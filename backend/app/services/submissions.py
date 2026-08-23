import json
import os
import sqlite3
from uuid import uuid4
from datetime import datetime, timezone
from typing import Any, Dict, List

DATABASE_PATH = os.getenv("DATABASE_PATH", os.path.join(os.path.dirname(__file__), "submissions.db"))


def _connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("""
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kind TEXT NOT NULL,
            payload TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    connection.commit()
    return connection


def save_submission(kind: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    created_at = datetime.now(timezone.utc).isoformat()
    anonymous_id = f"anon-{uuid4().hex[:12]}"
    stored_payload = {"anonymous_id": anonymous_id, **payload}
    with _connection() as connection:
        cursor = connection.execute(
            "INSERT INTO submissions (kind, payload, created_at) VALUES (?, ?, ?)",
            (kind, json.dumps(stored_payload), created_at),
        )
        return {"id": cursor.lastrowid, "kind": kind, "anonymous_id": anonymous_id, "payload": stored_payload, "created_at": created_at}


def list_submissions() -> List[Dict[str, Any]]:
    with _connection() as connection:
        rows = connection.execute("SELECT id, kind, payload, created_at FROM submissions ORDER BY id DESC").fetchall()
    return [{"id": row["id"], "kind": row["kind"], "payload": json.loads(row["payload"]), "created_at": row["created_at"]} for row in rows]