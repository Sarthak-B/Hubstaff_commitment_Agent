from __future__ import annotations

import datetime as dt
import logging
from zoneinfo import ZoneInfo

from .config import Config
from .hubstaff_web import normalize_name
from .reporting_reader import ReportingReader
from .rules import DayInput, decide, format_seconds
from .sheets import TIME_RE, CommitmentSheet, google_client, load_control_panel, reporting_excerpt

log = logging.getLogger("commitment_agent")


def yesterday(tz: str) -> dt.date:
    return dt.datetime.now(ZoneInfo(tz)).date() - dt.timedelta(days=1)


def run(cfg: Config, day: dt.date, department: str = "", employee: str = "", dry_run: bool = False) -> int:
    gc = google_client(cfg.google_credentials)
    cp = load_control_panel(gc, cfg.control_panel_id)
    settings = cp.rule_settings()
    colors = cp.colors()
    reset = cp.settings.get("ESCALATION_RESET", "monthly").strip().lower()

    people = [
        e for e in cp.employees
        if (not department or e.department.lower() == department.lower())
        and (not employee or e.name.lower() == employee.lower())
    ]
    if not people:
        log.warning("No matching active employees in the Control Panel")
        return 0

    run_at = dt.datetime.now(ZoneInfo(cfg.timezone)).strftime("%Y-%m-%d %H:%M")
    try:
        with cfg.hubstaff() as hub:
            tracked = hub.daily_seconds(day)  # normalized Hubstaff name -> seconds
    except Exception as exc:
        if not dry_run:
            cp.log([[run_at, day.isoformat(), "(all)", "", "", "", "", "", f"ERROR: Hubstaff: {exc}"]])
        raise

    reader = ReportingReader(cfg.groq_model)
    log_rows: list[list] = []
    failures = 0

    for emp in people:
        try:
            plan = cp.plan_for(emp, day)
            sheet = CommitmentSheet.open(gc, emp.commitment_url, emp.commitment_tab)
            existing = sheet.find(day)
            off_label = plan.off_label
            # Respect an off day someone already typed into the sheet (e.g. "WEEK OFF")
            if not off_label and existing and existing.hours_text and not TIME_RE.match(existing.hours_text):
                off_label = existing.hours_text

            if off_label:
                result = decide(DayInput(0, plan.min_seconds, True, off_label=off_label), settings)
                seconds, reason, evidence = None, "", "off day"
            else:
                # People with no tracked time don't appear in the report: they count as 0.
                seconds = tracked.get(normalize_name(emp.hubstaff_name), 0)
                excerpt = reporting_excerpt(gc, emp.reporting_url, day, max_chars=cfg.report_max_chars)
                finding = reader.read(emp.name, day, format_seconds(seconds), format_seconds(plan.min_seconds), excerpt)
                reason, evidence = finding.reason.strip(), finding.evidence
                prior_h, prior_r = sheet.prior_violations(day, reset)
                result = decide(DayInput(
                    tracked_seconds=seconds, min_seconds=plan.min_seconds,
                    report_updated=finding.report_updated, reason=reason or None,
                    prior_hours_violations=prior_h, prior_report_violations=prior_r,
                ), settings)

            if not dry_run:
                row = sheet.ensure_row(day)
                sheet.write(row, result.hours, result.report, colors)

            status = "dry run" if dry_run else "ok"
            if seconds is not None and normalize_name(emp.hubstaff_name) not in tracked:
                status += " (not in Hubstaff report: no time tracked, or Hubstaff Name differs)"
            if cfg.quiet_logs:
                log.info("employee %d/%d done", len(log_rows) + 1, len(people))
            else:
                log.info("%s | %s | hours=%s/%s report=%s | %s", emp.name, day,
                         result.hours.mark.value, result.hours.value or "-", result.report.mark.value, evidence)
            log_rows.append([run_at, day.isoformat(), emp.name, emp.department,
                             format_seconds(seconds) if seconds is not None else "",
                             result.hours.mark.value, result.report.mark.value, reason, status])
        except Exception as exc:  # one person's broken sheet must not stop the rest
            failures += 1
            log.error("Failed for employee %d/%d (details in Run Log)", len(log_rows) + 1, len(people)) \
                if cfg.quiet_logs else log.exception("Failed for %s", emp.name)
            log_rows.append([run_at, day.isoformat(), emp.name, emp.department, "", "", "", "", f"ERROR: {exc}"])

    if not dry_run:
        cp.log(log_rows)
    return failures
