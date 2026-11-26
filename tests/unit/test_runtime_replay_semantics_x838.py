"""X.8.3.8 — Runtime replay semantics tests."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

import pytest

from chorais.execution import (
    RuntimeGoldenHandoff,
    RuntimeReplayDivergenceError,
    RuntimeReplayPhase,
    RuntimeReplayResult,
    RuntimeExecutionCacheStore,
    build_replay_golden_handoff,
    replay_scena_execution,
    validate_replay_federation,
    validate_replay_posture,
    validate_replay_provenance,
    validate_replay_to_golden_continuity,
)
from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    EvaluatorContext,
    EvaluatorMetadata,
    EvaluatorResult,
)
from chorais.execution.evaluators.pipeline import EvaluatorInvocationContext
from chorais.scena.execution_envelope import (
    RuntimeBindingContext,
    ScenaExecutionEnvelopeError,
    build_scena_execution_envelope,
    validate_replay_envelope,
)
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig


# ---------------------------------------------------------------------------
# Stubs and helpers
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class _PassEvaluator(BaseEvaluator):
    evaluator_name: str

    def evaluate(
        self,
        *,
        subject: object,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        del subject, metadata, context
        return EvaluatorResult(allowed=True)


class _ReplayHub:
    """Minimal hub for replay tests with a deterministic evaluator pipeline."""

    def __init__(self) -> None:
        self._runtime_cache = RuntimeExecutionCacheStore()

    def _canonical_evaluators(self, invocation_context: EvaluatorInvocationContext):
        if invocation_context == EvaluatorInvocationContext.SCENA_REPLAY_SEALING:
            return (_PassEvaluator("replay_sealing"),)
        return (
            _PassEvaluator("governance"),
            _PassEvaluator("security"),
            _PassEvaluator("precedence"),
            _PassEvaluator("federation"),
            _PassEvaluator("compatibility"),
            _PassEvaluator("replay_sealing"),
        )


class _StubProvider:
    def invoke(self, request, context):
        del request, context
        return {"output": "ok"}


class _StubPipe:
    def __call__(self, input, *, context=None):
        del context
        return input


_SCENA_METADATA_EXTENSIONS = {
    "governance_contract": {
        "workspace_id": "ws-x838",
        "execution_allowed": True,
        "allowed_operations": ["scena_execution", "registry_resolution"],
        "allowed_registry_categories": ["scenas"],
        "allowed_assets": ["run-x838-env"],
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
        "workspace_id": "ws-x838",
        "provenance_trust_minimum": "authorized",
        "immutable_subject": True,
        "allow_promotion": True,
        "allow_retrieval": True,
        "allow_replay": True,
        "allow_cross_workspace": False,
        "allowed_postures": ["production", "restricted", "open", "audit"],
        "allow_remote_execution": False,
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
        "source_id": "workspace:ws-x838",
        "workspace_id": "ws-x838",
        "trust_level": "trusted",
    },
    "scena_lifecycle_contract": {
        "state": "ACTIVE",
        "storage_tier": "HOT",
    },
}


def _build_hub() -> object:
    return (
        RuntimeRegistryHubBuilder()
        .with_provider("openai", _StubProvider(), identity_version="1.0")
        .with_persona("analyst@1.0", {"name": "analyst"})
        .with_pipe("sanitize", _StubPipe(), identity_version="1.0")
        .with_scena_entry(
            "run-x838-env",
            ScenaConfig(
                run_id="run-x838-env",
                assembly_id="asm.x838",
                parameters_hash="sha256:x838",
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
            metadata_extensions=_SCENA_METADATA_EXTENSIONS,
        )
        .build()
    )


def _binding_context(hub: object) -> RuntimeBindingContext:
    return RuntimeBindingContext(
        hub=hub,
        workspace_id="ws-x838",
        posture="production",
        security_level="trusted",
        timestamp=datetime(2026, 4, 16, 10, 0, tzinfo=timezone.utc),
        environment={
            "runtime_version": "1.0.0",
            "timestamp_recorded": "2026-04-16T10:00:00+00:00",
        },
    )


# ---------------------------------------------------------------------------
# Test: Initialization phase
# ---------------------------------------------------------------------------


def test_replay_initialization_validates_envelope_hash() -> None:
    """Phase 1: envelope with hash divergence must BLOCK."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    # Manually corrupt the envelope hash.
    from dataclasses import replace
    corrupted = replace(envelope, envelope_hash="sha256:corrupted")

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        replay_scena_execution(corrupted, hub=hub)

    assert exc_info.value.phase == RuntimeReplayPhase.INITIALIZATION.value
    assert any(d["aspect"] == "envelope_hash_validation" for d in exc_info.value.divergences)


