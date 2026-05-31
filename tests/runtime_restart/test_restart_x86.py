from __future__ import annotations

from chorais.execution import RuntimeEvaluatorInvocation


def test_restartability_reconstructed_context_yields_same_binding(build_context, hub_canonical) -> None:
    context_a = build_context(registry_hub=hub_canonical)
    context_b = build_context(registry_hub=hub_canonical)

    result_a = RuntimeEvaluatorInvocation.invoke_execution(
        context_a,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        envelope_canonical_hash="env-hash-789",
    )
    result_b = RuntimeEvaluatorInvocation.invoke_execution(
        context_b,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        envelope_canonical_hash="env-hash-789",
    )

    assert result_a.determinism_evidence is not None
    assert result_b.determinism_evidence is not None
    assert result_a.determinism_evidence.input_fingerprint == result_b.determinism_evidence.input_fingerprint
    assert result_a.determinism_evidence.output_fingerprint == result_b.determinism_evidence.output_fingerprint

    assert result_a.behavioural_matrix_binding is not None
    assert result_b.behavioural_matrix_binding is not None
    assert dict(result_a.behavioural_matrix_binding) == dict(result_b.behavioural_matrix_binding)
    assert result_a.behavioural_matrix_result is not None
    assert result_b.behavioural_matrix_result is not None
    assert dict(result_a.behavioural_matrix_result) == dict(result_b.behavioural_matrix_result)
    assert result_a.behavioural_trace is not None
    assert result_b.behavioural_trace is not None
    assert dict(result_a.behavioural_trace) == dict(result_b.behavioural_trace)
