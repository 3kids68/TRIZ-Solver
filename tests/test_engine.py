import pytest
import json
import os
from src.engine import TRIZEngine
from src.models import EngineeringParameter, InventivePrinciple

def create_mock_data(tmp_path, write_bom=False):
    params = [
        {"id": 1, "name": "Weight of moving object", "description": "Weight of moving object", "keywords": ["weight", "moving"]}
    ]
    principles = [
        {"id": 35, "name": "Parameter changes", "description": "Change physical state", "examples": ["Liquid to solid"]}
    ]
    matrix = {
        "1,2": [35, 10, 1, 28]
    }

    encoding = 'utf-8-sig' if write_bom else 'utf-8'

    with open(tmp_path / "parameters.json", "w", encoding=encoding) as f:
        json.dump(params, f)

    with open(tmp_path / "principles.json", "w", encoding=encoding) as f:
        json.dump(principles, f)

    with open(tmp_path / "matrix.json", "w", encoding=encoding) as f:
        json.dump(matrix, f)

def test_engine_init_and_load_data_success(tmp_path):
    create_mock_data(tmp_path)
    engine = TRIZEngine(str(tmp_path))

    assert len(engine.parameters) == 1
    assert 1 in engine.parameters
    assert engine.parameters[1].name == "Weight of moving object"

    assert len(engine.principles) == 1
    assert 35 in engine.principles
    assert engine.principles[35].name == "Parameter changes"

    assert len(engine.matrix) == 1
    assert "1,2" in engine.matrix
    assert engine.matrix["1,2"] == [35, 10, 1, 28]

def test_engine_init_and_load_data_missing_files(tmp_path, capsys):
    # Empty directory
    engine = TRIZEngine(str(tmp_path))

    # Should not crash, but dictionaries should be empty
    assert len(engine.parameters) == 0
    assert len(engine.principles) == 0
    assert len(engine.matrix) == 0

    # Should print error messages
    captured = capsys.readouterr()
    assert "Error loading parameters:" in captured.out
    assert "Error loading principles:" in captured.out
    assert "Error loading matrix:" in captured.out

def test_engine_init_and_load_data_malformed_json(tmp_path, capsys):
    with open(tmp_path / "parameters.json", "w", encoding="utf-8") as f:
        f.write("invalid json")
    with open(tmp_path / "principles.json", "w", encoding="utf-8") as f:
        f.write("invalid json")
    with open(tmp_path / "matrix.json", "w", encoding="utf-8") as f:
        f.write("invalid json")

    engine = TRIZEngine(str(tmp_path))

    assert len(engine.parameters) == 0
    assert len(engine.principles) == 0
    assert len(engine.matrix) == 0

    captured = capsys.readouterr()
    assert "Error loading parameters:" in captured.out
    assert "Error loading principles:" in captured.out
    assert "Error loading matrix:" in captured.out

def test_engine_init_and_load_data_with_bom(tmp_path, capsys):
    create_mock_data(tmp_path, write_bom=True)
    engine = TRIZEngine(str(tmp_path))

    # Python 3 open(encoding="utf-8") fails to parse JSON if there's a BOM at the start of the file.
    # The current engine implementation uses encoding="utf-8" instead of "utf-8-sig",
    # so it will catch an exception and print an error message, leaving dictionaries empty.

    assert len(engine.parameters) == 0
    assert len(engine.principles) == 0
    assert len(engine.matrix) == 0

    captured = capsys.readouterr()
    assert "Error loading parameters:" in captured.out
    assert "Error loading principles:" in captured.out
    assert "Error loading matrix:" in captured.out
