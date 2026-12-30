from __future__ import annotations

import argparse
import datetime as dt
import logging
import sys

from .config import Config


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="commitment-agent")
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="Mark commitment sheets for one day (default: yesterday)")
    r.add_argument("--date", help="YYYY-MM-DD; default yesterday in TIMEZONE")
    r.add_argument("--department", default="", help="Only this department")
    r.add_argument("--employee", default="", help="Only this employee (name as in the dashboard)")
    r.add_argument("--dry-run", action="store_true", help="Decide and log, but write nothing")

    t = sub.add_parser("test-hubstaff", help="Read one day of Hubstaff tracked time through the API and show it")
    t.add_argument("--date", help="YYYY-MM-DD; default yesterday")

    i = sub.add_parser("import-roster", help="Read a roster sheet or image for the dashboard (encrypted in and out)")
    i.add_argument("--source", required=True, choices=["sheet", "image"])
    i.add_argument("--upload", default="", help="Encrypted image file (source=image)")
    i.add_argument("--out", required=True, help="Where to write the encrypted result")

    m = sub.add_parser("remind", help="Email everyone whose reporting sheet doesn't mention yesterday yet")
    m.add_argument("--date", help="YYYY-MM-DD; default yesterday")
    m.add_argument("--dry-run", action="store_true", help="Find who would be reminded, but send nothing")

    x = sub.add_parser("extra-hours", help="Write one person's extra Hubstaff hours into their reporting sheet's Notes")
    x.add_argument("--start", help="YYYY-MM-DD; default 3 days before yesterday")
    x.add_argument("--end", help="YYYY-MM-DD; default yesterday")
    x.add_argument("--dry-run", action="store_true", help="Work it out, but write nothing")
    x.add_argument("--person", default="", help="Only this person (Hubstaff name); default everyone in EXTRA_PEOPLE")

    c = sub.add_parser("copy-hr-tabs", help="Copy the HR Overview + HR Calc tabs into another reporting sheet")
    c.add_argument("--source", required=True, help="Reporting sheet that has the tabs")
    c.add_argument("--dest", required=True, help="Reporting sheet to add them to")
    c.add_argument("--label", required=True, help="Subtitle, e.g. 'Isha  ·  DM Associate'")
    c.add_argument("--tasks-col", default="B")
    c.add_argument("--notes-col", default="C")
    c.add_argument("--links-col", default="D")
    c.add_argument("--first-row", type=int, default=6, help="First row of Daily Reporting holding dates")
    c.add_argument("--clean-tasks", action="store_true", help="Tasks are free-form daily reports: tidy them")
    c.add_argument("--only-source", action="store_true", help="Tabs already copied: only rebuild HR Calc!A8")

    n = sub.add_parser("rename-sheet", help="Rename a Google Sheet shared with the service account as Editor")
    n.add_argument("--url", required=True, help="Sheet link")
    n.add_argument("--title", required=True, help="New name")

    args = p.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    if args.cmd == "import-roster":
        return import_roster(args)
    if args.cmd == "copy-hr-tabs":
        return copy_hr_tabs(args)
    if args.cmd == "rename-sheet":
        return rename_sheet(args)
    cfg = Config.from_env(need_google=args.cmd in ("run", "remind", "extra-hours"))

    from .runner import run, yesterday

    day = dt.date.fromisoformat(args.date) if getattr(args, "date", None) else yesterday(cfg.timezone)

    if args.cmd == "test-hubstaff":
        from .rules import format_seconds

        with cfg.hubstaff() as hub:
            print(f"Token OK. Organization {hub.org_id}, {hub.member_count} members visible. Reading {day}...")
            times = hub.daily_seconds(day)
            late = hub.late_night(day, cfg.timezone, cfg.late_night_until)
        print(f"{len(times)} members with tracked time on {day}")
        print(f"{len(late)} members worked after midnight (until {cfg.late_night_until} the next morning)")
        if not cfg.quiet_logs:
            for name, seconds in sorted(times.items()):
                print(f"  {format_seconds(seconds)}  {name}")
        else:
            print("Names and times hidden because the repo is public: make it private and set SHOW_DETAILS_IN_LOGS=true.")
        return 0

    if args.cmd == "remind":
        return remind(cfg, day, args.dry_run)
    if args.cmd == "extra-hours":
        return extra_hours(cfg, args)

    failures = run(cfg, day, args.department, args.employee, args.dry_run)
    return 1 if failures else 0


