from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_normalize_valid_input():
    response = client.post("/api/normalize", json={"text": "heavy weight"})
    assert response.status_code == 200

def test_normalize_invalid_input_too_long():
    response = client.post("/api/normalize", json={"text": "a" * 1001})
    assert response.status_code == 422 # Unprocessable Entity from pydantic validation

def test_solve_valid_input():
    response = client.post("/api/solve", json={"improving_id": 1, "worsening_id": 2})
    assert response.status_code == 200

def test_solve_invalid_input_improving_id_low():
    response = client.post("/api/solve", json={"improving_id": 0, "worsening_id": 2})
    assert response.status_code == 422

def test_solve_invalid_input_improving_id_high():
    response = client.post("/api/solve", json={"improving_id": 40, "worsening_id": 2})
    assert response.status_code == 422

def test_solve_invalid_input_worsening_id_low():
    response = client.post("/api/solve", json={"improving_id": 1, "worsening_id": 0})
    assert response.status_code == 422

def test_solve_invalid_input_worsening_id_high():
    response = client.post("/api/solve", json={"improving_id": 1, "worsening_id": 40})
    assert response.status_code == 422
