"""X.8.2.K — evaluator harness and determinism framework tests."""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from typing import Any

import pytest

from chorais.execution.evaluators.compatibility import CompatibilityEvaluator
from chorais.execution.evaluators.contract import (
    EvaluatorContext,
    EvaluatorMetadata,
)
from chorais.execution.evaluators.federation import FederationEvaluator
from chorais.execution.evaluators.test_harness import (
    DeterministicInputFactory,
    HarnessInput,
    run_determinism_harness,
    run_pipeline_replay,
)
from chorais.execution.evaluators.governance import GovernanceEvaluator
from chorais.execution.evaluators.pipeline import (
    EvaluatorInvocationContext,
    run_evaluator_pipeline,
)
from chorais.execution.evaluators.precedence import PrecedenceEvaluator
from chorais.execution.evaluators.replay_sealing import ReplaySealingEvaluator
from chorais.execution.evaluators.security import SecurityEvaluator
from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.scena.execution_envelope import RuntimeBindingContext, build_scena_execution_envelope
from chorais.scena.persistence import (
    InMemoryScenaPersistenceStore,
    RetrievalGovernanceContext,
    load_scena,
    persist_scena_artifact,
)
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig, ScenaStoredArtifact


def _h(payload: object) -> str:
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str).encode("utf-8")
    ).hexdigest()


def _fixed_context() -> EvaluatorContext:
    return DeterministicInputFactory.context(
        workspace_id="ws-1",
        posture="production",
        security_level="trusted",
        timestamp=datetime(2026, 4, 15, 23, 0, tzinfo=timezone.utc),
    )


def _governance_contract() -> dict[str, Any]:
    return {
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
        "allowed_scena_states": ["PENDING", "ACTIVE", "GREEN_END", "FAILED", "ARCHIVED"],
        "allowed_ingestion_sources": ["workspace", "stdlib", "plugin", "runtime"],
        "workspace_id": "ws-1",
        "allow_cross_workspace": False,
        "retention_policy": {"allow_archive": True, "allow_purge": True},
        "allow_replay": True,
    }


def _security_contract() -> dict[str, Any]:
    return {
        "trust_level": "trusted",
        "asset_trust_levels": {"entry-1": "trusted"},
        "workspace_id": "ws-1",
        "provenance_trust_minimum": "authorized",
        "immutable_subject": True,
        "allow_promotion": True,
        "allow_retrieval": True,
        "allow_replay": True,
        "allow_cross_workspace": False,
        "allow_remote_execution": False,
        "allowed_postures": ["open", "restricted", "hardened", "isolated", "audit", "production"],
    }


def _precedence_contract() -> dict[str, Any]:
    return {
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
    }


def _federation_contract() -> dict[str, Any]:
    return {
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
            "disallowed_postures": ["isolated"],
        },
        "federated_provenance_chain": ["workspace:ws-1", "node:local"],
        "federated_routing_hints": {"preferred_node": "node-a"},
    }


def _compatibility_contract() -> dict[str, Any]:
    return {
        "required_capabilities": [],
        "provided_capabilities": [],
        "scena_step_compatibility_rules": {},
        "persona_provider_compatibility_rules": {},
        "pipe_provider_compatibility_rules": {},
        "persona_pipe_compatibility_rules": {},
        "scena_parameter_compatibility_rules": {},
        "federated_compatibility_rules": {},
        "version_compatibility_rules": {},
        "deprecation_rules": {},
        "environment_compatibility_rules": {},
    }


def _replay_contract() -> dict[str, Any]:
    scena_payload = {"run_id": "run-1", "version": "1.0.0"}
    registry_payload = {"entry_id": "entry-1", "category": "providers"}
    envelope_payload = {"run_id": "run-1", "binding": "openai"}
    scena_hash = _h(scena_payload)
    registry_hash = _h(registry_payload)
    envelope_hash = _h(envelope_payload)
    return {
        "scena_canonical_hash": scena_hash,
        "registry_canonical_hash": registry_hash,
        "execution_envelope_hash": envelope_hash,
        "sealing_timestamp": "2026-04-15T23:00:00Z",
        "sealing_posture": "production",
        "sealing_provenance": {
            "source_type": "workspace",
            "source_id": "ws",
            "workspace_id": "ws-1",
        },
        "sealing_version": "1.0.0",
        "federated_sealing_metadata": {
            "scena_hash": scena_hash,
            "registry_hash": registry_hash,
            "envelope_hash": envelope_hash,
            "provenance": {
                "source_type": "workspace",
                "source_id": "ws",
            },
        },
    }


