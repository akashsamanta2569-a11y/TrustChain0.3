import os
import sqlite3


DATABASE_URL = os.environ.get("DATABASE_URL")


def get_connection():
    if DATABASE_URL:
        import psycopg

        return psycopg.connect(DATABASE_URL)
    if os.environ.get("VERCEL") == "1":
        raise RuntimeError("DATABASE_URL must be set to a persistent PostgreSQL database on Vercel.")
    return sqlite3.connect("certificates.db")


def placeholder():
    return "%s" if DATABASE_URL else "?"


def init_db():
    if DATABASE_URL:
        schema = """
            CREATE TABLE IF NOT EXISTS certificates (
                id BIGSERIAL PRIMARY KEY,
                student_name TEXT NOT NULL,
                course_name TEXT NOT NULL,
                issuer TEXT NOT NULL,
                certificate_hash TEXT NOT NULL,
                previous_hash TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        """
    else:
        schema = """
            CREATE TABLE IF NOT EXISTS certificates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                course_name TEXT NOT NULL,
                issuer TEXT NOT NULL,
                certificate_hash TEXT NOT NULL,
                previous_hash TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        """

    conn = get_connection()
    try:
        conn.execute(schema)
        conn.commit()
    finally:
        conn.close()
