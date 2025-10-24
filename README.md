# Task Tracker API

Minimal FastAPI + SQLModel Task Tracker.

## Run locally

1. Create venv and install dependencies.

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
# or pip install fastapi uvicorn sqlmodel
uvicorn app.main:app --reload