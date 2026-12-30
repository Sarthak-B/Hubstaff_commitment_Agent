"""Reads Hubstaff tracked time through the Hubstaff API v2 with an organization access token.

No browser and no login: the token (Hubstaff > Settings > Organization > API tokens) is sent
as a bearer token. It sees only what the member it is assigned to can see, so it must be
assigned to an owner or manager.
"""

from __future__ import annotations

import datetime as dt
import logging
import re
import time
from collections import defaultdict
from dataclasses import dataclass
from zoneinfo import ZoneInfo

import requests

API = "https://api.hubstaff.com/v2"
PAGE_LIMIT = 500


class HubstaffError(RuntimeError):
    pass


class SlotsUnavailable(HubstaffError):
    """Hubstaff won't give 10-minute activity slots for that time (too far back)."""


@dataclass
class LateNight:
    seconds: int
    until: dt.datetime  # local time the last after-midnight work ended


def _parse_time(text: str) -> dt.datetime:
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00"))


def sum_late_night(slots: list[dict], names: dict[int, str], tz: str) -> dict[str, LateNight]:
    """10-minute activity slots -> normalized member name -> tracked seconds and when the work ended."""
    out: dict[str, LateNight] = {}
    for a in slots:
        name, start = names.get(a.get("user_id")), a.get("starts_at") or a.get("time_slot")
        tracked = int(a.get("tracked") or 0)
        if not name or not start or tracked <= 0:
            continue
        end = (_parse_time(start) + dt.timedelta(seconds=tracked)).astimezone(ZoneInfo(tz))
        key = normalize_name(name)
        cur = out.get(key)
        out[key] = LateNight((cur.seconds if cur else 0) + tracked, max(end, cur.until) if cur else end)
    return out


def normalize_name(name: str) -> str:
    return re.sub(r"\s+", " ", name or "").strip().lower()


def sum_tracked(activities: list[dict], names: dict[int, str]) -> dict[str, int]:
    """Daily activity rows (one per user/project/task) -> normalized member name -> total seconds."""
    totals: dict[str, int] = defaultdict(int)
    for a in activities:
        name = names.get(a.get("user_id"))
        if name:
            totals[normalize_name(name)] += int(a.get("tracked") or 0)
    return dict(totals)


