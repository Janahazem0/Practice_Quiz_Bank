# Deployment Guide

The application is a Flask server with a SQLite database. It cannot be deployed as a static GitHub Pages site; it needs a Python-capable web host.

## Docker

Build and run locally:

```bash
docker build -t practice-question-bank .
docker run --rm -p 8000:8000 -e SECRET_KEY="replace-with-a-long-random-secret" practice-question-bank
```

Open `http://localhost:8000`.

## Render (Docker web service)

1. Push the project branch to GitHub and create a Render Web Service from the repository.
2. Select Docker as the runtime.
3. Set the environment variable `SECRET_KEY` to a long, random secret.
4. Deploy and open the public service URL.
5. Verify sign-up/login, TA question creation and submission, instructor review and publishing, student quiz generation, submission, results, and history.

## Persistent data

The current application uses a local SQLite file. A container's writable filesystem may be ephemeral, so configure a persistent disk and place the database there before using the deployment for durable evaluation data. Do not assume a deployment is durable until this is configured and verified.

## Important

- GitHub Pages serves static sites and does not run this Flask backend.
- Do not use Flask's development server for production.
- Keep `SECRET_KEY` out of source control.
- Confirm the actual deployed URL and all four MVP workflows before marking deployment complete.
