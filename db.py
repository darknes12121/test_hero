import sqlite3
from datetime import datetime

DB_PATH = "radar.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS sources (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT UNIQUE NOT NULL,
    currency    TEXT
    );
CREATE TABLE IF NOT EXISTS products (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    title       TEXT NOT NULL,
    source_id   INTEGER NOT NULL REFERENCES sources(id),
    price       REAL NOT NULL,
    old_price   REAL,
    rating      REAL,
    UNIQUE (title, source_id)
);
CREATE TABLE IF NOT EXISTS price_history (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id  INTEGER NOT NULL REFERENCES products(id),
    price       REAL NOT NULL,
    cheched_at  TEXT NOT NULL
);
"""

class Database:
    def __init__(self, path=DB_PATH):
        self.conn = sqlite3.connect(path)
        self.conn.executescript(SCHEMA)

    def close(self):
        self.conn.close()

    def _source_id(self, name, currency):
        self.conn.execute("INSERT OR IGNORE INTO sources (name, currency) VALUES (?,?)",
                          (name, currency))
        return (self.conn.execute("SELECT id FROM sources WHERE name = ?", (name,))
                .fetchone()[0])