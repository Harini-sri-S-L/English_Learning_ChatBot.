
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator, TypedDict


DATABASE_PATH = Path(
    os.getenv(
        "DATABASE_PATH",
        str(Path(__file__).resolve().parent / "learning_progress.db")
    )
)


SCHEMA = """
CREATE TABLE IF NOT EXISTS completed_activities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    activity_type TEXT NOT NULL CHECK (length(trim(activity_type)) > 0),
    activity_name TEXT NOT NULL CHECK (length(trim(activity_name)) > 0),
    completed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS quiz_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    activity_id INTEGER NOT NULL UNIQUE,
    score INTEGER NOT NULL CHECK (score >= 0),
    total_questions INTEGER NOT NULL CHECK (total_questions > 0),
    completed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (activity_id) REFERENCES completed_activities(id) ON DELETE CASCADE,
    CHECK (score <= total_questions)
);

CREATE TABLE IF NOT EXISTS vocabulary_activity (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    activity_id INTEGER NOT NULL UNIQUE,
    word TEXT NOT NULL CHECK (length(trim(word)) > 0),
    was_correct INTEGER NOT NULL CHECK (was_correct IN (0, 1)),
    practiced_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (activity_id) REFERENCES completed_activities(id) ON DELETE CASCADE
);

CREATE VIEW IF NOT EXISTS learning_progress AS
SELECT
    activity_type,
    COUNT(*) AS completed_count,
    MAX(completed_at) AS last_completed_at
FROM completed_activities
GROUP BY activity_type;
"""


class ActivityCount(TypedDict):
    activity_type: str
    completed_count: int
    last_completed_at: str


class QuizAttempt(TypedDict):
    score: int
    total_questions: int
    score_percentage: float


class ProgressSummary(TypedDict):
    total_activities: int
    quizzes_completed: int
    vocabulary_practices: int
    average_quiz_score: float | None
    activity_counts: list[ActivityCount]
    quiz_attempts: list[QuizAttempt]


@contextmanager
def get_connection(
    database_path: Path = DATABASE_PATH,
) -> Iterator[sqlite3.Connection]:
    """Open a database connection that commits or rolls back and then closes."""
    database_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        with connection:
            yield connection
    finally:
        connection.close()


def initialize_database(database_path: Path = DATABASE_PATH) -> None:
    """Create the database tables and progress view if they do not exist."""
    with get_connection(database_path) as connection:
        connection.executescript(SCHEMA)


def _insert_completed_activity(
    connection: sqlite3.Connection, activity_type: str, activity_name: str
) -> int:
    cursor = connection.execute(
        "INSERT INTO completed_activities (activity_type, activity_name) "
        "VALUES (?, ?)",
        (activity_type, activity_name),
    )
    return int(cursor.lastrowid)


def record_completed_activity(
    activity_type: str,
    activity_name: str,
    database_path: Path = DATABASE_PATH,
) -> int:
    """Save a completed learning activity and return its database ID."""
    if not activity_type.strip() or not activity_name.strip():
        raise ValueError("Activity type and name must not be empty.")

    with get_connection(database_path) as connection:
        return _insert_completed_activity(
            connection, activity_type.strip(), activity_name.strip()
        )


def record_quiz_result(
    quiz_name: str,
    score: int,
    total_questions: int,
    database_path: Path = DATABASE_PATH,
) -> int:
    """Save a quiz and its score as one completed learning activity."""
    if not quiz_name.strip():
        raise ValueError("Quiz name must not be empty.")
    if (
        isinstance(score, bool)
        or not isinstance(score, int)
        or isinstance(total_questions, bool)
        or not isinstance(total_questions, int)
        or total_questions <= 0
        or score < 0
        or score > total_questions
    ):
        raise ValueError(
            "Quiz score must be between zero and the question total.")

    with get_connection(database_path) as connection:
        activity_id = _insert_completed_activity(
            connection, "quiz", quiz_name.strip()
        )
        connection.execute(
            "INSERT INTO quiz_results (activity_id, score, total_questions) "
            "VALUES (?, ?, ?)",
            (activity_id, score, total_questions),
        )
        return activity_id


def record_vocabulary_practice(
    word: str,
    was_correct: bool,
    database_path: Path = DATABASE_PATH,
) -> int:
    """Save one vocabulary practice attempt and its result."""
    if not word.strip():
        raise ValueError("Vocabulary word must not be empty.")
    if not isinstance(was_correct, bool):
        raise ValueError("Vocabulary practice result must be true or false.")

    with get_connection(database_path) as connection:
        activity_id = _insert_completed_activity(
            connection, "vocabulary_practice", "Vocabulary practice"
        )
        connection.execute(
            "INSERT INTO vocabulary_activity (activity_id, word, was_correct) "
            "VALUES (?, ?, ?)",
            (activity_id, word.strip(), int(was_correct)),
        )
        return activity_id


def get_progress_summary(
    database_path: Path = DATABASE_PATH,
) -> ProgressSummary:
    """Read totals and quiz scores for the learning progress page."""
    with get_connection(database_path) as connection:
        activity_counts = [
            ActivityCount(
                activity_type=row["activity_type"],
                completed_count=row["completed_count"],
                last_completed_at=row["last_completed_at"],
            )
            for row in connection.execute(
                "SELECT activity_type, completed_count, last_completed_at "
                "FROM learning_progress ORDER BY activity_type"
            )
        ]
        quiz_rows = connection.execute(
            "SELECT score, total_questions FROM quiz_results "
            "ORDER BY completed_at, id"
        ).fetchall()

    quiz_attempts = [
        QuizAttempt(
            score=row["score"],
            total_questions=row["total_questions"],
            score_percentage=row["score"] / row["total_questions"] * 100,
        )
        for row in quiz_rows
    ]
    average_quiz_score = (
        sum(attempt["score_percentage"] for attempt in quiz_attempts)
        / len(quiz_attempts)
        if quiz_attempts
        else None
    )
    activity_counts_by_type = {
        activity["activity_type"]: activity["completed_count"]
        for activity in activity_counts
    }

    return ProgressSummary(
        total_activities=sum(activity_counts_by_type.values()),
        quizzes_completed=len(quiz_attempts),
        vocabulary_practices=activity_counts_by_type.get(
            "vocabulary_practice", 0),
        average_quiz_score=average_quiz_score,
        activity_counts=activity_counts,
        quiz_attempts=quiz_attempts,
    )
