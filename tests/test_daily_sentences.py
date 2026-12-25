import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from chatbot.daily_sentences import (
    CATEGORIES,
    get_sentences_for_category,
    load_daily_sentences,
)


class DailySentencesTests(unittest.TestCase):
    def test_every_category_has_sentences_with_meanings_and_situations(self):
        sentences = load_daily_sentences()

        for category in CATEGORIES:
            category_sentences = get_sentences_for_category(sentences, category)
            self.assertTrue(category_sentences)
            for sentence in category_sentences:
                self.assertTrue(sentence["meaning"].strip())
                self.assertTrue(sentence["situation"].strip())

    def test_category_filter_returns_only_matching_sentences(self):
        sentences = load_daily_sentences()

        greetings = get_sentences_for_category(sentences, "Greetings")

        self.assertTrue(all(item["category"] == "Greetings" for item in greetings))
        self.assertGreater(len(greetings), 1)

    def test_unknown_category_is_rejected(self):
        with self.assertRaises(ValueError):
            get_sentences_for_category(load_daily_sentences(), "Restaurant")

    def test_invalid_json_entry_has_a_clear_error(self):
        with TemporaryDirectory() as temporary_directory:
            invalid_file = Path(temporary_directory) / "bad-sentences.json"
            invalid_file.write_text('[{"sentence": "Hello"}]', encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "missing text field"):
                load_daily_sentences(invalid_file)


if __name__ == "__main__":
    unittest.main()
