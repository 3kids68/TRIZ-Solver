import pytest
from unittest.mock import patch
from src.engine import TRIZEngine
from src.models import EngineeringParameter

@pytest.fixture
def engine():
    with patch.object(TRIZEngine, '_load_data'):
        eng = TRIZEngine(data_dir="dummy")
        eng.parameters = {
            1: EngineeringParameter(id=1, name="Weight of moving object", keywords=["weight", "mass", "heavy", "moving"]),
            2: EngineeringParameter(id=2, name="Length of moving object", keywords=["length", "long", "short", "distance", "moving"]),
            3: EngineeringParameter(id=3, name="Temperature", keywords=["hot", "cold", "temperature", "heat", "degree"]),
        }
        return eng

def test_normalize_input_happy_path(engine):
    """Test standard happy path where keywords clearly match one parameter."""
    best_match, logs = engine.normalize_input_to_parameter("The mass is too heavy")
    assert best_match is not None
    assert best_match.id == 1
    assert "Analyzing input: 'the mass is too heavy'" in logs
    assert "Primary match selected: ID 1" in logs

def test_normalize_input_case_insensitivity(engine):
    """Test that input matching is case-insensitive."""
    best_match, logs = engine.normalize_input_to_parameter("TEMPERATURE is HOT")
    assert best_match is not None
    assert best_match.id == 3
    assert "Analyzing input: 'temperature is hot'" in logs

def test_normalize_input_no_match(engine):
    """Test edge case where no keywords match."""
    best_match, logs = engine.normalize_input_to_parameter("Color is too bright")
    assert best_match is None
    assert "No keywords matched." in logs

def test_normalize_input_tie_breaking(engine):
    """Test that the parameter with the most keyword matches wins."""
    # "moving" matches both ID 1 and ID 2
    # "long" and "distance" match ID 2
    # So ID 2 should score 3, while ID 1 scores 1
    best_match, logs = engine.normalize_input_to_parameter("long distance moving")
    assert best_match is not None
    assert best_match.id == 2
    assert "Primary match selected: ID 2" in logs

def test_normalize_input_empty_string(engine):
    """Test behavior with an empty string."""
    best_match, logs = engine.normalize_input_to_parameter("")
    assert best_match is None
    assert "No keywords matched." in logs
