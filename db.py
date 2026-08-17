"""
db.py
-----
Local SQLite database layer. Stores document chunks and their embedding
vectors in a single .db file.

Schema:
    documents(id INTEGER PRIMARY KEY, source TEXT, content TEXT, embedding TEXT)

The embedding column stores a JSON-serialized list of floats (simple and
portable; good enough for small datasets).
"""

import sqlite3
import json
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "knowledge.db")


def get_connection(db_path: str = DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA journal_mode=WAL;")
    return conn


def init_db(db_path: str = DB_PATH) -> None:
    """Creates the table if it doesn't exist yet. Idempotent (safe to re-run)."""
    conn = get_connection(db_path)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT NOT NULL,
            content TEXT NOT NULL,
            embedding TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def clear_documents(db_path: str = DB_PATH) -> None:
    """Clears existing rows before re-running ingestion."""
    conn = get_connection(db_path)
    conn.execute("DELETE FROM documents")
    conn.commit()
    conn.close()


def insert_chunk(source: str, content: str, embedding: list, db_path: str = DB_PATH) -> None:
    conn = get_connection(db_path)
    conn.execute(
        "INSERT INTO documents (source, content, embedding) VALUES (?, ?, ?)",
        (source, content, json.dumps(embedding)),
    )
    conn.commit()
    conn.close()


def fetch_all_chunks(db_path: str = DB_PATH):
    """Returns all rows as (id, source, content, embedding-as-list)."""
    conn = get_connection(db_path)
    rows = conn.execute("SELECT id, source, content, embedding FROM documents").fetchall()
    conn.close()
    return [
        {"id": r[0], "source": r[1], "content": r[2], "embedding": json.loads(r[3])}
        for r in rows
    ]


def count_chunks(db_path: str = DB_PATH) -> int:
    conn = get_connection(db_path)
    n = conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
    conn.close()
    return n