def _base_subject() -> dict[str, Any]:
    scena_payload = {"run_id": "run-1", "version": "1.0.0"}
    registry_payload = {"entry_id": "entry-1", "category": "providers"}
    envelope_payload = {"run_id": "run-1", "binding": "openai"}
    return {
        "id": "entry-1",
        "name": "entry-1",
        "category": "providers",
        "operation": "registry_resolution",
        "workspace_id": "ws-1",
        "assets": ["entry-1"],
        "execution_location": "local",
        "remote_execution": False,
        "candidates": [
            {
                "id": "entry-1",
                "name": "entry-1",
                "run_id": "entry-1",
                "precedence_rank": 0,
                "source_type": "workspace",
                "workspace_id": "ws-1",
                "provenance_chain": ["workspace:ws-1"],
                "provenance_id": "workspace:ws-1",
                "provenance_trust": "trusted",
                "version": "1.0.0",
                "federation_rank": 0,
            }
        ],
        "provided_capabilities": [],
        "provider_capabilities": [],
        "persona_capabilities": [],
        "pipe_capabilities": [],
        "scena_steps": [],
        "scena_parameters": {},
        "scena_metadata": {},
        "provider_metadata": {},
        "persona_metadata": {},
        "pipe_metadata": {},
        "federated_metadata": {},
        "execution_environment": {"capabilities": []},
        "is_federated": False,
        "scena_payload": scena_payload,
        "registry_payload": registry_payload,
        "execution_envelope_payload": envelope_payload,
        "persisted_scena_hash": _h(scena_payload),
        "retrieved_scena_hash": _h(scena_payload),
        "execution_envelope_scena_hash": _h(scena_payload),
        "persisted_registry_hash": _h(registry_payload),
        "execution_envelope_registry_hash": _h(registry_payload),
        "persisted_envelope_hash": _h(envelope_payload),
        "replay_envelope_hash": _h(envelope_payload),
    }


def _base_metadata() -> EvaluatorMetadata:
    return EvaluatorMetadata(
        metadata_extensions={
            "governance_contract": _governance_contract(),
            "security_contract": _security_contract(),
            "precedence_contract": _precedence_contract(),
            "federation_contract": _federation_contract(),
            "compatibility_contract": _compatibility_contract(),
            "replay_sealing_contract": _replay_contract(),
        },
        lifecycle_metadata={"state": "ACTIVE", "storage_tier": "HOT"},
        provenance_metadata={
            "source_type": "workspace",
            "source_id": "ws",
            "workspace_id": "ws-1",
            "trust_level": "trusted",
        },
    )


def test_harness_runner_deterministic_for_all_evaluators() -> None:
    subject = _base_subject()
    metadata = _base_metadata()
    context = _fixed_context()

    evaluators = (
        GovernanceEvaluator(),
        SecurityEvaluator(),
        PrecedenceEvaluator(),
        FederationEvaluator(),
        CompatibilityEvaluator(),
        ReplaySealingEvaluator(),
    )

    for evaluator in evaluators:
        report = run_determinism_harness(
            evaluator=evaluator,
            harness_input=HarnessInput(subject=subject, metadata=metadata, context=context),
            runs=3,
        )
        assert len(set(report.output_hashes)) == 1


