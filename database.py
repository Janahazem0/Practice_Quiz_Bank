import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("quiz_bank.db")


def get_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection



def init_db():
    db = get_db()
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL CHECK(role IN ('ta','instructor','student'))
    );
    CREATE TABLE IF NOT EXISTS questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        course TEXT NOT NULL,
        week INTEGER NOT NULL,
        question TEXT NOT NULL,
        a TEXT NOT NULL, b TEXT NOT NULL, c TEXT NOT NULL, d TEXT NOT NULL,
        correct TEXT NOT NULL CHECK(correct IN ('a','b','c','d')),
        explanation TEXT NOT NULL,
        status TEXT NOT NULL CHECK(status IN ('draft','pending','approved','rejected','published')),
        author_id INTEGER NOT NULL,
        FOREIGN KEY(author_id) REFERENCES users(id)
    );
    CREATE TABLE IF NOT EXISTS quiz_attempts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER NOT NULL,
        course TEXT NOT NULL,
        week INTEGER NOT NULL,
        score INTEGER DEFAULT 0,
        completed INTEGER DEFAULT 0,
        started_at INTEGER,
        FOREIGN KEY(student_id) REFERENCES users(id)
    );
    CREATE TABLE IF NOT EXISTS quiz_attempt_questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        attempt_id INTEGER NOT NULL,
        question_id INTEGER NOT NULL,
        answer TEXT DEFAULT '',
        UNIQUE(attempt_id, question_id),
        FOREIGN KEY(attempt_id) REFERENCES quiz_attempts(id),
        FOREIGN KEY(question_id) REFERENCES questions(id)
    );
    """)

    # Add timer timestamp to databases created by earlier versions.
    attempt_columns = {row["name"] for row in db.execute("PRAGMA table_info(quiz_attempts)")}
    if "started_at" not in attempt_columns:
        db.execute("ALTER TABLE quiz_attempts ADD COLUMN started_at INTEGER")

    # Remove accounts that were included as fixed demo credentials in older versions.
    # Delete dependent rows first so SQLite foreign-key checks do not fail.
    legacy_usernames = ("ta_demo", "instructor_demo", "student_demo",
                        "hagar_rabea", "doaa_amin", "jana_hazem")
    placeholders = ",".join("?" for _ in legacy_usernames)
    legacy_users = db.execute(
        f"SELECT id FROM users WHERE username IN ({placeholders})",
        legacy_usernames
    ).fetchall()
    legacy_ids = [row["id"] for row in legacy_users]

    if legacy_ids:
        id_placeholders = ",".join("?" for _ in legacy_ids)
        legacy_questions = db.execute(
            f"SELECT id FROM questions WHERE author_id IN ({id_placeholders})",
            legacy_ids
        ).fetchall()
        question_ids = [row["id"] for row in legacy_questions]

        # Find attempts owned by old demo student accounts.
        legacy_attempts = db.execute(
            f"SELECT id FROM quiz_attempts WHERE student_id IN ({id_placeholders})",
            legacy_ids
        ).fetchall()
        attempt_ids = [row["id"] for row in legacy_attempts]

        # Remove join-table references before deleting attempts or questions.
        if attempt_ids:
            attempt_placeholders = ",".join("?" for _ in attempt_ids)
            db.execute(
                f"DELETE FROM quiz_attempt_questions WHERE attempt_id IN ({attempt_placeholders})",
                attempt_ids
            )
        if question_ids:
            q_placeholders = ",".join("?" for _ in question_ids)
            db.execute(
                f"DELETE FROM quiz_attempt_questions WHERE question_id IN ({q_placeholders})",
                question_ids
            )
            db.execute(
                f"DELETE FROM questions WHERE id IN ({q_placeholders})",
                question_ids
            )
        if attempt_ids:
            attempt_placeholders = ",".join("?" for _ in attempt_ids)
            db.execute(
                f"DELETE FROM quiz_attempts WHERE id IN ({attempt_placeholders})",
                attempt_ids
            )
        db.execute(
            f"DELETE FROM users WHERE id IN ({id_placeholders})",
            legacy_ids
        )

    db.commit()
    db.close()

