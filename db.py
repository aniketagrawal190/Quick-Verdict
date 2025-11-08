import sqlite3
from datetime import datetime

DB_NAME = 'summaries.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS reviews (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        url TEXT,
        summary TEXT,
        sentiment TEXT,
        created_at TEXT
    )''')
    conn.commit()
    conn.close()

def save_analysis(url, summary, sentiment):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO reviews (url, summary, sentiment, created_at) VALUES (?, ?, ?, ?)",
              (url, summary, sentiment, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

def get_all_analyses():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT id, url, summary, sentiment, created_at FROM reviews ORDER BY created_at DESC")
    rows = c.fetchall()
    conn.close()
    return rows