class HubstaffAPI:
    def __init__(self, token: str, org_id: str = ""):
        self.org_id = org_id
        self.s = requests.Session()
        self.s.headers.update({"Authorization": f"Bearer {token}", "Accept": "application/json"})
        self.names: dict[int, str] = {}  # user_id -> name
        self.emails: dict[int, str] = {}  # user_id -> email

    def __enter__(self) -> "HubstaffAPI":
        if not self.org_id:
            self.org_id = self._find_org_id()
        members = self._all(f"/organizations/{self.org_id}/members", "members", {"include[]": "users"},
                            sideload=self._remember_users)
        if len(members) <= 1:
            raise HubstaffError(
                "The Hubstaff token sees only one member, so it is assigned to a regular member. Create a "
                "token assigned to an owner or manager (Hubstaff > Settings > Organization > API tokens) "
                "and put it in the HUBSTAFF_API_TOKEN secret.")
        self.member_count = len(members)
        return self

    def __exit__(self, *exc) -> None:
        self.s.close()

    def _get(self, path: str, params: dict) -> dict:
        for attempt in range(4):
            r = self.s.get(API + path, params=params, timeout=60)
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(int(r.headers.get("Retry-After") or 5 * (attempt + 1)))
                continue
            if r.status_code == 401:
                raise HubstaffError("Hubstaff rejected the token (expired, revoked, or its member left). "
                                    "Create a new one and update the HUBSTAFF_API_TOKEN secret.")
            if r.status_code == 400 and path.endswith("/activities"):
                raise SlotsUnavailable(r.text[:300])
            if r.status_code == 403:
                raise HubstaffError(f"The Hubstaff token is not allowed to read {path}: assign it to an owner or manager.")
            r.raise_for_status()
            return r.json()
        raise HubstaffError(f"Hubstaff API kept failing for {path} (HTTP {r.status_code})")

    def _all(self, path: str, key: str, params: dict, sideload=None) -> list[dict]:
        items: list[dict] = []
        params = {**params, "page_limit": PAGE_LIMIT}
        while True:
            data = self._get(path, params)
            items += data.get(key, [])
            if sideload:
                sideload(data)
            nxt = (data.get("pagination") or {}).get("next_page_start_id")
            if not nxt:
                return items
            params["page_start_id"] = nxt

    def _remember_users(self, data: dict) -> None:
        for u in data.get("users", []):
            self.names[u["id"]] = u.get("name") or f"{u.get('first_name', '')} {u.get('last_name', '')}"
            if u.get("email"):
                self.emails[u["id"]] = u["email"]

    def _find_org_id(self) -> str:
        orgs = self._get("/organizations", {}).get("organizations", [])
        if len(orgs) != 1:
            raise HubstaffError(f"The token sees {len(orgs)} organizations; set the HUBSTAFF_ORG_ID variable")
        return str(orgs[0]["id"])

    def member_emails(self) -> dict[str, str]:
        """Normalized member name -> email, for everyone the token can see."""
        return {normalize_name(n): self.emails[uid] for uid, n in self.names.items() if uid in self.emails}

    def user_id(self, name: str) -> int | None:
        key = normalize_name(name)
        return next((uid for uid, n in self.names.items() if normalize_name(n) == key), None)

    def late_night(self, day: dt.date, tz: str, until: str = "06:00",
                   user_id: int | None = None) -> dict[str, LateNight]:
        """Work tracked after midnight following `day` (00:00 to `until` on day+1, local time)."""
        zone, nxt = ZoneInfo(tz), day + dt.timedelta(days=1)
        floor = getattr(self, "_slot_floor", None)
        if floor and nxt <= floor:
            return {}  # older than Hubstaff keeps 10-minute slots
        h, m = (int(x) for x in until.split(":")[:2])
        start = dt.datetime.combine(nxt, dt.time(0, 0), zone).astimezone(dt.timezone.utc)
        stop = dt.datetime.combine(nxt, dt.time(h, m), zone).astimezone(dt.timezone.utc)
        params = {"time_slot[start]": start.isoformat().replace("+00:00", "Z"),
                  "time_slot[stop]": stop.isoformat().replace("+00:00", "Z")}
        if user_id:
            params["user_ids[]"] = user_id
        try:
            slots = self._all(f"/organizations/{self.org_id}/activities", "activities", params)
        except SlotsUnavailable as e:
            # Older than Hubstaff keeps 10-minute slots: no after-midnight split, daily totals only.
            logging.getLogger(__name__).warning("No 10-minute Hubstaff data for %s and earlier days: %s", nxt, e)
            m_ = re.search(r"retention limit date of (\d{4}-\d{2}-\d{2})", str(e))
            self._slot_floor = dt.date.fromisoformat(m_[1]) - dt.timedelta(days=1) if m_ else nxt
            return {}
        return sum_late_night(slots, self.names, tz)

    def daily_range(self, user_id: int, start: dt.date, stop: dt.date) -> dict[dt.date, int]:
        """date -> tracked seconds for one member, fetched 31 days at a time."""
        out: dict[dt.date, int] = defaultdict(int)
        a = start
        while a <= stop:
            b = min(stop, a + dt.timedelta(days=30))
            for r in self._all(f"/organizations/{self.org_id}/activities/daily", "daily_activities",
                               {"date[start]": a.isoformat(), "date[stop]": b.isoformat(), "user_ids[]": user_id}):
                if r.get("user_id") == user_id:
                    out[dt.date.fromisoformat(r["date"])] += int(r.get("tracked") or 0)
            a = b + dt.timedelta(days=1)
        return dict(out)

    def daily_seconds(self, day: dt.date) -> dict[str, int]:
        """Normalized member name -> tracked seconds for `day`."""
        rows = self._all(f"/organizations/{self.org_id}/activities/daily", "daily_activities",
                         {"date[start]": day.isoformat(), "date[stop]": day.isoformat(), "include[]": "users"},
                         sideload=self._remember_users)
        return sum_tracked(rows, self.names)