def remind(cfg: Config, day: dt.date, dry_run: bool) -> int:
    import os

    from . import reminders
    from .runner import _summary
    from .sheets import google_client
    from .team import Team

    env = lambda k, d="": os.environ.get(k, "").strip() or d
    sender, password, deadline = env("REMINDER_FROM", "hr@flexifunnels.com"), env("REMINDER_APP_PASSWORD"), env("RUN_TIME", "11:15")
    deadline_label = dt.datetime.strptime(deadline, "%H:%M").strftime("%-I:%M %p")
    with cfg.hubstaff() as hub:
        emails = hub.member_emails()
    due, no_email, unreadable = reminders.due(Team.from_env(), google_client(cfg.google_credentials), day, emails)
    title = f"### Reminders for {day}: {len(due)} to send"
    lines = [title, "", f"- No email found in Hubstaff (check their Hubstaff name): {no_email}",
             f"- Sheets that couldn't be read: {unreadable}"]
    if not cfg.quiet_logs:
        lines += ["", *[f"- {r.employee.name}" for r in due]]
    if dry_run or not due:
        _summary(lines + ["", "Dry run: nothing sent." if dry_run else "Nobody to remind."])
        print("\n".join(lines))
        return 0
    if not password:
        _summary(lines + ["", "Not sent: add the REMINDER_APP_PASSWORD secret."])
        logging.error("REMINDER_APP_PASSWORD secret is missing: no reminders sent")
        return 1
    sent = reminders.send(due, day, deadline_label, sender, password)
    _summary(lines + ["", f"Sent {sent} reminders from {sender}."])
    print(f"Sent {sent} reminders")
    return 0


def extra_hours(cfg: Config, args) -> int:
    import json
    import os

    from . import extra_hours as xh
    from .hubstaff_api import normalize_name
    from .rules import parse_hhmm
    from .runner import _summary, yesterday
    from .sheets import google_client

    env = lambda k, d="": os.environ.get(k, "").strip() or d
    people = json.loads(env("EXTRA_PEOPLE", "[]"))
    if not people and env("EXTRA_SHEET_URL") and env("EXTRA_HUBSTAFF_NAME"):
        people = [{"name": env("EXTRA_HUBSTAFF_NAME"), "url": env("EXTRA_SHEET_URL")}]
    if args.person:
        people = [p for p in people if normalize_name(p["name"]) == normalize_name(args.person)]
    if not people:
        logging.error("Nobody to do: set EXTRA_PEOPLE (or --person matches nobody)")
        return 1
    end = dt.date.fromisoformat(args.end) if args.end else yesterday(cfg.timezone)
    start = dt.date.fromisoformat(args.start) if args.start else end - dt.timedelta(days=3)
    if start > end or (end - start).days > 400:
        logging.error("Bad date range %s to %s", start, end)
        return 1
    gc, failures, lines = google_client(cfg.google_credentials), 0, []
    with cfg.hubstaff() as hub:
        for n, p in enumerate(people, start=1):
            first = max(start, dt.date.fromisoformat(p["since"])) if p.get("since") else start
            days = [first + dt.timedelta(days=k) for k in range((end - first).days + 1)]
            who = f"person {n}/{len(people)}" if cfg.quiet_logs else p["name"]
            try:
                st = xh.run(hub, gc, p["url"], p["name"], days, parse_hhmm(p.get("min") or env("EXTRA_MIN", "7:20")),
                            cfg.timezone, cfg.late_night_until, args.dry_run,
                            p.get("tasks_col", "B"), p.get("notes_col", "C"))
                msg = (f"{who}: {st['days_with_extra']} days with extra hours, {st['written']} cells "
                       f"{'to update' if args.dry_run else 'updated'}, {st['unchanged']} unchanged, "
                       f"{st['no_row']} dates without a row")
            except Exception as e:
                failures += 1
                logging.exception("%s failed", who)
                msg = f"{who}: FAILED ({type(e).__name__}: {str(e)[:150]})"
            lines.append(msg)
            print(msg)
    _summary([f"### Extra hours {start} to {end}{' (dry run)' if args.dry_run else ''}", "", *[f"- {l}" for l in lines]])
    return 1 if failures else 0


