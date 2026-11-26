"""X.8.2.I — RuntimeRegistryHub evaluator integration tests."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

import pytest

from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry
from chorais.scena.execution_envelope import RuntimeBindingContext, build_scena_execution_envelope
from chorais.scena.ingestion import GovernanceContext, create_scena
from chorais.scena.persistence import InMemoryScenaPersistenceStore, RetrievalGovernanceContext, load_scena, persist_scena_artifact
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig, ScenaStoredArtifact


class _StubProvider:
    def invoke(self, request: Any, context: Any) -> dict[str, Any]:
        del request
        del context
        return {"output": "ok"}


class _StubPipe:
    def __call__(self, input: Any, *, context: Any = None) -> Any:
        del context
        return input


def _base_metadata(*, workspace_id: str = "ws-1") -> dict[str, Any]:
    return {
        "governance_contract": {
            "risk_class": "medium",
            "impact_class": "medium",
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
            "allowed_assets": [],
            "allowed_scena_states": ["PENDING", "ACTIVE", "FAILED", "GREEN_END", "ARCHIVED", "PURGED"],
            "allowed_ingestion_sources": ["workspace", "stdlib", "plugin", "runtime", "distributed"],
            "workspace_id": workspace_id,
            "allow_cross_workspace": False,
            "retention_policy": {"allow_archive": True, "allow_purge": True},
            "allow_replay": True,
        },
        "security_contract": {
            "trust_level": "trusted",
            "asset_trust_levels": {},
            "workspace_id": workspace_id,
            "provenance_trust_minimum": "authorized",
            "immutable_subject": True,
            "allow_promotion": True,
            "allow_retrieval": True,
            "allow_replay": True,
            "allow_cross_workspace": False,
            "allow_remote_execution": False,
            "allowed_postures": ["open", "restricted", "hardened", "isolated", "audit", "production"],
        },
        "provenance_contract": {
            "source_type": "workspace",
            "source_id": f"workspace:{workspace_id}",
            "workspace_id": workspace_id,
            "trust_level": "trusted",
        },
        "federation_contract": {
            "allowed_execution_locations": ["local", "remote"],
            "federated_trust_level": "authorized",
            "federated_precedence_rules": {"allow_remote_outrank_local": False},
            "federated_workspace_boundaries": {
                "allow_cross_workspace_execution": False,
                "allow_cross_workspace_replay": False,
            },
            "federated_ingestion_permissions": {"allow_remote_ingestion": False},
            "federated_materialization_permissions": {
                "allow_remote_materialization": False,
                "allow_remote_promotion": False,
                "allow_remote_retrieval": False,
            },
            "federated_replay_permissions": {
                "allow_remote_replay": False,
                "allow_cross_node_replay": False,
                "disallowed_postures": [],
            },
            "federated_provenance_chain": [f"workspace:{workspace_id}"],
            "federated_routing_hints": {"preferred_node": "local"},
        },
        "precedence_contract": {
            "source_type_priority": {
                "workspace": 0,
                "stdlib": 1,
                "plugin": 2,
                "remote": 3,
            },
            "rank_bounds": {"min": 0, "max": 1024},
            "federated_precedence_rules": {"allow_remote_override": False},
            "conflict_resolution_strategy": "deterministic_tiebreak",
            "allow_cross_workspace": False,
            "overlay_depth": 0,
        },
        "scena_lifecycle_contract": {
            "state": "ACTIVE",
            "storage_tier": "HOT",
        },
    }


def _hub_with_provider(*, metadata: dict[str, Any] | None = None) -> RuntimeRegistryHub:
    providers = ProviderRegistry()
    providers.register("openai", _StubProvider(), metadata_extensions=metadata or _base_metadata(), identity_version="1.0")
    return RuntimeRegistryHub(
        providers=providers,
        memory=MemoryRegistry(),
        safety=SafetyRegistry(),
    )


def test_registry_resolution_runs_canonical_evaluator_pipeline() -> None:
    hub = _hub_with_provider()

    _ = hub.get_entry("providers", "openai")

    trace = hub.evaluator_traces.get("registry_entry_resolution")
    assert isinstance(trace, dict)
    assert trace["executed_evaluators"] == [
        "governance",
        "security",
        "precedence",
        "federation",
        "compatibility",
        "replay_sealing",
    ]
    assert any(
        item.get("details", {}).get("invocation_context") == "registry_entry_resolution"
        for item in hub.boundary_diagnostics
    )


def test_registry_resolution_blocks_when_governance_contract_disallows_operation() -> None:
    metadata = _base_metadata()
    metadata["security_contract"] = {
        **metadata["security_contract"],
        "trust_level": "guest",
    }
    hub = _hub_with_provider(metadata=metadata)

    with pytest.raises(RuntimeRegistryHub.EvaluatorPipelineBlockedError):
        hub.get_entry("providers", "openai")


def test_scena_creation_calls_hub_evaluator_integration() -> None:
    hub = _hub_with_provider()
    created: list[str] = []

    context = GovernanceContext(
        register_scena=lambda run_id, cfg, caps, metadata, boundary, source: created.append(run_id),
        source_type="runtime",
        source_id="runtime",
        source_uri="runtime://create",
        trust_level="authorized",
        posture="open",
        allow_scena_creation=True,
        registry_hub=hub,
    )

    run_id = create_scena(
        "assembly.alpha",
        {"temperature": 0.1},
        owner="owner",
        workspace_id="ws-1",
        version="1.0",
        governance_context=context,
    )

    assert run_id in created
    trace = hub.evaluator_traces.get("scena_creation")
    assert isinstance(trace, dict)
    assert trace["executed_evaluators"] == [
        "governance",
        "security",
        "compatibility",
        "replay_sealing",
    ]


def test_persistence_retrieval_calls_hub_evaluator_integration() -> None:
    hub = _hub_with_provider()
    store = InMemoryScenaPersistenceStore()

    config = ScenaConfig(
        run_id="run-x82i-1",
        assembly_id="asm.integration",
        parameters_hash="sha256:abc",
        created_at=datetime(2026, 4, 15, 12, 0, tzinfo=timezone.utc),
        owner="tester",
        version="1.0.0",
        posture="production",
    )
    artifact = ScenaStoredArtifact(
        config=config,
        capabilities=ScenaCapabilityContract(),
        metadata_extensions=_base_metadata(),
    )

    ctx = RetrievalGovernanceContext(
        workspace_id="ws-1",
        posture="production",
        trust_level="trusted",
        registry_hub=hub,
    )
    persist_scena_artifact(artifact, store, run_id=config.run_id, governance_context=ctx)
    loaded = load_scena(config.run_id, store, governance_context=ctx)

    assert loaded.run_id == config.run_id
    assert "scena_persistence_retrieval" in hub.evaluator_traces


def test_execution_envelope_calls_hub_evaluator_integration() -> None:
    hub = (
        RuntimeRegistryHubBuilder()
        .with_provider("openai", _StubProvider(), identity_version="1.0")
        .with_persona("analyst@1.0", {"name": "analyst"})
        .with_pipe("sanitize", _StubPipe(), identity_version="1.0")
        .with_scena_entry(
            "run-x82i-env",
            ScenaConfig(
                run_id="run-x82i-env",
                assembly_id="asm.execution",
                parameters_hash="sha256:xyz",
                created_at=datetime(2026, 4, 15, 12, 0, tzinfo=timezone.utc),
                owner="tester",
                version="1.0.0",
                posture="production",
            ),
            capabilities=ScenaCapabilityContract(
                required_providers=frozenset({"openai"}),
                required_personas=frozenset({"analyst@1.0"}),
                required_pipes=frozenset({"sanitize"}),
                supports_streaming=True,
            ),
            metadata_extensions=_base_metadata(),
        )
        .build()
    )

    envelope = build_scena_execution_envelope(
        "run-x82i-env",
        binding_context=RuntimeBindingContext(
            hub=hub,
            workspace_id="ws-1",
            posture="production",
            security_level="trusted",
            parameters={"temperature": 0.2},
            environment={"network": True},
        ),
    )

    assert envelope.run_id == "run-x82i-env"
    assert envelope.envelope_hash
    assert envelope.sealing is not None
    assert envelope.sealing.envelope_hash == envelope.envelope_hash
    assert "posture" in envelope.runtime_metadata
    assert len(envelope.evaluator_results) == 6
    assert [result.evaluator_name for result in envelope.evaluator_results] == [
        "governance",
        "security",
        "precedence",
        "federation",
        "compatibility",
        "replay_sealing",
    ]
    trace = hub.evaluator_traces.get("scena_execution_envelope")
    assert isinstance(trace, dict)
    assert trace["executed_evaluators"] == [
        "governance",
        "security",
        "precedence",
        "federation",
        "compatibility",
        "replay_sealing",
    ]
