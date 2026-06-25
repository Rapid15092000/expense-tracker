import sqlite3
import os
from flask import g

DATABASE = os.path.join(os.path.dirname(__file__), "..", "spendly.db")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE, detect_types=sqlite3.PARSE_DECLTYPES)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def init_db():
    db = sqlite3.connect(DATABASE)
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            name          TEXT    NOT NULL,
            email         TEXT    NOT NULL UNIQUE,
            password_hash TEXT    NOT NULL,
            created_at    TEXT    DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS expenses (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id     INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            amount      REAL    NOT NULL,
            category    TEXT    NOT NULL,
            description TEXT,
            date        TEXT    NOT NULL,
            created_at  TEXT    DEFAULT CURRENT_TIMESTAMP
        );
    """)
    db.commit()
    db.close()


def seed_db():
    from werkzeug.security import generate_password_hash
    db = sqlite3.connect(DATABASE)
    db.execute("PRAGMA foreign_keys = ON")

    db.executemany(
        "INSERT OR IGNORE INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        [
            ("Nitish Kumar", "nitish@example.com", generate_password_hash("password123")),
            ("Priya Sharma", "priya@example.com",  generate_password_hash("password123")),
        ],
    )

    db.executemany(
        "INSERT OR IGNORE INTO expenses (user_id, amount, category, description, date) VALUES (?, ?, ?, ?, ?)",
        [
            (1, 4500.00, "Bills",     "Electricity bill",   "2026-06-01"),
            (1, 3200.00, "Food",      "Grocery run",        "2026-06-05"),
            (1, 2050.00, "Health",    "Pharmacy",           "2026-06-10"),
            (1, 1800.00, "Transport", "Metro monthly pass", "2026-06-01"),
            (2,  800.00, "Food",      "Dinner out",         "2026-06-15"),
            (2, 1200.00, "Bills",     "Internet",           "2026-06-02"),
        ],
    )

    db.commit()
    db.close()
