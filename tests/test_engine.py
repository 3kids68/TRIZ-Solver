import pytest
from src.engine import TRIZEngine
from src.models import IdealityFactor

@pytest.fixture
def engine():
    # Use 'data' as data_dir, it exists and should be fine for instantiation
    return TRIZEngine(data_dir="data")

def test_calculate_ideality_basic(engine):
    benefits = [IdealityFactor(name="Function A", weight=10.0), IdealityFactor(name="Function B", weight=5.0)]
    costs = [IdealityFactor(name="Cost X", weight=3.0)]
    harms = [IdealityFactor(name="Harm Y", weight=2.0)]

    # num = 10 + 5 = 15
    # den = 3 + 2 = 5
    # ideality = 15 / 5 = 3.0
    assert engine.calculate_ideality(benefits, costs, harms) == 3.0

def test_calculate_ideality_rounding(engine):
    benefits = [IdealityFactor(name="B", weight=10.0)]
    costs = [IdealityFactor(name="C", weight=3.0)]
    harms = []

    # num = 10
    # den = 3
    # ideality = 10 / 3 = 3.3333... -> 3.33
    assert engine.calculate_ideality(benefits, costs, harms) == 3.33

def test_calculate_ideality_division_by_zero(engine):
    benefits = [IdealityFactor(name="B", weight=10.0)]
    costs = []
    harms = []

    # den = 0
    assert engine.calculate_ideality(benefits, costs, harms) == 9999.0

def test_calculate_ideality_zero_numerator(engine):
    benefits = []
    costs = [IdealityFactor(name="C", weight=5.0)]
    harms = [IdealityFactor(name="H", weight=5.0)]

    # num = 0
    # den = 10
    assert engine.calculate_ideality(benefits, costs, harms) == 0.0

def test_calculate_ideality_all_empty(engine):
    assert engine.calculate_ideality([], [], []) == 9999.0

def test_calculate_ideality_weights_zero(engine):
    benefits = [IdealityFactor(name="B", weight=0.0)]
    costs = [IdealityFactor(name="C", weight=0.0)]
    harms = [IdealityFactor(name="H", weight=0.0)]

    # num = 0
    # den = 0
    assert engine.calculate_ideality(benefits, costs, harms) == 9999.0

def test_calculate_ideality_large_values(engine):
    benefits = [IdealityFactor(name="B", weight=1000000.0)]
    costs = [IdealityFactor(name="C", weight=500000.0)]
    harms = [IdealityFactor(name="H", weight=500000.0)]

    # 1,000,000 / 1,000,000 = 1.0
    assert engine.calculate_ideality(benefits, costs, harms) == 1.0
