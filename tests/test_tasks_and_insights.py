from fastapi.testclient import TestClient
from app.main import app
from app.api.v1.routes import tasks as tasks_module

client = TestClient(app)

def setup_function():
    tasks_module._reset_state_for_tests()

def test_crud_and_stats():
    # create
    r = client.post("/api/v1/tasks", json={"title": "Revisar DNS 2.4G", "description": "Validar canal y RSSI"})
    assert r.status_code == 201
    assert r.json()["id"] == 1

    r = client.post("/api/v1/tasks", json={"title": "Revisar DNS 5G", "description": ""})
    assert r.status_code == 201

    # stats
    r = client.get("/api/v1/insights/tasks/stats")
    assert r.status_code == 200
    data = r.json()
    assert data["total_tasks"] == 2
    assert data["tasks_with_description"] == 1
    assert data["tasks_without_description"] == 1
    assert any(item["word"] == "revisar" for item in data["top_title_words"])
