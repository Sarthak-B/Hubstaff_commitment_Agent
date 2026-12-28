"""Google Sheets access: commitment sheets (read/write) and reporting sheets (read)."""

from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass, field

import gspread
from google.oauth2.service_account import Credentials

from .dates import date_patterns, format_like, infer_years, mentions_date, parse_with_year_flag
from .rules import Cell, Mark, parse_hhmm

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
TIME_RE = re.compile(r"^\s*\d{1,2}:\d{2}(:\d{2})?\s*$")
# "05:00:00 + 04:00:00": the day's hours plus work after midnight (written by the agent)
LATE_RE = re.compile(r"^\s*\d{1,2}:\d{2}(:\d{2})?\s*\+\s*\d{1,2}:\d{2}(:\d{2})?\s*$")


def is_off_label(typed: str) -> bool:
    """Text typed in column B that marks an off day (WEEK OFF, CL...), not hours or a colour word."""
    t = (typed or "").strip()
    return bool(t) and not TIME_RE.match(t) and not LATE_RE.match(t) and t.lower() not in ("green", "yellow", "red", "white")


def google_client(creds_info: dict) -> gspread.Client:
    # BackOffHTTPClient waits and retries when Google says "too many requests" (60 reads a minute).
    return gspread.authorize(Credentials.from_service_account_info(creds_info, scopes=SCOPES),
                             http_client=gspread.BackOffHTTPClient)


def _col_letter(i: int) -> str:
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


# ------------------------------------------------------------ Commitment sheet

def _classify(bg: dict | None) -> Mark:
    if not bg:
        return Mark.WHITE
    r, g, b = bg.get("red", 0), bg.get("green", 0), bg.get("blue", 0)
    if r > 0.85 and g > 0.85 and b < 0.5:
        return Mark.YELLOW
    if r > 0.75 and g < 0.45 and b < 0.45:
        return Mark.RED
    if g > 0.7 and r < 0.75 and b < 0.6:
        return Mark.GREEN
    return Mark.WHITE


@dataclass
class CommitmentRow:
    row: int  # 1-based
    day: dt.date
    hours_text: str
    hours_mark: Mark
    report_mark: Mark


@dataclass
class CommitmentSheet:
    ws: gspread.Worksheet
    rows: list[CommitmentRow] = field(default_factory=list)
    last_row: int = 1
    last_date_text: str = ""

    @classmethod
    def open(cls, gc: gspread.Client, url: str, tab: str = "") -> "CommitmentSheet":
        sh = gc.open_by_url(url)
        if tab:
            sheet = cls(sh.worksheet(tab))
            sheet.refresh()
            return sheet
        # No tab given: the first tab that actually holds dated rows (e.g. Jai Sahu's is "Sheet2").
        first = None
        for ws in sh.worksheets():
            sheet = cls(ws)
            sheet.refresh()
            if sheet.rows:
                return sheet
            first = first or sheet
        return first

    def refresh(self) -> None:
        title = self.ws.title.replace("'", "''")
        meta = self.ws.spreadsheet.fetch_sheet_metadata(params={
            "includeGridData": "true",
            "ranges": f"'{title}'!A1:C{max(self.ws.row_count, 2)}",
            "fields": "sheets.data.rowData.values(formattedValue,effectiveFormat.backgroundColor)",
        })
        row_data = meta["sheets"][0]["data"][0].get("rowData", [])[1:]  # row 1 is the header
        cells = [rd.get("values", []) for rd in row_data]
        texts = [(v[0].get("formattedValue", "") if v else "") for v in cells]
        # Some sheets write '28 December' or '3/1' with no year, so one sheet can hold several
        # '27 December' rows: work out each row's year from the rows around it.
        days = infer_years([parse_with_year_flag(t) for t in texts], dt.date.today())
        self.rows = []
        self.last_row = 1
        for i, (vals, text, day) in enumerate(zip(cells, texts, days), start=2):
            cell = lambda j: vals[j] if j < len(vals) else {}
            if not day:
                continue
            self.last_row, self.last_date_text = i, text
            self.rows.append(CommitmentRow(
                row=i, day=day,
                hours_text=cell(1).get("formattedValue", ""),
                hours_mark=_classify(cell(1).get("effectiveFormat", {}).get("backgroundColor")),
                report_mark=_classify(cell(2).get("effectiveFormat", {}).get("backgroundColor")),
            ))

    def find(self, day: dt.date) -> CommitmentRow | None:
        # If a date somehow appears twice, the newest (lowest in the sheet) row is the live one.
        return next((r for r in reversed(self.rows) if r.day == day), None)

    def ensure_row(self, day: dt.date) -> int:
        """Row for `day`, adding it (and any missing days before it) in the sheet's own date style."""
        existing = self.find(day)
        if existing:
            return existing.row
        last = self.rows[-1].day if self.rows else None
        if last and last > day:
            raise ValueError(f"{day} is missing from the commitment sheet, which already goes on to {last}")
        new_days = [last + dt.timedelta(days=k) for k in range(1, (day - last).days + 1)] if last else [day]
        if len(new_days) > 60:
            raise ValueError(f"commitment sheet stops at {last}; add rows up to {day} first")
        start = self.last_row + 1
        need = start + len(new_days) - 1 - self.ws.row_count
        if need > 0:
            self.ws.add_rows(need + 50)
        sample = self.last_date_text
        self.ws.update([[format_like(sample, d) if sample else format_like("1- January - 2000", d)] for d in new_days],
                       f"A{start}", value_input_option="RAW")
        self.refresh()
        found = self.find(day)
        if not found:
            raise ValueError(f"could not add a row for {day}")
        return found.row

    def prior_violations(self, day: dt.date, reset: str) -> tuple[int, int]:
        """Yellow/red cells in this period before `day`: (hours, reporting)."""
        hours = report = 0
        for r in self.rows:
            if r.day >= day:
                continue
            if reset == "monthly" and (r.day.year, r.day.month) != (day.year, day.month):
                continue
            hours += r.hours_mark in (Mark.YELLOW, Mark.RED)
            report += r.report_mark in (Mark.YELLOW, Mark.RED)
        return hours, report

    def write(self, row: int, hours: Cell, report: Cell, colors: dict[Mark, dict]) -> None:
        def cell_data(c: Cell) -> dict:
            data: dict = {"userEnteredFormat": {"backgroundColor": colors[c.mark]}, "note": c.note or ""}
            if TIME_RE.match(c.value):
                data["userEnteredValue"] = {"numberValue": parse_hhmm(c.value) / 86400}
                data["userEnteredFormat"]["numberFormat"] = {"type": "TIME", "pattern": "hh:mm:ss"}
            elif c.value:
                data["userEnteredValue"] = {"stringValue": c.value}
            return data

        self.ws.spreadsheet.batch_update({"requests": [{
            "updateCells": {
                "range": {"sheetId": self.ws.id, "startRowIndex": row - 1, "endRowIndex": row,
                          "startColumnIndex": 1, "endColumnIndex": 3},
                "rows": [{"values": [cell_data(hours), cell_data(report)]}],
                "fields": "userEnteredValue,userEnteredFormat.backgroundColor,userEnteredFormat.numberFormat,note",
            }
        }]})


