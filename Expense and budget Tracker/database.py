import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).with_name("expenses.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS categories(
    id INTEGER PRIMARY KEY, 
    name TEXT NOT NULL UNIQUE COLLATE NOCASE
);
CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY,
    category_id INTEGER NOT NULL REFERENCES categories(id),
    amount_paise INTEGER NOT NULL CHECK (amount_paise > 0),
    spent_on TEXT NOT NULL,  -- YYYY-MM-DD
    note TEXT
);
CREATE TABLE IF NOT EXISTS budgets(
    id INTEGER PRIMARY KEY,
    category_id INTEGER NOT NULL REFERENCES categories(id),
    month TEXT NOT NULL, --YYYY-MM
    limit_paise INTEGER NOT NULL CHECK (limit_paise > 0),
    UNIQUE (category_id, month)
);
"""
if __name__ == "__main__":
    con = sqlite3.connect(DB_PATH)
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(SCHEMA)
    con.close()
    print("Database ready!")