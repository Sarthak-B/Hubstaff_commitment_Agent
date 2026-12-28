import datetime as dt
import json

from commitment_agent import reminders
from commitment_agent.team import Team

DAY = dt.date(2026, 12, 27)


def _team(monkeypatch, roster=()):
    monkeypatch.setenv("EMPLOYEES", json.dumps([
        {"name": "Riya", "department": "Content", "type": "Intern", "hubstaff_name": "Riya Sharma",
         "commitment_url": "c1", "reporting_url": "r1"},
        {"name": "Aman", "department": "Content", "type": "Intern", "hubstaff_name": "Aman Gupta",
         "commitment_url": "c2", "reporting_url": "r2"},
        {"name": "Nolink", "department": "Content", "type": "Intern", "commitment_url": "c3", "reporting_url": ""},
        {"name": "Unknown", "department": "Content", "type": "Intern", "commitment_url": "c4", "reporting_url": "r4"},
    ]))
    monkeypatch.setenv("ROSTER", json.dumps(list(roster)))
    return Team.from_env()


class FakeSheet:
    def __init__(self, typed=""):
        self.typed = typed

    def find(self, day):
        return type("Row", (), {"hours_text": self.typed})() if self.typed else None


def test_reminds_only_people_missing_yesterday(monkeypatch):
    team = _team(monkeypatch)
    updated = {"r1"}  # Riya already reported
    monkeypatch.setattr(reminders.CommitmentSheet, "open", classmethod(lambda cls, gc, url, tab="": FakeSheet()))
    monkeypatch.setattr(reminders, "reporting_mentions", lambda gc, url, day: url in updated)
    emails = {"riya sharma": "riya@x.com", "aman gupta": "aman@x.com"}

    due, no_email, unreadable = reminders.due(team, None, DAY, emails)

    assert [r.email for r in due] == ["aman@x.com"]
    assert no_email == 1  # "Unknown" has no Hubstaff match
    assert unreadable == 0


def test_skips_off_day_typed_in_sheet(monkeypatch):
    team = _team(monkeypatch)
    monkeypatch.setattr(reminders.CommitmentSheet, "open",
                        classmethod(lambda cls, gc, url, tab="": FakeSheet("WEEK OFF" if url == "c2" else "")))
    monkeypatch.setattr(reminders, "reporting_mentions", lambda gc, url, day: False)
    due, _, _ = reminders.due(team, None, DAY, {"riya sharma": "riya@x.com", "aman gupta": "aman@x.com"})
    assert [r.employee.name for r in due] == ["Riya"]


def test_message():
    team_emp = type("E", (), {"name": "Riya", "hubstaff_name": "Riya Sharma", "reporting_url": "https://r"})()
    m = reminders.message(reminders.Reminder(team_emp, "riya@x.com"), DAY, "11:15 AM", "hr@x.com")
    assert m["To"] == "riya@x.com" and "11:15 AM" in m["Subject"] and "27 Dec" in m["Subject"]
    assert "Hi Riya," in m.get_content() and "https://r" in m.get_content()
