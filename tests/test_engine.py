import json
import os
import pytest
from src.engine import TRIZEngine
from src.models import EngineeringParameter, InventivePrinciple

def test_engine_init_and_load_data(tmp_path):
    """
    Test that TRIZEngine initializes correctly and loads
    parameters, principles, and matrix from valid JSON files.
    """
    # Create mock valid data
    params_data = [
        {
            "id": 1,
            "name": "Weight of moving object",
            "description": "The mass of the object, in a gravitational field.",
            "keywords": ["weight", "heavy", "mass"]
        }
    ]

    principles_data = [
        {
            "id": 1,
            "name": "Segmentation",
            "description": "Divide an object into independent parts.",
            "examples": ["Replace solid truck with truck and trailer"]
        }
    ]

    matrix_data = {
        "1,2": [1, 2, 3],
        "3,4": [4, 5]
    }

    # Write to tmp_path
    with open(tmp_path / "parameters.json", "w", encoding="utf-8") as f:
        json.dump(params_data, f)

    with open(tmp_path / "principles.json", "w", encoding="utf-8") as f:
        json.dump(principles_data, f)

    with open(tmp_path / "matrix.json", "w", encoding="utf-8") as f:
        json.dump(matrix_data, f)

    # Initialize engine
    engine = TRIZEngine(data_dir=str(tmp_path))

    # Assertions
    assert len(engine.parameters) == 1
    assert engine.parameters[1].name == "Weight of moving object"
    assert engine.parameters[1].keywords == ["weight", "heavy", "mass"]

    assert len(engine.principles) == 1
    assert engine.principles[1].name == "Segmentation"
    assert engine.principles[1].examples == ["Replace solid truck with truck and trailer"]

    assert engine.matrix == {"1,2": [1, 2, 3], "3,4": [4, 5]}

def test_engine_load_data_missing_files(tmp_path, capsys):
    """
    Test that TRIZEngine handles missing files gracefully during initialization.
    """
    # Initialize engine with an empty directory
    engine = TRIZEngine(data_dir=str(tmp_path))

    # Check that parameters, principles, and matrix are empty
    assert engine.parameters == {}
    assert engine.principles == {}
    assert engine.matrix == {}

    # Check that error messages were printed
    captured = capsys.readouterr()
    assert "Error loading parameters:" in captured.out
    assert "Error loading principles:" in captured.out
    assert "Error loading matrix:" in captured.out

def test_engine_load_data_invalid_json(tmp_path, capsys):
    """
    Test that TRIZEngine handles invalid JSON gracefully during initialization.
    """
    # Write invalid JSON files
    with open(tmp_path / "parameters.json", "w", encoding="utf-8") as f:
        f.write("{invalid_json:")

    with open(tmp_path / "principles.json", "w", encoding="utf-8") as f:
        f.write("[1, 2, }")

    with open(tmp_path / "matrix.json", "w", encoding="utf-8") as f:
        f.write("not a json")

    # Initialize engine
    engine = TRIZEngine(data_dir=str(tmp_path))

    # Check that parameters, principles, and matrix are empty
    assert engine.parameters == {}
    assert engine.principles == {}
    assert engine.matrix == {}

    # Check that error messages were printed
    captured = capsys.readouterr()
    assert "Error loading parameters:" in captured.out
    assert "Error loading principles:" in captured.out
    assert "Error loading matrix:" in captured.out
