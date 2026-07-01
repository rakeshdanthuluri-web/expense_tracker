import sqlite3
from werkzeug.security import generate_password_hash


def get_db():
    conn = sqlite3.connect("spendly.db")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now'))
        )
    """)
    db.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)
    db.commit()


def seed_db():
    db = get_db()
    existing = db.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    if existing > 0:
        return
    db.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        ("Demo User", "demo@spendly.com", generate_password_hash("demo123"))
    )
    db.commit()
    user_id = db.execute(
        "SELECT id FROM users WHERE email = ?", ("demo@spendly.com",)
    ).fetchone()[0]
    expenses = [
        (user_id, 45.99,  "Food",          "2026-06-01", "Grocery run"),
        (user_id, 12.50,  "Food",          "2026-06-05", "Lunch at cafe"),
        (user_id, 120.00, "Transport",     "2026-06-08", "Monthly transit pass"),
        (user_id, 9.99,   "Entertainment", "2026-06-10", "Netflix subscription"),
        (user_id, 55.00,  "Utilities",     "2026-06-12", "Electric bill"),
        (user_id, 30.00,  "Health",        "2026-06-15", "Pharmacy"),
        (user_id, 200.00, "Rent",          "2026-06-20", "Partial rent payment"),
        (user_id, 22.75,  "Food",          "2026-06-25", "Dinner out"),
    ]
    db.executemany(
        "INSERT INTO expenses (user_id, amount, category, date, description) VALUES (?, ?, ?, ?, ?)",
        expenses
    )
    db.commit()
