import pytest
from src.engine import TRIZEngine
from src.models import SolutionReport

@pytest.fixture
def engine():
    return TRIZEngine(data_dir="data")

def test_solve_contradiction_physical_contradiction(engine):
    # Act
    # Testing physical contradiction by setting both parameters to 1
    # Parameter 1 is "Weight of moving object (移動物體的重量)"
    report = engine.solve_contradiction(imp_id=1, wor_id=1)

    # Assert
    assert isinstance(report, SolutionReport)
    assert report.improving_parameter.id == 1
    assert report.worsening_parameter.id == 1

    # Assert physical contradiction specific values
    assert len(report.suggested_principles) == 2
    suggested_ids = [p.id for p in report.suggested_principles]
    assert 999 in suggested_ids
    assert 998 in suggested_ids

    assert report.strategy_note == "PHYSICAL CONTRADICTION (物理矛盾)"
    assert "!! PHYSICAL CONTRADICTION DETECTED !! (A vs A)" in report.execution_log
