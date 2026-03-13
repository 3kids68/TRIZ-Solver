import pytest
from src.engine import TRIZEngine
from src.models import IdealityFactor

def test_calculate_ideality():
    # Setup
    engine = TRIZEngine(data_dir="data")

    # Normal case
    benefits = [IdealityFactor(name="B1", weight=10.0), IdealityFactor(name="B2", weight=5.0)]
    costs = [IdealityFactor(name="C1", weight=2.0)]
    harms = [IdealityFactor(name="H1", weight=3.0)]

    assert engine.calculate_ideality(benefits, costs, harms) == 3.0

    # Edge case: Denominator is 0
    costs = []
    harms = []
    assert engine.calculate_ideality(benefits, costs, harms) == float('inf')

    # Edge case: No benefits
    benefits = []
    costs = [IdealityFactor(name="C1", weight=2.0)]
    assert engine.calculate_ideality(benefits, costs, harms) == 0.0

    # Edge case: Both 0
    benefits = []
    costs = []
    harms = []
    assert engine.calculate_ideality(benefits, costs, harms) == float('inf')
