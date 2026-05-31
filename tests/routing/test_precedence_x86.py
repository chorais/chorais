from __future__ import annotations

from chorais.execution import (
    EvaluatorContext,
    EvaluatorMetadata,
    EvaluatorSignal,
    PrecedenceArbitrationEngine,
    PrecedenceResultState,
)
from chorais.execution.evaluators.contract import (
    DiagnosticProvenance,
    EvaluatorDiagnostic,
    EvaluatorSeverity,
)


def _diag(code: str, severity: EvaluatorSeverity, evaluator: str) -> EvaluatorDiagnostic:
    return EvaluatorDiagnostic(
        code=code,
        severity=severity,
        evaluator_name=evaluator,
        message="diag",
        boundary="x869",
        category="scenas",
        entry_id="run-1",
        provenance=DiagnosticProvenance(workspace_id="ws-1", registry_entry_id="run-1"),
    )


def _ctx() -> EvaluatorContext:
    return EvaluatorContext(workspace_id="ws-1", posture="production", security_level="trusted")


def _meta() -> EvaluatorMetadata:
    return EvaluatorMetadata(
        metadata_extensions={
            "governance_contract": {},
            "security_contract": {},
            "federation_contract": {},
            "compatibility_contract": {},
        },
        provenance_metadata={"source_type": "workspace"},
    )


def test_precedence_security_block_dominates_federation_block() -> None:
    engine = PrecedenceArbitrationEngine()
    signals = (
        EvaluatorSignal("security", diagnostics=(_diag("X7S10", EvaluatorSeverity.BLOCK, "security"),)),
        EvaluatorSignal("federation", diagnostics=(_diag("X7F10", EvaluatorSeverity.BLOCK, "federation"),)),
    )
    result = engine.arbitrate(signals=signals, metadata=_meta(), context=_ctx())

    assert result.terminal_state == PrecedenceResultState.DOMINANT
    assert result.authoritative_outcome is not None
    assert result.authoritative_outcome.evaluator_name.startswith("security")


def test_precedence_suppressed_ambiguous_not_in_authoritative_payload() -> None:
    engine = PrecedenceArbitrationEngine()
    signals = (
        EvaluatorSignal("governance", diagnostics=()),
        EvaluatorSignal("security", diagnostics=()),
        EvaluatorSignal("federation", diagnostics=()),
    )
    result = engine.arbitrate(signals=signals, metadata=_meta(), context=_ctx())

    if result.behavioural_matrix_input.mode == "authoritative":
        payload = dict(result.behavioural_matrix_input.authoritative_outcome or {})
        assert "suppressed" not in payload
        assert "ambiguous" not in payload
