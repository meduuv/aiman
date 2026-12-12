import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class Memory:
    def __init__(self, data_dir: Path):
        data_dir.mkdir(parents=True, exist_ok=True)
        self.path = data_dir / "aiman.sqlite3"
        with self._connect() as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS experiences (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT NOT NULL,
                    topic TEXT NOT NULL,
                    reflection TEXT NOT NULL,
                    curiosity REAL NOT NULL,
                    mood TEXT NOT NULL,
                    metadata TEXT NOT NULL
                )
            """)

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.path)

    def recent(self, limit: int = 12) -> list[dict[str, Any]]:
        with self._connect() as db:
            rows = db.execute(
                "SELECT created_at, topic, reflection, curiosity, mood FROM experiences ORDER BY id DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [
            {"created_at": row[0], "topic": row[1], "reflection": row[2], "curiosity": row[3], "mood": row[4]}
            for row in reversed(rows)
        ]

    def save(self, topic: str, reflection: str, curiosity: float, mood: str, metadata: dict[str, Any] | None = None) -> None:
        created_at = datetime.now(timezone.utc).isoformat()
        with self._connect() as db:
            db.execute(
                "INSERT INTO experiences (created_at, topic, reflection, curiosity, mood, metadata) VALUES (?, ?, ?, ?, ?, ?)",
                (created_at, topic[:300], reflection[:6000], max(0.0, min(1.0, curiosity)), mood[:80], json.dumps(metadata or {})),
            )
