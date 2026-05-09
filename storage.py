import sqlite3
import pandas as pd
from typing import Optional

DEFAULT_DB = "scraper.db"

def init_db(db_path: str = DEFAULT_DB):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS scraps (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT,
            selector TEXT,
            text TEXT,
            scraped_at TEXT
        )
        """
    )
    conn.commit()
    conn.close()

def save_df(df: pd.DataFrame, db_path: str = DEFAULT_DB):
    if df.empty:
        return 0
    conn = sqlite3.connect(db_path)
    df.to_sql("scraps", conn, if_exists="append", index=False)
    conn.close()
    return len(df)

def load_recent(limit: int = 200, db_path: str = DEFAULT_DB) -> pd.DataFrame:
    conn = sqlite3.connect(db_path)
    q = f"SELECT * FROM scraps ORDER BY id DESC LIMIT {int(limit)}"
    df = pd.read_sql_query(q, conn)
    conn.close()
    return df
