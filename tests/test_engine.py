import pytest
import os
import json
from src.engine import TRIZEngine
from src.models import EngineeringParameter, InventivePrinciple

@pytest.fixture
def test_data_dir(tmp_path):
    data_dir = tmp_path / "data"
    data_dir.mkdir()

    # Create fake parameters
    parameters = [
        {"id": 1, "name": "Weight of moving object", "keywords": ["weight", "moving"]},
        {"id": 2, "name": "Weight of stationary object", "keywords": ["weight", "stationary"]}
    ]
    with open(data_dir / "parameters.json", "w", encoding="utf-8") as f:
        json.dump(parameters, f)

    # Create fake principles (we deliberately omit ID 99 which is in the matrix below)
    principles = [
        {"id": 1, "name": "Segmentation", "description": "Divide an object into independent parts", "examples": []},
        {"id": 2, "name": "Taking out", "description": "Separate an interfering part", "examples": []}
    ]
    with open(data_dir / "principles.json", "w", encoding="utf-8") as f:
        json.dump(principles, f)

    # Create fake matrix linking 1 and 2 to principle 99
    matrix = {
        "1,2": [99]
    }
    with open(data_dir / "matrix.json", "w", encoding="utf-8") as f:
        json.dump(matrix, f)

    return str(data_dir)

def test_missing_principle_warning(test_data_dir):
    engine = TRIZEngine(test_data_dir)

    report = engine.solve_contradiction(1, 2)

    # We expect 99 to be missing from the database, so suggested_principles should be empty
    # and execution_log should contain a warning
    assert len(report.suggested_principles) == 0

    warning_found = False
    for log in report.execution_log:
        if "Warning: Principle ID 99 not found in database." in log:
            warning_found = True
            break

    assert warning_found, "Expected missing principle warning in execution log"
