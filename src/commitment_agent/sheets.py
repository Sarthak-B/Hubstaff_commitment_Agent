"""Google Sheets access: Control Panel, commitment sheets and reporting sheets."""

from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass, field

import gspread
from google.oauth2.service_account import Credentials

from .dates import date_patterns, format_commitment_date, mentions_date, parse_any_date
from .rules import Cell, Mark, Settings, parse_hhmm

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
TIME_RE = re.compile(r"^\s*\d{1,2}:\d{2}(:\d{2})?\s*$")


def google_client(creds_info: dict) -> gspread.Client:
    return gspread.authorize(Credentials.from_service_account_info(creds_info, scopes=SCOPES))


def _col_letter(i: int) -> str:
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


def _hex_to_rgb(hex_color: str) -> dict:
    h = hex_color.lstrip("#")
    return {"red": int(h[0:2], 16) / 255, "green": int(h[2:4], 16) / 255, "blue": int(h[4:6], 16) / 255}


# ---------------------------------------------------------------- Control Panel

EMPLOYEE_HEADERS = [
    "Name", "Department", "Type", "Hubstaff Name",
    "Commitment Sheet URL", "Commitment Tab", "Reporting Sheet URL", "Active",
]
ROSTER_HEADERS = ["From Date", "To Date", "Department", "Employee", "Status", "Label", "Min Hours"]
SETTINGS_ROWS = [
    ["Key", "Value", "Meaning"],
    ["FULL_TIME_MIN", "7:20", "Minimum hours for full-time members"],
    ["INTERN_MIN", "6:00", "Minimum hours for interns"],
    ["MAX_YELLOWS", "2", "Yellows allowed before every violation turns red"],
    ["ESCALATION_SCOPE", "shared", "shared = hours + reporting yellows count together; separate = counted apart"],
    ["ESCALATION_RESET", "monthly", "monthly = yellow count restarts each month; never = whole sheet"],
    ["NOTE_ON_GREEN", "no", "yes = copy reporting-sheet remarks as a note even on green days"],
    ["COLOR_GREEN", "#74F94B", "Colour used for green"],
    ["COLOR_YELLOW", "#FFFF00", "Colour used for yellow"],
    ["COLOR_RED", "#FF0000", "Colour used for red"],
]
LOG_HEADERS = ["Run At", "Date", "Employee", "Department", "Tracked", "Working Hours", "Reporting", "Reason", "Status"]
OFF_STATUSES = {"WEEK OFF", "LEAVE", "HOLIDAY", "SUNDAY", "OFF"}


@dataclass
class Employee:
    name: str
    department: str
    type: str
    hubstaff_name: str  # exactly as shown in Hubstaff reports; empty = same as Name
    commitment_url: str
    commitment_tab: str
    reporting_url: str

    @property
    def is_intern(self) -> bool:
        return self.type.strip().lower().startswith("intern")


@dataclass
class RosterEntry:
    start: dt.date
    end: dt.date
    department: str
    employee: str
    status: str
    label: str
    min_hours: str

    def applies(self, emp: Employee, day: dt.date) -> bool:
        if not (self.start <= day <= self.end):
            return False
        if self.employee:
            return self.employee.strip().lower() == emp.name.strip().lower()
        dept = self.department.strip().lower()
        return dept in ("all", "") or dept == emp.department.strip().lower()

    @property
    def specificity(self) -> int:
        return 2 if self.employee else (1 if self.department.strip().lower() not in ("all", "") else 0)


@dataclass
class DayPlan:
    off_label: str | None
    min_seconds: int


