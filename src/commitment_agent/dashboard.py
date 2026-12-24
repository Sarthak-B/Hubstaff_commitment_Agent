"""Backend for the HTML dashboard.

- Roster entries are added/removed through a GitHub workflow that calls these functions.
- The dashboard's data (employees, roster, Run Log) is exported as an ENCRYPTED JSON file
  (AES-256-GCM, key from DASHBOARD_PASSPHRASE via PBKDF2-SHA256) to the `dashboard-data`
  branch, so it stays private even though the repo and the web page are public.
"""

from __future__ import annotations

import base64
import datetime as dt
import json
import os

import gspread
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

from .dates import parse_any_date
from .sheets import ROSTER_HEADERS, _records

PBKDF2_ITERATIONS = 250_000
STATUSES = {"WEEK OFF", "LEAVE", "HOLIDAY", "SUNDAY", "OFF", "HALF DAY", "WORKING"}


def _roster_row(from_date: str, to_date: str, department: str, employee: str,
                status: str, label: str, min_hours: str) -> list[str]:
    start = parse_any_date(from_date)
    if not start:
        raise SystemExit(f"Invalid From Date {from_date!r}")
    end = parse_any_date(to_date) if to_date else start
    if not end or end < start:
        raise SystemExit(f"Invalid To Date {to_date!r}")
    status = status.strip().upper()
    if status not in STATUSES:
        raise SystemExit(f"Status must be one of {sorted(STATUSES)}")
    return [start.isoformat(), end.isoformat(), department.strip() or "ALL", employee.strip(),
            status, label.strip(), min_hours.strip()]


def add_roster(gc: gspread.Client, spreadsheet_id: str, **fields: str) -> None:
    ws = gc.open_by_key(spreadsheet_id).worksheet("Roster")
    ws.append_row(_roster_row(**fields), value_input_option="RAW")


def remove_roster(gc: gspread.Client, spreadsheet_id: str, **fields: str) -> bool:
    """Deletes the first Roster row matching the given entry (dates compared as dates)."""
    want = _roster_row(**fields)
    ws = gc.open_by_key(spreadsheet_id).worksheet("Roster")
    for i, row in enumerate(ws.get_all_values()[1:], start=2):
        row = (row + [""] * 7)[:7]
        start, end = parse_any_date(row[0]), parse_any_date(row[1]) or parse_any_date(row[0])
        got = [start.isoformat() if start else "", end.isoformat() if end else "",
               row[2].strip() or "ALL", row[3].strip(), row[4].strip().upper(), row[5].strip(), row[6].strip()]
        if got == want:
            ws.delete_rows(i)
            return True
    return False


def snapshot(gc: gspread.Client, spreadsheet_id: str, timezone_name: str) -> dict:
    sh = gc.open_by_key(spreadsheet_id)
    today = dt.datetime.now(dt.timezone.utc).date()
    employees = [
        {"name": r.get("Name", "").strip(), "department": r.get("Department", "").strip(),
         "type": r.get("Type", "").strip(),
         "active": r.get("Active", "Yes").strip().lower() not in ("no", "n", "false", "0")}
        for r in _records(sh.worksheet("Employees")) if r.get("Name", "").strip()
    ]
    roster = []
    for r in _records(sh.worksheet("Roster")):
        start = parse_any_date(r.get("From Date", ""))
        if not start:
            continue
        end = parse_any_date(r.get("To Date", "")) or start
        if end < today - dt.timedelta(days=31):
            continue  # keep the file small: only the last month and the future
        roster.append({"from": start.isoformat(), "to": end.isoformat(),
                       "department": r.get("Department", "").strip() or "ALL",
                       "employee": r.get("Employee", "").strip(), "status": r.get("Status", "").strip().upper(),
                       "label": r.get("Label", "").strip(), "min_hours": r.get("Min Hours", "").strip()})
    try:
        log_values = sh.worksheet("Run Log").get_all_values()
    except gspread.WorksheetNotFound:
        log_values = []
    log = [dict(zip(log_values[0], row)) for row in log_values[1:][-300:]] if log_values else []
    return {"generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "timezone": timezone_name, "employees": employees, "roster": roster,
            "roster_headers": ROSTER_HEADERS, "run_log": log}


def encrypt(payload: dict, passphrase: str) -> dict:
    salt, iv = os.urandom(16), os.urandom(12)
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt,
                     iterations=PBKDF2_ITERATIONS).derive(passphrase.encode())
    data = AESGCM(key).encrypt(iv, json.dumps(payload).encode(), None)  # ciphertext || tag (WebCrypto layout)
    b64 = lambda b: base64.b64encode(b).decode()
    return {"v": 1, "kdf": "PBKDF2-SHA256", "iterations": PBKDF2_ITERATIONS,
            "salt": b64(salt), "iv": b64(iv), "data": b64(data)}


def decrypt(blob: dict, passphrase: str) -> dict:
    salt, iv, data = (base64.b64decode(blob[k]) for k in ("salt", "iv", "data"))
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt,
                     iterations=blob["iterations"]).derive(passphrase.encode())
    return json.loads(AESGCM(key).decrypt(iv, data, None))
