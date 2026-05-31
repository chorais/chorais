from __future__ import annotations

from chorais.execution import PrecedenceResultState, RuntimeEvaluatorInvocation


def test_dark_divergence_escalates_and_propagates_payload(build_context, hub_divergent) -> None:
    context = build_context(registry_hub=hub_divergent)
    result = RuntimeEvaluatorInvocation.invoke_execution(
        context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        envelope_canonical_hash="env-hash-789",
    )

    assert result.precedence_arbitration is not None
    assert result.precedence_arbitration.terminal_state == PrecedenceResultState.ESCALATE
    assert result.behavioural_matrix_binding is not None

    binding = dict(result.behavioural_matrix_binding)
    assert binding["mode"] == "escalate"
    escalation = dict(binding["escalation"])
    assert escalation["reason"] == "provider_persona_node_divergence_unresolved"
    assert isinstance(escalation["suppressed_candidates"], list)
    assert isinstance(escalation["ambiguous_candidates"], list)
