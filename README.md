# MCC Gazette Scraper 🕸️

A lightweight Telegram bot that **scrapes** the Malé City Council Gazette page for new bid/tender notices.

## Setup

1. **Telegram Bot**: Get token from @BotFather, get Chat ID from @userinfobot.
2. **Environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your Token & Chat ID
   ```
3. **Run**:
   ```bash
   pip install -r requirements.txt
   python -m app.main
   ```
   Or with Docker:
   ```bash
   docker compose up -d --build
   ```

## Configuration

- `POLL_SECONDS`: How often to check (default 1800 aka 30 mins)
- `REQUIRED_TYPES`: Comma-separated keywords to filter by (e.g. `ބީލަން,Bid`). Set `ENABLE_TYPE_FILTER=false` to get EVERYTHING.

## Architecture

- **Scraper**: `BeautifulSoup` parses `gazette.gov.mv` HTML.
- **Storage**: `sqlite3` tracks seen IDs to prevent duplicates.
- **Bot**: `python-telegram-bot` sends HTML-formatted alerts.
