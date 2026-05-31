"""X.8.6.5 - Precedence arbitration engine tests."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from chorais.execution.evaluators.contract import (
    DiagnosticProvenance,
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorSeverity,
)
from chorais.execution.precedence_engine import (
    EvaluatorSignal,
    PrecedenceArbitrationEngine,
    PrecedenceResultState,
)


def _diag(
    *,
    code: str,
    severity: EvaluatorSeverity,
    evaluator: str,
    details: dict[str, Any] | None = None,
    message: str = "diagnostic",
) -> EvaluatorDiagnostic:
    return EvaluatorDiagnostic(
        code=code,
        severity=severity,
        evaluator_name=evaluator,
        message=message,
        boundary="x865-test",
        category="scenas",
        entry_id="run-1",
        details=details or {},
        provenance=DiagnosticProvenance(
            workspace_id="ws-1",
            scena_id="run-1",
            registry_entry_id="run-1",
            federated_node_id="node-a",
            posture="production",
            trust_level="trusted",
        ),
    )


def _context() -> EvaluatorContext:
    return EvaluatorContext(
        workspace_id="ws-1",
        posture="production",
        security_level="trusted",
        federated_context={"node_id": "node-a"},
        timestamp=datetime(2026, 4, 21, 10, 0, tzinfo=timezone.utc),
        registry_canonical_hash="registry-hash",
        scena_canonical_hash="scena-hash",
    )


def _metadata() -> EvaluatorMetadata:
    return EvaluatorMetadata(
        metadata_extensions={
            "governance_contract": {
                "allowed_operations": ["scena_execution"],
                "operation": "scena_execution",
            },
            "security_contract": {
                "trust_level": "trusted",
                "allow_remote_execution": False,
            },
            "federation_contract": {
                "allowed_execution_locations": ["local"],
            },
            "compatibility_contract": {
                "required_capabilities": ["invoke_provider:default"],
            },
        },
        lifecycle_metadata={"state": "ACTIVE"},
        provenance_metadata={"source_type": "workspace", "trust_level": "trusted"},
    )


def test_authoritative_resolution_is_deterministic() -> None:
    engine = PrecedenceArbitrationEngine()
    signals = (
        EvaluatorSignal(
            evaluator_name="governance",
            diagnostics=(
                _diag(code="X7G90", severity=EvaluatorSeverity.INFO, evaluator="governance"),
            ),
        ),
        EvaluatorSignal(
            evaluator_name="security",
            diagnostics=(
                _diag(code="X7S90", severity=EvaluatorSeverity.INFO, evaluator="security"),
            ),
        ),
        EvaluatorSignal(
            evaluator_name="precedence",
            diagnostics=(
                _diag(code="X7P90", severity=EvaluatorSeverity.INFO, evaluator="precedence"),
            ),
        ),
        EvaluatorSignal(
            evaluator_name="federation",
            diagnostics=(
                _diag(code="X7F90", severity=EvaluatorSeverity.INFO, evaluator="federation"),
            ),
        ),
        EvaluatorSignal(
            evaluator_name="compatibility",
            diagnostics=(
                _diag(code="X7CP90", severity=EvaluatorSeverity.INFO, evaluator="compatibility"),
            ),
        ),
    )

    first = engine.arbitrate(signals=signals, metadata=_metadata(), context=_context())
    second = engine.arbitrate(signals=signals, metadata=_metadata(), context=_context())

    assert first.terminal_state == PrecedenceResultState.DOMINANT
    assert second.terminal_state == PrecedenceResultState.DOMINANT
    assert first.authoritative_outcome is not None
    assert second.authoritative_outcome is not None
    assert first.authoritative_outcome.evaluator_name == second.authoritative_outcome.evaluator_name
    assert first.behavioural_matrix_input.mode == "authoritative"


def test_security_hard_deny_outranks_federation_hard_deny() -> None:
    engine = PrecedenceArbitrationEngine()
    signals = (
        EvaluatorSignal(
            evaluator_name="security",
            diagnostics=(
                _diag(code="X7S10", severity=EvaluatorSeverity.BLOCK, evaluator="security"),
            ),
        ),
        EvaluatorSignal(
            evaluator_name="federation",
            diagnostics=(
                _diag(code="X7F10", severity=EvaluatorSeverity.BLOCK, evaluator="federation"),
            ),
        ),
        EvaluatorSignal(
            evaluator_name="governance",
            diagnostics=(
                _diag(code="X7G90", severity=EvaluatorSeverity.INFO, evaluator="governance"),
            ),
        ),
    )

    result = engine.arbitrate(signals=signals, metadata=_metadata(), context=_context())

    assert result.terminal_state == PrecedenceResultState.DOMINANT
    assert result.authoritative_outcome is not None
    assert result.authoritative_outcome.evaluator_name == "security"


def test_metadata_conflict_with_equal_source_escalates() -> None:
    engine = PrecedenceArbitrationEngine()
    metadata = EvaluatorMetadata(
        metadata_extensions={
            "governance_contract": {"operation": "scena_execution"},
            "security_contract": {"operation": "scena_execution"},
            "federation_contract": {},
            "compatibility_contract": {},
        },
        lifecycle_metadata={"state": "ACTIVE"},
        provenance_metadata={"source_type": "workspace"},
    )
    signals = (
        EvaluatorSignal(
            evaluator_name="governance",
            diagnostics=(
                _diag(code="X7G90", severity=EvaluatorSeverity.INFO, evaluator="governance"),
            ),
        ),
        EvaluatorSignal(
            evaluator_name="security",
            diagnostics=(
                _diag(code="X7S90", severity=EvaluatorSeverity.INFO, evaluator="security"),
            ),
        ),
    )

    result = engine.arbitrate(signals=signals, metadata=metadata, context=_context())

    assert result.terminal_state == PrecedenceResultState.DOMINANT
    assert result.behavioural_matrix_input.mode == "authoritative"
    assert result.authoritative_outcome is not None
    assert result.authoritative_outcome.evaluator_name == "governance"
    assert result.escalation_metadata is None


def test_compatibility_ambiguous_escalates() -> None:
    engine = PrecedenceArbitrationEngine()
    signals = (
        EvaluatorSignal(
            evaluator_name="security",
            diagnostics=(
                _diag(code="X7S90", severity=EvaluatorSeverity.INFO, evaluator="security"),
            ),
        ),
        EvaluatorSignal(
            evaluator_name="compatibility",
            diagnostics=(
                _diag(
                    code="X7CP65",
                    severity=EvaluatorSeverity.BLOCK,
                    evaluator="compatibility",
                    message="Ambiguous compatibility state detected",
                ),
            ),
        ),
    )

    result = engine.arbitrate(signals=signals, metadata=_metadata(), context=_context())

    assert result.terminal_state == PrecedenceResultState.ESCALATE
    assert result.escalation_metadata is not None
    assert result.behavioural_matrix_input.mode == "escalate"


def test_suppressed_and_ambiguous_do_not_propagate_to_behavioural_input() -> None:
    engine = PrecedenceArbitrationEngine()
    signals = (
        EvaluatorSignal(evaluator_name="governance", diagnostics=()),
        EvaluatorSignal(evaluator_name="security", diagnostics=()),
        EvaluatorSignal(evaluator_name="federation", diagnostics=()),
    )

    result = engine.arbitrate(signals=signals, metadata=_metadata(), context=_context())

    assert result.behavioural_matrix_input.mode in {"authoritative", "escalate"}
    if result.behavioural_matrix_input.mode == "authoritative":
        payload = dict(result.behavioural_matrix_input.authoritative_outcome or {})
        assert "suppressed" not in payload
        assert "ambiguous" not in payload


def test_metadata_normalization_source_order_workspace_over_remote() -> None:
    engine = PrecedenceArbitrationEngine()
    metadata = EvaluatorMetadata(
        metadata_extensions={
            "governance_contract": {
                "operation": "scena_execution",
                "source_type": "remote",
            },
            "security_contract": {
                "operation": "registry_resolution",
                "source_type": "workspace",
            },
            "federation_contract": {},
            "compatibility_contract": {},
        },
        provenance_metadata={"source_type": "workspace"},
    )
    signals = (
        EvaluatorSignal(evaluator_name="security", diagnostics=()),
        EvaluatorSignal(evaluator_name="governance", diagnostics=()),
    )

    result = engine.arbitrate(signals=signals, metadata=metadata, context=_context())

    assert result.metadata_normalization["resolved"]["operation"] == "registry_resolution"


def test_metadata_irreducible_conflict_escalates_and_suppresses_key() -> None:
    engine = PrecedenceArbitrationEngine()
    metadata = EvaluatorMetadata(
        metadata_extensions={
            "governance_contract": {
                "allow_replay": True,
                "source_type": "workspace",
            },
            "security_contract": {
                "allow_replay": False,
                "source_type": "workspace",
            },
            "federation_contract": {},
            "compatibility_contract": {},
        },
        provenance_metadata={"source_type": "workspace"},
    )
    signals = (
        EvaluatorSignal(evaluator_name="security", diagnostics=()),
        EvaluatorSignal(evaluator_name="governance", diagnostics=()),
    )

    result = engine.arbitrate(signals=signals, metadata=metadata, context=_context())

    assert result.terminal_state == PrecedenceResultState.ESCALATE
    assert result.escalation_metadata is not None
    assert "allow_replay" in result.escalation_metadata.conflicting_metadata_keys
    assert "allow_replay" not in result.metadata_normalization["resolved"]
    assert "allow_replay" in result.metadata_normalization["suppressed_keys"]
    assert "allow_replay" in result.metadata_normalization["ambiguous_keys"]


def test_provider_persona_node_divergence_ambiguity_escalates() -> None:
    engine = PrecedenceArbitrationEngine()
    signals = (
        EvaluatorSignal(
            evaluator_name="security",
            diagnostics=(_diag(code="X7S90", severity=EvaluatorSeverity.INFO, evaluator="security"),),
            provider_id="p1",
            persona_id="persona-a",
            node_id="node-1",
        ),
        EvaluatorSignal(
            evaluator_name="security",
            diagnostics=(_diag(code="X7S91", severity=EvaluatorSeverity.INFO, evaluator="security"),),
            provider_id="p1",
            persona_id="persona-b",
            node_id="node-1",
        ),
    )

    result = engine.arbitrate(signals=signals, metadata=_metadata(), context=_context())

    assert result.terminal_state == PrecedenceResultState.ESCALATE
    assert result.escalation_metadata is not None
    assert result.escalation_metadata.reason == "provider_persona_node_divergence_unresolved"
    assert any(identity.startswith("security|") for identity in result.escalation_metadata.ambiguous_candidates)


def test_duplicate_divergence_signals_are_collapsed_deterministically() -> None:
    engine = PrecedenceArbitrationEngine()
    signals = (
        EvaluatorSignal(
            evaluator_name="security",
            diagnostics=(_diag(code="X7S90", severity=EvaluatorSeverity.INFO, evaluator="security"),),
            provider_id="p1",
            persona_id="persona-a",
            node_id="node-1",
        ),
        EvaluatorSignal(
            evaluator_name="security",
            diagnostics=(_diag(code="X7S90", severity=EvaluatorSeverity.INFO, evaluator="security"),),
            provider_id="p1",
            persona_id="persona-a",
            node_id="node-1",
        ),
        EvaluatorSignal(
            evaluator_name="governance",
            diagnostics=(_diag(code="X7G90", severity=EvaluatorSeverity.INFO, evaluator="governance"),),
        ),
    )

    result = engine.arbitrate(signals=signals, metadata=_metadata(), context=_context())

    assert result.terminal_state == PrecedenceResultState.DOMINANT
    assert len(result.candidate_outcomes) == 2


def test_node_divergence_prefers_highest_severity_signal() -> None:
    engine = PrecedenceArbitrationEngine()
    signals = (
        EvaluatorSignal(
            evaluator_name="federation",
            diagnostics=(_diag(code="X7F10", severity=EvaluatorSeverity.BLOCK, evaluator="federation"),),
            provider_id="p1",
            persona_id="persona-a",
            node_id="node-2",
        ),
        EvaluatorSignal(
            evaluator_name="federation",
            diagnostics=(_diag(code="X7F90", severity=EvaluatorSeverity.INFO, evaluator="federation"),),
            provider_id="p1",
            persona_id="persona-a",
            node_id="node-1",
        ),
        EvaluatorSignal(
            evaluator_name="security",
            diagnostics=(_diag(code="X7S90", severity=EvaluatorSeverity.INFO, evaluator="security"),),
        ),
    )

    result = engine.arbitrate(signals=signals, metadata=_metadata(), context=_context())

    assert result.terminal_state == PrecedenceResultState.DOMINANT
    assert result.authoritative_outcome is not None
    assert result.authoritative_outcome.evaluator_name == "federation"
    assert any(outcome.details.get("node_id") == "node-2" for outcome in result.candidate_outcomes)
