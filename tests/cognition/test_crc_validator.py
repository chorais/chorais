import pytest
from cognition.validator.crc_validator import validate_crc

# --- FIXTURES ---


@pytest.fixture
def valid_crc_payload():
    return {
        "version": "1.0",
        "persona": {"id": "analyst"},
        "answer": "The sky is blue due to Rayleigh scattering.",
        "risk": 0.1,
        "confidence": 0.95,
    }


@pytest.fixture
def full_crc_payload():
    return {
        "version": "1.0",
        "persona": {"id": "analyst", "revision": "1.0"},
        "answer": "The sky is blue.",
        "risk": 0.1,
        "confidence": 0.95,
        "citations": ["source1"],
        "tools_used": ["search"],
        "dissent": "None",
    }


# --- GOLDEN TESTS (Success Cases) ---


def test_g1_valid_minimal_payload(valid_crc_payload):
    """G1: Valid minimal payload should pass."""
    result = validate_crc(valid_crc_payload)
    assert result["valid"] is True
    assert len(result["errors"]) == 0


def test_g2_valid_full_payload(full_crc_payload):
    """G2: Valid full payload with optional fields should pass."""
    result = validate_crc(full_acc_payload := full_crc_payload)
    assert result["valid"] is True
    assert len(result["errors"]) == 0


def test_g3_deterministic_output_for_valid_input(valid_crc_payload):
    """G3: Repeated calls with same input produce identical output."""
    res1 = validate_crc(valid_crc_payload)
    res2 = validate_crc(valid_crc_payload)
    assert res1 == res2


# --- DARK TESTS (Failure & Edge Cases) ---


def test_d1_missing_required_field():
    """D1: Missing required field 'version' should fail."""
    payload = {"persona": {"id": "p"}, "answer": "...", "risk": 0.1, "confidence": 0.9}
    result = validate_crc(payload)
    assert result["valid"] is False
    assert any("Missing required field: version" in e for e in result["errors"])


def test_d2_incorrect_type_required_field():
    """D2: Incorrect type for 'risk' (string instead of float/int) should fail."""
    payload = {
        "version": "1.0",
        "persona": {"id": "p"},
        "answer": "...",
        "risk": "low",  # Should be numeric
        "confidence": 0.9,
    }
    result = validate_crc(payload)
    assert result["valid"] is False
    assert any("Incorrect type for required field 'risk'" in e for e in result["errors"])


def test_d3_forbidden_cic_field():
    """D3: Presence of forbidden CIC field 'query' should fail."""
    payload = {
        "version": "1.0",
        "persona": {"id": "p"},
        "answer": "...",
        "risk": 0.1,
        "confidence": 0.9,
        "query": "What is the sky color?",  # Forbidden
    }
    result = validate_crc(payload)
    assert result["valid"] is False
    assert any("Forbidden or unknown field detected: query" in e for e in result["errors"])


def test_d4_forbidden_execution_field():
    """D4: Presence of forbidden execution field 'trace_hash' should fail."""
    payload = {
        "version": "1.0",
        "persona": {"id": "p"},
        "answer": "...",
        "risk": 0.1,
        "confidence": 0.9,
        "trace_hash": "abc-123",  # Forbidden
    }
    result = validate_crc(payload)
    assert result["valid"] is False
    assert any("Forbidden or unknown field detected: trace_hash" in e for e in result["errors"])


def test_d5_invalid_optional_type():
    """D5: Incorrect type for optional field 'citations' (string instead of list) should fail."""
    payload = {
        "version": "1.0",
        "persona": {"id": "p"},
        "answer": "...",
        "risk": 0.1,
        "confidence": 0.9,
        "citations": "source_is_here",  # Should be list
    }
    result = validate_crc(payload)
    assert result["valid"] is False
    assert any("Incorrect type for optional field 'citations'" in e for e in result["errors"])


def test_d6_structural_error_in_list():
    """D6: List containing non-string elements should fail."""
    payload = {
        "version": "1.0",
        "persona": {"id": "p"},
        "answer": "...",
        "risk": 0.1,
        "confidence": 0.9,
        "tools_used": ["search", 123],  # Contains an int instead of str
    }
    result = validate_crc(payload)
    assert result["valid"] is False
    assert any("Incorrect type in 'tools_used' list" in e for e in result["errors"])


def test_d7_deterministic_error_order():
    """D7: Error list must be sorted and deterministic."""
    payload = {
        "version": "1.0",
        "persona": {"id": "p"},
        "answer": "...",
        "risk": 0.1,
        "confidence": 0.9,
        "extra_one": True,
        "extra_two": True,
    }
    result = validate_crc(payload)
    # Ensure errors are sorted alphabetically (e_f_o_u_r vs e_f_t_w_o...)
    errors = result["errors"]
    assert errors == sorted(errors)
