import os
import tempfile
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db.base import Base
from app.deps import get_db
from app.main import create_app


@pytest.fixture()
def client():
    # cria um sqlite temporário isolado por teste
    fd, path = tempfile.mkstemp(suffix=".db")
    os.close(fd)

    engine = create_engine(
        f"sqlite:///{path}",
        connect_args={"check_same_thread": False},
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app = create_app()
    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as c:
        yield c

    os.remove(path)


def test_list_tasks_empty(client):
    r = client.get("/tasks")
    assert r.status_code == 200
    assert r.json() == []


def test_create_task(client):
    payload = {"titulo": "Comprar pão", "descricao": "Ir na padaria depois do trabalho"}
    r = client.post("/tasks", json=payload)
    assert r.status_code == 201

    data = r.json()
    assert data["id"] > 0
    assert data["titulo"] == "Comprar pão"
    assert data["descricao"] == "Ir na padaria depois do trabalho"
    assert data["status"] == "pendente"
    assert "data_criacao" in data


def test_update_task_title_and_desc(client):
    created = client.post("/tasks", json={"titulo": "A", "descricao": "B"}).json()
    task_id = created["id"]

    r = client.put(f"/tasks/{task_id}", json={"titulo": "Título novo", "descricao": "Desc nova"})
    assert r.status_code == 200
    data = r.json()
    assert data["titulo"] == "Título novo"
    assert data["descricao"] == "Desc nova"
    assert data["status"] == "pendente"


def test_toggle_status(client):
    created = client.post("/tasks", json={"titulo": "Estudar", "descricao": "FastAPI"}).json()
    task_id = created["id"]

    r = client.put(f"/tasks/{task_id}", json={"status": "concluida"})
    assert r.status_code == 200
    assert r.json()["status"] == "concluida"

    r2 = client.put(f"/tasks/{task_id}", json={"status": "pendente"})
    assert r2.status_code == 200
    assert r2.json()["status"] == "pendente"


def test_delete_task(client):
    created = client.post("/tasks", json={"titulo": "Apagar", "descricao": "Essa vai sair"}).json()
    task_id = created["id"]

    r = client.delete(f"/tasks/{task_id}")
    assert r.status_code == 204

    # confirma que sumiu
    r2 = client.put(f"/tasks/{task_id}", json={"titulo": "X"})
    assert r2.status_code == 404


def test_validation_error(client):
    # titulo vazio deve falhar
    r = client.post("/tasks", json={"titulo": "", "descricao": "ok"})
    assert r.status_code == 422
