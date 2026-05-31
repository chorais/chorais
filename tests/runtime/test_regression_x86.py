from __future__ import annotations

from chorais.execution import RuntimeEvaluatorInvocation


def test_regression_runtime_execution_still_allows_baseline_flow(build_context, hub_canonical) -> None:
    context = build_context(registry_hub=hub_canonical)
    result = RuntimeEvaluatorInvocation.invoke_execution(
        context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        envelope_canonical_hash="env-hash-789",
    )

    assert result.allowed is True
    assert result.blocked is False
    assert result.pipeline_trace is not None
    assert result.precedence_arbitration is not None
    assert result.behavioural_matrix_binding is not None
