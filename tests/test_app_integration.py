import unittest
from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


APP_FILE = Path(__file__).resolve().parent.parent / "app.py"
MODULE_PAGES = (
    "English Conversation",
    "Grammar Correction",
    "Vocabulary Learning",
    "Grammar Quiz",
    "Daily English Sentences",
    "Learning Progress",
)


class AppIntegrationTests(unittest.TestCase):
    def test_all_module_pages_open_without_errors(self):
        app = AppTest.from_file(str(APP_FILE), default_timeout=30).run()
        self.assertFalse(app.exception)

        for page in MODULE_PAGES:
            app.sidebar.radio[0].set_value(page).run()
            self.assertFalse(app.exception, f"{page}: {app.exception}")

    def test_learning_actions_are_sent_to_database_helpers(self):
        with (
            patch("database.db_manager.record_completed_activity") as record_activity,
            patch("database.db_manager.record_quiz_result") as record_quiz,
            patch(
                "database.db_manager.record_vocabulary_practice"
            ) as record_vocabulary,
        ):
            app = AppTest.from_file(str(APP_FILE), default_timeout=30).run()

            app.sidebar.radio[0].set_value("Grammar Quiz").run()
            app.radio[0].set_value("am")
            app.form_submit_button[0].click().run()
            self.assertFalse(app.exception)

            app.sidebar.radio[0].set_value("Vocabulary Learning").run()
            app.button[0].click().run()
            self.assertFalse(app.exception)

            app.sidebar.radio[0].set_value("Grammar Correction").run()
            app.text_area[0].set_value("she have a apple")
            app.button[0].click().run()
            self.assertFalse(app.exception)

            app.sidebar.radio[0].set_value("Daily English Sentences").run()
            app.button[0].click().run()
            self.assertFalse(app.exception)

            app.sidebar.radio[0].set_value("English Conversation").run()
            app.chat_input[0].set_value("Hello there!").run()
            self.assertFalse(app.exception)

        record_quiz.assert_called_once_with("Grammar Quiz", 1, 10)
        record_vocabulary.assert_called_once_with("apple", True)
        self.assertEqual(
            record_activity.call_args_list,
            [
                unittest.mock.call("grammar_correction", "Grammar correction"),
                unittest.mock.call("daily_sentence", "Daily English sentence"),
                unittest.mock.call("conversation", "English Conversation"),
            ],
        )

    def test_progress_page_shows_charts_when_activity_exists(self):
        summary = {
            "total_activities": 2,
            "quizzes_completed": 1,
            "vocabulary_practices": 1,
            "average_quiz_score": 80.0,
            "activity_counts": [
                {
                    "activity_type": "quiz",
                    "completed_count": 1,
                    "last_completed_at": "2026-12-25 10:00:00",
                },
                {
                    "activity_type": "vocabulary_practice",
                    "completed_count": 1,
                    "last_completed_at": "2026-12-25 10:01:00",
                },
            ],
            "quiz_attempts": [
                {"score": 8, "total_questions": 10, "score_percentage": 80.0}
            ],
        }
        with patch("database.db_manager.get_progress_summary", return_value=summary):
            app = AppTest.from_file(str(APP_FILE), default_timeout=30).run()
            app.sidebar.radio[0].set_value("Learning Progress").run()

        self.assertFalse(app.exception)
        self.assertEqual(len(app.get("vega_lite_chart")), 2)


if __name__ == "__main__":
    unittest.main()
