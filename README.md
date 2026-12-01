# Akshith Srinivas — Portfolio

Multi-page portfolio website with a FastAPI + SQLite backend.

## Run locally

```bash
pip install -r requirements.txt
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Open http://localhost:8000 (API docs at `/docs`).

## Deploy

`render.yaml` deploys this as a free Render web service (Dashboard → New → Blueprint).
