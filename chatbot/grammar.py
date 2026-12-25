import re
from typing import Callable, Match, Pattern, TypedDict


class GrammarResult(TypedDict):
    original: str
    corrected: str
    explanations: list[str]
    examples: list[str]
    was_corrected: bool


Rule = tuple[Pattern[str], Callable[[Match[str]], str], str, str]


def _keep_subject_case(subject: str, verb: str) -> str:
    if subject[0].isupper():
        subject = subject.capitalize()
    else:
        subject = subject.lower()
    return f"{subject} {verb}"


RULES: tuple[Rule, ...] = (
    (
        re.compile(r"\bi\s+is\b", re.IGNORECASE),
        lambda _: "I am",
        "Use 'am' with 'I'.",
        "I am ready.",
    ),
    (
        re.compile(r"\b(you|we|they)\s+is\b", re.IGNORECASE),
        lambda match: _keep_subject_case(match.group(1), "are"),
        "Use 'are' with 'you', 'we', and 'they'.",
        "They are at home.",
    ),
    (
        re.compile(r"\b(he|she|it)\s+are\b", re.IGNORECASE),
        lambda match: _keep_subject_case(match.group(1), "is"),
        "Use 'is' with 'he', 'she', and 'it'.",
        "She is happy.",
    ),
    (
        re.compile(r"\bi\s+has\b", re.IGNORECASE),
        lambda _: "I have",
        "Use 'have' with 'I'.",
        "I have a blue bag.",
    ),
    (
        re.compile(r"\b(you|we|they)\s+has\b", re.IGNORECASE),
        lambda match: _keep_subject_case(match.group(1), "have"),
        "Use 'have' with 'you', 'we', and 'they'.",
        "We have two books.",
    ),
    (
        re.compile(r"\b(he|she|it)\s+have\b", re.IGNORECASE),
        lambda match: _keep_subject_case(match.group(1), "has"),
        "Use 'has' with 'he', 'she', and 'it'.",
        "He has a new hat.",
    ),
    (
        re.compile(r"\b(he|she|it)\s+do\s+not\b", re.IGNORECASE),
        lambda match: _keep_subject_case(match.group(1), "does not"),
        "Use 'does not' with 'he', 'she', and 'it'.",
        "She does not eat meat.",
    ),
    (
        re.compile(r"\b(i|you|we|they)\s+does\s+not\b", re.IGNORECASE),
        lambda match: _keep_subject_case(match.group(1), "do not"),
        "Use 'do not' with 'I', 'you', 'we', and 'they'.",
        "They do not eat meat.",
    ),
    (
        re.compile(
            r"\b(he|she|it)\s+does\s+(like|want|need|work|play|live|eat|speak|help)\b",
            re.IGNORECASE,
        ),
        lambda match: _keep_subject_case(match.group(1), match.group(2).lower()),
        "After 'does', use the basic form of the verb.",
        "He does like music.",
    ),
    (
        re.compile(r"\bi\s+am\s+(agree|understand|know|like|want|need)\b", re.IGNORECASE),
        lambda match: f"I {match.group(1).lower()}",
        "Do not put 'am' before these verbs.",
        "I agree with you.",
    ),
    (
        re.compile(
            r"\b(he|she|it)\s+(go|do|have)\b", re.IGNORECASE
        ),
        lambda match: _keep_subject_case(
            match.group(1),
            {"go": "goes", "do": "does", "have": "has"}[match.group(2).lower()],
        ),
        "In the present tense, use 'goes', 'does', or 'has' with 'he', 'she', and 'it'.",
        "He goes to school.",
    ),
    (
        re.compile(
            r"\b(he|she|it)\s+(study|try|carry)\b", re.IGNORECASE
        ),
        lambda match: _keep_subject_case(
            match.group(1), f"{match.group(2).lower()[:-1]}ies"
        ),
        "For these verbs, change the final 'y' to 'ies' with 'he', 'she', or 'it'.",
        "She studies English.",
    ),
    (
        re.compile(
            r"\b(he|she|it)\s+(watch|wash|pass|teach|fix)\b", re.IGNORECASE
        ),
        lambda match: _keep_subject_case(match.group(1), f"{match.group(2).lower()}es"),
        "Add 'es' to these present-tense verbs with 'he', 'she', or 'it'.",
        "He watches television.",
    ),
    (
        re.compile(
            r"\b(he|she|it)\s+(like|want|need|work|play|live|eat|speak|help|drink|read)\b",
            re.IGNORECASE,
        ),
        lambda match: _keep_subject_case(match.group(1), f"{match.group(2).lower()}s"),
        "In the present tense, add 's' to this verb with 'he', 'she', or 'it'.",
        "She likes music.",
    ),
    (
        re.compile(
            r"\b(did not|didn't)\s+(went|ate|saw|came|took|made|bought|drank|wrote|spoke)\b",
            re.IGNORECASE,
        ),
        lambda match: f"{match.group(1).lower()} "
        + {
            "went": "go",
            "ate": "eat",
            "saw": "see",
            "came": "come",
            "took": "take",
            "made": "make",
            "bought": "buy",
            "drank": "drink",
            "wrote": "write",
            "spoke": "speak",
        }[match.group(2).lower()],
        "After 'did not' or 'didn't', use the basic form of the verb.",
        "I did not go to school yesterday.",
    ),
    (
        re.compile(r"\ba\s+(apple|orange|egg|umbrella|hour|honest)\b", re.IGNORECASE),
        lambda match: f"an {match.group(1)}",
        "Use 'an' before these words because they begin with a vowel sound.",
        "She ate an apple.",
    ),
    (
        re.compile(
            r"\ban\s+(book|car|dog|house|school|student|university)\b", re.IGNORECASE
        ),
        lambda match: f"a {match.group(1)}",
        "Use 'a' before these words because they begin with a consonant sound.",
        "He read a book.",
    ),
)


def correct_sentence(sentence: str) -> GrammarResult:
    """Apply a small set of beginner-friendly grammar rules to a sentence."""
    original = sentence.strip()
    if not original:
        raise ValueError("Please provide a sentence to check.")

    corrected = original
    explanations: list[str] = []
    examples: list[str] = []

    for pattern, replacement, explanation, example in RULES:
        updated = pattern.sub(replacement, corrected)
        if updated != corrected:
            corrected = updated
            explanations.append(explanation)
            examples.append(example)

    if corrected and corrected[0].islower():
        corrected = corrected[0].upper() + corrected[1:]
        explanations.append("Start a sentence with a capital letter.")
        examples.append("My name is Sam.")

    if corrected[-1] not in ".!?":
        corrected += "."
        explanations.append("Finish a sentence with a punctuation mark.")
        examples.append("I like to read.")

    was_corrected = corrected != original
    if not was_corrected:
        explanations.append(
            "I did not spot any of the common mistakes I check for. "
            "This tool cannot check every grammar rule."
        )

    return {
        "original": original,
        "corrected": corrected,
        "explanations": explanations,
        "examples": examples,
        "was_corrected": was_corrected,
    }
