import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from chatbot.vocabulary import (
    LEVELS,
    get_practice_options,
    get_words_for_level,
    load_vocabulary,
)


class VocabularyTests(unittest.TestCase):
    def test_loads_at_least_one_hundred_words_at_all_levels(self):
        words = load_vocabulary()

        self.assertGreaterEqual(len(words), 100)
        for level in LEVELS:
            self.assertTrue(get_words_for_level(words, level))

    def test_practice_offers_four_choices_and_contains_the_answer(self):
        words = load_vocabulary()
        target = words[0]

        options = get_practice_options(words, target)

        self.assertEqual(len(options), 4)
        self.assertIn(target["meaning"], options)
        self.assertEqual(len(set(options)), 4)

    def test_unknown_level_is_rejected(self):
        with self.assertRaises(ValueError):
            get_words_for_level(load_vocabulary(), "Expert")

    def test_invalid_json_entry_has_a_clear_error(self):
        with TemporaryDirectory() as temporary_directory:
            invalid_file = Path(temporary_directory) / "bad-vocabulary.json"
            invalid_file.write_text('[{"word": "missing fields"}]', encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "missing text field"):
                load_vocabulary(invalid_file)


if __name__ == "__main__":
    unittest.main()
