import pytest
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_read_root():
    response = client.get("/", follow_redirects=False)
    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"

def test_read_root_follows_redirect():
    response = client.get("/")
    assert response.status_code == 200

def test_favicon():
    response = client.get("/favicon.ico")
    # Endpoint returns 200 with null body if favicon doesn't exist
    assert response.status_code == 200
    assert response.text == "null"

def test_normalize():
    response = client.post("/api/normalize", json={"text": "weight"})
    assert response.status_code == 200
    data = response.json()
    assert "match" in data
    assert "logs" in data

def test_solve():
    response = client.post("/api/solve", json={"improving_id": 1, "worsening_id": 2})
    assert response.status_code == 200
    data = response.json()
    assert "improving_parameter" in data
    assert "worsening_parameter" in data

def test_solve_error():
    # Attempting to solve with invalid IDs
    response = client.post("/api/solve", json={"improving_id": 9999, "worsening_id": 2})
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data
    assert "Invalid Parameter IDs" in data["detail"]

def test_solve_physical_contradiction():
    # Attempting to solve with same IDs (Physical Contradiction)
    response = client.post("/api/solve", json={"improving_id": 1, "worsening_id": 1})
    assert response.status_code == 200
    data = response.json()
    assert "strategy_note" in data
    assert "PHYSICAL CONTRADICTION" in data["strategy_note"]
