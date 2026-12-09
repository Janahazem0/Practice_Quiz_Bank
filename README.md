# Practice Question Bank

A Flask web application for managing and practising multiple-choice questions. It supports local SQLite development and hosted PostgreSQL deployments (including Vercel + Neon).

## Features

1. **Question management:** TAs create MCQs with four options, one correct answer, an explanation, and course/week metadata. New questions are saved as drafts and can be submitted for review.
2. **Review and publishing:** Instructors review pending questions, approve or reject them, and publish approved questions.
3. **Quiz generation and taking:** Students select a course and week. The application selects 10 random published questions, records answers, and enforces a 15-minute timer on the server.
4. **Results and history:** The application calculates a percentage score, displays answers and explanations, and lists completed quiz attempts.
5. **Role and account management:** Public sign-up creates student accounts only. The project owner creates the first admin; admins can assign Student, TA, or Instructor roles.

## Technology

- Python 3.11+
- Flask
- SQLite for local development and automated tests
- PostgreSQL for hosted deployments
- HTML templates, CSS, and JavaScript
- pytest

## Run locally with SQLite

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Start the application:

   ```bash
   python app.py
   ```

4. Open `http://127.0.0.1:5000`.

The local SQLite database is created as `quiz_bank.db`.

## Deploy on Vercel with PostgreSQL

Vercel supports Flask directly and detects the top-level `app` object in `app.py`; a custom Gunicorn start command or static-site configuration is not needed.

1. Push or merge the `vercel-postgres-deploy` branch to the branch you want Vercel to deploy.
2. In Vercel, import this GitHub repository as a **Python/Flask project**.
3. In the Vercel Marketplace, add the **Neon Postgres** integration and connect its database to this Vercel project. The integration supplies `DATABASE_URL`.
4. In Vercel → Project → Settings → Environment Variables, add:
   - `SECRET_KEY`: a long, random secret value (do not commit it to GitHub).
   - Ensure `DATABASE_URL` is present for Production and Preview environments after connecting Neon.
5. Redeploy. The app creates its PostgreSQL tables automatically on startup.
6. Open the deployment URL and create the first admin against the hosted database. One safe way is to pull the Vercel environment variables locally (`vercel env pull .env.local`), load that file into the shell, then run:

   ```bash
   flask --app app create-admin
   ```

   Run this command only from a trusted machine. It prompts for the admin username and password. To provision staff accounts later, use `flask --app app create-staff --role ta` or `flask --app app create-staff --role instructor` against the same `DATABASE_URL`.

**Important:** Vercel's local filesystem is not a persistent database. The hosted app uses PostgreSQL whenever `DATABASE_URL` is set. Do not rely on the local SQLite file for deployed user accounts, questions, or quiz results.

### Existing local data

The deployment creates a new PostgreSQL database; it does not automatically copy records from a developer's local `quiz_bank.db`. If you need to preserve local users/questions/attempts, export and import that data separately before using the hosted site.

## Run tests

```bash
python -m pytest -q
```

The test suite continues to use isolated SQLite databases so it can run in GitHub Actions without production credentials.

## Project structure

- `app.py` — Flask routes, authentication, role checks, and application workflows.
- `database.py` — SQLite/PostgreSQL connection and schema initialization.
- `quiz_logic.py` — random question selection and score calculation.
- `templates/` — HTML pages.
- `static/` — CSS, JavaScript, and image assets.
- `tests/` — automated tests.
- `features/` — Gherkin behaviour scenarios.
- `.github/workflows/ci.yml` — automated quality checks.

## Project rules

- Public self-registration always creates Student accounts.
- TA and Instructor accounts are provisioned by the project owner.
- Admins sign in through the normal login page and use **Manage users** to assign Student, TA, or Instructor roles.
- Only TAs create and submit questions.
- Only instructors review and publish questions.
- Students can take quizzes only from published questions.
- A quiz requires at least 10 published questions for the selected course and week.
- Each generated quiz contains 10 unique randomly selected questions.
- Quiz attempts are timed for 15 minutes; the server enforces the deadline.
