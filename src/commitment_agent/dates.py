"""Date parsing and matching for the many date styles people type into sheets."""

from __future__ import annotations

import datetime as dt
import re

from dateutil import parser as dparser

_COMMIT_RE = re.compile(r"^\s*(\d{1,2})\s*-\s*([A-Za-z]+)\s*-\s*(\d{4})\s*$")


def format_commitment_date(d: dt.date) -> str:
    """Matches the existing style: '6- September - 2026'."""
    return f"{d.day}- {d:%B} - {d.year}"


def parse_with_year_flag(text: str) -> tuple[dt.date | None, bool]:
    """Parse a commitment-sheet date; the flag says whether the text itself names a year.

    Many sheets write '28 December' or '3/1' with no year: those come back with has_year False
    so the caller can work the year out from the rows around them (see infer_years).
    """
    text = (text or "").strip()
    if not text or not re.search(r"\d", text) or len(text) > 40:
        return None, False
    if _COMMIT_RE.match(text):
        return parse_any_date(text), True
    try:
        a = dparser.parse(text, dayfirst=True, default=dt.datetime(2024, 1, 1))  # 2024: leap year, so 29 Feb parses
        b = dparser.parse(text, dayfirst=True, default=dt.datetime(2020, 1, 1))
    except (ValueError, OverflowError):
        return None, False
    return a.date(), a.year == b.year


def infer_years(parsed: list[tuple[dt.date | None, bool]], today: dt.date) -> list[dt.date | None]:
    """Give year-less dates a year, assuming rows run in date order.

    A year written in the sheet always wins. Between those, a year-less date takes the year of the
    row before it, moving to the next year when the date would otherwise jump back by more than a
    month (31 Dec -> 1 Jan). With no year anywhere, the years are chosen so the last row lands
    nearest to today.
    """
    years: list[int | None] = []
    prev: dt.date | None = None
    any_year = any(d and y for d, y in parsed)
    year = None
    for d, has_year in parsed:
        if d is None:
            years.append(None)
            continue
        if has_year:
            year, cur = d.year, d
        else:
            if year is None:
                year = prev.year if prev else next((x.year for x, y in parsed if x and y), 2000)
            cur = _replace_year(d, year)
            if prev and cur < prev - dt.timedelta(days=31):
                year += 1
                cur = _replace_year(d, year)
        years.append(cur.year)
        prev = cur
    if not any_year and prev:
        # Years so far are relative: move them all so the last row lands nearest to today.
        last_d = next(d for d, _ in reversed(parsed) if d)
        best = min((today.year + k for k in (-1, 0, 1)), key=lambda y: abs((_replace_year(last_d, y) - today).days))
        shift = best - prev.year
        years = [y + shift if y is not None else None for y in years]
    return [_replace_year(d, y) if d else None for (d, _), y in zip(parsed, years)]


def _replace_year(d: dt.date, year: int) -> dt.date:
    try:
        return d.replace(year=year)
    except ValueError:  # 29 Feb in a non-leap year
        return d.replace(year=year, day=28)


_MONTHS = [dt.date(2000, m, 1).strftime("%B") for m in range(1, 13)]


def format_like(sample: str, d: dt.date) -> str:
    """Write `d` in the same style as `sample`, e.g. '28-Dec-26', '3/1', '6 Jan 27', '1- July - 2026'."""
    ref, _ = parse_with_year_flag(sample)
    if not ref:
        return format_commitment_date(d)
    parts = re.findall(r"\d+|[A-Za-z]+|[^\dA-Za-z]+", sample.strip())
    out, used_day = [], False
    for tok in parts:
        if tok.isdigit():
            n = int(tok)
            if len(tok) == 4 and n == ref.year:
                out.append(str(d.year))
            elif n == ref.day and not used_day:
                used_day = True
                out.append(f"{d.day:0{len(tok)}d}" if tok.startswith("0") else str(d.day))
            elif n == ref.month:
                out.append(f"{d.month:0{len(tok)}d}" if tok.startswith("0") else str(d.month))
            elif len(tok) == 2 and n == ref.year % 100:
                out.append(f"{d.year % 100:02d}")
            else:
                return format_commitment_date(d)
        elif tok.isalpha() and any(m.lower().startswith(tok.lower()[:3]) for m in _MONTHS):
            name = d.strftime("%B") if len(tok) > 3 and tok.lower() in (m.lower() for m in _MONTHS) else d.strftime("%b")
            out.append(name.upper() if tok.isupper() and len(tok) > 1 else name)
        else:
            out.append(tok)
    text = "".join(out)
    check, _ = parse_with_year_flag(text)
    return text if check and (check.month, check.day) == (d.month, d.day) else format_commitment_date(d)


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
