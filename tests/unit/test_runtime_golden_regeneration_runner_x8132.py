"""X.8.13.2 Delta 03 - Runtime golden regeneration runner tests."""

from __future__ import annotations

from dataclasses import replace
from datetime import datetime, timezone

import pytest

from chorais.execution import (
    GoldenRegenerationConformanceGateFailure,
    GoldenRegenerationConformanceGateResult,
    RuntimeReplayDivergenceError,
    RuntimeReplayPhase,
    RuntimeReplayResult,
    evaluate_golden_regeneration_conformance_gate,
    enforce_runtime_behavioral_conformance_gate,
    evaluate_runtime_behavioral_conformance_gate,
    run_golden_regeneration_canonicalization_stage,
    run_replay_canonicalization_stage,
    run_runtime_golden_regeneration,
)
from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.scena.execution_envelope import RuntimeBindingContext, build_scena_execution_envelope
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
        "workspace_id": "ws-x8132",
        "execution_allowed": True,
    },
    "security_contract": {
        "trust_level": "trusted",
        "workspace_id": "ws-x8132",
    },
    "precedence_contract": {
        "source_type_priority": {"workspace": 0},
    },
    "federation_contract": {
        "federation_boundary": "local",
    },
    "provenance_contract": {
        "source_type": "workspace",
        "source_id": "workspace:ws-x8132",
        "workspace_id": "ws-x8132",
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
            "run-x8132-env",
            ScenaConfig(
                run_id="run-x8132-env",
                assembly_id="asm.x8132",
                parameters_hash="sha256:x8132",
                created_at=datetime(2026, 5, 26, 12, 0, tzinfo=timezone.utc),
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
        workspace_id="ws-x8132",
        posture="production",
        security_level="trusted",
        timestamp=datetime(2026, 5, 26, 12, 0, tzinfo=timezone.utc),
        environment={
            "runtime_version": "1.0.0",
            "timestamp_recorded": "2026-05-26T12:00:00+00:00",
        },
    )


def test_runtime_golden_regeneration_runner_is_deterministic() -> None:
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x8132-env", binding_context=_binding_context(hub))
    golden_payload = {
        "golden_version": "1.0.0",
        "canonical_runtime": {
            "envelope_hash": envelope.envelope_hash,
            "scena_hash": envelope.provenance.scena_hash,
            "registry_hash": envelope.provenance.registry_hash,
        },
    }

    artifact_a = run_runtime_golden_regeneration(
        envelope=envelope,
        hub=hub,
        golden_payload=golden_payload,
        expected_scena_hash=envelope.provenance.scena_hash,
        expected_registry_hash=envelope.provenance.registry_hash,
    )
    artifact_b = run_runtime_golden_regeneration(
        envelope=envelope,
        hub=hub,
        golden_payload=golden_payload,
        expected_scena_hash=envelope.provenance.scena_hash,
        expected_registry_hash=envelope.provenance.registry_hash,
    )

    assert artifact_a.canonical_payload() == artifact_b.canonical_payload()
    assert artifact_a.continuity_hash != ""
    assert artifact_a.artifact_hash != ""
    assert artifact_a.handoff["continuity_status"] == "pass"
    assert artifact_a.conformance_gate["gate_passed"] is True
    assert artifact_a.conformance_gate["gate_status"] == "pass"


def test_runtime_behavioral_conformance_gate_reports_pass() -> None:
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x8132-env", binding_context=_binding_context(hub))
    golden_payload = {
        "golden_version": "1.0.0",
        "canonical_runtime": {
            "envelope_hash": envelope.envelope_hash,
            "scena_hash": envelope.provenance.scena_hash,
            "registry_hash": envelope.provenance.registry_hash,
        },
    }

    artifact = run_runtime_golden_regeneration(
        envelope=envelope,
        hub=hub,
        golden_payload=golden_payload,
        expected_scena_hash=envelope.provenance.scena_hash,
        expected_registry_hash=envelope.provenance.registry_hash,
    )
    gate = evaluate_runtime_behavioral_conformance_gate(
        replay_result=artifact.replay_result,
        handoff=artifact.handoff,
        continuity_hash=artifact.continuity_hash,
        artifact_hash=artifact.artifact_hash,
    )
    assert gate.gate_passed is True
    assert gate.gate_status == "pass"
    assert gate.gate_failures == ()
    assert gate.gate_hash != ""


def test_runtime_behavioral_conformance_gate_blocks_failures() -> None:
    replay_result = RuntimeReplayResult(
        succeeded=False,
        phase_completed=RuntimeReplayPhase.METADATA.value,
    )
    handoff = {
        "continuity_status": "fail",
        "behavioral_determinism_hash": "",
        "behavioral_replay_hash": "",
        "behavioral_golden_hash": "",
        "behavioral_equivalence_class": "",
        "continuity_failures": ["behavioral_equivalence_class"],
    }

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        enforce_runtime_behavioral_conformance_gate(
            replay_result=replay_result,
            handoff=handoff,
            continuity_hash="",
            artifact_hash="",
        )
    assert exc_info.value.phase == RuntimeReplayPhase.ENVELOPE.value
    assert exc_info.value.divergences[0]["aspect"].startswith("behavioral_conformance_gate.")


def test_runtime_golden_regeneration_blocks_on_behavioral_continuity_drift() -> None:
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x8132-env", binding_context=_binding_context(hub))
    golden_payload = {
        "golden_version": "1.0.0",
        "canonical_runtime": {"envelope_hash": envelope.envelope_hash},
    }

    runtime_metadata = dict(envelope.runtime_metadata)
    behavioral_matrix = dict(runtime_metadata.get("behavioral_matrix") or {})
    behavioral_matrix["equivalence_class"] = "sha256:drifted"
    runtime_metadata["behavioral_matrix"] = behavioral_matrix
    drifted_envelope = replace(envelope, runtime_metadata=runtime_metadata)

    with pytest.raises(RuntimeReplayDivergenceError) as exc_info:
        run_runtime_golden_regeneration(
            envelope=drifted_envelope,
            hub=hub,
            golden_payload=golden_payload,
            expected_scena_hash=drifted_envelope.provenance.scena_hash,
            expected_registry_hash=drifted_envelope.provenance.registry_hash,
        )
    assert exc_info.value.phase == "metadata_reconstruction"
    assert exc_info.value.divergences[0]["aspect"] == "behavioral_matrix.equivalence_class"


def test_golden_regeneration_canonicalization_stage_is_deterministic() -> None:
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x8132-env", binding_context=_binding_context(hub))
    golden_payload = {
        "golden_version": "1.0.0",
        "canonical_runtime": {
            "envelope_hash": envelope.envelope_hash,
            "scena_hash": envelope.provenance.scena_hash,
            "registry_hash": envelope.provenance.registry_hash,
        },
    }

    stage_a = run_golden_regeneration_canonicalization_stage(
        envelope=envelope,
        hub=hub,
        golden_payload=golden_payload,
        expected_scena_hash=envelope.provenance.scena_hash,
        expected_registry_hash=envelope.provenance.registry_hash,
    )
    stage_b = run_golden_regeneration_canonicalization_stage(
        envelope=envelope,
        hub=hub,
        golden_payload=golden_payload,
        expected_scena_hash=envelope.provenance.scena_hash,
        expected_registry_hash=envelope.provenance.registry_hash,
    )

    assert stage_a.canonical_payload() == stage_b.canonical_payload()
    assert stage_a.golden_regeneration_hash == stage_b.golden_regeneration_hash
    assert stage_a.status == "pass"
    assert stage_a.replay_to_golden_continuity_status == "pass"
    assert stage_a.behavioral_equivalence_class_present is True
    assert stage_a.determinism_fingerprints_present is True


def test_golden_regeneration_canonicalization_binding_payload_is_deterministic() -> None:
    stage_a = run_golden_regeneration_canonicalization_stage()
    stage_b = run_golden_regeneration_canonicalization_stage()

    assert stage_a.conformance_payload() == stage_b.conformance_payload()
    assert stage_a.golden_regeneration_hash == stage_b.golden_regeneration_hash
    assert stage_a.replay_canonicalization_hash_present is True
    assert stage_a.replay_continuity_matrix_hash_present is True
    assert stage_a.replay_behavioral_equivalence_class_present is True
    assert stage_a.replay_determinism_fingerprints_present is True
    assert stage_a.governance_conformance_status == "pass"
    assert stage_a.behavioral_continuity_status == "pass"
    assert stage_a.behavioral_determinism_fingerprints_present is True


def test_golden_regeneration_canonicalization_fails_on_replay_binding_divergence() -> None:
    replay_stage = run_replay_canonicalization_stage()
    drifted_replay_stage = replace(replay_stage, replay_to_golden_continuity_status="fail")

    stage = run_golden_regeneration_canonicalization_stage(replay_stage=drifted_replay_stage)
    aspects = [item.canonical_payload() for item in stage.diagnostic_aspects]

    assert stage.status == "fail"
    assert any(item["phase"] == "replay_binding" for item in aspects)
    assert any(item["aspect"] == "replay_to_golden_continuity_status" for item in aspects)


def test_golden_regeneration_canonicalization_fails_on_governance_binding_divergence() -> None:
    replay_stage = run_replay_canonicalization_stage()
    drifted_replay_stage = replace(
        replay_stage,
        governance_conformance_status="fail",
        governance_divergence_aspects=("governance.execution_allowed",),
    )

    stage = run_golden_regeneration_canonicalization_stage(replay_stage=drifted_replay_stage)
    aspects = [item.canonical_payload() for item in stage.diagnostic_aspects]

    assert stage.status == "fail"
    assert any(item["phase"] == "governance_binding" for item in aspects)
    assert any(item["aspect"] == "governance_conformance_status" for item in aspects)


def test_golden_regeneration_canonicalization_fails_on_behavioral_binding_divergence() -> None:
    replay_stage = run_replay_canonicalization_stage()
    hub = _build_hub()
    envelope = build_scena_execution_envelope("run-x8132-env", binding_context=_binding_context(hub))

    runtime_metadata = dict(envelope.runtime_metadata)
    behavioral_matrix = dict(runtime_metadata.get("behavioral_matrix") or {})
    behavioral_matrix["equivalence_class"] = "sha256:drifted"
    runtime_metadata["behavioral_matrix"] = behavioral_matrix
    drifted_envelope = replace(envelope, runtime_metadata=runtime_metadata)
    golden_payload = {
        "golden_version": "1.0.0",
        "canonical_runtime": {"envelope_hash": drifted_envelope.envelope_hash},
    }

    stage = run_golden_regeneration_canonicalization_stage(
        envelope=drifted_envelope,
        hub=hub,
        golden_payload=golden_payload,
        expected_scena_hash=drifted_envelope.provenance.scena_hash,
        expected_registry_hash=drifted_envelope.provenance.registry_hash,
        replay_stage=replay_stage,
    )
    aspects = [item.canonical_payload() for item in stage.diagnostic_aspects]

    assert stage.status == "fail"
    assert any(item["phase"] == "behavioral_binding" for item in aspects)
    assert any(item["aspect"].startswith("runtime_divergence.") for item in aspects)


def test_golden_regeneration_conformance_gate_is_deterministic() -> None:
    stage_a = run_golden_regeneration_canonicalization_stage()
    stage_b = run_golden_regeneration_canonicalization_stage()

    assert isinstance(stage_a.conformance_gate, GoldenRegenerationConformanceGateResult)
    assert isinstance(stage_b.conformance_gate, GoldenRegenerationConformanceGateResult)
    assert stage_a.conformance_gate is not None
    assert stage_b.conformance_gate is not None
    assert stage_a.conformance_gate.canonical_payload() == stage_b.conformance_gate.canonical_payload()
    assert stage_a.conformance_gate.gate_hash == stage_b.conformance_gate.gate_hash
    assert stage_a.conformance_gate.status == "pass"


def test_evaluate_golden_regeneration_conformance_gate_classifies_replay_binding_divergence() -> None:
    replay_stage = run_replay_canonicalization_stage()
    drifted = replace(replay_stage, replay_to_golden_continuity_status="fail")
    stage = run_golden_regeneration_canonicalization_stage(replay_stage=drifted)

    gate = evaluate_golden_regeneration_conformance_gate(stage)
    assert gate.status == "fail"
    assert any(item.phase == "replay_binding" for item in gate.failures)


def test_evaluate_golden_regeneration_conformance_gate_classifies_governance_and_behavioral_divergence() -> None:
    failures = (
        GoldenRegenerationConformanceGateFailure(
            phase="governance_binding",
            aspect="governance_conformance_status",
            divergence_classification="policy_violation",
        ),
        GoldenRegenerationConformanceGateFailure(
            phase="behavioral_binding",
            aspect="behavioral_continuity_status",
            divergence_classification="mismatch",
        ),
    )
    gate = GoldenRegenerationConformanceGateResult(status="fail", gate_hash="sha256:test", failures=failures)

    assert gate.status == "fail"
    assert gate.failures[0].phase == "governance_binding"
    assert gate.failures[1].phase == "behavioral_binding"
