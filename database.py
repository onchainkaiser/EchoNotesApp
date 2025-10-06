import sqlite3
from datetime import datetime

DB_NAME = "echonotes.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transcription TEXT,
            summary TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_note(transcription, summary):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO notes (transcription, summary, created_at) VALUES (?, ?, ?)",
        (transcription, summary, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )
    conn.commit()
    conn.close()

def get_all_notes():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, transcription, summary, created_at FROM notes ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows
