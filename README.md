# Practice Question Bank

A Flask and SQLite web application that lets teaching assistants create multiple-choice questions, instructors review and publish them, and students practise using generated quizzes.

## MVP features

<<<<<<< HEAD
1. **Question management:** TAs create MCQs with four options, one correct answer, an explanation, and course/week metadata. New questions are saved as drafts and can be submitted for review.
2. **Review and publishing:** Instructors review pending questions, approve or reject them, and publish approved questions.
3. **Quiz generation and taking:** Students select a course and week. The application selects 10 random published questions for that selection, records answers, and supports a timed attempt.
=======
1. **Question management:** TAs create MCQs with four options, one correct answer, an explanation, and course/week metadata. New questions are saved as drafts and can be submitted for review. TAs can edit their rejected questions and resubmit them.
2. **Review and publishing:** Instructors review pending questions, approve or reject them, and publish approved questions.
3. **Quiz generation and taking:** Students select a course and week. The application selects 10 random published questions for that selection, displays a 15-minute countdown, automatically submits when time expires, and asks for confirmation before manual submission.
>>>>>>> b7d4d2eec9f6c24a7d1d7ce7e857cf54e9980fbe
4. **Results and history:** The application calculates a percentage score, displays answers and explanations, and lists completed quiz attempts.

## Technology

- Python
- Flask
- SQLite
- HTML templates, CSS, and JavaScript
- pytest

## Run locally

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Start the application:

   ```bash
   python app.py
   ```

4. Open `http://127.0.0.1:5000` in your browser.

The application initializes the SQLite database when it starts. For production, configure a strong secret key through an environment variable and run behind a production WSGI server; do not use Flask's development server.

## Run tests

```bash
python -m pytest -q
```

## Project structure

- `app.py` — Flask routes, authentication, role checks, and application workflows.
- `database.py` — SQLite connection and schema initialization.
- `quiz_logic.py` — random question selection and score calculation.
- `templates/` — HTML pages.
- `static/` — CSS, JavaScript, and image assets.
- `tests/` — automated tests.
- `features/` — Gherkin behaviour scenarios.
- `docs/project/` — project planning and engineering documentation.

## Important project rules

- Public self-registration creates student accounts only. TA and instructor accounts must be provisioned by the project owner; users cannot grant themselves staff privileges.
- The project owner can create staff accounts securely from the application environment with `flask --app app create-staff --role ta` or `flask --app app create-staff --role instructor`. The command prompts for a username and a password (entered without echo) and stores a password hash. Run it against the same database used by the deployed application.
- The project owner creates the first administrator from the trusted application environment with `flask --app app create-admin`. This command is allowed only while no admin account exists, requires a username and a password of at least 8 characters, and stores a password hash. Run it against the same database used by the deployed application.
- Admins sign in through the normal login page and use **Manage users** on their dashboard to assign Student, TA, or Instructor roles. Admin accounts cannot be changed from that page, and public registration always creates Student accounts.
- Only TAs create and submit questions.
- Only instructors review and publish questions.
- Students can take quizzes only from published questions.
- A quiz requires at least 10 published questions for the selected course and week.
- Each generated quiz contains 10 unique randomly selected questions.
- The application records the submitted attempt and calculates the score as a percentage.

## Project quality and evaluation

See `docs/project/`, `features/core_rules.feature`, and `.github/workflows/ci.yml` for the current project documentation, behaviour scenarios, and CI configuration. Check the instructor's evaluation checklist before claiming that a requirement has passed.
