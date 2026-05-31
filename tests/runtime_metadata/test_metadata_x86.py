from __future__ import annotations

from chorais.execution import EvaluatorContext, EvaluatorMetadata, PrecedenceArbitrationEngine, PrecedenceResultState


def _ctx() -> EvaluatorContext:
    return EvaluatorContext(workspace_id="ws-1", posture="production", security_level="trusted")


def test_metadata_source_order_workspace_over_remote() -> None:
    engine = PrecedenceArbitrationEngine()
    metadata = EvaluatorMetadata(
        metadata_extensions={
            "governance_contract": {"operation": "scena_execution", "source_type": "remote"},
            "security_contract": {"operation": "registry_resolution", "source_type": "workspace"},
            "federation_contract": {},
            "compatibility_contract": {},
        },
        provenance_metadata={"source_type": "workspace"},
    )
    result = engine.arbitrate(signals=(), metadata=metadata, context=_ctx())
    assert result.metadata_normalization["resolved"]["operation"] == "registry_resolution"


def test_metadata_ambiguous_conflict_triggers_escalation_surface() -> None:
    engine = PrecedenceArbitrationEngine()
    metadata = EvaluatorMetadata(
        metadata_extensions={
            "governance_contract": {"allow_replay": True, "source_type": "workspace"},
            "security_contract": {"allow_replay": False, "source_type": "workspace"},
            "federation_contract": {},
            "compatibility_contract": {},
        },
        provenance_metadata={"source_type": "workspace"},
    )
    result = engine.arbitrate(signals=(), metadata=metadata, context=_ctx())

    assert result.terminal_state == PrecedenceResultState.ESCALATE
    assert "allow_replay" in result.metadata_normalization["suppressed_keys"]
    assert "allow_replay" in result.metadata_normalization["ambiguous_keys"]
