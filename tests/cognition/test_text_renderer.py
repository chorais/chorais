import json

import pytest
from cognition.renderer.text_renderer import render_text_mode

# --- GOLDEN TESTS (Success Cases) ---


def test_g1_minimal_cic_prompt():
    """G1: Minimal CIC -> Minimal Text Prompt (Printed)."""
    cic_minimal = {"version": "1.0", "query": "hello", "persona": {"id": "p1"}, "context": {}}
    # Expected: System block with minimal persona, User block, Assistant block.
    # Note: No extra whitespace or trailing spaces in blocks.
    expected = 'System:\n{"id":"p1"}\nUser:\nhello\nAssistant:\n'
    result = render_text_mode(cic_minimal)
    assert result == expected


def test_g2_full_cic_expansion():
    """G2: Full CIC With Non-Empty Optional Fields."""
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
        "context": {
            "memory_items": [{"id": "m1"}],
            "conversation_turn": 5,
            "session_id": "sess-123",
        },
    }
    # Expected: Persona JSON must be sorted and compact.
    # Alphabetical order of keys: cognition, constraints, id, revision, style, weights
    expected_persona_json = '{"cognition":{"desc":"test"},"constraints":["no jokes"],"id":"analyst","revision":"1.0.0","style":{"tone":"formal"},"weights":{"temp":0.7}}'

    result = render_text_mode(cic_full)

    # Verify the existence of blocks and correct structure
    assert "System:\n" in result
    assert "User:\nWhy is the sky blue?" in result
    assert "Assistant:\n" in result
    assert expected_persona_json in result


def test_g3_determinism_stability():
    """G3: Identical CIC inputs MUST produce byte-for-byte identical output."""
    cic = {
        "version": "1.0",
        "query": "test query",
        "persona": {"id": "p1", "style": {"a": 1}},
        "context": {"memory_items": ["m1"]},
    }

    run1 = render_text_mode(cic)
    run2 = render_text_mode(cic)
    assert run1 == run2


# --- DARK TESTS (Failure & Edge Cases) ---


def test_d1_ignore_crc_fields():
    """D1: CIC contains CRC fields like answer, risk, confidence. They MUST be ignored."""
    cic = {
        "version": "1.0",
        "query": "test",
        "persona": {"id": "p1"},
        "answer": "I don't know",
        "risk": 0.5,
        "confidence": 0.9,
        "dissent": ["no"],
    }
    result = render_text_mode(cic)
    # Check that forbidden strings do not appear in the output prompt content
    assert "I don't know" not in result
    assert "0.5" not in result
    assert "0.9" not in result
    assert "no" not in result


def test_d2_ignore_execution_fields():
    """D2: CIC contains execution fields like trace_hash, timestamp. They MUST be ignored."""
    cic = {
        "version": "1.0",
        "query": "test",
        "persona": {"id": "p1"},
        "trace_hash": "abc-123",
        "timestamp": "2026-06-04T00:00:00Z",
    }
    result = render_text_mode(cic)
    assert "abc-123" not in result
    assert "2026-06-04" not in result


def test_d3_pruning_empty_optional_fields():
    """D3: Empty optional fields must be pruned from persona and prompt."""
    cic = {
        "version": "1.0",
        "query": "test",
        "persona": {"id": "p1", "style": {}, "constraints": [], "weights": None},
        "context": {},  # Empty context should be omitted
    }
    result = render_text_mode(cic)
    # Check persona JSON does not contain the keys with empty/None values
    assert '"style"' not in result
    assert '"constraints"' not in result
    assert '"weights"' not in result
    # Check context is omitted entirely from prompt
    assert "context" not in result


def test_d4_deterministic_formatting():
    """D4: Re-running the same input must be byte-for_byte identical."""
    cic = {
        "version": "1.0",
        "query": "test",
        "persona": {"id": "p1", "style": {"a": 1}},
        "context": {"memory_items": ["m1"]},
    }
    for _ in range(5):
        assert render_text_mode(cic) == render_text_mode(cic)


def test_d5_missing_required_query():
    """D5: Missing required 'query' field should be handled gracefully (default to empty)."""
    cic = {"version": "1.0", "persona": {"id": "p1"}}
    result = render_text_mode(cic)
    # Should not crash; User block should contain empty string or handle missing key
    assert "User:\n" in result