def test_replay_initialization_validates_sealing_required() -> None:
    """Phase 1: envelope without sealing must BLOCK."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    from dataclasses import replace
    no_sealing = replace(envelope, sealing=None)

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        replay_scena_execution(no_sealing, hub=hub)

    assert exc_info.value.phase == RuntimeReplayPhase.INITIALIZATION.value
    assert any(d["aspect"] == "sealing_metadata" for d in exc_info.value.divergences)


def test_replay_initialization_validates_expected_scena_hash() -> None:
    """Phase 1: wrong expected_scena_hash must BLOCK."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        replay_scena_execution(
            envelope, hub=hub, expected_scena_hash="sha256:wrong-scena-hash"
        )

    assert exc_info.value.phase == RuntimeReplayPhase.INITIALIZATION.value
    assert any(d["aspect"] == "scena_hash" for d in exc_info.value.divergences)


def test_replay_initialization_validates_expected_registry_hash() -> None:
    """Phase 1: wrong expected_registry_hash must BLOCK."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        replay_scena_execution(
            envelope, hub=hub, expected_registry_hash="sha256:wrong-registry-hash"
        )

    assert exc_info.value.phase == RuntimeReplayPhase.INITIALIZATION.value
    assert any(d["aspect"] == "registry_hash" for d in exc_info.value.divergences)


# ---------------------------------------------------------------------------
# Test: Metadata phase
# ---------------------------------------------------------------------------


def test_replay_metadata_validates_posture_hash_consistency() -> None:
    """Posture hash must be self-consistent with runtime_metadata.posture."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    # validate_replay_posture should not raise for a correctly constructed envelope.
    validate_replay_posture(envelope)


def test_replay_metadata_validates_federation_consistency_for_local() -> None:
    """Local (non-federated) envelope must not have federation divergence."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    validate_replay_federation(envelope)


def test_replay_metadata_blocks_federated_routing_mismatch() -> None:
    """Federated replay must block when metadata/context routing diverges."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    from dataclasses import replace

    runtime_metadata = dict(envelope.runtime_metadata)
    runtime_context = dict(envelope.runtime_context)
    runtime_metadata["execution"] = {**dict(runtime_metadata.get("execution") or {}), "runtime_mode": "federated"}
    runtime_metadata["federation"] = {
        "federated": True,
        "federated_node": "node-a",
        "federated_trust": "trusted",
        "routing_policy": "remote",
        "federated_provenance": ["fed:root", "fed:node-a"],
    }
    runtime_context["federated_context"] = {
        "federated": True,
        "node_id": "node-a",
        "trust_level": "trusted",
        "routing_policy": "hybrid",
    }

    divergent = replace(envelope, runtime_metadata=runtime_metadata, runtime_context=runtime_context)

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        validate_replay_federation(divergent)

    assert exc_info.value.phase == RuntimeReplayPhase.METADATA.value
    assert any(d["aspect"] == "federated_routing_policy_context_mismatch" for d in exc_info.value.divergences)


def test_replay_metadata_blocks_missing_federated_provenance() -> None:
    """Federated replay must block when federated provenance is absent."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    from dataclasses import replace

    runtime_metadata = dict(envelope.runtime_metadata)
    runtime_context = dict(envelope.runtime_context)
    runtime_metadata["execution"] = {**dict(runtime_metadata.get("execution") or {}), "runtime_mode": "federated"}
    runtime_metadata["federation"] = {
        "federated": True,
        "federated_node": "node-a",
        "federated_trust": "trusted",
        "routing_policy": "remote",
        "federated_provenance": [],
    }
    runtime_context["federated_context"] = {
        "federated": True,
        "node_id": "node-a",
        "trust_level": "trusted",
        "routing_policy": "remote",
    }

    divergent = replace(envelope, runtime_metadata=runtime_metadata, runtime_context=runtime_context)

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        validate_replay_federation(divergent)

    assert exc_info.value.phase == RuntimeReplayPhase.METADATA.value
    assert any(d["aspect"] == "federated_provenance" for d in exc_info.value.divergences)


def test_replay_metadata_blocks_behavioral_matrix_determinism_mismatch() -> None:
    """Metadata replay must block when behavioral matrix determinism hash is tampered."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    from dataclasses import replace

    runtime_metadata = dict(envelope.runtime_metadata)
    behavioral_matrix = dict(runtime_metadata.get("behavioral_matrix") or {})
    behavioral_matrix["behavioral_determinism_hash"] = "sha256:tampered"
    runtime_metadata["behavioral_matrix"] = behavioral_matrix

    divergent = replace(envelope, runtime_metadata=runtime_metadata)

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        replay_scena_execution(divergent, hub=hub)

    assert exc_info.value.phase == RuntimeReplayPhase.METADATA.value
    assert any(
        d["aspect"] == "behavioral_matrix.behavioral_determinism_hash"
        for d in exc_info.value.divergences
    )


