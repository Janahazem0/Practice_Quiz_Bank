# Practice Quiz Bank – ECU Edition

A coursework prototype for the Egyptian Chinese University (ECU), using the university logo and a visual identity inspired by the supplied ECU logo (red, grey and white).

Built with **HTML, CSS, JavaScript, Python Flask and SQLite**.

## Run on Windows
Open this extracted folder in VS Code. The file `app.py` must be visible directly in the Explorer. Then run these commands in the VS Code terminal:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000`.

If PowerShell blocks virtual-environment activation, run without activating it:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe app.py
```

## Account registration
- New users register from the **Create account** link on the login page.
- Every self-registered account is automatically assigned the **Student** role.
- TA and Instructor roles are reserved for authorized staff and must be assigned by an administrator directly in the database.
- Usernames must be 3–24 letters/numbers/underscores; passwords must be at least 6 characters and are stored as password hashes.

## Demo workflow
1. Log in as the TA and create questions for the same course and week.
2. Submit each question for review.
3. Log in as the instructor, review and approve questions.
4. Publish the approved questions.
5. Log in as the student and start a quiz for that course/week. At least 10 published questions are required.
6. Answer all questions, submit, and review the score, explanations and history.

## Project structure
- `app.py`: Flask routes and application workflow (backend).
- `database.py`: SQLite schema and connection.
- `quiz_logic.py`: random question selection and score calculation.
- `templates/`: all HTML pages.
- `static/css/`: styling, including ECU-inspired colors and responsive layout.
- `static/js/`: browser-side JavaScript.
- `static/images/ecu-logo.png`: supplied ECU logo.
- `tests/`: automated unit tests.
- `features/`: Gherkin acceptance scenarios.
- `.github/workflows/`: GitHub Actions CI workflow.
- `docs/project/`: project documentation.

## Tests
After installing requirements, run:

```powershell
pytest
```

## Important coursework notes
This is a learning prototype, not production-ready software. The app hashes passwords for newly registered accounts and  This is still a coursework prototype: do not deploy it publicly with real accounts or personal data. Before public deployment, add CSRF protection, administrator-controlled staff registration, stronger validation, integration tests and security review. The Gherkin scenarios are documented but require step definitions and a BDD runner to execute automatically.