# ------------------------------------------------------------- Reporting sheet

def _reporting_tabs(gc: gspread.Client, url: str) -> list[tuple[str, list[str]]]:
    """(tab title, one text line per row incl. cell notes) for every tab of a reporting sheet."""
    meta = gc.open_by_url(url).fetch_sheet_metadata(params={
        "includeGridData": "true",
        "fields": "sheets(properties.title,data.rowData.values(formattedValue,note))",
    })
    tabs = []
    for s in meta.get("sheets", []):
        lines: list[str] = []
        for i, rd in enumerate((s.get("data") or [{}])[0].get("rowData", []), start=1):
            parts = []
            for j, v in enumerate(rd.get("values", [])):
                text = (v.get("formattedValue") or "").strip()
                note = (v.get("note") or "").strip()
                if text:
                    parts.append(f"{_col_letter(j)}: {text}")
                if note:
                    parts.append(f"[note on {_col_letter(j)}{i}: {note}]")
            lines.append(f"row {i}: " + " | ".join(parts) if parts else "")
        tabs.append((s["properties"]["title"], lines))
    return tabs


def reporting_mentions(gc: gspread.Client, url: str, day: dt.date) -> bool:
    """True if any tab name or row of the reporting sheet mentions `day` (no LLM: used for reminders)."""
    pats = date_patterns(day)
    return any(mentions_date(title, pats) or any(line and mentions_date(line, pats) for line in lines)
               for title, lines in _reporting_tabs(gc, url))


def reporting_excerpt(gc: gspread.Client, url: str, day: dt.date,
                      window: int = 6, max_chars: int = 16_000) -> str:
    """Text view of every tab, focused on rows that mention `day`, including cell notes."""
    pats = date_patterns(day)
    tabs: list[tuple[str, list[str], set[int], bool]] = []
    any_match = False
    for title, lines in _reporting_tabs(gc, url):
        hits = {i for i, line in enumerate(lines) if line and mentions_date(line, pats)}
        title_hit = mentions_date(title, pats)
        any_match |= bool(hits) or title_hit
        tabs.append((title, lines, hits, title_hit))

    out: list[str] = []
    # Tabs that mention the date go first, so a length cut drops the least useful text.
    for title, lines, hits, title_hit in sorted(tabs, key=lambda t: not (t[2] or t[3])):
        keep: set[int] = set(range(min(3, len(lines))))  # headers
        if title_hit:
            keep |= set(range(len(lines)))
        for h in hits:
            keep |= set(range(max(0, h - window), min(len(lines), h + window + 1)))
        if not any_match:  # no date found anywhere: show the latest rows of each tab
            filled = [i for i, line in enumerate(lines) if line]
            keep |= set(filled[-40:])
        body = [lines[i] for i in sorted(keep) if lines[i]]
        if body:
            out.append(f"=== Tab: {title} ===\n" + "\n".join(body))
    text = "\n\n".join(out)
    if len(text) > max_chars:
        text = text[:max_chars] + "\n[... truncated ...]"
    return text
