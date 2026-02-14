"""Filtering logic for scrapped notices."""

from __future__ import annotations

from typing import Any

from app import config
from app.logger import get_logger

log = get_logger(__name__)


def is_relevant(item: dict[str, Any]) -> bool:
    """Return True if the item matches configured filters."""
    if not config.ENABLE_TYPE_FILTER:
        return True

    text = item.get("raw_text", "").lower()
    required = [t.lower() for t in config.REQUIRED_TYPES]
    
    # Check if any required type keyword is present in the text
    # (e.g. "ބީލަން" or "Bid")
    for req in required:
        if req in text:
            return True
            
    return False
