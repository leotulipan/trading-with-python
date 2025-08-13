from pathlib import Path
import sqlite3
from typing import Optional


def ensure_bootstrap(db_path: Path) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        cur = conn.cursor()
        # Newsletter entries
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS newsletter_entries (
                id INTEGER PRIMARY KEY,
                symbol_raw TEXT NOT NULL,
                buy_price REAL,
                sell_price REAL,
                validity TEXT CHECK(validity IN ('day','week')) NOT NULL,
                source_type TEXT CHECK(source_type IN ('daily','weekly')) NOT NULL,
                ingested_at TEXT NOT NULL
            )
            """
        )
        # Manual symbol overrides
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS symbol_overrides (
                id INTEGER PRIMARY KEY,
                symbol_raw TEXT NOT NULL,
                ibkr_symbol TEXT NOT NULL,
                instrument_type TEXT,
                UNIQUE(symbol_raw)
            )
            """
        )
        conn.commit()