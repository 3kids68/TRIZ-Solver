import pytest
import os
import json
from src.engine import TRIZEngine
from src.models import IdealityFactor

@pytest.fixture
def mock_data_dir(tmp_path):
    parameters = [
        {
            "id": 1,
            "name": "Weight of moving object",
            "description": "Mass of the object",
            "keywords": ["weight", "heavy", "mass"]
        },
        {
            "id": 2,
            "name": "Weight of stationary object",
            "description": "Mass of the stationary object",
            "keywords": ["stationary weight", "immobile mass"]
        }
    ]

    principles = [
        {
            "id": 1,
            "name": "Segmentation",
            "description": "Divide an object into independent parts.",
            "examples": ["Use a multi-part truck"]
        },
        {
            "id": 2,
            "name": "Taking out",
            "description": "Separate an interfering part.",
            "examples": ["Locate a noisy compressor outside"]
        },
        {
            "id": 10,
            "name": "Prior action",
            "description": "Perform required changes before needed.",
            "examples": ["Pre-pasted wallpaper"]
        },
        {
            "id": 28,
            "name": "Mechanics substitution",
            "description": "Replace a mechanical means.",
            "examples": ["Use an acoustic field"]
        },
        {
            "id": 35,
            "name": "Parameter changes",
            "description": "Change an object's physical state.",
            "examples": ["Freeze the center of a liquid"]
        }
    ]

    matrix = {
        "1,2": [1, 2]
    }

    with open(tmp_path / "parameters.json", "w", encoding="utf-8") as f:
        json.dump(parameters, f)

    with open(tmp_path / "principles.json", "w", encoding="utf-8") as f:
        json.dump(principles, f)

    with open(tmp_path / "matrix.json", "w", encoding="utf-8") as f:
        json.dump(matrix, f)

    return str(tmp_path)


def test_triz_engine_init_and_load(mock_data_dir):
    engine = TRIZEngine(mock_data_dir)

    assert len(engine.parameters) == 2
    assert engine.parameters[1].name == "Weight of moving object"

    assert len(engine.principles) == 5
    assert engine.principles[1].name == "Segmentation"

    assert engine.matrix["1,2"] == [1, 2]

def test_triz_engine_load_error(tmp_path):
    # Missing files should print errors but not crash, leaving dicts empty
    engine = TRIZEngine(str(tmp_path))

    assert engine.parameters == {}
    assert engine.principles == {}
    assert engine.matrix == {}

def test_normalize_input_to_parameter(mock_data_dir):
    engine = TRIZEngine(mock_data_dir)

    # Exact keyword match
    param, logs = engine.normalize_input_to_parameter("it has too much weight")
    assert param is not None
    assert param.id == 1

    # Partial word match handling
    param, logs = engine.normalize_input_to_parameter("heavy item")
    assert param is not None
    assert param.id == 1

    # No match
    param, logs = engine.normalize_input_to_parameter("something else entirely")
    assert param is None

def test_solve_contradiction_happy_path(mock_data_dir):
    engine = TRIZEngine(mock_data_dir)

    report = engine.solve_contradiction(1, 2)
    assert report.improving_parameter.id == 1
    assert report.worsening_parameter.id == 2
    assert len(report.suggested_principles) == 2
    assert report.suggested_principles[0].id == 1
    assert report.suggested_principles[1].id == 2
    assert "Standard Matrix Solution" in report.strategy_note

def test_solve_contradiction_physical_contradiction(mock_data_dir):
    engine = TRIZEngine(mock_data_dir)

    report = engine.solve_contradiction(1, 1)
    assert report.improving_parameter.id == 1
    assert report.worsening_parameter.id == 1
    assert len(report.suggested_principles) == 2
    assert report.suggested_principles[0].id == 999
    assert report.suggested_principles[1].id == 998
    assert "PHYSICAL CONTRADICTION" in report.strategy_note

def test_solve_contradiction_heuristic_fallback(mock_data_dir):
    engine = TRIZEngine(mock_data_dir)

    # Non-existent matrix cell, but valid parameters
    report = engine.solve_contradiction(2, 1)
    assert report.improving_parameter.id == 2
    assert report.worsening_parameter.id == 1
    assert len(report.suggested_principles) == 4
    # Expected heuristic fallback principles: [35, 10, 1, 28]
    assert report.suggested_principles[0].id == 35
    assert report.suggested_principles[1].id == 10
    assert report.suggested_principles[2].id == 1
    assert report.suggested_principles[3].id == 28
    assert "Heuristic Fallback" in report.strategy_note

def test_solve_contradiction_invalid_parameters(mock_data_dir):
    engine = TRIZEngine(mock_data_dir)

    with pytest.raises(ValueError, match="Invalid Parameter IDs"):
        engine.solve_contradiction(99, 1)

def test_calculate_ideality(mock_data_dir):
    engine = TRIZEngine(mock_data_dir)

    benefits = [IdealityFactor(name="Speed", weight=5.0)]
    costs = [IdealityFactor(name="Money", weight=2.0)]
    harms = [IdealityFactor(name="Pollution", weight=0.5)]

    result = engine.calculate_ideality(benefits, costs, harms)
    # 5.0 / 2.5 = 2.0
    assert result == 2.0

def test_calculate_ideality_zero_denominator(mock_data_dir):
    engine = TRIZEngine(mock_data_dir)

    benefits = [IdealityFactor(name="Speed", weight=5.0)]
    costs = []
    harms = []

    result = engine.calculate_ideality(benefits, costs, harms)
    assert result == 9999.0
