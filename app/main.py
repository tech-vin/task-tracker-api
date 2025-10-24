from fastapi import FastAPI
from .config import settings
from .database import init_db
from .routes import router as tasks_router

app = FastAPI(title=settings.APP_NAME)
app.include_router(tasks_router)

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/health")
def health():
    return {"status": "ok"}