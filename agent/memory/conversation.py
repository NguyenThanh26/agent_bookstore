import sqlite3
import json
from typing import Optional

DB_PATH = "bookstore.db"

def get_conn():
    return sqlite3.connect(DB_PATH)

def set_pending(user_id: str, data: dict):
    conn = get_conn()
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS memory (
        user_id TEXT PRIMARY KEY,
        data TEXT
    )
    """)
    c.execute("""
    INSERT OR REPLACE INTO memory (user_id, data)
    VALUES (?, ?)
    """, (user_id, json.dumps(data)))
    conn.commit()
    conn.close()

def get_pending(user_id: str) -> Optional[dict]:
    conn = get_conn()
    c = conn.cursor()
    c.execute("SELECT data FROM memory WHERE user_id=?", (user_id,))
    row = c.fetchone()
    conn.close()
    return json.loads(row[0]) if row else None

def clear_pending(user_id: str):
    conn = get_conn()
    c = conn.cursor()
    c.execute("DELETE FROM memory WHERE user_id=?", (user_id,))
    conn.commit()
    conn.close()
