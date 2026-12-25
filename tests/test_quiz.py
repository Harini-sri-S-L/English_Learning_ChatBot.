import unittest

from chatbot.quiz import load_quiz_questions, score_quiz


class QuizTests(unittest.TestCase):
    def test_loads_fifty_questions_with_four_valid_options(self):
        questions = load_quiz_questions()

        self.assertGreaterEqual(len(questions), 50)
        for question in questions:
            self.assertEqual(len(question["options"]), 4)
            self.assertEqual(len(set(question["options"])), 4)
            self.assertIn(question["answer"], question["options"])

    def test_scores_right_wrong_and_unanswered_questions(self):
        questions = load_quiz_questions()[:3]
        answers = {
            questions[0]["id"]: questions[0]["answer"],
            questions[1]["id"]: next(
                option
                for option in questions[1]["options"]
                if option != questions[1]["answer"]
            ),
        }

        result = score_quiz(questions, answers)

        self.assertEqual(result["total"], 3)
        self.assertEqual(result["score"], 1)
        self.assertTrue(result["results"][0]["is_correct"])
        self.assertFalse(result["results"][1]["is_correct"])
        self.assertIsNone(result["results"][2]["selected_answer"])
        self.assertTrue(result["results"][2]["explanation"])

    def test_rejects_an_answer_not_in_the_question_options(self):
        question = load_quiz_questions()[0]

        with self.assertRaisesRegex(ValueError, "Invalid answer"):
            score_quiz([question], {question["id"]: "not an option"})

    def test_rejects_an_empty_quiz(self):
        with self.assertRaisesRegex(ValueError, "At least one quiz question"):
            score_quiz([], {})


if __name__ == "__main__":
    unittest.main()
