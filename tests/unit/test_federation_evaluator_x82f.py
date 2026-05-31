"""X.8.2.F — Federation evaluator canonicalization tests."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from chorais.execution.evaluators.contract import (
    EvaluatorContext,
    EvaluatorMetadata,
    EvaluatorResult,
)
from chorais.execution.evaluators.federation import FederationEvaluator
from chorais.execution.evaluators.pipeline import (
    EvaluatorInvocationContext,
    run_evaluator_pipeline,
)


def _federation_contract(**overrides: Any) -> dict[str, Any]:
    base = {
        "allowed_execution_locations": ["local", "remote"],
        "federated_trust_level": "authorized",
        "federated_precedence_rules": {
            "allow_remote_outrank_local": False,
        },
        "federated_workspace_boundaries": {
            "allow_cross_workspace_execution": False,
            "allow_cross_workspace_replay": False,
        },
        "federated_ingestion_permissions": {
            "allow_remote_ingestion": False,
        },
        "federated_materialization_permissions": {
            "allow_remote_materialization": False,
            "allow_remote_promotion": False,
            "allow_remote_retrieval": False,
        },
        "federated_replay_permissions": {
            "allow_remote_replay": False,
            "allow_cross_node_replay": False,
            "disallowed_postures": ["isolated"],
        },
        "federated_provenance_chain": ["workspace:ws-1", "node:local"],
        "federated_routing_hints": {
            "preferred_node": "node-a",
        },
    }
    base.update(overrides)
    return base


def _metadata(
    *,
    federation: dict[str, Any] | None = None,
    provenance: dict[str, Any] | None = None,
    workspace: dict[str, Any] | None = None,
) -> EvaluatorMetadata:
    return EvaluatorMetadata(
        metadata_extensions={"federation_contract": federation or _federation_contract()},
        provenance_metadata=provenance
        or {
            "source_type": "workspace",
            "source_id": "ws",
            "workspace_id": "ws-1",
            "trust_level": "trusted",
        },
        workspace_metadata=workspace or {},
    )


def _context(*, posture: str = "production", workspace_id: str = "ws-1") -> EvaluatorContext:
    return EvaluatorContext(
        workspace_id=workspace_id,
        posture=posture,
        security_level="trusted",
        timestamp=datetime(2026, 4, 15, 17, 0, tzinfo=timezone.utc),
    )


def _subject(
    *,
    operation: str = "scena_execution",
    locality: str = "local",
    workspace_id: str = "ws-1",
    remote_workspace_id: str = "ws-1",
    selected_source: str = "workspace",
    has_local_candidate: bool = True,
) -> dict[str, Any]:
    subject = {
        "id": "run-1",
        "name": "run-1",
        "category": "scenas",
        "operation": operation,
        "workspace_id": workspace_id,
        "asset_workspace_id": workspace_id,
        "execution_location": locality,
        "selected_candidate": {
            "name": "selected",
            "source_type": selected_source,
        },
        "has_local_candidate": has_local_candidate,
    }
    if locality == "remote":
        subject["remote_execution"] = True
        subject["remote_node"] = {
            "node_id": "node-b",
            "workspace_id": remote_workspace_id,
            "trust_level": "trusted",
        }
        subject["remote_workspace_id"] = remote_workspace_id
        subject["remote_node_id"] = "node-b"
    return subject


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


def test_missing_federation_contract_blocks() -> None:
    evaluator = FederationEvaluator()
    result = evaluator.evaluate(subject=_subject(), metadata=EvaluatorMetadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7F01" for d in result.diagnostics)


def test_malformed_federation_contract_blocks() -> None:
    evaluator = FederationEvaluator()
    result = evaluator.evaluate(subject=_subject(), metadata=_metadata(federation={"federated_trust_level": "trusted"}), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7F02" for d in result.diagnostics)


def test_require_local_blocks_remote_execution() -> None:
    evaluator = FederationEvaluator()
    contract = _federation_contract(require_local_execution=True)
    result = evaluator.evaluate(
        subject=_subject(locality="remote"),
        metadata=_metadata(federation=contract),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7F10" for d in result.diagnostics)


def test_require_remote_blocks_local_execution() -> None:
    evaluator = FederationEvaluator()
    contract = _federation_contract(require_remote_execution=True)
    result = evaluator.evaluate(
        subject=_subject(locality="local"),
        metadata=_metadata(federation=contract),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7F11" for d in result.diagnostics)


def test_remote_forbidden_blocks_remote_execution() -> None:
    evaluator = FederationEvaluator()
    contract = _federation_contract(forbid_remote_execution=True)
    result = evaluator.evaluate(
        subject=_subject(locality="remote"),
        metadata=_metadata(federation=contract),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7F12" for d in result.diagnostics)


def test_remote_node_trust_too_low_blocks() -> None:
    evaluator = FederationEvaluator()
    subject = _subject(locality="remote")
    subject["remote_node"]["trust_level"] = "guest"
    contract = _federation_contract(federated_trust_level="trusted")
    result = evaluator.evaluate(subject=subject, metadata=_metadata(federation=contract), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7F21" for d in result.diagnostics)


def test_cross_workspace_execution_blocks() -> None:
    evaluator = FederationEvaluator()
    result = evaluator.evaluate(
        subject=_subject(locality="remote", workspace_id="ws-1", remote_workspace_id="ws-2"),
        metadata=_metadata(),
        context=_context(workspace_id="ws-1"),
    )
    assert result.allowed is False
    assert any(d.code == "X7F32" for d in result.diagnostics)


def test_remote_outrank_local_blocked() -> None:
    evaluator = FederationEvaluator()
    result = evaluator.evaluate(
        subject=_subject(locality="remote", selected_source="remote", has_local_candidate=True),
        metadata=_metadata(),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7F40" for d in result.diagnostics)


def test_ambiguous_federated_precedence_blocks() -> None:
    evaluator = FederationEvaluator()
    subject = _subject(locality="local")
    subject["federated_precedence_ambiguous"] = True
    result = evaluator.evaluate(subject=subject, metadata=_metadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7F41" for d in result.diagnostics)


def test_remote_ingestion_disallowed_blocks() -> None:
    evaluator = FederationEvaluator()
    result = evaluator.evaluate(
        subject=_subject(operation="scena_ingestion", locality="remote"),
        metadata=_metadata(),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7F50" for d in result.diagnostics)


def test_remote_materialization_disallowed_blocks() -> None:
    evaluator = FederationEvaluator()
    result = evaluator.evaluate(
        subject=_subject(operation="scena_materialization", locality="remote"),
        metadata=_metadata(),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7F51" for d in result.diagnostics)


def test_remote_promotion_disallowed_blocks() -> None:
    evaluator = FederationEvaluator()
    result = evaluator.evaluate(
        subject=_subject(operation="scena_promotion", locality="remote"),
        metadata=_metadata(),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7F52" for d in result.diagnostics)


def test_remote_retrieval_disallowed_blocks() -> None:
    evaluator = FederationEvaluator()
    result = evaluator.evaluate(
        subject=_subject(operation="scena_retrieval", locality="remote"),
        metadata=_metadata(),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7F53" for d in result.diagnostics)


def test_remote_replay_disallowed_blocks() -> None:
    evaluator = FederationEvaluator()
    subject = _subject(operation="scena_replay", locality="remote")
    subject["cross_node_replay"] = True
    result = evaluator.evaluate(subject=subject, metadata=_metadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7F60" for d in result.diagnostics)


def test_replay_disallowed_in_posture_blocks() -> None:
    evaluator = FederationEvaluator()
    contract = _federation_contract(
        federated_replay_permissions={
            "allow_remote_replay": True,
            "allow_cross_node_replay": True,
            "disallowed_postures": ["production"],
        }
    )
    subject = _subject(operation="scena_replay", locality="local")
    subject["cross_node_replay"] = False
    result = evaluator.evaluate(subject=subject, metadata=_metadata(federation=contract), context=_context(posture="production"))
    assert result.allowed is False
    assert any(d.code == "X7F63" for d in result.diagnostics)


def test_routing_hint_info_emitted_when_hint_ignored() -> None:
    evaluator = FederationEvaluator()
    contract = _federation_contract(
        federated_precedence_rules={"allow_remote_outrank_local": True},
        federated_ingestion_permissions={"allow_remote_ingestion": True},
        federated_materialization_permissions={"allow_remote_materialization": True, "allow_remote_promotion": True, "allow_remote_retrieval": True},
        federated_replay_permissions={"allow_remote_replay": True, "allow_cross_node_replay": True, "disallowed_postures": []},
        federated_workspace_boundaries={"allow_cross_workspace_execution": True, "allow_cross_workspace_replay": True},
        federated_routing_hints={"preferred_node": "node-a"},
    )
    subject = _subject(locality="remote", selected_source="remote", has_local_candidate=False)
    result = evaluator.evaluate(subject=subject, metadata=_metadata(federation=contract), context=_context())
    assert result.allowed is True
    assert any(d.code == "X7F80" for d in result.diagnostics)
    assert any(d.code == "X7F90" for d in result.diagnostics)


def test_determinism_same_inputs_same_hash() -> None:
    evaluator = FederationEvaluator()
    contract = _federation_contract(
        federated_precedence_rules={"allow_remote_outrank_local": True},
        federated_ingestion_permissions={"allow_remote_ingestion": True},
        federated_materialization_permissions={"allow_remote_materialization": True, "allow_remote_promotion": True, "allow_remote_retrieval": True},
        federated_replay_permissions={"allow_remote_replay": True, "allow_cross_node_replay": True, "disallowed_postures": []},
        federated_workspace_boundaries={"allow_cross_workspace_execution": True, "allow_cross_workspace_replay": True},
    )
    subject = _subject(locality="remote", selected_source="remote", has_local_candidate=False)
    metadata = _metadata(federation=contract)
    context = _context()
    r1 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    r2 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    assert r1.canonical_hash() == r2.canonical_hash()


def test_pipeline_integration_federation_runs_fourth_and_blocks() -> None:
    calls: list[str] = []

    class _GovernancePass:
        evaluator_name = "governance"

        def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
            del subject
            del metadata
            del context
            calls.append("governance")
            return EvaluatorResult(allowed=True)

    class _SecurityPass:
        evaluator_name = "security"

        def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
            del subject
            del metadata
            del context
            calls.append("security")
            return EvaluatorResult(allowed=True)

    class _PrecedencePass:
        evaluator_name = "precedence"

        def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
            del metadata
            del context
            calls.append("precedence")
            transformed = dict(subject)
            transformed["selected_candidate"] = {"source_type": "remote"}
            transformed["has_local_candidate"] = True
            transformed["execution_location"] = "remote"
            transformed["remote_execution"] = True
            transformed["remote_node"] = {
                "node_id": "node-z",
                "workspace_id": "ws-2",
                "trust_level": "trusted",
            }
            transformed["remote_workspace_id"] = "ws-2"
            return EvaluatorResult(allowed=True, transformed_subject=transformed)

    fed = FederationEvaluator()
    comp = _PassthroughEvaluator("compatibility", calls)
    replay = _PassthroughEvaluator("replay_sealing", calls)

    result, trace = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.SCENA_EXECUTION_ENVELOPE,
        evaluators=(_GovernancePass(), _SecurityPass(), _PrecedencePass(), fed, comp, replay),
        subject=_subject(locality="local"),
        metadata=_metadata(),
        context=_context(),
    )

    assert result.allowed is False
    assert trace.executed_evaluators == ("governance", "security", "precedence", "federation")
    assert calls == ["governance", "security", "precedence"]
