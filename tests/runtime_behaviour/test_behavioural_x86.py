from __future__ import annotations

from chorais.execution import RuntimeEvaluatorInvocation


def test_behavioural_authoritative_or_escalate_only(build_context, hub_canonical) -> None:
    context = build_context(registry_hub=hub_canonical)
    result = RuntimeEvaluatorInvocation.invoke_execution(
        context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        envelope_canonical_hash="env-hash-789",
    )

    assert result.behavioural_matrix_binding is not None
    mode = result.behavioural_matrix_binding["mode"]
    assert mode in {"authoritative", "escalate"}


def test_behavioural_blocking_path_still_produces_binding_contract(build_context, hub_block) -> None:
    context = build_context(registry_hub=hub_block)
    result = RuntimeEvaluatorInvocation.invoke_execution(
        context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        envelope_canonical_hash="env-hash-789",
    )

    assert result.allowed is False
    assert result.behavioural_matrix_binding is not None
    assert result.behavioural_matrix_binding["mode"] in {"authoritative", "escalate"}
