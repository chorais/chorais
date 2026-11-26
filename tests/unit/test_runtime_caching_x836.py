"""X.8.3.6 — Runtime caching model tests."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

import pytest

from chorais.execution import (
    RuntimeExecutionCacheStore,
    RuntimeEvaluatorCacheValue,
    RuntimeEvaluatorInvocation,
    build_runtime_cache_scope,
    build_runtime_envelope_cache_key,
    build_runtime_evaluator_cache_key,
    build_runtime_replay_cache_key,
    canonical_runtime_cache_fingerprint,
)
from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    EvaluatorContext,
    EvaluatorMetadata,
    EvaluatorResult,
)
from chorais.execution.evaluators.pipeline import EvaluatorInvocationContext
from chorais.runtime.context import ExecutionContext
from chorais.scena.execution_envelope import (
    RuntimeBindingContext,
    build_scena_execution_envelope,
    validate_replay_envelope,
)
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig


@dataclass(frozen=True)
class _CountingEvaluator(BaseEvaluator):
    evaluator_name: str
    calls: dict[str, int]

    def evaluate(
        self,
        *,
        subject: object,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        del subject
        del metadata
        del context
        self.calls[self.evaluator_name] = self.calls.get(self.evaluator_name, 0) + 1
        return EvaluatorResult(allowed=True)


class _CountingHub:
    def __init__(self, calls: dict[str, int]) -> None:
        self._runtime_cache = RuntimeExecutionCacheStore()
        self._calls = calls

    def _canonical_evaluators(self, invocation_context: EvaluatorInvocationContext):
        if invocation_context == EvaluatorInvocationContext.SCENA_REPLAY_SEALING:
            return (_CountingEvaluator("replay_sealing", self._calls),)
        return (
            _CountingEvaluator("governance", self._calls),
            _CountingEvaluator("security", self._calls),
            _CountingEvaluator("precedence", self._calls),
            _CountingEvaluator("federation", self._calls),
            _CountingEvaluator("compatibility", self._calls),
            _CountingEvaluator("replay_sealing", self._calls),
        )


class _StubProvider:
    def invoke(self, request, context):
        del request
        del context
        return {"output": "ok"}


class _StubPipe:
    def __call__(self, input, *, context=None):
        del context
        return input


def _build_runtime_execution_context(hub: object | None = None) -> ExecutionContext:
    context = ExecutionContext(
        request_id="run-x836",
        timestamp=datetime(2026, 4, 16, 10, 0, tzinfo=timezone.utc),
        persona_id="persona-a",
        cluster_id="cluster-a",
        assembly_id="assembly-a",
    )
    context.metadata = {
        "workspace_id": "ws-x836",
        "posture": "production",
        "trust_level": "trusted",
        "security_level": "trusted",
        "timestamp_recorded": "2026-04-16T10:00:00+00:00",
        "runtime_version": "1.0.0",
        "scena_lifecycle_state": "ACTIVE",
        "required_capabilities": ["cap-a"],
        "provided_capabilities": ["cap-a"],
    }
    if hub is not None:
        context.registry_hub = hub
    return context


def _build_envelope_hub() -> object:
    return (
        RuntimeRegistryHubBuilder()
        .with_provider("openai", _StubProvider(), identity_version="1.0")
        .with_persona("analyst@1.0", {"name": "analyst"})
        .with_pipe("sanitize", _StubPipe(), identity_version="1.0")
        .with_scena_entry(
            "run-x836-env",
            ScenaConfig(
                run_id="run-x836-env",
                assembly_id="asm.x836",
                parameters_hash="sha256:x836",
                created_at=datetime(2026, 4, 16, 10, 0, tzinfo=timezone.utc),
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
            metadata_extensions={
                "governance_contract": {
                    "workspace_id": "ws-x836",
                    "execution_allowed": True,
                    "allowed_operations": ["scena_execution"],
                    "allowed_registry_categories": ["scenas"],
                    "allowed_assets": ["run-x836-env"],
                    "allowed_scena_states": ["ACTIVE"],
                    "retention_policy": {
                        "allow_archive": True,
                        "allow_purge": True,
                    },
                    "allowed_ingestion_sources": ["workspace"],
                    "allow_replay": True,
                },
                "security_contract": {
                    "trust_level": "trusted",
                    "asset_trust_levels": {},
                    "workspace_id": "ws-x836",
                    "provenance_trust_minimum": "authorized",
                    "immutable_subject": True,
                    "allow_promotion": True,
                    "allow_retrieval": True,
                    "allow_replay": True,
                    "allow_cross_workspace": False,
                    "allow_remote_execution": False,
                    "allowed_postures": ["production", "restricted", "open", "audit"],
                    "trust_version": "1.0.0",
                },
                "precedence_contract": {
                    "source_type_priority": {"workspace": 0},
                    "rank_bounds": {"min": 0, "max": 1024},
                    "conflict_resolution_strategy": "deterministic_tiebreak",
                },
                "federation_contract": {
                    "federation_boundary": "local",
                    "allowed_execution_locations": ["local"],
                    "federated_trust_level": "trusted",
                },
                "provenance_contract": {
                    "source_type": "workspace",
                    "source_id": "workspace:ws-x836",
                    "workspace_id": "ws-x836",
                    "trust_level": "trusted",
                },
                "scena_lifecycle_contract": {
                    "state": "ACTIVE",
                    "storage_tier": "HOT",
                },
            },
        )
        .build()
    )


def test_runtime_evaluator_cache_key_is_deterministic_and_federated_isolated() -> None:
    key_a = build_runtime_evaluator_cache_key(
        evaluator_name="governance",
        scena_hash="scena-hash",
        registry_hash="registry-hash",
        envelope_hash="env-hash",
        runtime_posture_hash="posture-hash",
        runtime_trust_level="trusted",
        federated_node_id="node-a",
        capability_version_matrix_hash="cap-hash",
        binding_metadata_hash="bind-hash",
        scena_parameters_hash="params-hash",
    )
    key_b = build_runtime_evaluator_cache_key(
        evaluator_name="governance",
        scena_hash="scena-hash",
        registry_hash="registry-hash",
        envelope_hash="env-hash",
        runtime_posture_hash="posture-hash",
        runtime_trust_level="trusted",
        federated_node_id="node-a",
        capability_version_matrix_hash="cap-hash",
        binding_metadata_hash="bind-hash",
        scena_parameters_hash="params-hash",
    )
    key_c = build_runtime_evaluator_cache_key(
        evaluator_name="governance",
        scena_hash="scena-hash",
        registry_hash="registry-hash",
        envelope_hash="env-hash",
        runtime_posture_hash="posture-hash",
        runtime_trust_level="trusted",
        federated_node_id="node-b",
        capability_version_matrix_hash="cap-hash",
        binding_metadata_hash="bind-hash",
        scena_parameters_hash="params-hash",
    )

    assert key_a == key_b
    assert key_a != key_c


def test_runtime_cache_store_invalidation_is_deterministic() -> None:
    store = RuntimeExecutionCacheStore()
    key = "eval-key"
    scope = build_runtime_cache_scope(
        scena_hash="scena-hash",
        registry_hash="registry-hash",
        envelope_hash="env-hash",
        metadata_hash="meta-hash",
        posture_hash="posture-hash",
        trust_level="trusted",
        federated_node_id="node-a",
        federated_trust="trusted",
        routing_policy="local",
        lifecycle_state="ACTIVE",
    )
    value = RuntimeEvaluatorCacheValue(
        evaluator_name="governance",
        evaluator_result_hash="result-hash",
        allowed=True,
    )
    store.set_evaluator_runtime(key, value, scope=scope)
    assert store.get_evaluator_runtime(key) is not None

    store.invalidate_for_posture_or_trust(posture_hash="posture-hash", trust_level=None)
    assert store.get_evaluator_runtime(key) is None


def test_runtime_invocation_cache_does_not_skip_required_evaluators() -> None:
    calls: dict[str, int] = {}
    hub = _CountingHub(calls)
    execution_context = _build_runtime_execution_context(hub)

    RuntimeEvaluatorInvocation.invoke_execution(
        execution_context,
        scena_canonical_hash="scena-hash",
        registry_canonical_hash="registry-hash",
    )
    RuntimeEvaluatorInvocation.invoke_execution(
        execution_context,
        scena_canonical_hash="scena-hash",
        registry_canonical_hash="registry-hash",
    )

    assert calls == {
        "governance": 2,
        "security": 2,
        "precedence": 2,
        "federation": 2,
        "compatibility": 2,
        "replay_sealing": 2,
    }
    assert hub._runtime_cache.stats.evaluator_hits >= 6


def test_runtime_envelope_cache_and_replay_cache_integrate_without_bypass() -> None:
    hub = _build_envelope_hub()
    binding_context = RuntimeBindingContext(
        hub=hub,
        workspace_id="ws-x836",
        posture="production",
        security_level="trusted",
        timestamp=datetime(2026, 4, 16, 10, 0, tzinfo=timezone.utc),
        environment={"runtime_version": "1.0.0", "timestamp_recorded": "2026-04-16T10:00:00+00:00"},
    )

    envelope_one = build_scena_execution_envelope("run-x836-env", binding_context=binding_context)
    envelope_two = build_scena_execution_envelope("run-x836-env", binding_context=binding_context)

    assert envelope_one.envelope_hash == envelope_two.envelope_hash
    assert hub._runtime_cache.stats.envelope_hits >= 1

    validate_replay_envelope(envelope_one, cache_store=hub._runtime_cache)
    validate_replay_envelope(envelope_one, cache_store=hub._runtime_cache)
    assert hub._runtime_cache.stats.replay_hits >= 1


def test_replay_cache_hit_does_not_skip_validation() -> None:
    hub = _build_envelope_hub()
    binding_context = RuntimeBindingContext(
        hub=hub,
        workspace_id="ws-x836",
        posture="production",
        security_level="trusted",
        timestamp=datetime(2026, 4, 16, 10, 0, tzinfo=timezone.utc),
        environment={"runtime_version": "1.0.0", "timestamp_recorded": "2026-04-16T10:00:00+00:00"},
    )
    envelope = build_scena_execution_envelope("run-x836-env", binding_context=binding_context)
    validate_replay_envelope(envelope, cache_store=hub._runtime_cache)

    tampered = envelope.__class__(
        envelope_id=envelope.envelope_id,
        run_id=envelope.run_id,
        scena_config=envelope.scena_config,
        bound_providers=dict(envelope.bound_providers),
        bound_personas=dict(envelope.bound_personas),
        bound_pipes=dict(envelope.bound_pipes),
        execution_context=envelope.execution_context,
        provenance=envelope.provenance,
        evaluator_results=envelope.evaluator_results,
        evaluator_diagnostics=envelope.evaluator_diagnostics,
        provenance_chain=envelope.provenance_chain,
        envelope_hash=envelope.envelope_hash,
        sealing=envelope.sealing.__class__(
            sealing_version=envelope.sealing.sealing_version,
            sealing_timestamp=envelope.sealing.sealing_timestamp,
            sealing_posture="strict",
            sealing_provenance=envelope.sealing.sealing_provenance,
            scena_hash=envelope.sealing.scena_hash,
            registry_hash=envelope.sealing.registry_hash,
            envelope_hash=envelope.sealing.envelope_hash,
        ) if envelope.sealing is not None else None,
        runtime_metadata=dict(envelope.runtime_metadata),
        runtime_context=dict(envelope.runtime_context),
    )

    with pytest.raises(Exception, match="posture mismatch"):
        validate_replay_envelope(tampered, cache_store=hub._runtime_cache)


def test_runtime_cache_key_builders_are_hash_stable() -> None:
    payload = {
        "scena_hash": "s",
        "registry_hash": "r",
        "binding_metadata_hash": "b",
        "runtime_posture_hash": "p",
        "runtime_trust_hash": "t",
        "federated_metadata_hash": "f",
        "capability_matrix_hash": "c",
    }
    key_a = build_runtime_envelope_cache_key(**payload)
    key_b = build_runtime_envelope_cache_key(**payload)
    replay_a = build_runtime_replay_cache_key(
        scena_hash="s",
        registry_hash="r",
        envelope_hash="e",
        sealing_metadata_hash="m",
    )
    replay_b = build_runtime_replay_cache_key(
        scena_hash="s",
        registry_hash="r",
        envelope_hash="e",
        sealing_metadata_hash="m",
    )

    assert key_a == key_b
    assert replay_a == replay_b
    assert canonical_runtime_cache_fingerprint(payload) == canonical_runtime_cache_fingerprint(payload)
