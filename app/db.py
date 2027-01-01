import json
import os
import sqlite3

from contextlib import closing
from datetime import datetime, timezone

from cryptography.fernet import Fernet
from dotenv import load_dotenv

load_dotenv()
DB_PATH = os.getenv("DB_PATH", "shield.db")
cipher = Fernet(os.environ["ENCRYPTION_KEY"])  # key to start the server


def _run(sql: str, params: tuple = ()) -> int:
    with closing(sqlite3.connect(DB_PATH)) as con, con:  
        con.execute("PRAGMA secure_delete = ON")  
        return con.execute(sql, params).rowcount


def init_db() -> None:
    _run("""CREATE TABLE IF NOT EXISTS records (
        id INTEGER PRIMARY KEY,
        user_id TEXT NOT NULL,
        purpose TEXT NOT NULL,
        created_at TEXT NOT NULL,
        mapping BLOB NOT NULL)""")
    _run("CREATE INDEX IF NOT EXISTS idx_records_user ON records (user_id)")


def save_record(user_id: str, purpose: str, mapping: dict[str, str]) -> None:
    """Consent log + encrypted mapping. The raw message is not saved."""
    _run(
        "INSERT INTO records (user_id, purpose, created_at, mapping) VALUES (?, ?, ?, ?)",
        (user_id, purpose, datetime.now(timezone.utc).isoformat(),
         cipher.encrypt(json.dumps(mapping).encode())),
    )

def delete_user(user_id: str) -> int:
    return _run("DELETE FROM records WHERE user_id = ?", (user_id,))



def get_user_records(user_id: str) -> list[dict]:
    """Decrypts a user's records so they can see their own data."""
    with closing(sqlite3.connect(DB_PATH)) as con:
        rows = con.execute(
            "SELECT purpose, created_at, mapping FROM records WHERE user_id = ?",
            (user_id,),
        ).fetchall()
    return [
        {"purpose": p, "created_at": t, "data": json.loads(cipher.decrypt(m))}
        for p, t, m in rows
    ]
