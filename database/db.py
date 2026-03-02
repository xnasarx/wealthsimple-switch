import sqlite3
import json
from datetime import datetime

DB_NAME = "wealthsimple.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS cases (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT,
        last_name TEXT,
        email TEXT,
        phone TEXT,
        age INTEGER,
        pdf_path TEXT,
        extracted_json TEXT,
        total_fee REAL,
        triage_reason TEXT,
        path TEXT,
        status TEXT DEFAULT 'pending',
        resolution_note TEXT,
        timestamp TEXT
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS advisor_actions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        case_id INTEGER,
        action_type TEXT,
        note TEXT,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_case(data):

    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
    INSERT INTO cases
    (first_name, last_name, email, phone, age, pdf_path,
     extracted_json, total_fee, triage_reason, path, timestamp)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, data)

    conn.commit()
    conn.close()


def get_cases():
    conn = sqlite3.connect(DB_NAME)
    return conn.execute("SELECT * FROM cases").fetchall()


def update_status(case_id, status, note=None):

    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("UPDATE cases SET status=?, resolution_note=? WHERE id=?",
              (status, note, case_id))

    c.execute("""
    INSERT INTO advisor_actions(case_id, action_type, note, timestamp)
    VALUES (?, ?, ?, ?)
    """, (case_id, status, note,
          datetime.utcnow().isoformat()))

    conn.commit()
    conn.close()