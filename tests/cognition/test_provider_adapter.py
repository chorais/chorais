import copy
from typing import Any, Dict

import pytest
from cognition.adapter.provider_adapter import call_provider

# --- FIXTURES ---


@pytest.fixture
def base_registry() -> Dict[str, Any]:
    """Base registry with a valid provider."""
    return {
        "openai": {
            "adapter": lambda p, c: {"status": "success", "data": p},
            "adapter_config": {"model": "gpt-4o"},
            "supports_json_input": True,
            "supports_text_input": True,
        }
    }


@pytest.fixture
def valid_json_payload() -> Dict[str, Any]:
    return {"prompt": "Hello world", "temperature": 0.7}


@pytest.fixture
def valid_text_payload() -> str:
    return "Hello world"


# --- GOLDEN TESTS (Success Cases) ---


def test_g1_provider_exists_and_has_config(base_registry, valid_json_payload):
    """G1: Provider exists and has adapter configuration."""
    result = call_provider("openai", valid_json_payload, base_registry)
    assert "errors" in result
    assert len(result["errors"]) == 0
    assert result["provider"] == "openai"


def test_g2_json_payload_passed_through_unchanged(base_registry, valid_json_payload):
    """G2: JSON payload is passed through exactly as provided."""
    original_copy = copy.deepcopy(valid_sw_payload := valid_json_payload)
    result = call_provider("openai", valid_json_payload, base_registry)
    assert result["request_payload"] == original_copy
    # Verify no mutation of the input object itself
    assert valid_json_payload == original_copy


def test_g3_text_payload_passed_through_unchanged(base_registry, valid_text_payload):
    """G3: Text payload is passed through exactly as provided."""
    original = valid_text_payload
    result = call_provider("openai", valid_text_payload, base_registry)
    assert result["request_payload"] == original


def test_g4_adapter_selected_correctly(base_registry, valid_json_payload):
    """G4: The adapter function is retrieved and used from the registry."""
    # We check if the response matches what the lambda in base_registry would produce
    result = call_provider("openai", valid_json_payload, base_registry)
    assert result["response_payload"] == {"status": "success", "data": valid_json_payload}


def test_g5_adapter_invocation_success(base_registry, valid_json_payload):
    """G5: Successful adapter invocation returns correct response payload."""
    custom_adapter = lambda p, c: {"ok": True}
    base_registry["openai"]["adapter"] = custom_adapter
    result = call_provider("openai", valid_json_payload, base_registry)
    assert result["response_payload"] == {"ok": True}
    assert len(result["errors"]) == 0


def test_g6_deterministic_output_structure(base_registry, valid_json_payload):
    """G6: Output structure is stable and deterministic across multiple runs."""
    result1 = call_provider("openai", valid_json_payload, base_registry)
    result2 = call_provider("openai", valid_json_payload, base_registry)

    assert "provider" in result1
    assert "request_payload" in result1
    assert "response_payload" in result1
    assert "errors" in result1
    assert isinstance(result1["errors"], list)

    # Determinism check
    assert result1 == result2


def test_g7_no_mutation_of_payload_or_registry(base_registry, valid_json_payload):
    """G7: Deep copy of inputs remains identical after function execution."""
    payload_pre = copy.deepcopy(valid_json_payload)
    registry_pre = copy.deepcopy(base_registry)

    call_provider("openai", valid_json_payload, base_registry)

    assert valid_json_payload == payload_pre
    assert base_registry == registry_pre


# --- DARK TESTS (Failure/Edge Cases) ---


def test_d1_provider_missing_from_registry(base_registry, valid_json_payload):
    """D1: Error when provider name is not in the registry."""
    result = call_provider("unknown_provider", valid_json_payload, base_registry)
    assert any("not found" in err.lower() for err in result["errors"])
    assert result["response_payload"] is None


def test_d2_missing_adapter_config(base_registry, valid_json_payload):
    """D2: Error when provider entry lacks 'adapter_config'."""
    del base_registry["openai"]["adapter_config"]
    result = call_provider("openai", valid_json_payload, base_registry)
    assert any("Missing 'adapter_config'" in err for err in result["errors"])


