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
    r.add_argument("--employee", default="", help="Only this employee (name as in Control Panel)")
    r.add_argument("--dry-run", action="store_true", help="Decide and log, but write nothing")

    sub.add_parser("init-control-panel", help="Create the Employees/Roster/Settings/Run Log tabs")
    t = sub.add_parser("test-hubstaff", help="Sign in to Hubstaff, open the report and show the times it reads")
    t.add_argument("--date", help="YYYY-MM-DD; default yesterday")

    for name, help_text in (("add-roster", "Add a Roster row"), ("remove-roster", "Remove a matching Roster row")):
        a = sub.add_parser(name, help=help_text)
        a.add_argument("--from-date", required=True)
        a.add_argument("--to-date", default="")
        a.add_argument("--department", default="ALL")
        a.add_argument("--employee", default="")
        a.add_argument("--status", required=True)
        a.add_argument("--label", default="")
        a.add_argument("--min-hours", default="")

    e = sub.add_parser("export-dashboard", help="Write the encrypted dashboard data file")
    e.add_argument("--out", required=True)

    args = p.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    cfg = Config.from_env(need_hubstaff=args.cmd in ("run", "test-hubstaff"))

    if args.cmd in ("add-roster", "remove-roster", "export-dashboard"):
        import json
        import os
        from pathlib import Path

        from . import dashboard
        from .sheets import google_client

        gc = google_client(cfg.google_credentials)
        if args.cmd == "export-dashboard":
            passphrase = os.environ.get("DASHBOARD_PASSPHRASE", "")
            if len(passphrase) < 12:
                raise SystemExit("DASHBOARD_PASSPHRASE secret must be at least 12 characters")
            blob = dashboard.encrypt(dashboard.snapshot(gc, cfg.control_panel_id, cfg.timezone), passphrase)
            Path(args.out).parent.mkdir(parents=True, exist_ok=True)
            Path(args.out).write_text(json.dumps(blob))
            print(f"Encrypted dashboard data written to {args.out}")
            return 0
        fields = dict(from_date=args.from_date, to_date=args.to_date, department=args.department,
                      employee=args.employee, status=args.status, label=args.label, min_hours=args.min_hours)
        if args.cmd == "add-roster":
            dashboard.add_roster(gc, cfg.control_panel_id, **fields)
            print("Roster entry added.")
            return 0
        if dashboard.remove_roster(gc, cfg.control_panel_id, **fields):
            print("Roster entry removed.")
            return 0
        print("No matching Roster entry found.")
        return 1

    if args.cmd == "test-hubstaff":
        from .rules import format_seconds
        from .runner import yesterday

        day = dt.date.fromisoformat(args.date) if args.date else yesterday(cfg.timezone)
        with cfg.hubstaff() as hub:
            print(f"Signed in. Organization {hub.org_id}. Reading report for {day}...")
            try:
                times = hub.daily_seconds(day)
            finally:
                hub.snapshot(f"report_{day.isoformat()}")
        print(f"{len(times)} members with tracked time (screenshot + HTML saved in debug/)")
        if not cfg.quiet_logs:
            for name, seconds in sorted(times.items()):
                print(f"  {format_seconds(seconds)}  {name}")
        else:
            print("Names and times hidden because the repo is public: see the debug artifact or make the repo private.")
        return 0

    if args.cmd == "init-control-panel":
        from .sheets import google_client, init_control_panel

        init_control_panel(google_client(cfg.google_credentials), cfg.control_panel_id)
        print("Control Panel tabs are ready.")
        return 0

    from .runner import run, yesterday

    day = dt.date.fromisoformat(args.date) if args.date else yesterday(cfg.timezone)
    failures = run(cfg, day, args.department, args.employee, args.dry_run)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
