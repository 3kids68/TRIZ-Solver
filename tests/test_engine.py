import pytest
from src.engine import TRIZEngine
from src.models import IdealityFactor

@pytest.fixture
def engine():
    return TRIZEngine(data_dir="data")

def test_calculate_ideality_happy_path(engine):
    benefits = [IdealityFactor(name="Speed", weight=8.0), IdealityFactor(name="Quality", weight=6.0)]
    costs = [IdealityFactor(name="Price", weight=4.0)]
    harms = [IdealityFactor(name="Pollution", weight=3.0)]

    # num = 8.0 + 6.0 = 14.0
    # den = 4.0 + 3.0 = 7.0
    # result = 14.0 / 7.0 = 2.0
    assert engine.calculate_ideality(benefits, costs, harms) == 2.0

def test_calculate_ideality_den_zero(engine):
    benefits = [IdealityFactor(name="Speed", weight=8.0)]
    costs = []
    harms = []

    # den = 0 -> should return float('inf')
    assert engine.calculate_ideality(benefits, costs, harms) == float('inf')

def test_calculate_ideality_num_zero(engine):
    benefits = []
    costs = [IdealityFactor(name="Price", weight=4.0)]
    harms = [IdealityFactor(name="Pollution", weight=3.0)]

    # num = 0.0 -> should return 0.0
    assert engine.calculate_ideality(benefits, costs, harms) == 0.0

def test_calculate_ideality_all_empty(engine):
    benefits = []
    costs = []
    harms = []

    # den = 0 -> should return float('inf')
    assert engine.calculate_ideality(benefits, costs, harms) == float('inf')
