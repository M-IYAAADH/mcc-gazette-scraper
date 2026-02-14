"""Main entry point."""

from __future__ import annotations

import asyncio
from datetime import datetime, timezone

from telegram import Bot

from app import config
from app.scraper import fetch_notices
from app.filters import is_relevant
from app.telegram_bot import send_notice
from app.storage import NoticeStore
from app.health import start_health_server, update_health
from app.logger import get_logger

log = get_logger(__name__)


async def run() -> None:
    if not config.TELEGRAM_BOT_TOKEN or not config.TELEGRAM_CHAT_ID:
        log.critical("TELEGRAM_BOT_TOKEN / CHAT_ID not set")
        return

    start_health_server()
    bot = Bot(token=config.TELEGRAM_BOT_TOKEN)
    store = NoticeStore()

    log.info("MCC Gazette Scraper started. Poll every %ds", config.POLL_SECONDS)

    while True:
        try:
            update_health(last_poll=datetime.now(timezone.utc).isoformat())
            
            items = fetch_notices()
            new_items = [i for i in items if not store.is_sent(i["id"])]
            relevant_items = [i for i in new_items if is_relevant(i)]
            
            log.info("Poll: %d items, %d new, %d relevant", len(items), len(new_items), len(relevant_items))
            
            # Send oldest first
            for item in reversed(relevant_items):
                await send_notice(bot, item)
                store.mark_sent(item["id"])
                
            update_health(last_success=datetime.now(timezone.utc).isoformat())
            
        except Exception as e:
            log.error("Loop error: %s", e)
            update_health(last_error=str(e))
            
        await asyncio.sleep(config.POLL_SECONDS)


def main() -> None:
    asyncio.run(run())


if __name__ == "__main__":
    main()
