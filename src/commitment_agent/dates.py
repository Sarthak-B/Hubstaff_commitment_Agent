"""Date parsing and matching for the many date styles people type into sheets."""

from __future__ import annotations

import datetime as dt
import re

from dateutil import parser as dparser

_COMMIT_RE = re.compile(r"^\s*(\d{1,2})\s*-\s*([A-Za-z]+)\s*-\s*(\d{4})\s*$")


def format_commitment_date(d: dt.date) -> str:
    """Matches the existing style: '6- September - 2026'."""
    return f"{d.day}- {d:%B} - {d.year}"


def parse_any_date(text: str, dayfirst: bool = True) -> dt.date | None:
    text = (text or "").strip()
    if not text:
        return None
    m = _COMMIT_RE.match(text)
    if m:
        try:
            return dt.datetime.strptime(f"{m[1]} {m[2]} {m[3]}", "%d %B %Y").date()
        except ValueError:
            try:
                return dt.datetime.strptime(f"{m[1]} {m[2]} {m[3]}", "%d %b %Y").date()
            except ValueError:
                return None
    if not re.search(r"\d", text) or len(text) > 40:
        return None
    try:
        return dparser.parse(text, dayfirst=dayfirst, fuzzy=False).date()
    except (ValueError, OverflowError):
        return None


def _ordinal(n: int) -> str:
    suffix = "th" if 11 <= n % 100 <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def date_patterns(d: dt.date) -> list[re.Pattern]:
    """Regexes that find day `d` written in common styles inside free text."""
    day, mon, yr = d.day, d.month, d.year
    months = [d.strftime("%B"), d.strftime("%b")]
    if d.strftime("%B") == "September":
        months.append("Sept")
    day_forms = [str(day), f"{day:02d}", _ordinal(day)]
    pats: list[str] = []
    for sep in ["/", "-", "."]:
        for dd in {str(day), f"{day:02d}"}:
            for mm in {str(mon), f"{mon:02d}"}:
                for yy in {str(yr), str(yr)[2:]}:
                    pats.append(rf"\b{dd}{re.escape(sep)}{mm}{re.escape(sep)}{yy}\b")
                    pats.append(rf"\b{mm}{re.escape(sep)}{dd}{re.escape(sep)}{yy}\b")
    pats.append(rf"\b{d.isoformat()}\b")
    for m in months:
        for dd in day_forms:
            pats.append(rf"\b{dd}\s*[-,/ ]?\s*(of\s+)?{m}\b")
            pats.append(rf"\b{m}\s*[-,/ ]?\s*{dd}\b")
    return [re.compile(p, re.IGNORECASE) for p in pats]


def mentions_date(text: str, patterns: list[re.Pattern]) -> bool:
    return any(p.search(text) for p in patterns)
