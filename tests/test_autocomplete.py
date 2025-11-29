from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_autocomplete_python():
    payload = {"language": "python", "code": "print("}
    resp = client.post("/autocomplete", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert "completion" in data
    assert data["completion"].startswith("print('Hello World')")
