import json
from pathlib import Path
from typing import TypedDict


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "vocabulary.json"
LEVELS = ("Beginner", "Intermediate", "Advanced")


class VocabularyWord(TypedDict):
    word: str
    level: str
    meaning: str
    example: str
    synonyms: list[str]
    antonyms: list[str]


def load_vocabulary(path: Path = DATA_FILE) -> list[VocabularyWord]:
    """Load and check the vocabulary list stored in the JSON file."""
    with path.open(encoding="utf-8") as vocabulary_file:
        words = json.load(vocabulary_file)

    if not isinstance(words, list):
        raise ValueError("The vocabulary file must contain a list of words.")

    required_text_fields = ("word", "level", "meaning", "example")
    required_list_fields = ("synonyms", "antonyms")

    for number, word in enumerate(words, start=1):
        if not isinstance(word, dict):
            raise ValueError(f"Vocabulary entry {number} must be an object.")
        if any(not isinstance(word.get(field), str) or not word[field].strip()
               for field in required_text_fields):
            raise ValueError(f"Vocabulary entry {number} has a missing text field.")
        if word["level"] not in LEVELS:
            raise ValueError(f"Vocabulary entry {number} has an unknown level.")
        if any(
            not isinstance(word.get(field), list)
            or any(not isinstance(item, str) for item in word[field])
            for field in required_list_fields
        ):
            raise ValueError(f"Vocabulary entry {number} has an invalid word list.")

    return words


def get_words_for_level(
    words: list[VocabularyWord], level: str
) -> list[VocabularyWord]:
    """Return only the words that match the chosen difficulty."""
    if level not in LEVELS:
        raise ValueError(f"Unknown vocabulary level: {level}")
    return [word for word in words if word["level"] == level]


def get_practice_options(
    words: list[VocabularyWord], target_word: VocabularyWord
) -> list[str]:
    """Build four stable meaning choices, with one correct answer."""
    other_meanings = [
        word["meaning"] for word in words if word["word"] != target_word["word"]
    ]
    if len(other_meanings) < 3:
        raise ValueError("At least three other words are needed for practice.")

    target_index = next(
        (index for index, word in enumerate(words) if word["word"] == target_word["word"]),
        None,
    )
    if target_index is None:
        raise ValueError("The practice word must be in the vocabulary list.")

    choices = [target_word["meaning"], *other_meanings[:3]]
    correct_position = target_index % len(choices)
    return choices[correct_position:] + choices[:correct_position]
