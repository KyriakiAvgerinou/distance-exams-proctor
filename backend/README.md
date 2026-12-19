# Distance Exams Proctor – Backend

FastAPI backend for the Distance Exams Proctor API.

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/) (it installs Python 3.12 for you if needed)

## Run locally

From the `backend/` directory:

```sh
uv sync                                # install dependencies into .venv
uv run fastapi dev src/backend/main.py # start the dev server with auto-reload
```

The server runs at http://127.0.0.1:8000.

- Health check: http://127.0.0.1:8000/health → `{"status": "ok"}`
- Interactive API docs (Swagger UI): http://127.0.0.1:8000/docs
