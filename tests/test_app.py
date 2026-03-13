import pytest
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_solve_contradiction_invalid_ids():
    response = client.post(
        "/api/solve",
        json={"improving_id": 9999, "worsening_id": 9999}
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid Parameter IDs"
