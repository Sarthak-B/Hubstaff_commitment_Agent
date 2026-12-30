"""Writes one person's extra hours from Hubstaff into the Notes column of their reporting sheet.

The reporting sheet's HR Calc tab reads lines like "Extra 2.5 hours" from the Notes column of
"Daily Reporting", so each day gets one line in that form:

    Extra 2.25 hours (Hubstaff 9:37 tracked, worked till 1:40 AM)

Rules:
- A day's work = Hubstaff time that day, minus 00:00-06:00 that morning (it belongs to the day
  before), plus 00:00-06:00 the next morning (late night).
- Off day (WEEK OFF / HOLIDAY in the row's notes or tasks): every hour is extra.
  Any other day, half days included: only hours above the minimum (7:20).
- Rounded to the nearest 0.25 h; nothing is written below 0.25 h.
- Re-running replaces the line it wrote before; anything else in the cell is kept.
"""

from __future__ import annotations

import datetime as dt
import logging
import re
from dataclasses import dataclass

import gspread

from .hubstaff_api import HubstaffAPI, normalize_name

log = logging.getLogger(__name__)

OFF_RE = re.compile(r"WEEK\s*OFF|HOLIDAY|BUT WORKED", re.I)
# "tomorrow's task - week off" is about the next day, not this one
TOMORROW_RE = re.compile(r"tomorrow.?s?\s*tasks?\b.*", re.I | re.S)
OURS_RE = re.compile(r"^\s*Extra [\d.]+ hours? \(Hubstaff[^\n]*\)\s*$", re.I)  # a line this job wrote
EPOCH = dt.date(1899, 12, 30)  # Google Sheets date serial 0


@dataclass
class DayWork:
    day: dt.date
    tracked: int  # Hubstaff time on the day itself
    worked: int  # tracked - this morning's early hours + next morning's early hours
    late_until: dt.datetime | None  # when the after-midnight work ended


def fmt_hours(h: float) -> str:
    return f"{h:.2f}".rstrip("0").rstrip(".")


def hhmm(seconds: int) -> str:
    return f"{seconds // 3600}:{seconds % 3600 // 60:02d}"


def extra_seconds(worked: int, min_seconds: int, tasks: str, notes: str) -> tuple[int, bool]:
    """(extra seconds, off day?)"""
    if OFF_RE.search(f"{TOMORROW_RE.sub('', tasks)}\n{notes}"):
        return worked, True
    return max(0, worked - min_seconds), False  # half days still need the full minimum


def note_line(w: DayWork, extra: int, off_day: bool) -> str:
    hours = round(extra / 3600 * 4) / 4
    if hours < 0.25:
        return ""
    detail = f"Hubstaff {hhmm(w.worked)} tracked"
    if off_day:
        detail += " on an off day"
    if w.late_until:
        detail += f", worked till {w.late_until.strftime('%-I:%M %p')}"
    return f"Extra {fmt_hours(hours)} {'hour' if hours == 1 else 'hours'} ({detail})"


def merge_note(existing: str, line: str) -> str:
    """Existing notes without our old line, plus the new line (if any)."""
    kept = [l for l in (existing or "").split("\n") if not OURS_RE.match(l)]
    while kept and not kept[-1].strip():
        kept.pop()
    if line:
        kept.append(line)
    return "\n".join(kept)


def day_work(hub: HubstaffAPI, name: str, days: list[dt.date], tz: str, until: str) -> dict[dt.date, DayWork]:
    key, uid = normalize_name(name), hub.user_id(name)
    daily = hub.daily_range(uid, min(days), max(days))
    early = {}  # date X -> work between 00:00 and `until` on X
    # Newest first, so once Hubstaff says 10-minute data is gone, older days skip the call.
    for d in sorted(set(days) | {d + dt.timedelta(days=1) for d in days}, reverse=True):
        early[d] = hub.late_night(d - dt.timedelta(days=1), tz, until, uid).get(key)
    out = {}
    for d in days:
        this_morning, next_morning = early.get(d), early.get(d + dt.timedelta(days=1))
        tracked = daily.get(d, 0)
        worked = tracked - (this_morning.seconds if this_morning else 0) + (next_morning.seconds if next_morning else 0)
        out[d] = DayWork(d, tracked, max(0, worked), next_morning.until if next_morning else None)
    return out


def reporting_tab(sh: gspread.Spreadsheet) -> gspread.Worksheet:
    for ws in sh.worksheets():
        if ws.title.strip().lower() == "daily reporting":
            return ws
    raise ValueError("No 'Daily Reporting' tab in the reporting sheet")


def _col(letter: str) -> int:
    """'A' -> 0, 'G' -> 6"""
    return gspread.utils.a1_to_rowcol(f"{letter}1")[1] - 1


def run(hub: HubstaffAPI, gc: gspread.Client, url: str, name: str, days: list[dt.date], min_seconds: int,
        tz: str, until: str, dry_run: bool = False, tasks_col: str = "B", notes_col: str = "C") -> dict[str, int]:
    """Dates are read from column A; `tasks_col` and `notes_col` say where the tasks and notes are."""
    if normalize_name(name) not in {normalize_name(n) for n in hub.names.values()}:
        raise ValueError(f"'{name}' is not a member in Hubstaff: check the Hubstaff name")
    ws = reporting_tab(gc.open_by_url(url))
    ti, ni = _col(tasks_col), _col(notes_col)
    last = gspread.utils.rowcol_to_a1(1, max(ti, ni) + 1).rstrip("1")
    grid = ws.get(f"A1:{last}", value_render_option=gspread.utils.ValueRenderOption.unformatted)
    cell = lambda r, i: str(r[i]) if len(r) > i and r[i] is not None else ""
    rows: dict[dt.date, tuple[int, str, str]] = {}
    for i, r in enumerate(grid, start=1):
        if r and isinstance(r[0], (int, float)) and 30000 < r[0] < 80000:
            rows[EPOCH + dt.timedelta(days=int(r[0]))] = (i, cell(r, ti), cell(r, ni))

    work = day_work(hub, name, days, tz, until)
    updates, stats = [], {"written": 0, "unchanged": 0, "no_row": 0, "days_with_extra": 0}
    for d in days:
        if d not in rows:
            stats["no_row"] += 1
            continue
        row, tasks, notes = rows[d]
        extra, off = extra_seconds(work[d].worked, min_seconds, tasks, notes)
        line = note_line(work[d], extra, off)
        stats["days_with_extra"] += bool(line)
        new = merge_note(notes, line)
        if new == (notes or "").rstrip("\n") or new == notes:
            stats["unchanged"] += 1
            continue
        updates.append({"range": f"{notes_col}{row}", "values": [[new]]})
        stats["written"] += 1
    if updates and not dry_run:
        ws.batch_update(updates, value_input_option="RAW")
    return stats
