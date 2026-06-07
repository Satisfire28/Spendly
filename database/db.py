import os
import sqlite3
from datetime import datetime, timedelta

from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "expense_tracker.db")

CATEGORIES = ["Food", "Transport", "Bills", "Health", "Entertainment", "Shopping", "Other"]


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now'))
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)
    conn.commit()
    conn.close()


def seed_db():
    conn = get_db()

    existing = conn.execute("SELECT COUNT(*) AS count FROM users").fetchone()
    if existing["count"] > 0:
        conn.close()
        return

    password_hash = generate_password_hash("demo123")
    cursor = conn.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        ("Demo User", "demo@spendly.com", password_hash),
    )
    user_id = cursor.lastrowid

    today = datetime.now()

    # Spread 8 dates between the 1st of this month and today, in descending order,
    # so every date stays inside the current month regardless of which day it is.
    span = today.day
    offsets = [(i * (span - 1)) // 7 for i in range(8)]

    def date_at_offset(n):
        return (today - timedelta(days=n)).strftime("%Y-%m-%d")

    sample_expenses = [
        (user_id, 1450.0, "Food", date_at_offset(offsets[0]), "Groceries"),
        (user_id, 650.0, "Food", date_at_offset(offsets[1]), "Lunch with friends"),
        (user_id, 2200.0, "Transport", date_at_offset(offsets[2]), "Fuel"),
        (user_id, 1800.0, "Bills", date_at_offset(offsets[3]), "Electricity bill"),
        (user_id, 540.0, "Health", date_at_offset(offsets[4]), "Pharmacy"),
        (user_id, 600.0, "Entertainment", date_at_offset(offsets[5]), "Movie tickets"),
        (user_id, 3200.0, "Shopping", date_at_offset(offsets[6]), "Clothing"),
        (user_id, 350.0, "Other", date_at_offset(offsets[7]), "Miscellaneous"),
    ]
    conn.executemany(
        "INSERT INTO expenses (user_id, amount, category, date, description) VALUES (?, ?, ?, ?, ?)",
        sample_expenses,
    )

    conn.commit()
    conn.close()
