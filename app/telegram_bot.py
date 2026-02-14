"""Telegram message sender."""

from __future__ import annotations

from typing import Any

from telegram import Bot
from telegram.constants import ParseMode

from app import config
from app.logger import get_logger

log = get_logger(__name__)


def _escape_html(text: str) -> str:
    """Escape HTML characters for Telegram HTML parse mode."""
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


async def send_notice(bot: Bot, item: dict[str, Any]) -> None:
    """Send a formatted HTML message to Telegram."""
    title = _escape_html(item.get("title", "No Title"))
    url = item.get("url", "")
    nid = item.get("id", "")
    
    msg = (
        f"🚨 <b>New Malé City Council Notice</b>\n\n"
        f"{title}\n\n"
        f"🔗 <a href='{url}'>Open in Gazette</a>\n"
        f"🆔 <code>{nid}</code>"
    )
    
    try:
        await bot.send_message(
            chat_id=config.TELEGRAM_CHAT_ID,
            text=msg,
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=config.DISABLE_WEB_PREVIEW,
        )
        log.info("Sent notice %s to Telegram", nid)
    except Exception as e:
        log.error("Failed to send Telegram message for %s: %s", nid, e)
