from __future__ import annotations

from chorais.execution import RuntimeEvaluatorInvocation


def test_golden_authoritative_binding_snapshot(build_context, hub_canonical) -> None:
    context = build_context(registry_hub=hub_canonical)
    result = RuntimeEvaluatorInvocation.invoke_execution(
        context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        envelope_canonical_hash="env-hash-789",
    )

    assert result.behavioural_matrix_binding is not None
    binding = dict(result.behavioural_matrix_binding)
    assert binding["mode"] == "authoritative"

    outcome = dict(binding["authoritative_outcome"])
    assert set(outcome.keys()) == {"evaluator_name", "severity", "boundary_class", "terminal_state"}
    assert outcome["terminal_state"] == "dominant"
    assert outcome["severity"] in {"PASS", "INFO", "WARN", "ERROR", "BLOCK"}
