import pytest
from src.engine import TRIZEngine
from src.models import EngineeringParameter

@pytest.fixture
def engine():
    engine = TRIZEngine("dummy_dir")
    engine.parameters = {
        1: EngineeringParameter(id=1, name="Weight of moving object", keywords=["weight", "mass", "moving"]),
        2: EngineeringParameter(id=2, name="Speed", keywords=["speed", "velocity", "fast"]),
        3: EngineeringParameter(id=3, name="Temperature", keywords=["temperature", "heat", "hot", "cold"])
    }
    return engine

def test_normalize_input_exact_match(engine):
    best_match, logs = engine.normalize_input_to_parameter("We need more speed")
    assert best_match is not None
    assert best_match.id == 2
    assert "Found 1 potential candidates." in logs
    assert "Primary match selected: ID 2" in logs

def test_normalize_input_case_insensitive(engine):
    best_match, logs = engine.normalize_input_to_parameter("The Velocity is too high")
    assert best_match is not None
    assert best_match.id == 2

def test_normalize_input_no_match(engine):
    best_match, logs = engine.normalize_input_to_parameter("Color is too bright")
    assert best_match is None
    assert "No keywords matched." in logs

def test_normalize_input_multiple_matches(engine):
    # 'weight' matches id 1
    # 'fast' and 'speed' matches id 2
    # So id 2 has score 2, id 1 has score 1, best match is id 2
    best_match, logs = engine.normalize_input_to_parameter("The weight is high, we need fast speed")
    assert best_match is not None
    assert best_match.id == 2
    assert "Found 2 potential candidates." in logs
    assert "Primary match selected: ID 2" in logs

def test_normalize_input_tie_breaker(engine):
    # 'weight' matches id 1
    # 'speed' matches id 2
    # both have score 1, the code updates best_match if score > max_score
    # since it iterates in order of self.parameters.values()
    # id 1 will be best_match first, then id 2 won't have score > max_score (1 > 1 is False)
    # so best_match should be id 1
    best_match, logs = engine.normalize_input_to_parameter("The weight is speed")
    assert best_match is not None
    assert best_match.id == 1
    assert "Found 2 potential candidates." in logs
    assert "Primary match selected: ID 1" in logs
