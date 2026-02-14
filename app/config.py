"""Centralised configuration loaded from environment / .env file."""

from __future__ import annotations

import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from project root
_env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(_env_path)


def _bool(val: str) -> bool:
    return val.strip().lower() in ("1", "true", "yes")


def _csv(val: str) -> list[str]:
    """Parse a comma-separated env value into a list of stripped, non-empty strings."""
    return [s.strip() for s in val.split(",") if s.strip()]


# ── Telegram ──────────────────────────────────────────────────────────────────
TELEGRAM_BOT_TOKEN: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID: str = os.getenv("TELEGRAM_CHAT_ID", "")

# ── Scraper ───────────────────────────────────────────────────────────────────
GAZETTE_URL: str = os.getenv(
    "GAZETTE_URL",
    "https://www.gazette.gov.mv/iulaan?office=secretariat-of-the-male-city-council",
)
POLL_SECONDS: int = int(os.getenv("POLL_SECONDS", "1800"))
USER_AGENT: str = os.getenv("USER_AGENT", "Mozilla/5.0 (Windows NT 10.0; Win64; x64)")

# ── Filtering ─────────────────────────────────────────────────────────────────
ENABLE_TYPE_FILTER: bool = _bool(os.getenv("ENABLE_TYPE_FILTER", "true"))
REQUIRED_TYPES: list[str] = _csv(
    os.getenv("REQUIRED_TYPES", "ބީލަން,Bid,Tender,EOI,RFP,RFQ")
)

# ── Storage ───────────────────────────────────────────────────────────────────
SQLITE_PATH: str = os.getenv("SQLITE_PATH", "data/state.db")

# ── Behaviour ─────────────────────────────────────────────────────────────────
DISABLE_WEB_PREVIEW: bool = _bool(os.getenv("DISABLE_WEB_PREVIEW", "false"))
LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO").upper()
MAX_SEEN_IDS: int = int(os.getenv("MAX_SEEN_IDS", "5000"))
