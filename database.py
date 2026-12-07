
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "translations.db"


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS translations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                direction TEXT NOT NULL,
                original_text TEXT NOT NULL,
                translated_text TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_translation(direction, original_text, translated_text):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            INSERT INTO translations
            (direction, original_text, translated_text)
            VALUES (?, ?, ?)
            """,
            (direction, original_text, translated_text),
        )


def get_translations():
    with sqlite3.connect(DB_PATH) as conn:
        return conn.execute("""
            SELECT id, direction, original_text,
                   translated_text, created_at
            FROM translations
            ORDER BY id DESC
        """).fetchall()
