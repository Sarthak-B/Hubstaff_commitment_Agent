import contextlib
import datetime as dt
import json
from types import SimpleNamespace

from commitment_agent import runner


class FakeHub:
    def daily_seconds(self, day):
        return {}

    def late_night(self, day, tz, until="06:00"):
        return {}


def test_missing_reporting_link_is_skipped_and_nothing_written(monkeypatch):
    monkeypatch.setenv("EMPLOYEES", json.dumps([
        {"name": "Asha", "department": "Content", "type": "Intern",
         "commitment_url": "https://docs.google.com/spreadsheets/d/x/edit", "reporting_url": ""},
    ]))
    monkeypatch.setenv("ROSTER", "[]")
    opened = []
    monkeypatch.setattr(runner, "google_client", lambda creds: object())
    monkeypatch.setattr(runner, "ReportingReader", lambda model: object())
    monkeypatch.setattr(runner.CommitmentSheet, "open", classmethod(lambda cls, *a, **k: opened.append(a)))
    cfg = SimpleNamespace(hubstaff=lambda: contextlib.nullcontext(FakeHub()), google_credentials={},
                          groq_model="m", quiet_logs=True, report_max_chars=1000,
                          timezone="Asia/Kolkata", late_night_until="06:00")

    failures = runner.run(cfg, dt.date(2026, 12, 27))

    assert failures == 1
    assert opened == []  # the commitment sheet was never even opened
