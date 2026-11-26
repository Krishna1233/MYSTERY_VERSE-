
import sqlite3
import json
from pathlib import Path


class StorageEngine:

    def __init__(self, database_path="mysteryverse.db"):
        self.database_path = database_path
        self.create_tables()

    def get_connection(self):

        return sqlite3.connect(self.database_path)

    def create_tables(self):

        with self.get_connection() as connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS mystery_records (
                    record_id TEXT PRIMARY KEY,
                    record_type TEXT NOT NULL,
                    record_data TEXT NOT NULL
                )
            """)

    def save_record(self, record_id, record_type, data):

        if not record_id or not record_type:
            raise ValueError("Record ID and type are required.")

        serialized_data = json.dumps(data)

        with self.get_connection() as connection:

            connection.execute("""
                INSERT OR REPLACE INTO mystery_records
                (record_id, record_type, record_data)
                VALUES (?, ?, ?)
            """, (
                record_id,
                record_type,
                serialized_data
            ))

        return True

    def get_record(self, record_id):

        with self.get_connection() as connection:

            result = connection.execute("""
                SELECT record_type, record_data
                FROM mystery_records
                WHERE record_id = ?
            """, (record_id,)).fetchone()

        if result is None:
            return None

        return {
            "record_type": result[0],
            "data": json.loads(result[1])
        }

    def delete_record(self, record_id):

        with self.get_connection() as connection:

            cursor = connection.execute("""
                DELETE FROM mystery_records
                WHERE record_id = ?
            """, (record_id,))

        return cursor.rowcount > 0
