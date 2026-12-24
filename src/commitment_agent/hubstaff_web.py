"""Reads Hubstaff tracked time through the web app with Playwright: no Hubstaff API.

Flow: sign in at account.hubstaff.com with email + password -> open the team
Time & Activity report for one day -> read every table row that has a member and a
duration -> total seconds per member name.
"""

from __future__ import annotations

import datetime as dt
import re
import time
import urllib.parse
from collections import defaultdict
from pathlib import Path

LOGIN_URL = "https://account.hubstaff.com/login"
DEFAULT_REPORT_URL = (
    "https://app.hubstaff.com/reports/{org_id}/team/time_and_activities"
    "?date={date}&date_end={date}&group_by=member"
)
DEBUG_DIR = Path("debug")
DURATION_RE = re.compile(r"^\s*(\d{1,3}):(\d{2})(?::(\d{2}))?\s*$")


class HubstaffWebError(RuntimeError):
    pass


def normalize_name(name: str) -> str:
    return re.sub(r"\s+", " ", name or "").strip().lower()


def _duration_seconds(text: str) -> int | None:
    m = DURATION_RE.match(text or "")
    if not m:
        return None
    return int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3] or 0)


# JS run in the page: every table-ish row as a list of cell texts (HTML tables and ARIA grids).
_ROWS_JS = """
() => {
  const rows = [];
  const push = (cells) => rows.push(cells.map(c => (c.innerText || '').trim().split('\\n')[0].trim()));
  document.querySelectorAll('tr').forEach(tr => push([...tr.querySelectorAll('th,td')]));
  document.querySelectorAll('[role=row]').forEach(r => {
    if (r.tagName !== 'TR') push([...r.querySelectorAll('[role=cell],[role=gridcell],[role=columnheader]')]);
  });
  return rows;
}
"""


def parse_rows(rows: list[list[str]], time_header: str = "Time") -> dict[str, int]:
    """Member name -> total seconds. Uses the column headed `time_header`, else the first duration cell."""
    time_idx: int | None = None
    for cells in rows:
        lowered = [c.strip().lower() for c in cells]
        if time_header.lower() in lowered and not any(_duration_seconds(c) is not None for c in cells):
            time_idx = lowered.index(time_header.lower())
            break

    totals: dict[str, int] = defaultdict(int)
    for cells in rows:
        durations = [(i, s) for i, c in enumerate(cells) if (s := _duration_seconds(c)) is not None]
        if not durations:
            continue
        name = next((c for c in cells if c and _duration_seconds(c) is None and not c.endswith("%")), "")
        if not name or normalize_name(name) in ("total", "totals", "grand total"):
            continue
        if time_idx is not None and time_idx < len(cells) and _duration_seconds(cells[time_idx]) is not None:
            seconds = _duration_seconds(cells[time_idx])
        else:
            seconds = durations[0][1]
        totals[normalize_name(name)] += seconds or 0
    return dict(totals)


class HubstaffWeb:
    def __init__(self, email: str, password: str, org_id: str = "", report_url: str = "",
                 time_header: str = "Time", headless: bool = True):
        self.email, self.password = email, password
        self.org_id = org_id
        self.report_url = report_url or DEFAULT_REPORT_URL
        self.time_header = time_header
        self.headless = headless

    def __enter__(self) -> "HubstaffWeb":
        from playwright.sync_api import sync_playwright

        self._pw = sync_playwright().start()
        self._browser = self._pw.chromium.launch(headless=self.headless)
        self.page = self._browser.new_context(viewport={"width": 1600, "height": 1000}).new_page()
        self.page.set_default_timeout(45_000)
        try:
            self._login()
        except Exception:
            self.snapshot("login_failed")
            self.__exit__(None, None, None)
            raise
        return self

    def __exit__(self, *exc) -> None:
        try:
            self._browser.close()
        finally:
            self._pw.stop()

    def snapshot(self, name: str) -> None:
        """Screenshot + HTML into debug/ (gitignored) for troubleshooting."""
        DEBUG_DIR.mkdir(exist_ok=True)
        try:
            self.page.screenshot(path=str(DEBUG_DIR / f"{name}.png"), full_page=True)
            (DEBUG_DIR / f"{name}.html").write_text(self.page.content())
        except Exception:
            pass

    def _login(self) -> None:
        page = self.page
        page.goto(LOGIN_URL, wait_until="domcontentloaded")
        page.get_by_test_id("login-email").fill(self.email)
        page.get_by_test_id("login-password").fill(self.password)
        page.get_by_test_id("login-submit").click()

        deadline = time.time() + 60
        while time.time() < deadline:
            host = urllib.parse.urlparse(page.url)
            if host.netloc == "app.hubstaff.com":
                break
            try:
                body = page.content().lower()
            except Exception:  # mid-navigation
                page.wait_for_timeout(500)
                continue
            if "invalid email or password" in body or "invalid login" in body:
                raise HubstaffWebError("Hubstaff rejected the email or password")
            if "two_factor" in host.path or "otp" in host.path or 'autocomplete="one-time-code"' in body:
                raise HubstaffWebError("Hubstaff is asking for a 2-step verification code; "
                                       "turn off 2FA on the automation account")
            if host.netloc == "account.hubstaff.com" and host.path not in ("/login", "/users/sign_in"):
                page.goto("https://app.hubstaff.com/", wait_until="domcontentloaded")
            page.wait_for_timeout(500)
        else:
            raise HubstaffWebError(f"Did not reach the Hubstaff app after login (stuck at {page.url})")

        page.wait_for_load_state("networkidle")
        if not self.org_id:
            self.org_id = self._find_org_id()

    def _find_org_id(self) -> str:
        candidates = [self.page.url] + self.page.eval_on_selector_all("a[href]", "els => els.map(e => e.href)")
        ids = []
        for href in candidates:
            for m in re.finditer(r"/(?:organizations|reports|dashboard)/(\d+)", href):
                ids.append(m[1])
        if not ids:
            self.snapshot("org_id_not_found")
            raise HubstaffWebError("Could not find the organization ID after login; set HUBSTAFF_ORG_ID")
        return max(set(ids), key=ids.count)

    def daily_seconds(self, day: dt.date) -> dict[str, int]:
        """Normalized member name -> tracked seconds for `day`."""
        page = self.page
        page.goto(self.report_url.format(org_id=self.org_id, date=day.isoformat()), wait_until="domcontentloaded")
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(1500)
        # Scroll to the bottom so lazily-loaded rows render
        last = -1
        for _ in range(30):
            height = page.evaluate("() => { window.scrollTo(0, document.body.scrollHeight); return document.body.scrollHeight }")
            page.wait_for_timeout(400)
            if height == last:
                break
            last = height
        rows = page.evaluate(_ROWS_JS)
        totals = parse_rows(rows, self.time_header)
        if not totals:
            self.snapshot(f"report_{day.isoformat()}")
            body = page.inner_text("body").lower()
            if "no data" in body or "no activity" in body or "no time" in body:
                return {}
            raise HubstaffWebError(
                "Could not read any member times from the Hubstaff report page. A screenshot and the HTML "
                "were saved in debug/. Check HUBSTAFF_REPORT_URL / HUBSTAFF_TIME_COLUMN.")
        return totals