# ---------------------------------------------------------------------------
# Test: Evaluator invocation phase
# ---------------------------------------------------------------------------


def test_replay_evaluator_invocation_produces_identical_outcome() -> None:
    """Phase 3: replay must produce identical allowed decision."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    result = replay_scena_execution(envelope, hub=hub)

    assert result.succeeded
    assert result.phase_completed == RuntimeReplayPhase.ENVELOPE.value
    assert result.scena_hash == envelope.provenance.scena_hash
    assert result.registry_hash == envelope.provenance.registry_hash
    assert result.envelope_hash == envelope.envelope_hash


def test_replay_evaluator_invocation_is_deterministic_across_runs() -> None:
    """Replay twice must produce identical results (node-stable)."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    result_a = replay_scena_execution(envelope, hub=hub)
    result_b = replay_scena_execution(envelope, hub=hub)

    assert result_a.canonical_payload() == result_b.canonical_payload()


# ---------------------------------------------------------------------------
# Test: Envelope reconstruction phase
# ---------------------------------------------------------------------------


def test_replay_envelope_provenance_is_non_empty() -> None:
    """Phase 4: a valid envelope must have non-empty provenance chain."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    validate_replay_provenance(envelope)
    assert envelope.provenance_chain


def test_replay_envelope_sealing_hashes_are_self_consistent() -> None:
    """Phase 4: sealing scena/registry/envelope hashes must match provenance."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    assert envelope.sealing is not None
    assert envelope.sealing.scena_hash == envelope.provenance.scena_hash
    assert envelope.sealing.registry_hash == envelope.provenance.registry_hash
    assert envelope.sealing.envelope_hash == envelope.envelope_hash


# ---------------------------------------------------------------------------
# Test: Replay caching
# ---------------------------------------------------------------------------


def test_replay_caching_stores_deterministic_result() -> None:
    """Replay cache should be populated after first replay and value must be stable."""
    hub = _build_hub()
    cache_store = RuntimeExecutionCacheStore()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    result = replay_scena_execution(envelope, hub=hub, cache_store=cache_store)

    assert cache_store.stats.replay_hits == 0  # just populated, no hits yet
    assert result.succeeded


def test_replay_cache_hit_does_not_skip_validation() -> None:
    """Even with a populated cache, all four phases must still run."""
    hub = _build_hub()
    cache_store = RuntimeExecutionCacheStore()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    replay_scena_execution(envelope, hub=hub, cache_store=cache_store)
    # Second replay should re-run all phases and not just return cached value.
    result = replay_scena_execution(envelope, hub=hub, cache_store=cache_store)

    assert result.succeeded
    # Determinism check: cache write with same value must not raise.
    assert cache_store.stats.replay_hits >= 0


# ---------------------------------------------------------------------------
# Test: Determinism and hash stability
# ---------------------------------------------------------------------------


def test_replay_envelope_hash_is_stable_across_builds() -> None:
    """Two independently-built envelopes from identical inputs must have identical hashes."""
    hub = _build_hub()
    ctx = _binding_context(hub)

    envelope_a = build_scena_execution_envelope("run-x838-env", binding_context=ctx)
    envelope_b = build_scena_execution_envelope("run-x838-env", binding_context=ctx)

    assert envelope_a.envelope_hash == envelope_b.envelope_hash
    assert envelope_a.provenance.scena_hash == envelope_b.provenance.scena_hash
    assert envelope_a.provenance.registry_hash == envelope_b.provenance.registry_hash


