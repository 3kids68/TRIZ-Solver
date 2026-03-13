from fastapi.testclient import TestClient
from app import app
import pytest

client = TestClient(app)

def test_solve_contradiction_success():
    # Using known IDs from the parameters.json based on logic (e.g. 1 and 2)
    # The matrix.json should have some values or it will fall back to heuristics
    response = client.post(
        "/api/solve",
        json={"improving_id": 1, "worsening_id": 2}
    )
    assert response.status_code == 200
    data = response.json()
    assert "improving_parameter" in data
    assert "worsening_parameter" in data
    assert "suggested_principles" in data
    assert "strategy_note" in data
    assert data["improving_parameter"]["id"] == 1
    assert data["worsening_parameter"]["id"] == 2

def test_solve_contradiction_physical_contradiction():
    response = client.post(
        "/api/solve",
        json={"improving_id": 1, "worsening_id": 1}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["strategy_note"] == "PHYSICAL CONTRADICTION (物理矛盾)"

def test_solve_contradiction_invalid_ids():
    response = client.post(
        "/api/solve",
        json={"improving_id": 9999, "worsening_id": 9999}
    )
    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid Parameter IDs"}

def test_solve_contradiction_missing_fields():
    response = client.post(
        "/api/solve",
        json={"improving_id": 1}
    )
    assert response.status_code == 422
