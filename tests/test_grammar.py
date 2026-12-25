import unittest

from chatbot.grammar import correct_sentence


class GrammarTests(unittest.TestCase):
    def test_corrects_common_subject_and_verb_mistakes(self):
        result = correct_sentence("she have a apple")

        self.assertEqual(result["corrected"], "She has an apple.")
        self.assertTrue(result["was_corrected"])
        self.assertTrue(result["explanations"])

    def test_uses_the_basic_verb_after_did_not(self):
        result = correct_sentence("they did not went home")

        self.assertEqual(result["corrected"], "They did not go home.")

    def test_corrects_simple_present_verb_forms(self):
        result = correct_sentence("he study English")

        self.assertEqual(result["corrected"], "He studies English.")

    def test_removes_am_before_common_action_and_thought_verbs(self):
        result = correct_sentence("i am agree")

        self.assertEqual(result["corrected"], "I agree.")

    def test_says_when_no_checked_rule_was_found(self):
        result = correct_sentence("I love reading books.")

        self.assertFalse(result["was_corrected"])
        self.assertEqual(result["corrected"], "I love reading books.")
        self.assertIn("cannot check every grammar rule", result["explanations"][0])

    def test_rejects_an_empty_sentence(self):
        with self.assertRaisesRegex(ValueError, "provide a sentence"):
            correct_sentence("  ")


if __name__ == "__main__":
    unittest.main()
