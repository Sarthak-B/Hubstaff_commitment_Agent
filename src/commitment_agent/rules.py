"""Pure marking rules: no I/O. See RULES.md."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Mark(str, Enum):
    GREEN = "green"
    WHITE = "white"
    YELLOW = "yellow"
    RED = "red"


@dataclass
class Cell:
    value: str
    mark: Mark
    note: str = ""


@dataclass
class Settings:
    max_yellows: int = 2
    # "shared": hours and reporting violations use one counter; "separate": one counter each
    escalation_scope: str = "shared"
    # Copy a reason from the reporting sheet as a note even when hours are fine
    note_on_green: bool = False


@dataclass
class DayInput:
    tracked_seconds: int
    min_seconds: int
    report_updated: bool
    reason: str | None = None
    off_label: str | None = None  # WEEK OFF / LEAVE / holiday name from the roster
    prior_hours_violations: int = 0
    prior_report_violations: int = 0
    # Work after midnight on the next day, added when the day itself is short
    late_seconds: int = 0
    late_until: str = ""  # e.g. "4:10 AM"


@dataclass
class DayResult:
    hours: Cell
    report: Cell
    violations: list[str] = field(default_factory=list)  # "hours" / "report"


def format_seconds(seconds: int) -> str:
    seconds = max(0, int(seconds))
    return f"{seconds // 3600:02d}:{seconds % 3600 // 60:02d}:{seconds % 60:02d}"


def late_note(late_seconds: int, until: str) -> str:
    h, m = late_seconds // 3600, late_seconds % 3600 // 60
    return f"Worked late till {until} (+{h}:{m:02d} after midnight)"


def parse_hhmm(text: str) -> int:
    """'7:20' or '07:20:00' -> seconds."""
    parts = [int(p) for p in str(text).strip().split(":")]
    while len(parts) < 3:
        parts.append(0)
    h, m, s = parts[:3]
    return h * 3600 + m * 60 + s


def decide(inp: DayInput, settings: Settings | None = None) -> DayResult:
    s = settings or Settings()

    if inp.off_label:
        return DayResult(Cell(inp.off_label, Mark.WHITE), Cell("", Mark.WHITE))

    reason = (inp.reason or "").strip()
    result = DayResult(Cell("", Mark.GREEN), Cell("", Mark.GREEN))

    counters = {"hours": inp.prior_hours_violations, "report": inp.prior_report_violations}

    def violation(kind: str) -> Mark:
        key = kind if s.escalation_scope == "separate" else "shared"
        if key == "shared":
            count = counters["hours"] + counters["report"]
        else:
            count = counters[kind]
        counters[kind] += 1
        result.violations.append(kind)
        return Mark.YELLOW if count < s.max_yellows else Mark.RED

    # Column B: working hours (hours are written only when short)
    if inp.tracked_seconds >= inp.min_seconds:
        result.hours = Cell("", Mark.GREEN, reason if s.note_on_green else "")
    elif inp.late_seconds > 0:
        # Short day, but they kept working after midnight: show "day + night" and judge the total.
        total = inp.tracked_seconds + inp.late_seconds
        text = f"{format_seconds(inp.tracked_seconds)} + {format_seconds(inp.late_seconds)}"
        note = late_note(inp.late_seconds, inp.late_until)
        if total >= inp.min_seconds:
            result.hours = Cell(text, Mark.GREEN, note)
        elif reason:
            result.hours = Cell(text, Mark.WHITE, f"{note}\n\n{reason}")
        else:
            result.hours = Cell(text, violation("hours"), note)
    elif reason:
        result.hours = Cell(format_seconds(inp.tracked_seconds), Mark.WHITE, reason)
    else:
        result.hours = Cell(format_seconds(inp.tracked_seconds), violation("hours"))

    # Column C: reporting sheet updated before the run
    if inp.report_updated:
        result.report = Cell("", Mark.GREEN)
    elif reason:
        result.report = Cell("", Mark.WHITE, reason)
    else:
        result.report = Cell("", violation("report"))

    return result
