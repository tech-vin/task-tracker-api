import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, create_engine, Session
from app.main import app
from app.database import engine as prod_engine
from app.models import Task

# Use a fresh in-memory sqlite engine for tests
TEST_DATABASE_URL = "sqlite:///:memory:"

@pytest.fixture(autouse=True)
def create_test_db(monkeypatch):
    test_engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
    SQLModel.metadata.create_all(test_engine)

# monkeypatch the app's engine and get_session to use test engine
    import app.database as database_module

    def get_test_session():
        with Session(test_engine) as session:
            yield session

    monkeypatch.setattr(database_module, "engine", test_engine)
    monkeypatch.setattr(database_module, "get_session", get_test_session)
    yield

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}

def test_create_list_get_update_delete_task():
    payload = {"title": "Test task", "description": "desc", "completed": False}
    r = client.post("/tasks/", json=payload)
    assert r.status_code == 201
    data = r.json()
    task_id = data["id"]
    assert data["title"] == payload["title"]

    r = client.get("/tasks/")
    assert r.status_code == 200
    assert len(r.json()) == 1

    r = client.get(f"/tasks/{task_id}")
    assert r.status_code == 200

    update = {"title": "updated", "description": "x", "completed": True}
    r = client.put(f"/tasks/{task_id}", json=update)
    assert r.status_code == 200
    assert r.json()["title"] == "updated"

    r = client.delete(f"/tasks/{task_id}")
    assert r.status_code == 204

    r = client.get(f"/tasks/{task_id}")
    assert r.status_code == 404