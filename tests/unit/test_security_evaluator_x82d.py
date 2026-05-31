"""X.8.2.D — Security evaluator canonicalization tests."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from chorais.execution.evaluators.contract import (
    EvaluatorContext,
    EvaluatorMetadata,
    EvaluatorResult,
)
from chorais.execution.evaluators.security import SecurityEvaluator
from chorais.execution.evaluators.pipeline import (
    EvaluatorInvocationContext,
    run_evaluator_pipeline,
)


def _security_contract(**overrides: Any) -> dict[str, Any]:
    base = {
        "trust_level": "trusted",
        "asset_trust_levels": {
            "openai": "trusted",
            "analyst@1.0": "trusted",
            "sanitize": "trusted",
            "run-1": "trusted",
        },
        "workspace_id": "ws-1",
        "provenance_trust_minimum": "authorized",
        "immutable_subject": True,
        "allow_promotion": True,
        "allow_retrieval": True,
        "allow_replay": True,
        "allow_cross_workspace": False,
        "allow_remote_execution": False,
        "allowed_postures": ["open", "restricted", "hardened", "isolated", "audit", "production"],
        "trusted_sources": ["workspace", "stdlib", "runtime", "plugin"],
        "allow_cold_promotion": False,
        "operation": "registry_resolution",
        "category": "scenas",
    }
    base.update(overrides)
    return base


def _metadata(
    *,
    security: dict[str, Any] | None = None,
    lifecycle: dict[str, Any] | None = None,
    provenance: dict[str, Any] | None = None,
) -> EvaluatorMetadata:
    return EvaluatorMetadata(
        metadata_extensions={"security_contract": security or _security_contract()},
        lifecycle_metadata=lifecycle or {"state": "ACTIVE", "storage_tier": "HOT"},
        provenance_metadata=provenance
        or {
            "source_type": "workspace",
            "source_id": "ws",
            "workspace_id": "ws-1",
            "trust_level": "trusted",
        },
    )


def _context(*, posture: str = "production", workspace_id: str = "ws-1") -> EvaluatorContext:
    return EvaluatorContext(
        workspace_id=workspace_id,
        posture=posture,
        security_level="authorized",
        timestamp=datetime(2026, 4, 15, 13, 0, tzinfo=timezone.utc),
    )


def _subject(
    *,
    operation: str = "registry_resolution",
    category: str = "scenas",
    name: str = "run-1",
    remote_execution: bool = False,
    workspace_id: str = "ws-1",
) -> dict[str, Any]:
    return {
        "id": name,
        "name": name,
        "operation": operation,
        "category": category,
        "assets": ["openai", "analyst@1.0", "sanitize", name],
        "remote_execution": remote_execution,
        "workspace_id": workspace_id,
    }


class _PassthroughEvaluator:
    def __init__(self, name: str, calls: list[str]) -> None:
        self.evaluator_name = name
        self._calls = calls

    def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
        del subject
        del metadata
        del context
        self._calls.append(self.evaluator_name)
        return EvaluatorResult(allowed=True)


def test_missing_security_contract_blocks() -> None:
    evaluator = SecurityEvaluator()
    result = evaluator.evaluate(subject=_subject(), metadata=EvaluatorMetadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7S01" for d in result.diagnostics)


def test_authoritative_security_posture_untrusted_blocks() -> None:
    evaluator = SecurityEvaluator()
    metadata = _metadata()
    metadata = EvaluatorMetadata(
        metadata_extensions={
            **dict(metadata.metadata_extensions),
            "authoritative_security_posture": {
                "security_level": "untrusted",
                "loader_trust": 0,
                "provider_trust": 0,
                "persona_trust": 0,
                "pipe_trust": 0,
            },
        },
        capability_contracts=dict(metadata.capability_contracts),
        lifecycle_metadata=dict(metadata.lifecycle_metadata),
        provenance_metadata=dict(metadata.provenance_metadata),
        posture_metadata=dict(metadata.posture_metadata),
        workspace_metadata=dict(metadata.workspace_metadata),
    )
    result = evaluator.evaluate(subject=_subject(), metadata=metadata, context=_context())
    assert result.allowed is False
    assert any(d.code == "X7S06" for d in result.diagnostics)


def test_authoritative_security_posture_non_monotonic_blocks() -> None:
    evaluator = SecurityEvaluator()
    metadata = _metadata()
    metadata = EvaluatorMetadata(
        metadata_extensions={
            **dict(metadata.metadata_extensions),
            "authoritative_security_posture": {
                "security_level": "trusted",
                "loader_trust": 1,
                "provider_trust": 2,
                "persona_trust": 2,
                "pipe_trust": 1,
            },
        },
        capability_contracts=dict(metadata.capability_contracts),
        lifecycle_metadata=dict(metadata.lifecycle_metadata),
        provenance_metadata=dict(metadata.provenance_metadata),
        posture_metadata=dict(metadata.posture_metadata),
        workspace_metadata=dict(metadata.workspace_metadata),
    )
    result = evaluator.evaluate(subject=_subject(), metadata=metadata, context=_context())
    assert result.allowed is False
    assert any(d.code == "X7S08" for d in result.diagnostics)


def test_malformed_security_contract_blocks_with_error() -> None:
    evaluator = SecurityEvaluator()
    result = evaluator.evaluate(
        subject=_subject(),
        metadata=_metadata(security={"workspace_id": "ws-1"}),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7S02" for d in result.diagnostics)


def test_posture_operation_gate_blocks() -> None:
    evaluator = SecurityEvaluator()
    result = evaluator.evaluate(
        subject=_subject(operation="scena_execution"),
        metadata=_metadata(security=_security_contract(operation="scena_execution")),
        context=_context(posture="audit"),
    )
    assert result.allowed is False
    assert any(d.code == "X7S10" for d in result.diagnostics)


def test_subject_trust_below_posture_minimum_blocks() -> None:
    evaluator = SecurityEvaluator()
    security = _security_contract(trust_level="authorized")
    result = evaluator.evaluate(
        subject=_subject(operation="scena_execution"),
        metadata=_metadata(security=security),
        context=_context(posture="production"),
    )
    assert result.allowed is False
    assert any(d.code == "X7S11" for d in result.diagnostics)


def test_asset_trust_below_minimum_blocks() -> None:
    evaluator = SecurityEvaluator()
    security = _security_contract(asset_trust_levels={"openai": "guest"})
    result = evaluator.evaluate(
        subject=_subject(operation="scena_execution"),
        metadata=_metadata(security=security),
        context=_context(posture="production"),
    )
    assert result.allowed is False
    assert any(d.code == "X7S12" for d in result.diagnostics)


def test_immutability_mutation_flag_blocks() -> None:
    evaluator = SecurityEvaluator()
    subject = _subject(operation="scena_execution")
    subject["mutated"] = True
    result = evaluator.evaluate(subject=subject, metadata=_metadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7S20" for d in result.diagnostics)


def test_immutability_hash_mismatch_blocks() -> None:
    evaluator = SecurityEvaluator()
    subject = _subject(operation="scena_execution")
    subject["subject_hash"] = "abc"
    subject["expected_subject_hash"] = "xyz"
    result = evaluator.evaluate(subject=subject, metadata=_metadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7S21" for d in result.diagnostics)


def test_cross_workspace_access_blocks() -> None:
    evaluator = SecurityEvaluator()
    result = evaluator.evaluate(
        subject=_subject(workspace_id="ws-other"),
        metadata=_metadata(security=_security_contract(workspace_id="ws-other", allow_cross_workspace=False)),
        context=_context(workspace_id="ws-1"),
    )
    assert result.allowed is False
    assert any(d.code in {"X7S30", "X7S31"} for d in result.diagnostics)


def test_remote_execution_disallowed_blocks() -> None:
    evaluator = SecurityEvaluator()
    result = evaluator.evaluate(
        subject=_subject(operation="scena_execution", remote_execution=True),
        metadata=_metadata(security=_security_contract(allow_remote_execution=False, operation="scena_execution")),
        context=_context(posture="production"),
    )
    assert result.allowed is False
    assert any(d.code == "X7S40" for d in result.diagnostics)


def test_remote_required_but_absent_blocks() -> None:
    evaluator = SecurityEvaluator()
    security = _security_contract(operation="scena_execution", allow_remote_execution=True, require_remote_execution=True)
    result = evaluator.evaluate(
        subject=_subject(operation="scena_execution", remote_execution=False),
        metadata=_metadata(security=security),
        context=_context(posture="open"),
    )
    assert result.allowed is False
    assert any(d.code == "X7S41" for d in result.diagnostics)


def test_provenance_malformed_blocks() -> None:
    evaluator = SecurityEvaluator()
    result = evaluator.evaluate(
        subject=_subject(),
        metadata=_metadata(provenance={"source_type": "workspace"}),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7S51" for d in result.diagnostics)


def test_provenance_trust_too_low_blocks() -> None:
    evaluator = SecurityEvaluator()
    security = _security_contract(provenance_trust_minimum="trusted")
    result = evaluator.evaluate(
        subject=_subject(),
        metadata=_metadata(security=security, provenance={"source_type": "workspace", "source_id": "id", "trust_level": "guest"}),
        context=_context(posture="production"),
    )
    assert result.allowed is False
    assert any(d.code == "X7S53" for d in result.diagnostics)


def test_purged_state_blocks_access() -> None:
    evaluator = SecurityEvaluator()
    result = evaluator.evaluate(
        subject=_subject(operation="scena_retrieval"),
        metadata=_metadata(lifecycle={"state": "PURGED", "storage_tier": "COLD"}),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7S60" for d in result.diagnostics)


def test_archived_execution_blocked_in_production() -> None:
    evaluator = SecurityEvaluator()
    result = evaluator.evaluate(
        subject=_subject(operation="scena_execution"),
        metadata=_metadata(lifecycle={"state": "ARCHIVED", "storage_tier": "WARM"}),
        context=_context(posture="production"),
    )
    assert result.allowed is False
    assert any(d.code == "X7S61" for d in result.diagnostics)


def test_active_promotion_blocks() -> None:
    evaluator = SecurityEvaluator()
    result = evaluator.evaluate(
        subject=_subject(operation="scena_promotion"),
        metadata=_metadata(lifecycle={"state": "ACTIVE", "storage_tier": "HOT"}),
        context=_context(posture="open"),
    )
    assert result.allowed is False
    assert any(d.code == "X7S62" for d in result.diagnostics)


def test_retrieval_permission_blocks() -> None:
    evaluator = SecurityEvaluator()
    result = evaluator.evaluate(
        subject=_subject(operation="scena_retrieval"),
        metadata=_metadata(security=_security_contract(allow_retrieval=False, operation="scena_retrieval")),
        context=_context(posture="open"),
    )
    assert result.allowed is False
    assert any(d.code == "X7S63" for d in result.diagnostics)


def test_promotion_permission_blocks() -> None:
    evaluator = SecurityEvaluator()
    result = evaluator.evaluate(
        subject=_subject(operation="scena_promotion"),
        metadata=_metadata(security=_security_contract(allow_promotion=False, operation="scena_promotion"), lifecycle={"state": "ARCHIVED", "storage_tier": "WARM"}),
        context=_context(posture="open"),
    )
    assert result.allowed is False
    assert any(d.code == "X7S64" for d in result.diagnostics)


def test_replay_permission_blocks() -> None:
    evaluator = SecurityEvaluator()
    result = evaluator.evaluate(
        subject=_subject(operation="scena_replay"),
        metadata=_metadata(security=_security_contract(allow_replay=False, operation="scena_replay")),
        context=_context(posture="open"),
    )
    assert result.allowed is False
    assert any(d.code == "X7S65" for d in result.diagnostics)


def test_determinism_same_inputs_same_hash() -> None:
    evaluator = SecurityEvaluator()
    subject = _subject(operation="scena_execution")
    metadata = _metadata(security=_security_contract(operation="scena_execution", allow_remote_execution=False))
    context = _context(posture="production")
    r1 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    r2 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    assert r1.canonical_hash() == r2.canonical_hash()


def test_pipeline_integration_security_runs_second_and_blocks() -> None:
    calls: list[str] = []

    class _GovernancePass:
        evaluator_name = "governance"

        def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
            del subject
            del metadata
            del context
            calls.append("governance")
            return EvaluatorResult(allowed=True)

    sec = SecurityEvaluator()
    prec = _PassthroughEvaluator("precedence", calls)
    fed = _PassthroughEvaluator("federation", calls)
    comp = _PassthroughEvaluator("compatibility", calls)
    replay = _PassthroughEvaluator("replay_sealing", calls)

    security = _security_contract(
        operation="scena_execution",
        trust_level="authorized",  # too low for production
    )

    result, trace = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.SCENA_EXECUTION_ENVELOPE,
        evaluators=(_GovernancePass(), sec, prec, fed, comp, replay),
        subject=_subject(operation="scena_execution"),
        metadata=_metadata(security=security),
        context=_context(posture="production"),
    )

    assert result.allowed is False
    assert trace.executed_evaluators == ("governance", "security")
    assert calls == ["governance"]
