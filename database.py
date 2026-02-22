import sqlite3
from datetime import datetime

connection = sqlite3.connect("automation_logs.db", check_same_thread=False)
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    time TEXT,
    status TEXT,
    error TEXT,
    analysis TEXT
)
""")
connection.commit()

def save_log(status, error, analysis):
    cursor.execute(
        "INSERT INTO logs VALUES (?, ?, ?, ?)",
        (str(datetime.now()), status, error, analysis)
    )
    connection.commit()