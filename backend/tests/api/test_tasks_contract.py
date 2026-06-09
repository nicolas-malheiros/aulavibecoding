import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_create_task_contract():
    payload = {
        "description": "Contract Test Task",
        "completion_date": "2026-06-15",
        "responsible": "Contract Tester"
    }
    response = client.post("/tasks", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["description"] == payload["description"]
def test_list_tasks_contract():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
