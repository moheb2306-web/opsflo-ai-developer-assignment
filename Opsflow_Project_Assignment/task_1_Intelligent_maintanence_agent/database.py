import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "database" / "maintenance.db"


def create_table():
    DB_PATH.parent.mkdir(exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS maintenance_complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint TEXT NOT NULL,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection.commit()
    connection.close()


def save_complaint(complaint, category, priority):
    connection = sqlite3.connect(DB_PATH)
    # The ? marks keep user text safe from SQL injection
    cursor = connection.execute(
        "INSERT INTO maintenance_complaints (complaint, category, priority) VALUES (?, ?, ?)",
        (complaint, category, priority),
    )
    connection.commit()
    record_id = cursor.lastrowid
    connection.close()
    return record_id


def get_all_complaints():
    connection = sqlite3.connect(DB_PATH)
    rows = connection.execute("SELECT * FROM maintenance_complaints").fetchall()
    connection.close()
    return rows
