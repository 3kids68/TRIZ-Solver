import pytest
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_read_root():
    response = client.get("/", follow_redirects=False)
    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"

    response = client.get("/")
    assert response.status_code == 200 # since it follows redirect to /static/index.html

def test_favicon():
    response = client.get("/favicon.ico")
    assert response.status_code in [200, 404]

def test_normalize_input():
    response = client.post("/api/normalize", json={"text": "weight"})
    assert response.status_code == 200
    data = response.json()
    assert "match" in data
    assert "logs" in data
    assert isinstance(data["match"], (dict, type(None)))
    assert isinstance(data["logs"], list)

def test_normalize_input_invalid():
    # Missing text field
    response = client.post("/api/normalize", json={})
    assert response.status_code == 422

def test_solve_contradiction():
    response = client.post("/api/solve", json={"improving_id": 1, "worsening_id": 2})
    assert response.status_code == 200
    data = response.json()
    assert "suggested_principles" in data
    assert "strategy_note" in data

def test_solve_contradiction_invalid():
    # Invalid missing fields
    response = client.post("/api/solve", json={"improving_id": 1})
    assert response.status_code == 422

def test_solve_contradiction_logic_error():
    # Test error handling logic if applicable
    # e.g., passing ids that don't exist
    response = client.post("/api/solve", json={"improving_id": -999, "worsening_id": -999})
    assert response.status_code in [400, 422]
