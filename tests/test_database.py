import sqlite3
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from database.db_manager import get_connection, initialize_database


class DatabaseTests(unittest.TestCase):
    def test_initializes_tables_and_progress_view(self):
        with TemporaryDirectory() as temporary_directory:
            database_path = Path(temporary_directory) / "nested" / "learning.db"

            initialize_database(database_path)

            with get_connection(database_path) as connection:
                schema_objects = {
                    row["name"]
                    for row in connection.execute(
                        "SELECT name FROM sqlite_master "
                        "WHERE type IN ('table', 'view')"
                    )
                }

            self.assertTrue(
                {
                    "completed_activities",
                    "quiz_results",
                    "vocabulary_activity",
                    "learning_progress",
                }.issubset(schema_objects)
            )

    def test_initialization_is_safe_to_run_more_than_once(self):
        with TemporaryDirectory() as temporary_directory:
            database_path = Path(temporary_directory) / "learning.db"
            initialize_database(database_path)
            with get_connection(database_path) as connection:
                connection.execute(
                    "INSERT INTO completed_activities (activity_type, activity_name) "
                    "VALUES (?, ?)",
                    ("quiz", "Grammar Quiz"),
                )

            initialize_database(database_path)

            with get_connection(database_path) as connection:
                row = connection.execute(
                    "SELECT completed_count FROM learning_progress WHERE activity_type = ?",
                    ("quiz",),
                ).fetchone()

            self.assertEqual(row["completed_count"], 1)

    def test_quiz_result_is_linked_and_shown_in_progress(self):
        with TemporaryDirectory() as temporary_directory:
            database_path = Path(temporary_directory) / "learning.db"
            initialize_database(database_path)
            with get_connection(database_path) as connection:
                cursor = connection.execute(
                    "INSERT INTO completed_activities (activity_type, activity_name) "
                    "VALUES (?, ?)",
                    ("quiz", "Grammar Quiz"),
                )
                connection.execute(
                    "INSERT INTO quiz_results (activity_id, score, total_questions) "
                    "VALUES (?, ?, ?)",
                    (cursor.lastrowid, 8, 10),
                )
                progress = connection.execute(
                    "SELECT completed_count FROM learning_progress "
                    "WHERE activity_type = ?",
                    ("quiz",),
                ).fetchone()
                result = connection.execute(
                    "SELECT score, total_questions FROM quiz_results"
                ).fetchone()

            self.assertEqual(progress["completed_count"], 1)
            self.assertEqual(result["score"], 8)
            self.assertEqual(result["total_questions"], 10)

    def test_invalid_quiz_score_is_rejected(self):
        with TemporaryDirectory() as temporary_directory:
            database_path = Path(temporary_directory) / "learning.db"
            initialize_database(database_path)

            with self.assertRaises(sqlite3.IntegrityError):
                with get_connection(database_path) as connection:
                    cursor = connection.execute(
                        "INSERT INTO completed_activities (activity_type, activity_name) "
                        "VALUES (?, ?)",
                        ("quiz", "Grammar Quiz"),
                    )
                    connection.execute(
                        "INSERT INTO quiz_results (activity_id, score, total_questions) "
                        "VALUES (?, ?, ?)",
                        (cursor.lastrowid, 11, 10),
                    )


if __name__ == "__main__":
    unittest.main()
