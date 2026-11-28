
import sqlite3
import json
from datetime import datetime

DB_NAME = "test_cases.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS test_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            requirement TEXT NOT NULL,
            feature TEXT,
            purpose TEXT,
            assumptions TEXT,
            test_cases TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_test_cases(requirement, result):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO test_history
        (requirement, feature, purpose, assumptions,
         test_cases, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        requirement,
        result.get("feature", ""),
        result.get("purpose", ""),
        json.dumps(result.get("assumptions", [])),
        json.dumps(result.get("test_cases", [])),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_all_history():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, requirement, feature, purpose,
               assumptions, test_cases, created_at
        FROM test_history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    conn.close()

    history = []

    for record in records:
        history.append({
            "id": record[0],
            "requirement": record[1],
            "feature": record[2],
            "purpose": record[3],
            "assumptions": json.loads(record[4]),
            "test_cases": json.loads(record[5]),
            "created_at": record[6]
        })

    return history


def delete_history(history_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM test_history WHERE id = ?",
        (history_id,)
    )

    conn.commit()
    conn.close()