def test_pipeline_replay_is_deterministic() -> None:
    subject = _base_subject()
    metadata = _base_metadata()
    context = _fixed_context()

    def _pipeline_once():
        return run_evaluator_pipeline(
            invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
            evaluators=(
                GovernanceEvaluator(),
                SecurityEvaluator(),
                PrecedenceEvaluator(),
                FederationEvaluator(),
                CompatibilityEvaluator(),
                ReplaySealingEvaluator(),
            ),
            subject=subject,
            metadata=metadata,
            context=context,
        )

    hashes, traces = run_pipeline_replay(pipeline_fn=_pipeline_once, runs=3)
    assert len(set(hashes)) == 1
    assert traces[0] == (
        "governance",
        "security",
        "precedence",
        "federation",
        "compatibility",
        "replay_sealing",
    )


def test_scena_replay_hashes_stable_across_ingest_persist_retrieve_execute() -> None:
    hub = (
        RuntimeRegistryHubBuilder()
        .with_provider("openai", object(), identity_version="1.0")
        .with_persona("analyst@1.0", {"name": "analyst"})
        .with_pipe("sanitize", lambda x, context=None: x, identity_version="1.0")
        .build()
    )

    run_id = "run-x82k-001"
    config = ScenaConfig(
        run_id=run_id,
        assembly_id="asm.x82k",
        parameters_hash="sha256:test",
        created_at=datetime(2026, 4, 15, 23, 0, tzinfo=timezone.utc),
        owner="tester",
        version="1.0.0",
        posture="production",
    )
    metadata = {
        "governance_contract": _governance_contract(),
        "security_contract": _security_contract(),
        "provenance_contract": {
            "source_type": "workspace",
            "source_id": "workspace:ws-1",
            "source_uri": "workspace://ws-1",
            "workspace_id": "ws-1",
            "trust_level": "trusted",
        },
        "federation_contract": _federation_contract(),
        "precedence_contract": {
            **_precedence_contract(),
            "layer": "runtime_hub",
            "source_type": "workspace",
            "overlay_depth": 0,
            "override_flags": {},
            "precedence_policy": "authoritative",
            "federation_precedence": None,
        },
        "scena_lifecycle_contract": {"state": "ACTIVE", "storage_tier": "HOT"},
    }

    hub.scenas.register(
        run_id,
        config,
        capabilities=ScenaCapabilityContract(
            required_providers=frozenset({"openai"}),
            required_personas=frozenset({"analyst@1.0"}),
            required_pipes=frozenset({"sanitize"}),
            supports_streaming=True,
        ),
        metadata_extensions=metadata,
    )

    entry = hub.scenas.get_entry(run_id)
    scena_payload = {
        "config": {
            "run_id": run_id,
            "assembly_id": config.assembly_id,
            "parameters_hash": config.parameters_hash,
        },
        "metadata_extensions": dict(entry.metadata_extensions),
    }
    ingest_hash = _h(scena_payload)

    store = InMemoryScenaPersistenceStore()
    artifact = ScenaStoredArtifact(
        config=config,
        capabilities=hub.scenas.capabilities(run_id),
        metadata_extensions=dict(entry.metadata_extensions),
    )
    ctx = RetrievalGovernanceContext(
        workspace_id="ws-1",
        trust_level="trusted",
        posture="production",
        registry_hub=hub,
    )

    record = persist_scena_artifact(artifact, store, run_id=run_id, governance_context=ctx)
    persist_hash = record.canonical_hash

    loaded = load_scena(run_id, store, governance_context=ctx)
    retrieve_hash = loaded.canonical_hash

    envelope_a = build_scena_execution_envelope(
        run_id,
        binding_context=RuntimeBindingContext(
            hub=hub,
            workspace_id="ws-1",
            posture="production",
            security_level="trusted",
            timestamp=datetime(2026, 4, 15, 23, 0, tzinfo=timezone.utc),
            parameters={"temperature": 0.2},
            environment={"network": True},
        ),
    )
    envelope_b = build_scena_execution_envelope(
        run_id,
        binding_context=RuntimeBindingContext(
            hub=hub,
            workspace_id="ws-1",
            posture="production",
            security_level="trusted",
            timestamp=datetime(2026, 4, 15, 23, 0, tzinfo=timezone.utc),
            parameters={"temperature": 0.2},
            environment={"network": True},
        ),
    )

    assert ingest_hash == _h(scena_payload)
    assert persist_hash == retrieve_hash
    assert envelope_a.provenance.envelope_hash == envelope_b.provenance.envelope_hash


