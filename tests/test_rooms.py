import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_room():
    payload = {"name": "Test Room", "language": "python"}
    response = client.post("/rooms/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["id"]
    assert data["name"] == "Test Room"
    assert data["language"] == "python"
    assert "created_at" in data
