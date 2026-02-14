"""SQLite-backed deduplication store."""

from __future__ import annotations

import os
import sqlite3
from datetime import datetime, timezone

from app import config
from app.logger import get_logger

log = get_logger(__name__)


class NoticeStore:
    def __init__(self, db_path: str | None = None) -> None:
        self._path = db_path or config.SQLITE_PATH
        os.makedirs(os.path.dirname(self._path) or ".", exist_ok=True)
        self._conn = sqlite3.connect(self._path, check_same_thread=False)
        self._create_table()

    def _create_table(self) -> None:
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS sent_notices (
                id      TEXT PRIMARY KEY,
                sent_at TEXT NOT NULL
            )
            """
        )
        self._conn.commit()

    def is_sent(self, notice_id: str) -> bool:
        cur = self._conn.execute("SELECT 1 FROM sent_notices WHERE id = ?", (notice_id,))
        return cur.fetchone() is not None

    def mark_sent(self, notice_id: str) -> None:
        now = datetime.now(timezone.utc).isoformat()
        self._conn.execute(
            "INSERT OR IGNORE INTO sent_notices (id, sent_at) VALUES (?, ?)",
            (notice_id, now),
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()
