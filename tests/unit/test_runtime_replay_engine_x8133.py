"""X.8.13.3 Delta 01 - Runtime replay engine tests."""

from __future__ import annotations

import time
from datetime import datetime, timezone

import pytest

from chorais.execution import (
    ReplayCanonicalizationStageResult,
    ReplayConformanceGateResult,
    ReplayEngineScenario,
    ReplayEngineRequest,
    ReplayContinuityMatrixResult,
    evaluate_replay_conformance_gate,
    build_default_replay_engine_request,
    run_replay_canonicalization_stage,
    RuntimeReplayDivergenceError,
    RuntimeReplayEngine,
)
from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.scena.execution_envelope import RuntimeBindingContext
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig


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
        "workspace_id": "ws-x8133",
        "execution_allowed": True,
        "allowed_operations": ["scena_execution", "registry_resolution"],
        "allowed_registry_categories": ["scenas"],
        "allowed_assets": ["run-x8133-env"],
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
        "workspace_id": "ws-x8133",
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
    },
    "federation_contract": {
        "federation_boundary": "local",
    },
    "provenance_contract": {
        "source_type": "workspace",
        "source_id": "workspace:ws-x8133",
        "workspace_id": "ws-x8133",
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
            "run-x8133-env",
            ScenaConfig(
                run_id="run-x8133-env",
                assembly_id="asm.x8133",
                parameters_hash="sha256:x8133",
                created_at=datetime(2026, 5, 26, 13, 0, tzinfo=timezone.utc),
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
        workspace_id="ws-x8133",
        posture="production",
        security_level="trusted",
        timestamp=datetime(2026, 5, 26, 13, 0, tzinfo=timezone.utc),
        environment={
            "runtime_version": "1.0.0",
            "timestamp_recorded": "2026-05-26T13:00:00+00:00",
        },
    )


def test_runtime_replay_engine_is_first_class_and_deterministic() -> None:
    engine = RuntimeReplayEngine()
    hub = _build_hub()
    request = ReplayEngineRequest(
        run_id="run-x8133-env",
        binding_context=_binding_context(hub),
        replay_signal="RePlay",
    )

    result_a = engine.run(request)
    result_b = engine.run(request)

    assert result_a.canonical_payload() == result_b.canonical_payload()
    assert result_a.continuity_status == "pass"
    assert result_a.replay_result.succeeded is True
    assert result_a.golden_artifact.conformance_gate["gate_passed"] is True
    assert result_a.governance_conformance_status == "pass"
    assert result_a.security_posture_status == "pass"
    assert result_a.governance_divergence_aspects == ()
    assert result_a.security_divergence_aspects == ()


def test_runtime_replay_engine_classifies_baseline_divergence() -> None:
    engine = RuntimeReplayEngine()
    hub = _build_hub()

    result = engine.run(
        ReplayEngineRequest(
            run_id="run-x8133-env",
            binding_context=_binding_context(hub),
            live_baseline={"envelope_hash": "sha256:wrong"},
        )
    )

    assert result.continuity_status == "diverged"
    assert any(item.aspect == "live_baseline.envelope_hash" for item in result.diagnostics)


def test_runtime_replay_engine_enforces_baseline_divergence_block() -> None:
    engine = RuntimeReplayEngine()
    hub = _build_hub()

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        engine.run(
            ReplayEngineRequest(
                run_id="run-x8133-env",
                binding_context=_binding_context(hub),
                live_baseline={"envelope_hash": "sha256:wrong"},
                enforce_baselines=True,
            )
        )

    assert exc_info.value.phase == "continuity_comparison"
    assert exc_info.value.divergences[0]["aspect"] == "live_baseline.envelope_hash"


def test_runtime_replay_engine_multi_scenario_matrix_is_deterministic() -> None:
    engine = RuntimeReplayEngine()
    hub = _build_hub()

    scenarios = (
        ReplayEngineScenario(
            scenario_id="baseline_pass",
            request=ReplayEngineRequest(
                run_id="run-x8133-env",
                binding_context=_binding_context(hub),
            ),
        ),
        ReplayEngineScenario(
            scenario_id="baseline_envelope_mismatch",
            request=ReplayEngineRequest(
                run_id="run-x8133-env",
                binding_context=_binding_context(hub),
                live_baseline={"envelope_hash": "sha256:wrong"},
            ),
        ),
        ReplayEngineScenario(
            scenario_id="golden_gate_mismatch",
            request=ReplayEngineRequest(
                run_id="run-x8133-env",
                binding_context=_binding_context(hub),
                golden_baseline={"conformance_gate_status": "fail"},
            ),
        ),
    )

    matrix_a = engine.run_multi_scenario(scenarios)
    matrix_b = engine.run_multi_scenario(scenarios)

    assert isinstance(matrix_a, ReplayContinuityMatrixResult)
    assert matrix_a.canonical_payload() == matrix_b.canonical_payload()
    assert matrix_a.summary["scenarios_total"] == 3
    assert matrix_a.summary["scenarios_pass"] == 1
    assert matrix_a.summary["scenarios_diverged"] == 2
    assert matrix_a.matrix_hash != ""
    assert matrix_a.entries[0].governance_conformance_status == "pass"
    assert matrix_a.entries[0].security_posture_status == "pass"


def test_runtime_replay_engine_multi_scenario_matrix_can_enforce() -> None:
    engine = RuntimeReplayEngine()
    hub = _build_hub()
    scenarios = (
        ReplayEngineScenario(
            scenario_id="baseline_envelope_mismatch",
            request=ReplayEngineRequest(
                run_id="run-x8133-env",
                binding_context=_binding_context(hub),
                live_baseline={"envelope_hash": "sha256:wrong"},
            ),
        ),
    )

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        engine.run_multi_scenario(scenarios, enforce_matrix=True)

    assert exc_info.value.phase == "continuity_comparison"
    assert exc_info.value.divergences[0]["aspect"].startswith("baseline_envelope_mismatch.")


def test_replay_canonicalization_stage_is_deterministic() -> None:
    stage_a = run_replay_canonicalization_stage()
    stage_b = run_replay_canonicalization_stage()

    assert isinstance(stage_a, ReplayCanonicalizationStageResult)
    assert stage_a.canonical_payload() == stage_b.canonical_payload()
    assert stage_a.replay_to_golden_continuity_status == "pass"
    assert stage_a.replay_canonicalization_hash != ""
    assert stage_a.continuity_matrix_hash != ""
    assert stage_a.governance_conformance_status == "pass"
    assert stage_a.security_posture_status == "pass"
    assert stage_a.governance_divergence_aspects == ()
    assert stage_a.security_divergence_aspects == ()
    assert stage_a.replay_conformance_gate is not None
    assert stage_a.replay_conformance_gate.gate_status == "pass"


def test_replay_identity_hash_is_stable_across_fresh_hub_constructions() -> None:
    """Q-M2.1-4 x8133 regression guard: determinism-hygiene pin.

    Wall-clock lifecycle metadata stamped at hub construction must never
    influence replay identity. Two fresh hubs built from identical logical
    inputs must produce identical scena_hash and registry_hash even when
    their constructions straddle a wall-clock second boundary (the ~1.1 s
    pause guarantees that straddle, so this test fails deterministically
    against the pre-fix behaviour).
    """
    request_a = build_default_replay_engine_request()
    time.sleep(1.1)
    request_b = build_default_replay_engine_request()

    envelope_a = RuntimeReplayEngine().reconstruct_envelope(request_a)
    envelope_b = RuntimeReplayEngine().reconstruct_envelope(request_b)

    assert envelope_a.provenance.scena_hash == envelope_b.provenance.scena_hash
    assert (
        envelope_a.provenance.registry_hash == envelope_b.provenance.registry_hash
    )


def test_replay_canonicalization_stage_captures_divergence_classification() -> None:
    base = build_default_replay_engine_request()
    scenarios = (
        ReplayEngineScenario(
            scenario_id="baseline_envelope_mismatch",
            request=ReplayEngineRequest(
                run_id=base.run_id,
                binding_context=base.binding_context,
                live_baseline={"envelope_hash": "sha256:wrong"},
            ),
        ),
        ReplayEngineScenario(
            scenario_id="golden_gate_mismatch",
            request=ReplayEngineRequest(
                run_id=base.run_id,
                binding_context=base.binding_context,
                golden_baseline={"conformance_gate_status": "fail"},
            ),
        ),
    )
    stage = run_replay_canonicalization_stage(request=base, scenarios=scenarios)
    aspects = [item.aspect for item in stage.replay_diagnostics]

    assert any(aspect.startswith("baseline_envelope_mismatch.") for aspect in aspects)
    assert any(aspect.startswith("golden_gate_mismatch.") for aspect in aspects)
    assert stage.replay_conformance_gate is not None
    assert stage.replay_conformance_gate.gate_status == "fail"
    assert any(item.scenario_index is not None for item in stage.replay_conformance_gate.failures)


def test_runtime_replay_engine_classifies_governance_divergence() -> None:
    engine = RuntimeReplayEngine()
    hub = _build_hub()

    result = engine.run(
        ReplayEngineRequest(
            run_id="run-x8133-env",
            binding_context=_binding_context(hub),
            replay_governance={
                "governance_mode": "strict",
                "workspace_governance_level": 1,
                "scena_governance_level": 2,
                "workspace_id": "ws-x8133",
                "execution_allowed": False,
            },
        )
    )

    assert result.continuity_status == "diverged"
    assert result.governance_conformance_status == "fail"
    assert "governance.ingress.execution_allowed" in result.governance_divergence_aspects
    assert "governance.ingress.scena_vs_workspace_level" in result.governance_divergence_aspects


def test_runtime_replay_engine_classifies_security_posture_divergence() -> None:
    engine = RuntimeReplayEngine()
    hub = _build_hub()

    result = engine.run(
        ReplayEngineRequest(
            run_id="run-x8133-env",
            binding_context=_binding_context(hub),
            replay_posture={
                "security": {
                    "security_level": "untrusted",
                }
            },
        )
    )

    assert result.continuity_status == "diverged"
    assert result.security_posture_status == "fail"
    assert any(aspect == "security_posture.X8440" for aspect in result.security_divergence_aspects)


def test_replay_conformance_gate_is_deterministic() -> None:
    stage = run_replay_canonicalization_stage()
    gate_a = evaluate_replay_conformance_gate(stage)
    gate_b = evaluate_replay_conformance_gate(stage)

    assert isinstance(gate_a, ReplayConformanceGateResult)
    assert gate_a.canonical_payload() == gate_b.canonical_payload()
    assert gate_a.gate_status == "pass"
    assert gate_a.gate_hash != ""


def test_replay_conformance_gate_classifies_negative_paths() -> None:
    base = build_default_replay_engine_request()
    request = ReplayEngineRequest(
        run_id=base.run_id,
        binding_context=base.binding_context,
        replay_governance={
            "governance_mode": "strict",
            "workspace_governance_level": 1,
            "scena_governance_level": 2,
            "workspace_id": "ws-x8133",
            "execution_allowed": False,
        },
        replay_posture={
            "security": {
                "security_level": "untrusted",
            }
        },
    )
    scenarios = (
        ReplayEngineScenario(
            scenario_id="scenario_diverged",
            request=ReplayEngineRequest(
                run_id=base.run_id,
                binding_context=base.binding_context,
                live_baseline={"envelope_hash": "sha256:wrong"},
            ),
        ),
    )
    stage = run_replay_canonicalization_stage(request=request, scenarios=scenarios)
    gate = stage.replay_conformance_gate

    assert gate is not None
    assert gate.gate_status == "fail"
    assert "continuity_matrix.scenarios_diverged" in gate.divergence_aspects
    assert any(item.scenario_index == 0 for item in gate.failures)
