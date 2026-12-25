import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from database.db_manager import (
    get_progress_summary,
    initialize_database,
    record_completed_activity,
    record_quiz_result,
    record_vocabulary_practice,
)


class ProgressTests(unittest.TestCase):
    def test_saved_activity_and_quiz_data_appears_in_progress_summary(self):
        with TemporaryDirectory() as temporary_directory:
            database_path = Path(temporary_directory) / "learning.db"
            initialize_database(database_path)

            record_quiz_result("Grammar Quiz", 8, 10, database_path)
            record_quiz_result("Grammar Quiz", 6, 10, database_path)
            record_vocabulary_practice("apple", True, database_path)
            record_vocabulary_practice("book", False, database_path)
            record_completed_activity(
                "daily_sentence", "Daily English sentence", database_path
            )
            record_completed_activity(
                "grammar_correction", "Grammar correction", database_path
            )

            progress = get_progress_summary(database_path)

        counts = {
            item["activity_type"]: item["completed_count"]
            for item in progress["activity_counts"]
        }
        self.assertEqual(progress["total_activities"], 6)
        self.assertEqual(progress["quizzes_completed"], 2)
        self.assertEqual(progress["vocabulary_practices"], 2)
        self.assertEqual(progress["average_quiz_score"], 70)
        self.assertEqual(counts["quiz"], 2)
        self.assertEqual(counts["vocabulary_practice"], 2)
        self.assertEqual(counts["daily_sentence"], 1)
        self.assertEqual(counts["grammar_correction"], 1)
        self.assertEqual(
            [attempt["score_percentage"] for attempt in progress["quiz_attempts"]],
            [80, 60],
        )

    def test_invalid_activity_inputs_are_rejected(self):
        with TemporaryDirectory() as temporary_directory:
            database_path = Path(temporary_directory) / "learning.db"
            initialize_database(database_path)

            with self.assertRaisesRegex(ValueError, "Quiz score"):
                record_quiz_result("Grammar Quiz", 11, 10, database_path)
            with self.assertRaisesRegex(ValueError, "must not be empty"):
                record_completed_activity("", "Activity", database_path)
            with self.assertRaisesRegex(ValueError, "must not be empty"):
                record_vocabulary_practice("", True, database_path)
            with self.assertRaisesRegex(ValueError, "true or false"):
                record_vocabulary_practice("apple", 1, database_path)

            progress = get_progress_summary(database_path)

        self.assertEqual(progress["total_activities"], 0)


if __name__ == "__main__":
    unittest.main()
