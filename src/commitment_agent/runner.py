from __future__ import annotations

import datetime as dt
import logging
import os
from zoneinfo import ZoneInfo

from .config import Config
from .hubstaff_api import normalize_name
from .reporting_reader import ReportingReader
from .rules import DayInput, decide, format_seconds
from .sheets import CommitmentSheet, google_client, is_off_label, reporting_excerpt
from .team import Team

log = logging.getLogger("commitment_agent")


def yesterday(tz: str) -> dt.date:
    return dt.datetime.now(ZoneInfo(tz)).date() - dt.timedelta(days=1)


def _summary(lines: list[str]) -> None:
    """Writes the GitHub Actions job summary (shown on the run page)."""
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a") as f:
            f.write("\n".join(lines) + "\n")


def _clock(t: dt.datetime) -> str:
    return t.strftime("%-I:%M %p")


def _was_short(team: Team, emp, sheet: CommitmentSheet, day: dt.date, seconds: int) -> bool:
    """Whether `day` was a working day with fewer hours than the minimum (so late-night work went to it)."""
    plan = team.plan_for(emp, day)
    row = sheet.find(day)
    if plan.off_label or (row and is_off_label(row.hours_text)):
        return False
    return seconds < plan.min_seconds


def run(cfg: Config, day: dt.date, department: str = "", employee: str = "", dry_run: bool = False) -> int:
    team = Team.from_env()
    settings, colors, reset = team.rule_settings(), team.colors(), team.escalation_reset()

    people = [
        e for e in team.employees
        if (not department or e.department.lower() == department.lower())
        and (not employee or e.name.lower() == employee.lower())
    ]
    if not people:
        log.warning("No matching active employees. Add employees in the dashboard (EMPLOYEES variable).")
        return 0

    prev = day - dt.timedelta(days=1)
    with cfg.hubstaff() as hub:
        tracked = hub.daily_seconds(day)  # normalized Hubstaff name -> seconds
        # Work between midnight and LATE_NIGHT_UNTIL counts for the day before if that day was short.
        late_next = hub.late_night(day, cfg.timezone, cfg.late_night_until)  # early hours of day+1
        tracked_prev = hub.daily_seconds(prev)
        late_in = hub.late_night(prev, cfg.timezone, cfg.late_night_until)  # early hours of `day` itself

    gc = google_client(cfg.google_credentials)
    reader = ReportingReader(cfg.groq_model)
    rows: list[str] = []
    failures = 0

    for n, emp in enumerate(people, start=1):
        who = f"employee {n}/{len(people)}" if cfg.quiet_logs else emp.name
        try:
            if not emp.commitment_url:
                raise ValueError("no commitment sheet link set in the dashboard")
            if not emp.reporting_url:
                raise ValueError("no reporting sheet link set in the dashboard: skipped, nothing written")
            plan = team.plan_for(emp, day)
            sheet = CommitmentSheet.open(gc, emp.commitment_url, emp.commitment_tab)
            existing = sheet.find(day)
            off_label = plan.off_label
            # Respect an off day someone already typed into the sheet (e.g. "WEEK OFF")
            if not off_label and existing and is_off_label(existing.hours_text):
                off_label = existing.hours_text.strip()

            note = ""
            if off_label:
                result = decide(DayInput(0, plan.min_seconds, True, off_label=off_label), settings)
                seconds, reason = None, ""
            else:
                key = normalize_name(emp.hubstaff_name)
                # People with no tracked time don't appear in the report: they count as 0.
                seconds = tracked.get(key, 0)
                if key not in tracked:
                    note = "not in Hubstaff report (no time, or Hubstaff name differs)"
                # This day's own after-midnight hours already went to the day before: don't count them twice.
                carried = late_in.get(key)
                if carried and _was_short(team, emp, sheet, prev, tracked_prev.get(key, 0)):
                    seconds = max(0, seconds - carried.seconds)
                    note = f"{note} {format_seconds(carried.seconds)} after midnight counted for {prev}".strip()
                late = late_next.get(key) if seconds < plan.min_seconds else None
                late_seconds = late.seconds if late else 0
                excerpt = reporting_excerpt(gc, emp.reporting_url, day, max_chars=cfg.report_max_chars)
                finding = reader.read(emp.name, day, format_seconds(seconds + late_seconds),
                                      format_seconds(plan.min_seconds), excerpt)
                reason = finding.reason.strip()
                prior_h, prior_r = sheet.prior_violations(day, reset)
                result = decide(DayInput(
                    tracked_seconds=seconds, min_seconds=plan.min_seconds,
                    report_updated=finding.report_updated, reason=reason or None,
                    prior_hours_violations=prior_h, prior_report_violations=prior_r,
                    late_seconds=late_seconds, late_until=_clock(late.until) if late else "",
                ), settings)

            if not dry_run:
                sheet.write(sheet.ensure_row(day), result.hours, result.report, colors)

            log.info("%s: hours=%s report=%s%s", who, result.hours.mark.value, result.report.mark.value,
                     "" if cfg.quiet_logs else f" tracked={format_seconds(seconds or 0)} {note}")
            rows.append(f"| {emp.name} | {emp.department} | {format_seconds(seconds) if seconds is not None else off_label} "
                        f"| {result.hours.mark.value} | {result.report.mark.value} | {reason.replace('|', '/')} | {note} |")
        except Exception as exc:  # one person's broken sheet must not stop the rest
            failures += 1
            if cfg.quiet_logs:
                log.error("%s failed: %s", who, type(exc).__name__)
            else:
                log.exception("%s failed", who)
            rows.append(f"| {emp.name} | {emp.department} | | | | | ERROR: {str(exc)[:150].replace('|', '/')} |")

    title = f"### {day} {'(dry run) ' if dry_run else ''}: {len(people) - failures} marked, {failures} failed"
    if cfg.quiet_logs:
        _summary([title, "", "Details hidden (public repo). Set SHOW_DETAILS_IN_LOGS=true on a private repo to list them here."])
    else:
        _summary([title, "", "| Employee | Dept | Tracked | Hours | Report | Reason | Note |", "|---|---|---|---|---|---|---|", *rows])
    return failures
