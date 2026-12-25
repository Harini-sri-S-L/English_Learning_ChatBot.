import json
from pathlib import Path
from typing import TypedDict


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "daily_sentences.json"
CATEGORIES = (
    "Greetings",
    "Shopping",
    "Travel",
    "School",
    "Workplace",
    "Everyday conversations",
)


class DailySentence(TypedDict):
    category: str
    sentence: str
    meaning: str
    situation: str


def load_daily_sentences(path: Path = DATA_FILE) -> list[DailySentence]:
    """Load and check the daily sentences stored in the JSON file."""
    with path.open(encoding="utf-8") as sentences_file:
        sentences = json.load(sentences_file)

    if not isinstance(sentences, list):
        raise ValueError("The daily sentences file must contain a list.")

    required_fields = ("category", "sentence", "meaning", "situation")
    for number, sentence in enumerate(sentences, start=1):
        if not isinstance(sentence, dict):
            raise ValueError(f"Daily sentence {number} must be an object.")
        if any(
            not isinstance(sentence.get(field), str) or not sentence[field].strip()
            for field in required_fields
        ):
            raise ValueError(f"Daily sentence {number} has a missing text field.")
        if sentence["category"] not in CATEGORIES:
            raise ValueError(f"Daily sentence {number} has an unknown category.")

    return sentences


def get_sentences_for_category(
    sentences: list[DailySentence], category: str
) -> list[DailySentence]:
    """Return only the sentences for the chosen situation."""
    if category not in CATEGORIES:
        raise ValueError(f"Unknown daily sentence category: {category}")
    return [sentence for sentence in sentences if sentence["category"] == category]