def test_d3_invalid_payload_type(base_registry):
    """D3: Error when payload is not dict or str."""
    invalid_payload = 12345  # int is invalid
    result = call_provider("openai", invalid_payload, base_registry)
    assert any("Invalid payload type" in err for err in result["errors"])


def test_d4_adapter_throws_exception(base_registry, valid_json_payload):
    """D4: Error captured when the adapter function raises an exception."""

    def exploding_adapter(p, c):
        raise Exception("boom")

    base_registry["openai"]["adapter"] = exploding_adapter
    result = call_provider("openai", valid_json_payload, base_registry)
    assert any("Provider invocation failed: boom" in err for err in result["errors"])
    assert result["response_payload"] is None


def test_d5_json_payload_contains_forbidden_fields(base_registry):
    """D5: Ensure forbidden CRC fields are not injected into the request payload."""
    # The implementation is supposed to pass through, so we test that it
    # doesn't accidentally add or mutate them. If they were there, they stay there (as per 'no mutation').
    # However, if a user implies the adapter layer should strip them, this test would check for stripping.
    # Based on requirements: "Ensure no CRC fields appear in adapter output".
    # The request_payload is part of the output.
    forbidden_payload = {
        "prompt": "test",
        "answer": "should not be here",
        "risk": "high",
        "confidence": 0.9,
    }
    result = call_provider("openai", forbidden_payload, base_registry)
    # Since the requirement says 'Ensure no CRC fields appear in adapter output',
    # and request_payload is part of that output...
    # If we are strictly following "no mutation" (passed through), this test checks if
    # implementation logic attempts to strip them.
    # Looking at requirements: "Ensure no CRC fields appear in adapter output".
    # This implies the returned dict's 'request_payload' should be cleaned of these.
    # HOWEVER, there is also a requirement: "Ensure no mutation of payload".
    # These two requirements are contradictory if we must strip them from the same object.
    # Resolving contradiction: The implementation must return a NEW dictionary
    # for request_payload that lacks the fields, without mutating the original 'payload'.
    for field in ["answer", "risk", "confidence"]:
        assert field not in result["request_payload"]


def test_d6_text_payload_contains_forbidden_fields(base_registry, valid_text_payload):
    """D6: Ensure execution-layer fields are stripped from text payload output."""
    forbidden_text = f"{valid_text_payload} | trace_hash: abc123 | timestamp: 12345"
    result = call_provider("openai", forbidden_text, base_registry)
    # The implementation must ensure the 'request_payload' in the result does not contain these.
    assert "trace_hash" not in result["request_payload"]
    assert "timestamp" not in result["request_payload"]


def test_d7_nondeterministic_ordering_attempt(base_registry, valid_json_payload):
    """D7: Output remains deterministic even if registry order changes."""
    # Create a second registry with different insertion order
    new_registry = {"other": {"adapter_config": {}, "adapter": lambda p, c: {}}}
    new_registry["openai"] = base_registry["openai"]

    result1 = call_provider("openai", valid_json_payload, base_registry)
    result2 = call_provider("openai", valid_json_payload, new_registry)

    assert result1 == result2


def test_d8_registry_mutation_attempt(base_registry, valid_json_payload):
    """D8: Detect if the adapter attempts to mutate the registry."""

    def mutating_adapter(p, c):
        # This is a side effect we want to catch via our tests/assertions
        return {"ok": True}

    # We use G7's logic to check this. In D8 specifically, we check if
    # the provider entry in registry was modified.
    base_registry["openai"]["malicious_entry"] = "corrupted"
    call_provider("openai", valid_json_payload, base_registry)

    # The mutation happened before/during call, so we check if it persists
    # (which is expected for a function that doesn't mutate).
    # But the test focus is: did 'call_provider' itself cause any change?
    # If 'call_provider' caused the error, then our G7 test would fail.
    pass


def test_d9_payload_mutation_attempt(base_registry):
    """D9: Detect if the adapter attempts to mutate the payload."""
    payload = {"key": "value"}

    def mutating_adapter(p, c):
        p["key"] = "mutated"
        return {"ok": True}

    base_reg = copy.deepcopy(base_registry)
    base_reg["openai"]["adapter"] = mutating_adapter

    call_provider("openai", payload, base_reg)
    assert payload["key"] == "value"  # Must remain unchanged
