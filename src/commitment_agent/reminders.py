"""Morning reminder: emails everyone whose reporting sheet does not mention yesterday yet.

Emails come from Hubstaff (matched by Hubstaff name) and are sent through Gmail SMTP with an
app password of the sender account (REMINDER_FROM + REMINDER_APP_PASSWORD).
"""

from __future__ import annotations

import datetime as dt
import logging
import smtplib
from dataclasses import dataclass
from email.message import EmailMessage

from .hubstaff_api import normalize_name
from .sheets import TIME_RE, CommitmentSheet, google_client, reporting_mentions
from .team import Employee, Team

log = logging.getLogger(__name__)


@dataclass
class Reminder:
    employee: Employee
    email: str


def message(r: Reminder, day: dt.date, deadline: str, sender: str) -> EmailMessage:
    first = r.employee.hubstaff_name.split()[0] if r.employee.hubstaff_name else r.employee.name
    m = EmailMessage()
    m["From"] = sender
    m["To"] = r.email
    m["Subject"] = f"Reminder: update your reporting sheet for {day:%d %b} before {deadline} today"
    m.set_content(
        f"Hi {first},\n\n"
        f"Your reporting sheet doesn't have an entry for {day:%A, %d %B %Y} yet.\n"
        f"Please update it before {deadline} today. The commitment sheets are marked at {deadline}, "
        f"and a missing report is marked yellow or red.\n\n"
        f"If you worked less than your minimum hours, also write the reason there.\n\n"
        f"Your reporting sheet: {r.employee.reporting_url}\n\n"
        f"This is an automatic reminder.\n")
    return m


def due(team: Team, gc, day: dt.date, emails: dict[str, str]) -> tuple[list[Reminder], int, int]:
    """(people to remind, people whose email isn't known, people whose sheet couldn't be read)."""
    out: list[Reminder] = []
    no_email = unreadable = 0
    for emp in team.employees:
        if not emp.reporting_url or not emp.commitment_url:
            continue  # the daily run skips them too, so they can't be marked
        if team.plan_for(emp, day).off_label:
            continue
        try:
            existing = CommitmentSheet.open(gc, emp.commitment_url, emp.commitment_tab).find(day)
            typed = existing.hours_text.strip() if existing else ""
            if typed and not TIME_RE.match(typed) and typed.lower() not in ("green", "yellow", "red", "white"):
                continue  # off day already typed in the sheet (e.g. WEEK OFF)
            if reporting_mentions(gc, emp.reporting_url, day):
                continue
        except Exception as exc:
            unreadable += 1
            log.warning("Could not read the sheets of one employee (%s)", type(exc).__name__)
            continue
        email = emails.get(normalize_name(emp.hubstaff_name))
        if not email:
            no_email += 1
            continue
        out.append(Reminder(emp, email))
    return out, no_email, unreadable


def send(reminders: list[Reminder], day: dt.date, deadline: str, sender: str, app_password: str) -> int:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=60) as smtp:
        smtp.login(sender, app_password)
        for r in reminders:
            smtp.send_message(message(r, day, deadline, sender))
    return len(reminders)
