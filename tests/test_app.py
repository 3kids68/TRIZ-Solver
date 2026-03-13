import pytest
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_solve_contradiction_success():
    # Example test using valid ids (Assuming 1 and 2 are valid based on generic TRIZ matrix)
    response = client.post(
        "/api/solve",
        json={"improving_id": 1, "worsening_id": 2}
    )
    assert response.status_code == 200
    data = response.json()
    assert "improving_parameter" in data
    assert "worsening_parameter" in data
    assert "suggested_principles" in data

def test_solve_contradiction_exception():
    # Example using invalid ids which triggers ValueError("Invalid Parameter IDs")
    # Using negative or out of bounds ids
    response = client.post(
        "/api/solve",
        json={"improving_id": 999, "worsening_id": -999}
    )
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data
    assert data["detail"] == "Invalid Parameter IDs"