@dataclass
class ControlPanel:
    employees: list[Employee]
    roster: list[RosterEntry]
    settings: dict[str, str]
    log_ws: gspread.Worksheet | None = None

    def rule_settings(self) -> Settings:
        return Settings(
            max_yellows=int(self.settings.get("MAX_YELLOWS", "2")),
            escalation_scope=self.settings.get("ESCALATION_SCOPE", "shared").strip().lower(),
            note_on_green=self.settings.get("NOTE_ON_GREEN", "no").strip().lower() in ("yes", "true", "1"),
        )

    def colors(self) -> dict[Mark, dict]:
        return {
            Mark.GREEN: _hex_to_rgb(self.settings.get("COLOR_GREEN", "#74F94B")),
            Mark.YELLOW: _hex_to_rgb(self.settings.get("COLOR_YELLOW", "#FFFF00")),
            Mark.RED: _hex_to_rgb(self.settings.get("COLOR_RED", "#FF0000")),
            Mark.WHITE: {"red": 1, "green": 1, "blue": 1},
        }

    def plan_for(self, emp: Employee, day: dt.date) -> DayPlan:
        default_min = parse_hhmm(self.settings.get("INTERN_MIN" if emp.is_intern else "FULL_TIME_MIN",
                                                   "6:00" if emp.is_intern else "7:20"))
        entries = sorted((r for r in self.roster if r.applies(emp, day)), key=lambda r: r.specificity, reverse=True)
        if not entries:
            return DayPlan(None, default_min)
        top = entries[0]
        status = top.status.strip().upper()
        if status in OFF_STATUSES:
            return DayPlan(top.label.strip() or status, default_min)
        if top.min_hours.strip():
            return DayPlan(None, parse_hhmm(top.min_hours))
        if status == "HALF DAY":
            return DayPlan(None, default_min // 2)
        return DayPlan(None, default_min)

    def log(self, rows: list[list]) -> None:
        if self.log_ws is not None and rows:
            self.log_ws.append_rows(rows, value_input_option="USER_ENTERED")


def _records(ws: gspread.Worksheet) -> list[dict]:
    values = ws.get_all_values()
    if not values:
        return []
    headers = [h.strip() for h in values[0]]
    return [dict(zip(headers, row + [""] * (len(headers) - len(row)))) for row in values[1:] if any(row)]


def _ensure_tab(sh: gspread.Spreadsheet, title: str, header_rows: list[list[str]]) -> gspread.Worksheet:
    try:
        return sh.worksheet(title)
    except gspread.WorksheetNotFound:
        ws = sh.add_worksheet(title, rows=200, cols=max(len(r) for r in header_rows) + 2)
        ws.update(header_rows, "A1")
        ws.format("1:1", {"textFormat": {"bold": True}, "backgroundColor": _hex_to_rgb("#F4A63C")})
        ws.freeze(rows=1)
        return ws


def init_control_panel(gc: gspread.Client, spreadsheet_id: str) -> None:
    sh = gc.open_by_key(spreadsheet_id)
    _ensure_tab(sh, "Employees", [EMPLOYEE_HEADERS])
    _ensure_tab(sh, "Roster", [ROSTER_HEADERS])
    _ensure_tab(sh, "Settings", SETTINGS_ROWS)
    _ensure_tab(sh, "Run Log", [LOG_HEADERS])


def load_control_panel(gc: gspread.Client, spreadsheet_id: str) -> ControlPanel:
    sh = gc.open_by_key(spreadsheet_id)
    employees = [
        Employee(
            name=r["Name"].strip(), department=r["Department"].strip(), type=r["Type"].strip(),
            hubstaff_name=(r.get("Hubstaff Name", "").strip() or r["Name"].strip()),
            commitment_url=r["Commitment Sheet URL"].strip(),
            commitment_tab=r.get("Commitment Tab", "").strip(), reporting_url=r["Reporting Sheet URL"].strip(),
        )
        for r in _records(sh.worksheet("Employees"))
        if r.get("Name") and r.get("Active", "Yes").strip().lower() not in ("no", "n", "false", "0")
    ]
    roster = []
    for r in _records(sh.worksheet("Roster")):
        start = parse_any_date(r.get("From Date", ""))
        if not start:
            continue
        end = parse_any_date(r.get("To Date", "")) or start
        roster.append(RosterEntry(start, end, r.get("Department", ""), r.get("Employee", "").strip(),
                                  r.get("Status", ""), r.get("Label", ""), r.get("Min Hours", "")))
    settings = {r["Key"].strip(): r["Value"].strip() for r in _records(sh.worksheet("Settings")) if r.get("Key")}
    try:
        log_ws = sh.worksheet("Run Log")
    except gspread.WorksheetNotFound:
        log_ws = None
    return ControlPanel(employees, roster, settings, log_ws)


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

    @classmethod
    def open(cls, gc: gspread.Client, url: str, tab: str = "") -> "CommitmentSheet":
        sh = gc.open_by_url(url)
        ws = sh.worksheet(tab) if tab else sh.get_worksheet(0)
        sheet = cls(ws)
        sheet.refresh()
        return sheet

    def refresh(self) -> None:
        title = self.ws.title.replace("'", "''")
        meta = self.ws.spreadsheet.fetch_sheet_metadata(params={
            "includeGridData": "true",
            "ranges": f"'{title}'!A1:C{max(self.ws.row_count, 2)}",
            "fields": "sheets.data.rowData.values(formattedValue,effectiveFormat.backgroundColor)",
        })
        row_data = meta["sheets"][0]["data"][0].get("rowData", [])
        self.rows = []
        self.last_row = 1
        for i, rd in enumerate(row_data, start=1):
            vals = rd.get("values", [])
            cell = lambda j: vals[j] if j < len(vals) else {}
            day = parse_any_date(cell(0).get("formattedValue", ""))
            if i == 1 or not day:
                continue
            self.last_row = i
            self.rows.append(CommitmentRow(
                row=i, day=day,
                hours_text=cell(1).get("formattedValue", ""),
                hours_mark=_classify(cell(1).get("effectiveFormat", {}).get("backgroundColor")),
                report_mark=_classify(cell(2).get("effectiveFormat", {}).get("backgroundColor")),
            ))

    def find(self, day: dt.date) -> CommitmentRow | None:
        return next((r for r in self.rows if r.day == day), None)

    def ensure_row(self, day: dt.date) -> int:
        existing = self.find(day)
        if existing:
            return existing.row
        row = self.last_row + 1
        if row > self.ws.row_count:
            self.ws.add_rows(50)
        self.ws.update([[format_commitment_date(day)]], f"A{row}", value_input_option="RAW")
        self.refresh()
        return row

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

def reporting_excerpt(gc: gspread.Client, url: str, day: dt.date,
                      window: int = 6, max_chars: int = 16_000) -> str:
    """Text view of every tab, focused on rows that mention `day`, including cell notes."""
    sh = gc.open_by_url(url)
    meta = sh.fetch_sheet_metadata(params={
        "includeGridData": "true",
        "fields": "sheets(properties.title,data.rowData.values(formattedValue,note))",
    })
    pats = date_patterns(day)
    tabs: list[tuple[str, list[str], set[int], bool]] = []
    any_match = False
    for s in meta.get("sheets", []):
        title = s["properties"]["title"]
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
