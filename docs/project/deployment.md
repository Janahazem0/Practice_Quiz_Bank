# Deployment Guide

The application is a Flask server with a SQLite database. It cannot be deployed as a static GitHub Pages site; it needs a Python-capable web host.

## Docker

Build and run locally:

```bash
docker build -t practice-question-bank .
docker run --rm -p 8000:8000 -e SECRET_KEY="replace-with-a-long-random-secret" -e DATABASE_PATH=/var/data/quiz_bank.db -v pqb-data:/var/data practice-question-bank
```

Open `http://localhost:8000`.

## Render (Docker web service)

1. Push the project branch to GitHub and create a Render Web Service from the repository.
2. Select Docker as the runtime.
3. Set the environment variable `SECRET_KEY` to a long, random secret.
4. Add a persistent disk mounted at `/var/data` and set `DATABASE_PATH=/var/data/quiz_bank.db` as an environment variable.
5. Deploy and open the public service URL.
6. Verify sign-up/login, TA question creation and submission, instructor review and publishing, student quiz generation, submission, results, and history.

## Persistent data

The application reads the SQLite location from `DATABASE_PATH`; when unset, it uses `quiz_bank.db` in the project directory. A container's writable filesystem may be ephemeral, so mount a persistent disk and set `DATABASE_PATH` to a file on that disk before using the deployment for durable evaluation data. The database directory is created automatically. Do not assume a deployment is durable until persistence is configured and verified.

## Important

- GitHub Pages serves static sites and does not run this Flask backend.
- Do not use Flask's development server for production.
- Keep `SECRET_KEY` out of source control.
- Confirm the actual deployed URL and all four MVP workflows before marking deployment complete.
