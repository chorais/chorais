"""X.8.2.M — Evaluator performance and caching contract tests."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.execution.evaluators import EvaluatorCacheStore
from chorais.execution.evaluators.cache import build_evaluator_cache_key
from chorais.execution.evaluators.contract import EvaluatorContext, EvaluatorMetadata, EvaluatorResult
from chorais.execution.evaluators.pipeline import EvaluatorInvocationContext, run_evaluator_pipeline


class _CountingEvaluator:
    evaluator_name = ""

    def __init__(self, *, calls: dict[str, int], transformed_subject: dict[str, Any] | None = None) -> None:
        self._calls = calls
        self._transformed_subject = transformed_subject

    def evaluate(
        self,
        *,
        subject: Any,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        del subject
        del metadata
        del context
        self._calls[self.evaluator_name] = self._calls.get(self.evaluator_name, 0) + 1
        return EvaluatorResult(allowed=True, transformed_subject=self._transformed_subject)


class _GovernanceEvaluator(_CountingEvaluator):
    evaluator_name = "governance"


class _SecurityEvaluator(_CountingEvaluator):
    evaluator_name = "security"


class _PrecedenceEvaluator(_CountingEvaluator):
    evaluator_name = "precedence"


class _FederationEvaluator(_CountingEvaluator):
    evaluator_name = "federation"


class _CompatibilityEvaluator(_CountingEvaluator):
    evaluator_name = "compatibility"


class _ReplaySealingEvaluator(_CountingEvaluator):
    evaluator_name = "replay_sealing"


class _StubProvider:
    def invoke(self, request: Any, context: Any) -> dict[str, Any]:
        del request
        del context
        return {"output": "ok"}


def _base_metadata() -> EvaluatorMetadata:
    return EvaluatorMetadata(
        metadata_extensions={
            "governance_contract": {
                "risk_class": "medium",
                "impact_class": "medium",
                "allowed_operations": ["registry_resolution"],
                "allowed_registry_categories": ["providers"],
                "allowed_assets": [],
                "allowed_scena_states": ["ACTIVE"],
                "allowed_ingestion_sources": ["workspace"],
                "workspace_id": "ws-cache",
                "allow_cross_workspace": False,
                "retention_policy": {"allow_archive": True, "allow_purge": False},
                "allow_replay": True,
            },
            "security_contract": {
                "trust_level": "trusted",
                "asset_trust_levels": {},
                "workspace_id": "ws-cache",
                "provenance_trust_minimum": "authorized",
                "immutable_subject": True,
                "allow_promotion": True,
                "allow_retrieval": True,
                "allow_replay": True,
                "allow_cross_workspace": False,
                "allow_remote_execution": False,
                "allowed_postures": ["open", "production"],
            },
            "provenance_contract": {
                "source_type": "workspace",
                "source_id": "workspace:ws-cache",
                "workspace_id": "ws-cache",
                "trust_level": "trusted",
            },
            "federation_contract": {
                "allowed_execution_locations": ["local"],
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
                "federated_provenance_chain": ["workspace:ws-cache"],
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
        },
        capability_contracts={"capabilities_contract": {}},
        lifecycle_metadata={"state": "ACTIVE"},
        provenance_metadata={"source_type": "workspace", "source_id": "workspace:ws-cache"},
        posture_metadata={"posture": "production", "security_level": "trusted"},
        workspace_metadata={"workspace_id": "ws-cache"},
    )


def _base_context(*, node_id: str = "node-a") -> EvaluatorContext:
    return EvaluatorContext(
        workspace_id="ws-cache",
        posture="production",
        security_level="trusted",
        federated_context={"node_id": node_id, "category": "providers"},
        timestamp=datetime(2026, 4, 16, 10, 0, tzinfo=timezone.utc),
        registry_canonical_hash="registry-hash-cache",
        scena_canonical_hash="scena-hash-cache",
    )


def _base_subject() -> dict[str, Any]:
    return {
        "id": "provider:openai",
        "name": "openai",
        "run_id": "provider:openai",
        "category": "providers",
        "operation": "registry_resolution",
        "workspace_id": "ws-cache",
        "candidates": [{"id": "provider:openai", "precedence_rank": 0}],
    }


def test_pipeline_cache_reuses_full_result_without_reexecuting_evaluators() -> None:
    calls: dict[str, int] = {}
    cache = EvaluatorCacheStore()
    evaluators = (
        _GovernanceEvaluator(calls=calls),
        _SecurityEvaluator(calls=calls),
        _PrecedenceEvaluator(calls=calls),
        _FederationEvaluator(calls=calls),
        _CompatibilityEvaluator(calls=calls),
        _ReplaySealingEvaluator(calls=calls),
    )

    first = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        evaluators=evaluators,
        subject=_base_subject(),
        metadata=_base_metadata(),
        context=_base_context(),
        cache_store=cache,
    )
    second = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        evaluators=evaluators,
        subject=_base_subject(),
        metadata=_base_metadata(),
        context=_base_context(),
        cache_store=cache,
    )

    assert first == second
    assert all(value == 1 for value in calls.values())
    assert cache.stats.pipeline_hits >= 1


def test_cache_keys_are_deterministic_and_federated_isolated() -> None:
    metadata = {
        "metadata_extensions": {"x": 1},
        "capability_contracts": {},
        "lifecycle_metadata": {},
        "provenance_metadata": {},
        "posture_metadata": {},
        "workspace_metadata": {},
    }
    context = {
        "workspace_id": "ws-cache",
        "posture": "production",
        "security_level": "trusted",
        "federated_context": {"node_id": "node-a"},
        "registry_canonical_hash": "registry-hash-cache",
        "scena_canonical_hash": "scena-hash-cache",
    }
    key_one = build_evaluator_cache_key(
        invocation_context="registry_entry_resolution",
        evaluator_name="governance",
        subject={"id": "provider:openai"},
        metadata_payload=metadata,
        context_payload=context,
        posture="production",
        trust_level="trusted",
        federated_node_id="node-a",
    )
    key_two = build_evaluator_cache_key(
        invocation_context="registry_entry_resolution",
        evaluator_name="governance",
        subject={"id": "provider:openai"},
        metadata_payload=metadata,
        context_payload=context,
        posture="production",
        trust_level="trusted",
        federated_node_id="node-a",
    )
    key_three = build_evaluator_cache_key(
        invocation_context="registry_entry_resolution",
        evaluator_name="governance",
        subject={"id": "provider:openai"},
        metadata_payload=metadata,
        context_payload=context,
        posture="production",
        trust_level="trusted",
        federated_node_id="node-b",
    )

    assert key_one == key_two
    assert key_one != key_three


def test_cache_invalidation_for_scena_forces_recomputation() -> None:
    calls: dict[str, int] = {}
    cache = EvaluatorCacheStore()
    evaluators = (
        _GovernanceEvaluator(calls=calls),
        _SecurityEvaluator(calls=calls),
        _PrecedenceEvaluator(calls=calls),
        _FederationEvaluator(calls=calls),
        _CompatibilityEvaluator(calls=calls),
        _ReplaySealingEvaluator(calls=calls),
    )

    run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        evaluators=evaluators,
        subject=_base_subject(),
        metadata=_base_metadata(),
        context=_base_context(),
        cache_store=cache,
    )
    run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        evaluators=evaluators,
        subject=_base_subject(),
        metadata=_base_metadata(),
        context=_base_context(),
        cache_store=cache,
    )
    assert cache.stats.pipeline_hits >= 1

    cache.invalidate_for_scena("provider:openai")
    run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        evaluators=evaluators,
        subject=_base_subject(),
        metadata=_base_metadata(),
        context=_base_context(),
        cache_store=cache,
    )

    assert all(value == 2 for value in calls.values())


def test_hub_registry_cache_invalidation_on_registry_change() -> None:
    hub = RuntimeRegistryHubBuilder().with_provider("openai", _StubProvider(), identity_version="1.0").build()

    hub.get_entry("providers", "openai")
    hub.get_entry("providers", "openai")
    cache = object.__getattribute__(hub, "_evaluator_cache")
    before = cache.stats
    assert before.pipeline_hits >= 1

    hub.invalidate_evaluator_cache_for_registry_change(category="providers", entry_id="openai")
    hub.get_entry("providers", "openai")
    after = cache.stats

    assert after.pipeline_misses > before.pipeline_misses
