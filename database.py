import sqlite3


def init_db():
    conn = sqlite3.connect("certificates.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS certificates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            course_name TEXT NOT NULL,
            issuer TEXT NOT NULL,
            certificate_hash TEXT NOT NULL,
            previous_hash TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()
