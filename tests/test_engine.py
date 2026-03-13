import pytest
from src.engine import TRIZEngine
from src.models import SolutionReport

@pytest.fixture
def engine():
    # Initialize TRIZEngine with the path to the data directory
    return TRIZEngine('src/data')

def test_solve_contradiction_physical_contradiction(engine):
    # Test physical contradiction where imp_id == wor_id
    imp_id = 1
    wor_id = 1

    report = engine.solve_contradiction(imp_id, wor_id)

    assert isinstance(report, SolutionReport)
    assert report.improving_parameter.id == imp_id
    assert report.worsening_parameter.id == wor_id

    # Check that the strategy note matches
    assert report.strategy_note == "PHYSICAL CONTRADICTION (物理矛盾)"

    # Check that the separation principles are returned
    assert len(report.suggested_principles) == 2

    principle_ids = [p.id for p in report.suggested_principles]
    assert 999 in principle_ids
    assert 998 in principle_ids

    # Check that the execution log contains the expected message
    log_messages = [log for log in report.execution_log]
    assert "!! PHYSICAL CONTRADICTION DETECTED !! (A vs A)" in log_messages
    assert "Switching logic to SEPARATION PRINCIPLES." in log_messages

def test_solve_contradiction_invalid_ids(engine):
    # Test with invalid parameter IDs
    with pytest.raises(ValueError, match="Invalid Parameter IDs"):
        engine.solve_contradiction(9999, 9999)

def test_solve_contradiction_invalid_improving_id(engine):
    # Test with invalid improving parameter ID
    with pytest.raises(ValueError, match="Invalid Parameter IDs"):
        engine.solve_contradiction(9999, 1)

def test_solve_contradiction_invalid_worsening_id(engine):
    # Test with invalid worsening parameter ID
    with pytest.raises(ValueError, match="Invalid Parameter IDs"):
        engine.solve_contradiction(1, 9999)
