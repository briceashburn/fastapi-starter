# FastAPI Starter

A small FastAPI starter service with an HTML home page, a health endpoint, request logging, timing headers, and CORS middleware. The current health endpoint checks that the application is running; it does not connect to a database.

## Requirements

- Python 3

## Run locally

From this directory, create and activate a virtual environment, then install dependencies:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Start the development server:

```sh
uvicorn app.main:app --reload --host 127.0.0.1 --port 8080
```

Alternatively, run `python -m app.main`; this starts the service on port `8080`.

## Endpoints

- `/` — HTML home page
- `/health` — application health response
- `/docs` — Swagger UI
- `/redoc` — ReDoc

The request middleware logs request status and duration and adds an `X-Process-Time` response header.