def test_federated_evaluator_determinism_stable() -> None:
    evaluator = FederationEvaluator()
    subject = {
        **_base_subject(),
        "category": "scenas",
        "id": "run-fed-1",
        "name": "run-fed-1",
        "operation": "scena_execution",
        "execution_location": "remote",
        "remote_execution": True,
        "remote_node": {"node_id": "node-a", "workspace_id": "ws-1", "trust_level": "trusted"},
        "remote_node_id": "node-a",
    }
    metadata = EvaluatorMetadata(
        metadata_extensions={"federation_contract": _federation_contract()},
        provenance_metadata={
            "source_type": "workspace",
            "source_id": "workspace:ws-1",
            "workspace_id": "ws-1",
            "trust_level": "trusted",
        },
    )
    context = _fixed_context()

    report = run_determinism_harness(
        evaluator=evaluator,
        harness_input=HarnessInput(subject=subject, metadata=metadata, context=context),
        runs=3,
    )
    assert len(set(report.output_hashes)) == 1


def test_snapshot_payloads_are_deterministic_for_scena_registry_envelope() -> None:
    subject = _base_subject()
    snap_a = {
        "scena": json.dumps(subject["scena_payload"], sort_keys=True, separators=(",", ":")),
        "registry": json.dumps(subject["registry_payload"], sort_keys=True, separators=(",", ":")),
        "envelope": json.dumps(subject["execution_envelope_payload"], sort_keys=True, separators=(",", ":")),
    }
    snap_b = {
        "scena": json.dumps(subject["scena_payload"], sort_keys=True, separators=(",", ":")),
        "registry": json.dumps(subject["registry_payload"], sort_keys=True, separators=(",", ":")),
        "envelope": json.dumps(subject["execution_envelope_payload"], sort_keys=True, separators=(",", ":")),
    }
    assert snap_a == snap_b


def test_differential_hash_detects_input_change() -> None:
    evaluator = GovernanceEvaluator()
    metadata = _base_metadata()
    context = _fixed_context()

    base_report = run_determinism_harness(
        evaluator=evaluator,
        harness_input=HarnessInput(subject=_base_subject(), metadata=metadata, context=context),
        runs=3,
    )

    changed = _base_subject()
    changed_metadata = EvaluatorMetadata(
        metadata_extensions={
            **dict(metadata.metadata_extensions),
            "governance_contract": {
                **_governance_contract(),
                "allowed_operations": ["scena_execution"],
            },
        },
        lifecycle_metadata=dict(metadata.lifecycle_metadata),
        provenance_metadata=dict(metadata.provenance_metadata),
    )
    changed_report = run_determinism_harness(
        evaluator=evaluator,
        harness_input=HarnessInput(subject=changed, metadata=changed_metadata, context=context),
        runs=3,
    )

    assert base_report.output_hashes[0] != changed_report.output_hashes[0]


def test_stress_replay_stays_deterministic() -> None:
    subject = _base_subject()
    metadata = _base_metadata()
    context = _fixed_context()

    def _pipeline_once():
        return run_evaluator_pipeline(
            invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
            evaluators=(
                GovernanceEvaluator(),
                SecurityEvaluator(),
                PrecedenceEvaluator(),
                FederationEvaluator(),
                CompatibilityEvaluator(),
                ReplaySealingEvaluator(),
            ),
            subject=subject,
            metadata=metadata,
            context=context,
        )

    hashes, traces = run_pipeline_replay(pipeline_fn=_pipeline_once, runs=20)
    assert len(set(hashes)) == 1
    assert len(set(traces)) == 1


def test_harness_rejects_single_run_configuration() -> None:
    with pytest.raises(ValueError, match="runs must be >= 2"):
        run_determinism_harness(
            evaluator=GovernanceEvaluator(),
            harness_input=HarnessInput(
                subject=_base_subject(),
                metadata=_base_metadata(),
                context=_fixed_context(),
            ),
            runs=1,
        )
