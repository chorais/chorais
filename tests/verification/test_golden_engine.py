from __future__ import annotations

import json

import pytest

from cognition.engine.runtime import CognitionEngineRuntime
from cognition.prompt_builder.persona import PersonaPromptBuilder
from tests.verification._helpers import build_context, build_runtime_models


pytestmark = pytest.mark.integration


def assert_deterministic_json_equal(actual: dict, expected: dict) -> None:
    """Assert that two objects have deterministically equal JSON representations.
    
    This helper ensures that both objects serialize to identical JSON strings
    when keys are sorted, validating deterministic output without relying on
    governance canonicalization (which is overkill for test assertions).
    
    Args:
        actual: The actual object to compare
        expected: The expected object to compare
        
    Raises:
        AssertionError: If the JSON representations differ
    """
    actual_json = json.dumps(actual, sort_keys=True)
    expected_json = json.dumps(expected, sort_keys=True)
    assert actual_json == expected_json, (
        f"JSON representations differ:\n"
        f"  Actual:   {actual_json}\n"
        f"  Expected: {expected_json}"
    )


def test_golden_engine_deterministic_output_and_trace_hash() -> None:
    runtime_a = CognitionEngineRuntime()
    runtime_b = CognitionEngineRuntime()
    personas_a, cluster_a = build_runtime_models(runtime_a)
    personas_b, cluster_b = build_runtime_models(runtime_b)
    context_a = build_context("golden engine deterministic")
    context_b = build_context("golden engine deterministic")

    result_a = runtime_a.execute(cluster_a, personas_a, context_a)
    result_b = runtime_b.execute(cluster_b, personas_b, context_b)

    assert result_a.output_payload == result_b.output_payload
    assert result_a.trace_hash == result_b.trace_hash
    assert result_a.trace_hash == result_a.trace.canonical_hash


def test_golden_engine_prompt_structure_stable() -> None:
    runtime = CognitionEngineRuntime()
    personas, _ = build_runtime_models(runtime)
    persona = personas[0]
    context = build_context("golden prompt structure")
    behaviour_state = runtime.behaviour.evaluate_pre_execution_behaviour(persona, context)
    effective_weights = runtime.weights.compose_persona_weights(persona, context)
    memory_snapshot = runtime.memory.allocate_persona_scope(context.execution_id, persona.persona_id, persona.memory_spec or {})

    prompt_a = PersonaPromptBuilder().build(persona, context, effective_weights, behaviour_state, memory_snapshot)
    prompt_b = PersonaPromptBuilder().build(persona, context, effective_weights, behaviour_state, memory_snapshot)

    assert sorted(prompt_a.keys()) == sorted(prompt_b.keys())
    assert_deterministic_json_equal(prompt_a, prompt_b)
