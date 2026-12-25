import json
from pathlib import Path
from typing import TypedDict


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "quiz_questions.json"


class QuizQuestion(TypedDict):
    id: str
    question: str
    options: list[str]
    answer: str
    explanation: str


class QuestionResult(TypedDict):
    question: str
    selected_answer: str | None
    correct_answer: str
    explanation: str
    is_correct: bool


class QuizResult(TypedDict):
    score: int
    total: int
    results: list[QuestionResult]


def load_quiz_questions(path: Path = DATA_FILE) -> list[QuizQuestion]:
    """Load and check the beginner grammar questions stored in JSON."""
    with path.open(encoding="utf-8") as questions_file:
        questions = json.load(questions_file)

    if not isinstance(questions, list):
        raise ValueError("The quiz questions file must contain a list.")

    seen_ids: set[str] = set()
    required_text_fields = ("id", "question", "answer", "explanation")
    for number, question in enumerate(questions, start=1):
        if not isinstance(question, dict):
            raise ValueError(f"Quiz question {number} must be an object.")
        if any(
            not isinstance(question.get(field), str) or not question[field].strip()
            for field in required_text_fields
        ):
            raise ValueError(f"Quiz question {number} has a missing text field.")
        if question["id"] in seen_ids:
            raise ValueError(f"Quiz question {number} has a duplicate ID.")
        seen_ids.add(question["id"])

        options = question.get("options")
        if (
            not isinstance(options, list)
            or len(options) != 4
            or any(not isinstance(option, str) or not option.strip() for option in options)
            or len(set(options)) != 4
        ):
            raise ValueError(f"Quiz question {number} must have four unique options.")
        if question["answer"] not in options:
            raise ValueError(f"Quiz question {number} has an answer not in its options.")

    if len(questions) < 50:
        raise ValueError("The quiz questions file must contain at least 50 questions.")

    return questions


def score_quiz(
    questions: list[QuizQuestion], answers: dict[str, str | None]
) -> QuizResult:
    """Score selected answers and return feedback for each question."""
    if not questions:
        raise ValueError("At least one quiz question is required.")

    results: list[QuestionResult] = []
    for question in questions:
        selected_answer = answers.get(question["id"])
        if selected_answer is not None and selected_answer not in question["options"]:
            raise ValueError(f"Invalid answer for quiz question {question['id']}.")

        is_correct = selected_answer == question["answer"]
        results.append(
            {
                "question": question["question"],
                "selected_answer": selected_answer,
                "correct_answer": question["answer"],
                "explanation": question["explanation"],
                "is_correct": is_correct,
            }
        )

    return {
        "score": sum(result["is_correct"] for result in results),
        "total": len(results),
        "results": results,
    }
