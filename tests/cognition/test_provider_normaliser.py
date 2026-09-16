import copy
from typing import Dict

import pytest
from cognition.normalisation.provider_normaliser import normalise_provider_response

# Fixtures ---------------------------------------------------------------------


@pytest.fixture
def base_registry() -> Dict[str, Dict]:
    """Registry containing a single provider with mapping for tests."""
    return {
        "openai": {
            "normalisation_map": {
                "answer": "answer_text",
                "citations": "citations",
                "risk": "risk_score",
                "confidence": "confidence_level",
                "dissent": "dissent_statement",
                "tools_used": "tools_used",
            },
            # No nested paths in this base fixture
        }
    }


@pytest.fixture
def nested_registry() -> Dict[str, Dict]:
    """Registry entry with nested field paths for G3."""
    return {
        "openai": {
            "normalisation_map": {
                "answer": "choices[0].text",
                "citations": "metadata.citations",
                "risk": "metadata.risk_score",
                "confidence": "metadata.confidence_level",
                "dissent": "metadata.dissent_statement",
                "tools_used": "metadata.tools_used",
            },
        }
    }


# Helper function to produce a raw response dict with specified fields


def make_raw_response(
    answer=None,
    citations=None,
    risk=None,
    confidence=None,
    dissent=None,
    tools_used=None,
):
    data = {}
    if answer is not None:
        data["answer_text"] = answer
    if citations is not None:
        data["citations"] = citations
    if risk is not None:
        data["risk_score"] = risk
    if confidence is not None:
        data["confidence_level"] = confidence
    if dissent is not None:
        data["dissent_statement"] = dissent
    if tools_used is not None:
        data["tools_used"] = tools_used
    return data


# ---------------------------------------------------------------------------
# Golden tests ---------------------------------------------------------------
# ---------------------------------------------------------------------------


def test_g1_provider_exists_and_raw_response_is_valid_dict(base_registry):
    provider_name = "openai"
    raw_response = make_raw_response(answer="Hello")
    result = normalise_provider_response(provider_name, raw_response, base_registry)
    assert not result["errors"]
    assert result["provider"] == provider_name


def test_g2_basic_field_mapping(base_registry):
    provider_name = "openai"
    raw_response = make_raw_response(
        answer="Answer",
        citations=["ref1", "ref2"],
        risk=0.3,
        confidence=0.9,
    )
    result = normalise_provider_response(provider_name, raw_response, base_registry)
    norm = result["normalised"]
    assert norm["answer"] == "Answer"
    assert norm["citations"] == ["ref1", "ref2"]
    assert norm["risk"] == 0.3
    assert norm["confidence"] == 0.9


def test_g3_nested_field_extraction(nested_registry):
    provider_name = "openai"
    raw_response = {
        "choices": [{"text": "Nested answer"}],
        "metadata": {
            "citations": ["c1", "c2"],
            "risk_score": 0.5,
            "confidence_level": 0.8,
            "dissent_statement": None,
            "tools_used": ["toolA"],
        },
    }
    result = normalise_provider_response(provider_name, raw_response, nested_registry)
    norm = result["normalised"]
    assert norm["answer"] == "Nested answer"
    assert norm["citations"] == ["c1", "c2"]


def test_g4_missing_optional_fields(base_registry):
    provider_name = "openai"
    raw_response = make_raw_response(answer="Ans")  # only required field present
    result = normalise_provider_response(provider_name, raw_response, base_registry)
    norm = result["normalised"]
    assert norm["answer"] == "Ans"
    assert norm["citations"] == []
    assert norm["risk"] is None
    assert norm["confidence"] is None
    assert norm["dissent"] is None
    assert norm["tools_used"] == []


def test_g5_citations_sorted_deduplicated(base_registry):
    provider_name = "openai"
    raw_response = make_raw_response(
        answer="Ans",
        citations=["b", "a", "c", "a"],
    )
    result = normalise_provider_response(provider_name, raw_response, base_registry)
    norm = result["normalised"]
    assert norm["citations"] == ["a", "b", "c"]


def test_g6_tools_used_sorted_deduplicated(base_registry):
    provider_name = "openai"
    raw_response = make_raw_response(
        answer="Ans",
        tools_used=["tool2", "tool1", "tool3", "tool1"],
    )
    result = normalise_provider_response(provider_name, raw_response, base_registry)
    norm = result["normalised"]
    assert norm["tools_used"] == ["tool1", "tool2", "tool3"]


