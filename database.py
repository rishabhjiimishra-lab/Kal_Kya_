import json
import sqlite3
from pathlib import Path


DB_PATH = Path("astro_ai.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                name TEXT,
                place_name TEXT,
                birth_data TEXT NOT NULL,
                result TEXT NOT NULL
            )
            """
        )


def save_reading(name, place_name, birth_data, result):
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO readings (name, place_name, birth_data, result)
            VALUES (?, ?, ?, ?)
            """,
            (
                name,
                place_name,
                json.dumps(birth_data),
                json.dumps(result),
            ),
        )

        return cursor.lastrowid


def list_readings(limit=20):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT id, created_at, name, place_name, birth_data
            FROM readings
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()

    return [
        {
            "id": row["id"],
            "created_at": row["created_at"],
            "name": row["name"],
            "place_name": row["place_name"],
            "birth_data": json.loads(row["birth_data"]),
        }
        for row in rows
    ]
