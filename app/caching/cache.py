import json
import sqlite3
from app.utils.hashing import hash_email


class Cache:
    def __init__(self, db_path="cache.db"):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.create_tables()

    def create_tables(self):
        # Main cache
        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS email_cache (
            email_hash TEXT PRIMARY KEY,
            email_content TEXT,
            result TEXT
        )
        """)

        # Response cache
        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS response_cache (
            email_hash TEXT PRIMARY KEY,
            response TEXT
        )
        """)

        # Summary cache
        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS summary_cache (
            email_hash TEXT PRIMARY KEY,
            summary TEXT
        )
        """)

        self.conn.commit()

    # =====================
    # MAIN CACHE
    # =====================
    def get(self, email_content):
        email_hash = hash_email(email_content)

        cursor = self.conn.execute(
            "SELECT result FROM email_cache WHERE email_hash=?",
            (email_hash,)
        )

        row = cursor.fetchone()
        return json.loads(row[0]) if row else None

    def set(self, email_content, result):
        email_hash = hash_email(email_content)

        self.conn.execute(
            "INSERT OR REPLACE INTO email_cache VALUES (?, ?, ?)",
            (email_hash, email_content, json.dumps(result))
        )
        self.conn.commit()

    # =====================
    # RESPONSE CACHE
    # =====================
    def get_response(self, email_content):
        email_hash = hash_email(email_content)

        cursor = self.conn.execute(
            "SELECT response FROM response_cache WHERE email_hash=?",
            (email_hash,)
        )

        row = cursor.fetchone()
        return row[0] if row else None

    def set_response(self, email_content, response):
        email_hash = hash_email(email_content)

        self.conn.execute(
            "INSERT OR REPLACE INTO response_cache VALUES (?, ?)",
            (email_hash, response)
        )
        self.conn.commit()

    # =====================
    # SUMMARY CACHE
    # =====================
    def get_summary(self, email_content):
        email_hash = hash_email(email_content)

        cursor = self.conn.execute(
            "SELECT summary FROM summary_cache WHERE email_hash=?",
            (email_hash,)
        )

        row = cursor.fetchone()
        return row[0] if row else None

    def set_summary(self, email_content, summary):
        email_hash = hash_email(email_content)

        self.conn.execute(
            "INSERT OR REPLACE INTO summary_cache VALUES (?, ?)",
            (email_hash, summary)
        )
        self.conn.commit()