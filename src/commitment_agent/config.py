"""Settings come only from environment variables, which GitHub Actions fills from
repository Secrets and Variables (see README). There is no .env file."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass


@dataclass
class Config:
    google_credentials: dict
    hubstaff_email: str
    hubstaff_password: str
    hubstaff_org_id: str
    hubstaff_report_url: str
    hubstaff_time_column: str
    headless: bool
    groq_model: str
    report_max_chars: int
    timezone: str
    quiet_logs: bool  # hide names/hours/reasons in console logs (public repos)

    def hubstaff(self):
        from .hubstaff_web import HubstaffWeb

        return HubstaffWeb(self.hubstaff_email, self.hubstaff_password, self.hubstaff_org_id,
                           self.hubstaff_report_url, self.hubstaff_time_column, self.headless)

    @classmethod
    def from_env(cls, need_google: bool = True) -> "Config":
        return cls(
            google_credentials=json.loads(_require("GOOGLE_SERVICE_ACCOUNT_JSON")) if need_google else {},
            hubstaff_email=_require("HUBSTAFF_EMAIL"),
            hubstaff_password=_require("HUBSTAFF_PASSWORD"),
            hubstaff_org_id=_get("HUBSTAFF_ORG_ID"),
            hubstaff_report_url=_get("HUBSTAFF_REPORT_URL"),
            hubstaff_time_column=_get("HUBSTAFF_TIME_COLUMN") or "Time",
            headless=_get("HEADLESS").lower() != "false",
            groq_model=_get("GROQ_MODEL") or "openai/gpt-oss-120b",
            # Free Groq tier allows ~8K tokens/min: keep each sheet excerpt well under that.
            report_max_chars=int(_get("REPORT_MAX_CHARS") or 16000),
            timezone=_get("TIMEZONE") or "Asia/Kolkata",
            quiet_logs=_get("QUIET_LOGS").lower() == "true",
        )


def _get(name: str) -> str:
    return os.environ.get(name, "").strip()


def _require(name: str) -> str:
    value = _get(name)
    if value and name in ("HUBSTAFF_EMAIL", "HUBSTAFF_PASSWORD"):
        value = value.strip("\r\n") if name == "HUBSTAFF_PASSWORD" else value.strip()  # pasted secrets often end in a newline
    if not value:
        raise SystemExit(f"Missing {name}: add it under GitHub repo Settings > Secrets and variables > Actions")
    return value
