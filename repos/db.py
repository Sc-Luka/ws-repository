import sqlite3
from typing import Any


class SqliteRepository:

    def __init__(self, db_path: str = "users.db"):
        self.db_path = db_path
        self._create_table()

    def _make_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _create_table(self) -> None:
        with self._make_connection() as conn:
            query = """ 
            CREATE TABLE IF NOT EXISTS users (
                email TEXT PRIMARY KEY, 
                name TEXT NOT NULL, 
                age INTEGER NOT NULL 
            ) 
            """
            curr = conn.cursor()
            curr.execute(query)
            conn.commit()

    def save(self, user: dict[str, Any]) -> None:
        with self._make_connection() as conn:
            try:
                query = """INSERT INTO users (email, name, age) 
                VALUES (:email, :name, :age)"""
                curr = conn.cursor()
                curr.execute(query, user)
                conn.commit()
            except sqlite3.IntegrityError:
                raise ValueError("duplicate email")

    def find_by_email(self, email: str) -> dict[str, Any] | None:
        with self._make_connection() as conn:
            query = "SELECT * FROM users WHERE email=?"
            curr = conn.cursor()
            curr.execute(query, (email,))

            row = curr.fetchone()
            if row is None:
                return None
            else:
                return dict(row)