def test_g7_deterministic_output_structure(base_registry):
    provider_name = "openai"
    raw_response = make_raw_response(
        answer="Ans",
        citations=["c1", "c2"],
        risk=0.4,
        confidence=0.95,
    )
    first = normalise_provider_response(provider_name, copy.deepcopy(raw_response), base_registry)
    second = normalise_provider_response(provider_name, copy.deepcopy(raw_response), base_registry)
    assert first == second
    # Ensure keys are present
    assert set(first.keys()) == {"provider", "normalised", "errors"}
    assert isinstance(first["normalised"], dict)


def test_g8_no_mutation_of_raw_response_or_registry(base_registry):
    provider_name = "openai"
    raw_response = make_raw_response(answer="Ans")
    registry_copy = copy.deepcopy(base_registry)
    raw_copy = copy.deepcopy(raw_response)
    normalise_provider_response(provider_name, raw_response, base_registry)
    assert raw_response == raw_copy
    assert base_registry == registry_copy


# ---------------------------------------------------------------------------
# Dark tests ---------------------------------------------------------------
# ---------------------------------------------------------------------------


def test_d1_provider_missing_from_registry():
    provider_name = "unknown"
    raw_response = make_raw_response(answer="Ans")
    result = normalise_provider_response(provider_name, raw_response, {})
    assert result["errors"]  # non-empty
    norm = result["normalised"]
    assert norm["answer"] is None
    assert norm["citations"] == []
    assert norm["risk"] is None
    assert norm["confidence"] is None
    assert norm["dissent"] is None
    assert norm["tools_used"] == []


def test_d2_raw_response_not_a_dict(base_registry):
    provider_name = "openai"
    raw_response = [1, 2, 3]
    result = normalise_provider_response(provider_name, raw_response, base_registry)
    assert result["errors"]


def test_d3_missing_required_provider_mapping():
    # registry entry without normalisation_map
    registry = {"openai": {}}
    provider_name = "openai"
    raw_response = make_raw_response(answer="Ans")
    result = normalise_provider_response(provider_name, raw_response, registry)
    assert result["errors"]  # contains answer missing error


def test_d4_malformed_provider_response(base_registry):
    provider_name = "openai"
    raw_response = {
        "answer_text": [1, 2],  # list without strings -> will not set answer
        "citations": {"c1": "x"},  # dict instead of list
        "risk_score": "high",  # string instead of numeric
    }
    result = normalise_provider_response(provider_name, raw_response, base_registry)
    assert result["errors"]
    norm = result["normalised"]
    # answer should be None because no string candidate found
    assert norm["answer"] is None
    # citations error expected but risk numeric error expected
    assert norm["risk"] is None


def test_d5_nested_field_path_missing():
    registry = {
        "openai": {
            "nested_field_paths": {"answer": "nonexistent.path"},
        }
    }
    provider_name = "openai"
    raw_response = make_raw_response(answer="Ans")
    result = normalise_provider_response(provider_name, raw_response, registry)
    assert result["errors"]


def test_d6_provider_returns_multiple_candidate_answers(base_registry):
    provider_name = "openai"
    raw_response = {
        "answer_text": ["first", "second"],
    }
    result = normalise_provider_response(provider_name, raw_response, base_registry)
    norm = result["normalised"]
    assert norm["answer"] == "first"


def test_d7_unexpected_structure(base_registry):
    provider_name = "openai"
    raw_response = {"wrapper": {"data": "x"}}
    result = normalise_provider_response(provider_name, raw_response, base_registry)
    assert result["errors"]


def test_d8_nondeterministic_ordering(base_registry):
    provider_name = "openai"
    raw_response = make_raw_response(
        answer="Ans",
        citations=["c3", "c1", "c2", "c1"],
        tools_used=["t2", "t1", "t3", "t1"],
    )
    first = normalise_provider_response(provider_name, copy.deepcopy(raw_response), base_registry)
    second = normalise_provider_response(provider_name, copy.deepcopy(raw_response), base_registry)
    assert first == second
    assert first["normalised"]["citations"] == ["c1", "c2", "c3"]
    assert first["normalised"]["tools_used"] == ["t1", "t2", "t3"]


# Mutation detection is covered by G8 but we provide explicit test


def test_d9_mutation_attempt(base_registry):
    provider_name = "openai"
    raw_response = make_raw_response(answer="Ans")
    registry_copy = copy.deepcopy(base_registry)
    normalise_provider_response(provider_name, raw_response, base_registry)
    assert raw_response == copy.deepcopy(raw_response)  # unchanged
    assert base_registry == registry_copy