def copy_hr_tabs(args) -> int:
    import json
    import os

    from .hr_tabs import copy_tabs, rebuild_source
    from .sheets import google_client

    gc = google_client(json.loads(os.environ["GOOGLE_SERVICE_ACCOUNT_JSON"]))
    if args.only_source:
        rebuild_source(gc, args.dest, args.tasks_col, args.notes_col, args.links_col, args.first_row, args.clean_tasks)
        print("Rebuilt HR Calc source formula")
        return 0
    copy_tabs(gc, args.source, args.dest, args.label, args.tasks_col, args.notes_col, args.links_col,
              args.first_row, args.clean_tasks)
    print("Copied HR Overview and HR Calc")
    return 0


def rename_sheet(args) -> int:
    import json
    import os

    import gspread

    from .sheets import google_client

    title = args.title.strip()
    if not title:
        logging.error("The new name is empty")
        return 1
    gc = google_client(json.loads(os.environ["GOOGLE_SERVICE_ACCOUNT_JSON"]))
    try:
        sh = gc.open_by_url(args.url.strip())
        old = sh.title
        sh.update_title(title)
    except gspread.exceptions.APIError as e:
        if e.response.status_code in (403, 404):
            logging.error("The service account can't edit this sheet: share it with the service account as Editor.")
            return 1
        raise
    except gspread.exceptions.NoValidUrlKeyFound:
        logging.error("That is not a Google Sheets link")
        return 1
    print(f"Renamed '{old}' to '{title}'")
    return 0


def import_roster(args) -> int:
    """Always writes an encrypted result (entries, or an error message) so the dashboard can show it."""
    import base64
    import json
    import os
    import zoneinfo
    from pathlib import Path

    from . import roster_import as ri
    from .team import Team

    env = lambda k: os.environ.get(k, "").strip()
    try:
        key = ri.unwrap_key(os.environ["ROSTER_IMPORT_PRIVATE_KEY"], env("ROSTER_WRAPPED_KEY"))
    except Exception:
        logging.error("Could not unwrap the request key: the dashboard's public key and the "
                      "ROSTER_IMPORT_PRIVATE_KEY secret don't match, or the secret is missing.")
        return 1
    try:
        today = dt.datetime.now(zoneinfo.ZoneInfo(env("TIMEZONE") or "Asia/Kolkata")).date()
        creds = json.loads(env("GOOGLE_SERVICE_ACCOUNT_JSON")) if env("GOOGLE_SERVICE_ACCOUNT_JSON") else None
        payload = base64.b64decode(env("ROSTER_PAYLOAD")) if env("ROSTER_PAYLOAD") else None
        upload = Path(args.upload).read_bytes() if args.upload and Path(args.upload).exists() else None
        result = ri.run_import(args.source, key, payload, upload, Team.from_env().employees, today, creds,
                               env("GROQ_MODEL") or ri.DEFAULT_TEXT_MODEL, env("GROQ_VISION_MODEL") or ri.DEFAULT_VISION_MODEL)
        logging.info("Roster read: %d raw entries, %d kept, %d warnings",
                     result["read"], len(result["entries"]), len(result["warnings"]))
    except Exception as e:
        logging.exception("Roster import failed")
        msg = str(e) if isinstance(e, ValueError) else f"The roster couldn't be read ({type(e).__name__}). See the run log."
        result = {"error": msg}
    Path(args.out).write_bytes(ri.encrypt(key, json.dumps(result).encode()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
