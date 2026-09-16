import json
from copy import deepcopy

from cognition.renderer.json_renderer import render_json_mode

# --- GOLDEN TESTS (Success Cases) ---


def test_g1_minimal_cic_pruning():
    """G1: Minimal CIC -> Minimal Envelope (Pruned)."""
    # Input with empty optional fields and empty context
    cic_minimal = {
        "version": "1.0",
        "query": "hello",
        "persona": {"id": "p1"},  # no style, constraints, weights
        "behaviour_state": {},  # empty
        "context": {},  # empty
    }
    result_str = render_json_mode(cic_minimal)
    result = json.loads(result_str)

    assert "expected_output_contract" in result
    assert result["version"] == "1.0"
    assert "persona" in result
    assert "style" not in result["persona"]
    assert "context" not in result  # because it's empty
    assert "behaviour_state" not in result  # because it's empty


def test_g2_full_cic_expansion():
    """G2: Full CIC -> Complete Envelope."""
    cic_full = {
        "version": "1.0",
        "query": "Why is the sky blue?",
        "persona": {
            "id": "analyst",
            "revision": "1.0.0",
            "cognition": {"desc": "test"},
            "style": {"tone": "formal"},
            "constraints": ["no jokes"],
            "weights": {"temp": 0.7},
        },
        "behaviour_state": {"mode": "active", "risk": "low"},
        "context": {
            "memory_items": [{"id": "m1"}],
            "conversation_turn": 5,
            "session_id": "sess-123",
        },
    }
    result_str = render_json_mode(cic_full)
    result = json.loads(result_str)

    assert result["expected_output_contract"] == "CRC-1.0"
    assert result["persona"]["style"]["tone"] == "formal"
    assert result["behaviour_state"]["mode"] == "active"
    assert "memory_items" in result["context"]


def test_g3_deterministic_serialization():
    """G3: Identical inputs MUST produce byte-for-byte identical strings."""
    cic = {
        "version": "1.0",
        "query": "test",
        "persona": {"id": "p1"},
        "behaviour_state": {"mode": "test"},
        "context": {"memory_items": ["m1"]},
    }
    res1 = render_json_mode(cic)
    res2 = render_json_mode(cic)
    assert res1 == res2


def test_g4_input_immutability():
    """G4: Implementation MUST NOT mutate the input cic_data dictionary."""
    cic_original = {
        "version": "1.0",
        "query": "test",
        "persona": {"id": "p1"},
        "context": {"memory_items": ["m1"]},
    }
    cic_copy = deepcopy(cic_original)
    _ = render_json_mode(cic_original)
    assert cic_original == cic_copy


# --- DARK TESTS (Failure & Edge Cases) ---


def test_d1_null_optional_fields_pruning():
    """D1: Null optional fields in persona must be pruned."""
    cic = {
        "version": "1.0",
        "query": "test",
        "persona": {"id": "p1", "style": None, "constraints": [], "weights": {}},
    }
    result_str = render_json_mode(cic)
    result = json.loads(result_str)
    assert "style" not in result["persona"]
    assert "constraints" not in result["persona"]
    assert "weights" not in result["persona"]


def test_d2_missing_required_keys_handling():
    """D2: Handle missing keys in CIC without crashing (using .get)."""
    # Missing 'version' and 'query' entirely
    cic = {"persona": {"id": "p1"}}
    result_str = render_json_mode(cic)
    result = json.loads(result_str)
    assert result["version"] is None
    assert result["query"] is None


def test_d3_malformed_context_pruning():
    """D3: Context with no relevant keys (memory/turn/session) should be pruned."""
    cic = {"version": "1.0", "query": "test", "context": {"random_key": "irrelevant"}}
    result_str = render_json_mode(cic)
    result = json.loads(result_str)
    assert "context" not in result
