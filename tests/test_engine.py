import pytest
import os
import tempfile
import json
from src.engine import TRIZEngine
from src.models import EngineeringParameter

@pytest.fixture
def mock_data_dir():
    # Create a temporary directory with empty json files
    with tempfile.TemporaryDirectory() as tmpdir:
        with open(os.path.join(tmpdir, "parameters.json"), "w") as f:
            json.dump([], f)
        with open(os.path.join(tmpdir, "principles.json"), "w") as f:
            json.dump([], f)
        with open(os.path.join(tmpdir, "matrix.json"), "w") as f:
            json.dump({}, f)
        yield tmpdir

@pytest.fixture
def triz_engine(mock_data_dir):
    engine = TRIZEngine(mock_data_dir)
    return engine

def test_missing_principle_id_warning(triz_engine):
    # Setup test data directly in the engine instances
    # We add parameters 1 and 2
    param1 = EngineeringParameter(id=1, name="Param 1")
    param2 = EngineeringParameter(id=2, name="Param 2")
    triz_engine.parameters = {1: param1, 2: param2}

    # We setup the matrix to return a principle ID that doesn't exist
    missing_principle_id = 9999
    triz_engine.matrix = {"1,2": [missing_principle_id]}
    triz_engine.principles = {} # Ensure it's empty

    # Call the method
    report = triz_engine.solve_contradiction(1, 2)

    # Assert the output
    assert report.improving_parameter.id == 1
    assert report.worsening_parameter.id == 2
    assert len(report.suggested_principles) == 0
    assert report.strategy_note == "Standard Matrix Solution (標準矩陣解)"

    # Verify the warning is in the execution log
    expected_warning = f"Warning: Principle ID {missing_principle_id} not found in database."
    assert expected_warning in report.execution_log
