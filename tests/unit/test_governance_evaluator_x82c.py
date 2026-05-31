"""X.8.2.C — Governance evaluator canonicalization tests."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

import pytest

from chorais.execution.evaluators.contract import (
    EvaluatorContext,
    EvaluatorMetadata,
    EvaluatorResult,
)
from chorais.execution.evaluators.governance import GovernanceEvaluator
from chorais.execution.evaluators.pipeline import (
    EvaluatorInvocationContext,
    run_evaluator_pipeline,
)


def _governance_contract(**overrides: Any) -> dict[str, Any]:
    base = {
        "allowed_operations": [
            "registry_resolution",
            "scena_creation",
            "scena_ingestion",
            "scena_materialization",
            "scena_persistence",
            "scena_retrieval",
            "scena_execution",
            "scena_replay",
            "scena_archive",
            "scena_purge",
        ],
        "allowed_registry_categories": ["providers", "personas", "pipes", "scenas"],
        "allowed_assets": ["openai", "analyst@1.0", "sanitize", "run-1"],
        "allowed_scena_states": ["PENDING", "ACTIVE", "GREEN_END", "FAILED", "ARCHIVED"],
        "allowed_ingestion_sources": ["workspace", "stdlib", "plugin", "runtime"],
        "workspace_id": "ws-1",
        "allow_cross_workspace": False,
        "retention_policy": {"allow_archive": True, "allow_purge": False},
        "allow_replay": True,
        "operation": "registry_resolution",
        "category": "scenas",
    }
    base.update(overrides)
    return base


def _metadata(
    *,
    governance: dict[str, Any] | None = None,
    lifecycle: dict[str, Any] | None = None,
    provenance: dict[str, Any] | None = None,
) -> EvaluatorMetadata:
    return EvaluatorMetadata(
        metadata_extensions={"governance_contract": governance or _governance_contract()},
        lifecycle_metadata=lifecycle or {"state": "ACTIVE"},
        provenance_metadata=provenance
        or {"source_type": "workspace", "source_id": "ws", "workspace_id": "ws-1"},
    )


def _context(*, posture: str = "production", workspace_id: str = "ws-1") -> EvaluatorContext:
    return EvaluatorContext(
        workspace_id=workspace_id,
        posture=posture,
        security_level="authorized",
        timestamp=datetime(2026, 4, 15, 12, 0, tzinfo=timezone.utc),
    )


def _subject(
    *,
    operation: str = "registry_resolution",
    category: str = "scenas",
    name: str = "run-1",
) -> dict[str, Any]:
    return {"id": name, "name": name, "operation": operation, "category": category}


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


def test_missing_governance_contract_blocks() -> None:
    evaluator = GovernanceEvaluator()
    metadata = EvaluatorMetadata()
    result = evaluator.evaluate(subject=_subject(), metadata=metadata, context=_context())
    assert result.allowed is False
    assert any(d.code == "X7G01" for d in result.diagnostics)


def test_malformed_governance_contract_blocks_with_error() -> None:
    evaluator = GovernanceEvaluator()
    metadata = _metadata(governance={"workspace_id": "ws-1"})
    result = evaluator.evaluate(subject=_subject(), metadata=metadata, context=_context())
    assert result.allowed is False
    assert any(d.code == "X7G02" for d in result.diagnostics)


def test_posture_enforcement_blocks_disallowed_operation() -> None:
    evaluator = GovernanceEvaluator()
    metadata = _metadata(governance=_governance_contract(operation="scena_creation"))
    result = evaluator.evaluate(
        subject=_subject(operation="scena_creation"),
        metadata=metadata,
        context=_context(posture="locked"),
    )
    assert result.allowed is False
    assert any(d.code == "X7G10" for d in result.diagnostics)


def test_operation_allowlist_enforced() -> None:
    evaluator = GovernanceEvaluator()
    governance = _governance_contract(allowed_operations=["registry_resolution"])
    result = evaluator.evaluate(
        subject=_subject(operation="scena_execution"),
        metadata=_metadata(governance=governance),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7G11" for d in result.diagnostics)


def test_category_allowlist_enforced() -> None:
    evaluator = GovernanceEvaluator()
    governance = _governance_contract(allowed_registry_categories=["providers"])
    result = evaluator.evaluate(
        subject=_subject(category="scenas"),
        metadata=_metadata(governance=governance),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7G12" for d in result.diagnostics)


def test_asset_allowlist_enforced() -> None:
    evaluator = GovernanceEvaluator()
    governance = _governance_contract(allowed_assets=["allowed-asset"])
    result = evaluator.evaluate(
        subject=_subject(name="forbidden"),
        metadata=_metadata(governance=governance),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7G13" for d in result.diagnostics)


def test_workspace_boundary_enforced() -> None:
    evaluator = GovernanceEvaluator()
    result = evaluator.evaluate(
        subject=_subject(),
        metadata=_metadata(governance=_governance_contract(workspace_id="ws-other")),
        context=_context(workspace_id="ws-1"),
    )
    assert result.allowed is False
    assert any(d.code == "X7G20" for d in result.diagnostics)


def test_lifecycle_state_enforced() -> None:
    evaluator = GovernanceEvaluator()
    governance = _governance_contract(allowed_scena_states=["ACTIVE"])
    result = evaluator.evaluate(
        subject=_subject(),
        metadata=_metadata(governance=governance, lifecycle={"state": "ARCHIVED"}),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7G30" for d in result.diagnostics)


def test_retention_archive_rule_enforced() -> None:
    evaluator = GovernanceEvaluator()
    governance = _governance_contract(
        operation="scena_archive",
        retention_policy={"allow_archive": False, "allow_purge": False},
    )
    result = evaluator.evaluate(
        subject=_subject(operation="scena_archive"),
        metadata=_metadata(governance=governance),
        context=_context(posture="production"),
    )
    assert result.allowed is False
    assert any(d.code == "X7G40" for d in result.diagnostics)


def test_retention_purge_rule_enforced() -> None:
    evaluator = GovernanceEvaluator()
    governance = _governance_contract(
        operation="scena_purge",
        retention_policy={"allow_archive": True, "allow_purge": False},
    )
    result = evaluator.evaluate(
        subject=_subject(operation="scena_purge"),
        metadata=_metadata(governance=governance),
        context=_context(posture="open"),
    )
    assert result.allowed is False
    assert any(d.code == "X7G41" for d in result.diagnostics)


def test_replay_rule_enforced() -> None:
    evaluator = GovernanceEvaluator()
    governance = _governance_contract(operation="scena_replay", allow_replay=False)
    result = evaluator.evaluate(
        subject=_subject(operation="scena_replay"),
        metadata=_metadata(governance=governance),
        context=_context(posture="audit"),
    )
    assert result.allowed is False
    assert any(d.code == "X7G42" for d in result.diagnostics)


def test_ingestion_source_rule_enforced() -> None:
    evaluator = GovernanceEvaluator()
    governance = _governance_contract(operation="scena_ingestion", allowed_ingestion_sources=["workspace"])
    result = evaluator.evaluate(
        subject=_subject(operation="scena_ingestion"),
        metadata=_metadata(
            governance=governance,
            provenance={"source_type": "plugin", "source_id": "plugin-1", "workspace_id": "ws-1"},
        ),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7G50" for d in result.diagnostics)


def test_provenance_malformed_blocks() -> None:
    evaluator = GovernanceEvaluator()
    result = evaluator.evaluate(
        subject=_subject(),
        metadata=_metadata(provenance={"source_type": "workspace"}),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7G61" for d in result.diagnostics)


def test_determinism_same_inputs_same_hash() -> None:
    evaluator = GovernanceEvaluator()
    subject = _subject(operation="scena_execution")
    metadata = _metadata(governance=_governance_contract(operation="scena_execution"))
    context = _context(posture="production")
    r1 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    r2 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    assert r1.canonical_hash() == r2.canonical_hash()


def test_pipeline_integration_governance_runs_first_and_blocks() -> None:
    calls: list[str] = []
    gov = GovernanceEvaluator()
    sec = _PassthroughEvaluator("security", calls)
    comp = _PassthroughEvaluator("compatibility", calls)
    replay = _PassthroughEvaluator("replay_sealing", calls)

    governance = _governance_contract(operation="scena_creation", allowed_operations=["registry_resolution"])
    result, trace = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.SCENA_CREATION,
        evaluators=(gov, sec, comp, replay),
        subject=_subject(operation="scena_creation"),
        metadata=_metadata(governance=governance),
        context=_context(posture="production"),
    )

    assert result.allowed is False
    assert trace.executed_evaluators == ("governance",)
    assert calls == []
