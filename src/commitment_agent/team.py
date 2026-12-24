"""Who to check and when: employees + roster, managed from the dashboard and stored as
JSON in the GitHub repo variables EMPLOYEES and ROSTER. Rule settings come from optional
variables with sensible defaults."""

from __future__ import annotations

import datetime as dt
import json
import os
from dataclasses import dataclass

from .dates import parse_any_date
from .rules import Mark, Settings, parse_hhmm

OFF_STATUSES = {"WEEK OFF", "LEAVE", "HOLIDAY", "SUNDAY", "OFF"}


def _hex_to_rgb(hex_color: str) -> dict:
    h = hex_color.lstrip("#")
    return {"red": int(h[0:2], 16) / 255, "green": int(h[2:4], 16) / 255, "blue": int(h[4:6], 16) / 255}


@dataclass
class Employee:
    name: str
    department: str
    type: str
    hubstaff_name: str  # as shown in Hubstaff reports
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
class Team:
    employees: list[Employee]
    roster: list[RosterEntry]
    settings: dict[str, str]

    @classmethod
    def from_json(cls, employees_json: str, roster_json: str, settings: dict[str, str] | None = None) -> "Team":
        employees = []
        for e in json.loads(employees_json or "[]"):
            if not e.get("name", "").strip() or e.get("active", True) is False:
                continue
            employees.append(Employee(
                name=e["name"].strip(), department=e.get("department", "").strip(), type=e.get("type", "Full-time"),
                hubstaff_name=(e.get("hubstaff_name", "").strip() or e["name"].strip()),
                commitment_url=e.get("commitment_url", "").strip(), commitment_tab=e.get("commitment_tab", "").strip(),
                reporting_url=e.get("reporting_url", "").strip()))
        roster = []
        for r in json.loads(roster_json or "[]"):
            start = parse_any_date(r.get("from", ""))
            if not start:
                continue
            roster.append(RosterEntry(start, parse_any_date(r.get("to", "")) or start, r.get("department", "ALL"),
                                      r.get("employee", "").strip(), r.get("status", ""), r.get("label", ""),
                                      r.get("min_hours", "")))
        return cls(employees, roster, settings or {})

    @classmethod
    def from_env(cls) -> "Team":
        keys = ["FULL_TIME_MIN", "INTERN_MIN", "MAX_YELLOWS", "ESCALATION_SCOPE", "ESCALATION_RESET",
                "NOTE_ON_GREEN", "COLOR_GREEN", "COLOR_YELLOW", "COLOR_RED"]
        settings = {k: os.environ[k].strip() for k in keys if os.environ.get(k, "").strip()}
        return cls.from_json(os.environ.get("EMPLOYEES", ""), os.environ.get("ROSTER", ""), settings)

    def setting(self, key: str, default: str) -> str:
        return self.settings.get(key) or default

    def rule_settings(self) -> Settings:
        return Settings(
            max_yellows=int(self.setting("MAX_YELLOWS", "2")),
            escalation_scope=self.setting("ESCALATION_SCOPE", "shared").lower(),
            note_on_green=self.setting("NOTE_ON_GREEN", "no").lower() in ("yes", "true", "1"),
        )

    def escalation_reset(self) -> str:
        return self.setting("ESCALATION_RESET", "monthly").lower()

    def colors(self) -> dict[Mark, dict]:
        return {
            Mark.GREEN: _hex_to_rgb(self.setting("COLOR_GREEN", "#74F94B")),
            Mark.YELLOW: _hex_to_rgb(self.setting("COLOR_YELLOW", "#FFFF00")),
            Mark.RED: _hex_to_rgb(self.setting("COLOR_RED", "#FF0000")),
            Mark.WHITE: {"red": 1, "green": 1, "blue": 1},
        }

    def plan_for(self, emp: Employee, day: dt.date) -> DayPlan:
        default_min = parse_hhmm(self.setting("INTERN_MIN", "6:00") if emp.is_intern else self.setting("FULL_TIME_MIN", "7:20"))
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
