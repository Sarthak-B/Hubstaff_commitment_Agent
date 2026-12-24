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

    t = sub.add_parser("test-hubstaff", help="Sign in to Hubstaff, open the report and show the times it reads")
    t.add_argument("--date", help="YYYY-MM-DD; default yesterday")

    args = p.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    cfg = Config.from_env(need_google=args.cmd == "run")

    from .runner import run, yesterday

    day = dt.date.fromisoformat(args.date) if args.date else yesterday(cfg.timezone)

    if args.cmd == "test-hubstaff":
        from .rules import format_seconds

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
            print("Names and times hidden because the repo is public: make it private and set SHOW_DETAILS_IN_LOGS=true.")
        return 0

    failures = run(cfg, day, args.department, args.employee, args.dry_run)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
