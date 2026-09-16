from copy import deepcopy

import pytest

# Import the logical assembler
from cognition.crc.crc_assembler import assemble_crc_logical

# Key order expected by the contract
EXPECTED_ORDER = [
    "version",
    "persona",
    "persona_revision",
    "query",
    "answer",
    "reasoning",
    "confidence",
    "risk",
    "dissent",
    "persona_extensions",
    "context",
]

# Forbidden keys that must not appear in the output
FORBIDDEN_KEYS = {
    "behaviour_state",
    "errors",
    "timestamp",
    "trace_hash",
    "provider",
    "model",
    "latency_ms",
    "token_usage",
    "tools_used",
    "citations",
    "metadata",
}


@pytest.fixture
def minimal_cic() -> dict:
    return {
        "persona": "core/analyst",
        "persona_revision": "1.0.0",
        "query": "What is AI?",
    }


@pytest.fixture
def minimal_normalised() -> dict:
    return {
        "answer": "Artificial Intelligence refers to the simulation of human intelligence by machines.",
        "reasoning": "We consider ...",
        "confidence": 0.9,
        "risk": 0.2,
    }


# G1: minimal valid input


def test_golden_minimal(minimal_cic, minimal_normalised):
    crc = assemble_crc_logical(minimal_cic, minimal_normalised)
    # Required fields present
    for field in [
        "version",
        "persona",
        "persona_revision",
        "query",
        "answer",
        "reasoning",
        "confidence",
        "risk",
    ]:
        assert field in crc
    # Optional fields absent when empty
    for opt in ["dissent", "persona_extensions", "context"]:
        assert opt not in crc
    # Forbidden keys absence
    assert all(k not in crc for k in FORBIDDEN_KEYS)
    # Order matches expected order (trim to present keys)
    ordered_keys = list(crc.keys())
    assert ordered_keys == [k for k in EXPECTED_ORDER if k in ordered_keys]


# G2: optional fields propagation
@pytest.fixture
def cic_with_optional() -> dict:
    return {
        "persona": "core/analyst",
        "persona_revision": "1.0.0",
        "query": "Explain recursion.",
        "context": {"memory_items_used": [], "conversation_turn": 1},
        "persona_extensions": {"style": {"tone": "formal"}},
    }


@pytest.fixture
def normalised_with_dissent() -> dict:
    return {
        "answer": "Recursion is ...",
        "reasoning": "...",
        "confidence": 0.8,
        "risk": 0.1,
        "dissent": ["disagreement note"],
    }


def test_optional_fields_propagate(cic_with_optional, normalised_with_dissent):
    crc = assemble_crc_logical(cic_with_optional, normalised_with_dissent)
    # Optional fields present when non‑empty
    for opt in ["dissent", "persona_extensions", "context"]:
        assert opt in crc
    # Forbidden keys absence
    assert all(k not in crc for k in FORBIDDEN_KEYS)
    # Ensure key order respects mandatory first, then optional as defined
    ordered_keys = list(crc.keys())
    expected_keys = [k for k in EXPECTED_ORDER if k in crc]
    assert ordered_keys == expected_keys


# G3: deterministic output


def test_deterministic_output(minimal_cic, minimal_normalised):
    first = assemble_crc_logical(minimal_cic, minimal_normalised)
    second = assemble_crc_logical(minimal_cic, minimal_normalised)
    assert first == second


# G4: no mutation of inputs


def test_no_mutation_of_inputs(minimal_cic, minimal_normalised):
    cic_copy = deepcopy(minimal_cic)
    normalised_copy = deepcopy(minimal_normalised)
    assemble_crc_logical(minimal_cic, minimal_normalised)
    assert minimal_cic == cic_copy
    assert minimal_normalised == normalised_copy


# Dark tests

# D1: missing required CIC fields -> deterministic fallbacks (empty strings)


def test_missing_required_cic_fields():
    # Missing persona
    cic = {"persona_revision": "1.0", "query": "q"}
    normalised = {
        "answer": "A",
        "reasoning": "R",
        "confidence": 1,
        "risk": 0,
    }
    crc = assemble_crc_logical(cic, normalised)
    assert crc["persona"] == ""
    # Missing persona_revision
    cic2 = {"persona": "p", "query": "q"}
    crc2 = assemble_crc_logical(cic2, normalised)
    assert crc2["persona_revision"] == ""
    # Missing query
    cic3 = {"persona": "p", "persona_revision": "1.0"}
    crc3 = assemble_crc_logical(cic3, normalised)
    assert crc3["query"] == ""


# D2: missing required normalised fields -> deterministic fallbacks


def test_missing_required_normalised_fields():
    cic = {"persona": "p", "persona_revision": "1.0", "query": "q"}
    # Missing answer
    normalised1 = {
        "reasoning": "R",
        "confidence": 1,
        "risk": 0,
    }
    crc1 = assemble_crc_logical(cic, normalised1)
    assert crc1["answer"] == ""
    # Missing reasoning
    normalised2 = {
        "answer": "A",
        "confidence": 1,
        "risk": 0,
    }
    crc2 = assemble_crc_logical(cic, normalised2)
    assert crc2["reasoning"] == ""
    # Missing confidence
    normalised3 = {
        "answer": "A",
        "reasoning": "R",
        "risk": 0,
    }
    crc3 = assemble_crc_logical(cic, normalised3)
    assert crc3["confidence"] == 0.0
    # Missing risk
    normalised4 = {
        "answer": "A",
        "reasoning": "R",
        "confidence": 1,
    }
    crc4 = assemble_crc_logical(cic, normalised4)
    assert crc4["risk"] == 0.0


# D3: optional fields omitted when empty


def test_optional_fields_omitted_when_empty():
    cic = {
        "persona": "p",
        "persona_revision": "1.0",
        "query": "q",
        "context": {},
        "persona_extensions": {},
    }
    normalised = {
        "answer": "A",
        "reasoning": "R",
        "confidence": 1,
        "risk": 0.5,
        "dissent": [],
    }
    crc = assemble_crc_logical(cic, normalised)
    for opt in ["context", "persona_extensions", "dissent"]:
        assert opt not in crc


# D4: ensure no forbidden keys appear even if input contains them


def test_input_contains_forbidden_keys():
    cic = {
        "persona": "p",
        "persona_revision": "1.0",
        "query": "q",
        "metadata": {"trace_hash": "foo"},
    }
    normalised = {
        "answer": "A",
        "reasoning": "R",
        "confidence": 1,
        "risk": 0.5,
        "tools_used": ["tool"],
    }
    crc = assemble_crc_logical(cic, normalised)
    assert all(k not in crc for k in FORBIDDEN_KEYS)
