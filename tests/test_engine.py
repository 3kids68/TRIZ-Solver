import pytest
from src.engine import TRIZEngine
from src.models import EngineeringParameter, InventivePrinciple

def test_missing_principle_id_warning():
    """
    Test that TRIZEngine.solve_contradiction logs a warning
    when the matrix suggests a principle ID that is not loaded
    in the database (engine.principles).
    """
    # Initialize engine with an empty/invalid directory to get empty data
    engine = TRIZEngine(data_dir="/invalid_dir")

    # Setup test data
    engine.parameters = {
        1: EngineeringParameter(id=1, name="Param 1"),
        2: EngineeringParameter(id=2, name="Param 2")
    }

    # Principle 10 exists, but Principle 99 does NOT exist in engine.principles
    engine.principles = {
        10: InventivePrinciple(id=10, name="Principle 10", description="Desc")
    }

    # Matrix maps contradiction 1->2 to principles 10 and 99
    engine.matrix = {"1,2": [10, 99]}

    # Execute
    report = engine.solve_contradiction(1, 2)

    # Verify that only the existing principle is suggested
    assert len(report.suggested_principles) == 1
    assert report.suggested_principles[0].id == 10

    # Check if the warning log was appended to execution_log for the missing principle ID
    expected_warning = "Warning: Principle ID 99 not found in database."
    assert expected_warning in report.execution_log
