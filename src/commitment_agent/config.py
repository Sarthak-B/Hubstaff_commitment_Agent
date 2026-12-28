"""Settings come only from environment variables, which GitHub Actions fills from
repository Secrets and Variables (see README). There is no .env file."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass


@dataclass
class Config:
    google_credentials: dict
    hubstaff_token: str
    hubstaff_org_id: str
    groq_model: str
    report_max_chars: int
    timezone: str
    late_night_until: str  # work from midnight until this time counts for the day before (if it was short)
    quiet_logs: bool  # hide names/hours/reasons in console logs (public repos)

    def hubstaff(self):
        from .hubstaff_api import HubstaffAPI

        return HubstaffAPI(self.hubstaff_token, self.hubstaff_org_id)

    @classmethod
    def from_env(cls, need_google: bool = True) -> "Config":
        return cls(
            google_credentials=json.loads(_require("GOOGLE_SERVICE_ACCOUNT_JSON")) if need_google else {},
            hubstaff_token=_require("HUBSTAFF_API_TOKEN"),
            hubstaff_org_id=_get("HUBSTAFF_ORG_ID"),
            groq_model=_get("GROQ_MODEL") or "openai/gpt-oss-120b",
            # Free Groq tier allows ~8K tokens/min: keep each sheet excerpt well under that.
            report_max_chars=int(_get("REPORT_MAX_CHARS") or 16000),
            timezone=_get("TIMEZONE") or "Asia/Kolkata",
            late_night_until=_get("LATE_NIGHT_UNTIL") or "06:00",
            quiet_logs=_get("QUIET_LOGS").lower() == "true",
        )


def _get(name: str) -> str:
    return os.environ.get(name, "").strip()


def _require(name: str) -> str:
    value = _get(name)  # already stripped: pasted secrets often end in a newline
    if not value:
        raise SystemExit(f"Missing {name}: add it under GitHub repo Settings > Secrets and variables > Actions")
    return value