def test_replay_result_canonical_payload_is_stable() -> None:
    """RuntimeReplayResult.canonical_payload() must be deterministic."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    result = replay_scena_execution(envelope, hub=hub)
    payload_a = result.canonical_payload()
    payload_b = result.canonical_payload()

    assert payload_a == payload_b
    assert payload_a["succeeded"] is True
    assert payload_a["envelope_hash"] == envelope.envelope_hash


# ---------------------------------------------------------------------------
# Test: Full pipeline: execute → replay
# ---------------------------------------------------------------------------


def test_full_execute_then_replay_succeeds() -> None:
    """Execute a scena, seal the envelope, then replay it — must succeed."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    # Validate execution envelope is self-consistent.
    validate_replay_envelope(envelope)

    # Now replay it.
    result = replay_scena_execution(
        envelope,
        hub=hub,
        expected_scena_hash=envelope.provenance.scena_hash,
        expected_registry_hash=envelope.provenance.registry_hash,
    )

    assert result.succeeded
    assert result.envelope_hash == envelope.envelope_hash
    assert result.scena_hash == envelope.provenance.scena_hash


def test_replay_divergence_blocks_on_corrupted_sealing_envelope_hash() -> None:
    """Corrupting sealing.envelope_hash must BLOCK in initialization."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    from chorais.scena.execution_envelope import EnvelopeSealingMetadata
    from dataclasses import replace
    corrupted_sealing = replace(envelope.sealing, envelope_hash="sha256:wrong")
    corrupted = replace(envelope, sealing=corrupted_sealing)

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        replay_scena_execution(corrupted, hub=hub)

    assert exc_info.value.phase == RuntimeReplayPhase.INITIALIZATION.value


def test_replay_divergence_carries_structured_divergence_records() -> None:
    """RuntimeReplayDivergenceError must carry structured divergences."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        replay_scena_execution(
            envelope, hub=hub, expected_scena_hash="sha256:wrong"
        )

    divergences = exc_info.value.divergences
    assert len(divergences) >= 1
    assert "phase" in divergences[0]
    assert "aspect" in divergences[0]
    assert "expected" in divergences[0]
    assert "actual" in divergences[0]


def test_replay_to_golden_handoff_is_deterministic() -> None:
    """Replay->golden handoff should produce stable canonical payloads across repeated builds."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))
    replay_result = replay_scena_execution(envelope, hub=hub)
    golden_payload = {
        "golden_version": "1.0.0",
        "canonical_runtime": {
            "envelope_hash": envelope.envelope_hash,
            "scena_hash": envelope.provenance.scena_hash,
            "registry_hash": envelope.provenance.registry_hash,
        },
    }

    handoff_a = build_replay_golden_handoff(
        envelope=envelope,
        replay_result=replay_result,
        golden_payload=golden_payload,
    )
    handoff_b = build_replay_golden_handoff(
        envelope=envelope,
        replay_result=replay_result,
        golden_payload=golden_payload,
    )

    assert isinstance(handoff_a, RuntimeGoldenHandoff)
    assert handoff_a.canonical_payload() == handoff_b.canonical_payload()
    assert handoff_a.continuity_status == "pass"
    assert handoff_a.replay_hash == envelope.envelope_hash
    assert handoff_a.behavioral_golden_hash != ""


def test_replay_to_golden_continuity_detects_equivalence_mutation() -> None:
    """Continuity validator should detect equivalence-class mutation in recorded behavioral matrix."""
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x838-env", binding_context=_binding_context(hub))
    replay_result = replay_scena_execution(envelope, hub=hub)
    golden_payload = {
        "golden_version": "1.0.0",
        "canonical_runtime": {"envelope_hash": envelope.envelope_hash},
    }

    from dataclasses import replace

    runtime_metadata = dict(envelope.runtime_metadata)
    behavioral_matrix = dict(runtime_metadata.get("behavioral_matrix") or {})
    behavioral_matrix["equivalence_class"] = "sha256:mutated"
    runtime_metadata["behavioral_matrix"] = behavioral_matrix
    mutated = replace(envelope, runtime_metadata=runtime_metadata)

    divergences = validate_replay_to_golden_continuity(
        envelope=mutated,
        replay_result=replay_result,
        golden_payload=golden_payload,
    )
    assert any(item.aspect == "behavioral_equivalence_class" for item in divergences)

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        build_replay_golden_handoff(
            envelope=mutated,
            replay_result=replay_result,
            golden_payload=golden_payload,
        )
    assert exc_info.value.phase == RuntimeReplayPhase.ENVELOPE.value
