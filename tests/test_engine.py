import pytest
from src.engine import TRIZEngine
from src.models import EngineeringParameter

def test_missing_principle_id_warning():
    """
    Test that a warning is logged when the matrix returns a principle ID
    that does not exist in the principles database.
    """
    # Setup TRIZEngine with the existing data directory to avoid load errors
    engine = TRIZEngine(data_dir="src/data")

    # Ensure parameter 1 and 2 exist
    engine.parameters[1] = EngineeringParameter(id=1, name="Param 1", keywords=[])
    engine.parameters[2] = EngineeringParameter(id=2, name="Param 2", keywords=[])

    # Mock matrix such that solving contradiction 1 vs 2 returns a principle ID that is NOT in engine.principles
    fake_pid = 99999
    engine.matrix["1,2"] = [fake_pid]

    # Call solve_contradiction
    report = engine.solve_contradiction(1, 2)

    # Check if the warning log is present
    warning_message = f"Warning: Principle ID {fake_pid} not found in database."
    assert warning_message in report.execution_log

    # Ensure the fake principle was not added to suggested principles
    assert not any(p.id == fake_pid for p in report.suggested_principles)
