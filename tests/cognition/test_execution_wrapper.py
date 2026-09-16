import copy
import time
from datetime import datetime, timezone

import pytest
from cognition.crc.execution_wrapper import wrap_crc_logical
from freezegun import freeze_time


@pytest.fixture
def logical():
    return {
        "persona": "test_persona",
        "persona_revision": 1,
        "query": "What is AI?",
        "answer": "Artificial Intelligence.",
        "reasoning": "Because it's about computing.",
        "confidence": 0.9,
        "risk": 0.1,
    }


@pytest.fixture
def logical_with_optional():
    return {
        **{
            "persona": "test_persona",
            "persona_revision": 1,
            "query": "What is AI?",
            "answer": "Artificial Intelligence.",
            "reasoning": "Because it's about computing.",
            "confidence": 0.9,
            "risk": 0.1,
        },
        "dissent": "I disagree",
        "persona_extensions": {"extension_key": "value"},
        "context": {"some_context": "data"},
    }


@pytest.fixture
def metadata():
    return {
        "provider": "OpenAI",
        "model": "gpt-4o-mini",
        "latency_ms": 200,
        "token_usage": {"input": 10, "output": 20, "total": 30},
        "tools_used": ["tool1"],
        "citations": ["cite1", "cite2"],
    }


def test_g1_full_envelope_assembly(logical_with_optional, metadata):
    """G1 – Full envelope assembly"""
    output = wrap_crc_logical(logical_with_optional, metadata)

    # Top‑level fields
    required_fields = [
        "version",
        "persona",
        "persona_revision",
        "query",
        "answer",
        "reasoning",
        "confidence",
        "risk",
        "dissent",
        "metadata",
        "persona_extensions",
        "context",
    ]
    assert list(output.keys()) == required_fields

    # Metadata structure
    meta = output["metadata"]
    for k in ("timestamp", "trace_hash", "provider", "model", "latency_ms", "token_usage"):
        assert k in meta
    token_usage = meta["token_usage"]
    for t_k in ("input", "output", "total"):
        assert t_k in token_usage

    # Optional metadata fields present
    assert "tools_used" in meta
    assert "citations" in meta


def test_g2_optional_fields_omitted(logical, metadata):
    """G2 – Optional fields omitted when empty"""
    logical_empty = {
        **logical,
        "dissent": "",
        "persona_extensions": {},
        "context": {},
    }
    metadata_empty = copy.deepcopy(metadata)
    metadata_empty["tools_used"] = []
    metadata_empty["citations"] = []

    output = wrap_crc_logical(logical_empty, metadata_empty)

    # Optional fields must not be present
    for key in ("dissent", "persona_extensions", "context"):
        assert key not in output

    meta = output["metadata"]
    for opt_key in ("tools_used", "citations"):
        assert opt_key not in meta


def test_g3_deterministic_core_preserved(logical, metadata):
    """G3 – Deterministic core preserved"""
    original_logical_copy = copy.deepcopy(logical)
    wrap_crc_logical(logical, metadata)
    # Logical should remain unchanged
    assert logical == original_logical_copy


def test_g4_metadata_preserved(logical, metadata):
    """G4 – Metadata preserved"""
    original_meta_copy = copy.deepcopy(metadata)
    wrap_crc_logical(logical, metadata)
    assert metadata == original_meta_copy


def test_d1_timestamp_drift(logical, metadata):
    """D1 – Timestamp drift"""
    first_ts = wrap_crc_logical(logical, metadata)["metadata"]["timestamp"]
    time.sleep(1.1)
    second_ts = wrap_crc_logical(logical, metadata)["metadata"]["timestamp"]
    assert first_ts != second_ts


def test_d2_hash_drift(logical, metadata):
    """D2 – Hash drift"""
    first_hash = wrap_crc_logical(logical, metadata)["metadata"]["trace_hash"]
    time.sleep(1.1)
    second_hash = wrap_crc_logical(logical, metadata)["metadata"]["trace_hash"]
    assert first_hash != second_hash


def test_d3_hash_stability_when_timestamp_fixed(logical, metadata):
    """D3 – Hash stability when timestamp is fixed"""
    frozen_time = datetime(2026, 6, 9, 14, 52, 0, tzinfo=timezone.utc)
    with freeze_time(frozen_time.isoformat()):
        first_hash = wrap_crc_logical(logical, metadata)["metadata"]["trace_hash"]
        second_hash = wrap_crc_logical(logical, metadata)["metadata"]["trace_hash"]
    assert first_hash == second_hash


def test_d4_forbidden_mutation_of_logical(logical, metadata):
    """D4 – Forbidden mutation of logical"""
    original_copy = copy.deepcopy(logical)
    wrap_crc_logical(logical, metadata)
    assert logical == original_copy


def test_d5_forbidden_mutation_of_metadata(logical, metadata):
    """Forbidden mutation of metadata"""
    original_copy = copy.deepcopy(metadata)
    wrap_crc_logical(logical, metadata)
    assert metadata == original_copy


def test_d6_canonical_ordering_with_optional(logical_with_optional, metadata):
    """D6 - Canonical ordering when optional fields present"""
    output = wrap_crc_logical(logical_with_optional, metadata)

    expected_keys = [
        "version",
        "persona",
        "persona_revision",
        "query",
        "answer",
        "reasoning",
        "confidence",
        "risk",
        "dissent",
        "metadata",
        "persona_extensions",
        "context",
    ]

    assert list(output.keys()) == expected_keys


def test_d7_metadata_canonical_ordering(logical, metadata):
    """D7 - Metadata canonical ordering"""
    output = wrap_crc_logical(logical, metadata)
    meta = output["metadata"]
    base_order = [
        "timestamp",
        "trace_hash",
        "provider",
        "model",
        "latency_ms",
        "token_usage",
    ]
    expected_meta_keys = base_order
    if "tools_used" in meta:
        expected_meta_keys.append("tools_used")
    if "citations" in meta:
        expected_meta_keys.append("citations")

    assert list(meta.keys()) == expected_meta_keys


def test_d8_token_usage_structure(logical, metadata):
    """D8 - Token usage structure"""
    output = wrap_crc_logical(logical, metadata)
    token_usage = output["metadata"]["token_usage"]
    expected_tokens = {"input", "output", "total"}


def test_d6_canonical_ordering_without_optional(logical, metadata):
    """D6 - Canonical ordering when optional fields absent"""
    output = wrap_crc_logical(logical, metadata)

    expected_keys = [
        "version",
        "persona",
        "persona_revision",
        "query",
        "answer",
        "reasoning",
        "confidence",
        "risk",
        "metadata",
    ]

    assert list(output.keys()) == expected_keys
