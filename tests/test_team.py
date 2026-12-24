import datetime as dt
import json

from commitment_agent.rules import parse_hhmm
from commitment_agent.team import Team

EMP = json.dumps([
    {"name": "Riya Sharma", "department": "Content", "type": "Full-time", "hubstaff_name": "",
     "commitment_url": "https://c", "reporting_url": "https://r", "active": True},
    {"name": "Aman Gupta", "department": "Content", "type": "Intern", "hubstaff_name": "Aman G",
     "commitment_url": "https://c2", "reporting_url": "https://r2", "active": True},
    {"name": "Old Person", "department": "Design", "type": "Full-time", "active": False},
])
ROSTER = json.dumps([
    {"from": "2026-12-24", "to": "2026-12-26", "department": "Content", "employee": "", "status": "WEEK OFF"},
    {"from": "2026-12-25", "to": "2026-12-25", "department": "Content", "employee": "Riya Sharma", "status": "WORKING", "min_hours": "4:00"},
    {"from": "2026-12-30", "department": "ALL", "status": "HOLIDAY", "label": "Year end"},
])


def team():
    return Team.from_json(EMP, ROSTER)


def test_inactive_skipped_and_hubstaff_name_defaults():
    t = team()
    assert [e.name for e in t.employees] == ["Riya Sharma", "Aman Gupta"]
    assert t.employees[0].hubstaff_name == "Riya Sharma"
    assert t.employees[1].hubstaff_name == "Aman G"


def test_default_minimums():
    riya, aman = team().employees
    assert team().plan_for(riya, dt.date(2026, 12, 20)).min_seconds == parse_hhmm("7:20")
    assert team().plan_for(aman, dt.date(2026, 12, 20)).min_seconds == parse_hhmm("6:00")


def test_department_off_and_person_override():
    t = team()
    riya, aman = t.employees
    assert t.plan_for(aman, dt.date(2026, 12, 25)).off_label == "WEEK OFF"
    plan = t.plan_for(riya, dt.date(2026, 12, 25))  # her own WORKING row beats the department off
    assert plan.off_label is None and plan.min_seconds == parse_hhmm("4:00")


def test_all_holiday_uses_label():
    t = team()
    assert t.plan_for(t.employees[0], dt.date(2026, 12, 30)).off_label == "Year end"


def test_settings_override():
    t = Team.from_json(EMP, "[]", {"FULL_TIME_MIN": "8:00", "MAX_YELLOWS": "3"})
    assert t.plan_for(t.employees[0], dt.date(2026, 12, 1)).min_seconds == parse_hhmm("8:00")
    assert t.rule_settings().max_yellows == 3


def test_empty_variables():
    assert Team.from_json("", "").employees == []
