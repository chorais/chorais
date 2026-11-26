"""X.8.13.2 Delta 03 - Runtime golden regeneration runner.

Runs deterministic replay, enforces replay-to-golden behavioral continuity,
and emits a canonical golden regeneration artifact payload.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Any, Mapping

from chorais.execution.runtime_cache import RuntimeExecutionCacheStore
from chorais.execution.runtime_replay import (
    RuntimeReplayDivergenceError,
    RuntimeReplayPhase,
    RuntimeReplayResult,
    build_replay_golden_handoff,
    replay_scena_execution,
    validate_replay_to_golden_continuity,
)
from chorais.runtime.replay_contract import canonical_hash
from chorais.scena.execution_envelope import RuntimeBindingContext, build_scena_execution_envelope
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig
from chorais.execution.admission import RuntimeRegistryHubBuilder


@dataclass(frozen=True, slots=True)
class RuntimeGoldenRegenerationArtifact:
    """Deterministic golden regeneration artifact for runtime replay surfaces."""

    replay_result: RuntimeReplayResult
    handoff: Mapping[str, Any]
    golden_payload: Mapping[str, Any]
    conformance_gate: Mapping[str, Any]
    continuity_hash: str
    artifact_hash: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "handoff", MappingProxyType(dict(self.handoff)))
        object.__setattr__(self, "golden_payload", MappingProxyType(dict(self.golden_payload)))
        object.__setattr__(self, "conformance_gate", MappingProxyType(dict(self.conformance_gate)))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "replay_result": self.replay_result.canonical_payload(),
            "handoff": dict(self.handoff),
            "golden_payload": dict(self.golden_payload),
            "conformance_gate": dict(self.conformance_gate),
            "continuity_hash": self.continuity_hash,
            "artifact_hash": self.artifact_hash,
        }


@dataclass(frozen=True, slots=True)
class RuntimeBehavioralConformanceGateResult:
    """Deterministic behavioral conformance gate outcome for runtime goldens."""

    gate_passed: bool
    gate_status: str
    gate_failures: tuple[str, ...]
    gate_hash: str
    evidence: Mapping[str, Any]

    def __post_init__(self) -> None:
        object.__setattr__(self, "gate_failures", tuple(self.gate_failures))
        object.__setattr__(self, "evidence", MappingProxyType(dict(self.evidence)))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "gate_passed": self.gate_passed,
            "gate_status": self.gate_status,
            "gate_failures": list(self.gate_failures),
            "gate_hash": self.gate_hash,
            "evidence": dict(self.evidence),
        }


@dataclass(frozen=True, slots=True)
class GoldenRegenerationCanonicalizationFailure:
    """Structured divergence row for golden regeneration canonicalization."""

    phase: str
    aspect: str
    divergence_classification: str

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "phase": self.phase,
            "aspect": self.aspect,
            "divergence_classification": self.divergence_classification,
        }


@dataclass(frozen=True, slots=True)
class GoldenRegenerationConformanceGateFailure:
    """Structured failure row for golden regeneration conformance gating."""

    phase: str
    aspect: str
    divergence_classification: str
    scenario_index: int | None = None

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "phase": self.phase,
            "aspect": self.aspect,
            "divergence_classification": self.divergence_classification,
            "scenario_index": self.scenario_index,
        }


@dataclass(frozen=True, slots=True)
class GoldenRegenerationConformanceGateResult:
    """Deterministic conformance gate outcome for golden regeneration canonicalization."""

    status: str
    gate_hash: str
    failures: tuple[GoldenRegenerationConformanceGateFailure, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "failures", tuple(self.failures))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "gate_hash": self.gate_hash,
            "failures": [item.canonical_payload() for item in self.failures],
        }

    def conformance_payload(self) -> dict[str, Any]:
        return self.canonical_payload()


@dataclass(frozen=True, slots=True)
class GoldenRegenerationCanonicalizationResult:
    """Deterministic canonicalization projection for golden regeneration stage."""

    status: str
    golden_regeneration_hash: str
    replay_canonicalization_hash_present: bool
    replay_continuity_matrix_hash_present: bool
    behavioral_equivalence_class_present: bool
    replay_behavioral_equivalence_class_present: bool
    replay_to_golden_continuity_status: str
    replay_determinism_fingerprints_present: bool
    determinism_fingerprints_present: bool
    governance_conformance_status: str
    governance_divergence_aspects: tuple[str, ...] = ()
    behavioral_determinism_fingerprints_present: bool = False
    behavioral_continuity_status: str = ""
    diagnostic_aspects: tuple[GoldenRegenerationCanonicalizationFailure, ...] = ()
    conformance_gate: GoldenRegenerationConformanceGateResult | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "diagnostic_aspects", tuple(self.diagnostic_aspects))
        object.__setattr__(self, "governance_divergence_aspects", tuple(self.governance_divergence_aspects))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "golden_regeneration_hash": self.golden_regeneration_hash,
            "replay_canonicalization_hash_present": self.replay_canonicalization_hash_present,
            "replay_continuity_matrix_hash_present": self.replay_continuity_matrix_hash_present,
            "behavioral_equivalence_class_present": self.behavioral_equivalence_class_present,
            "replay_behavioral_equivalence_class_present": self.replay_behavioral_equivalence_class_present,
            "replay_to_golden_continuity_status": self.replay_to_golden_continuity_status,
            "replay_determinism_fingerprints_present": self.replay_determinism_fingerprints_present,
            "determinism_fingerprints_present": self.determinism_fingerprints_present,
            "governance_conformance_status": self.governance_conformance_status,
            "governance_divergence_aspects": list(self.governance_divergence_aspects),
            "behavioral_determinism_fingerprints_present": self.behavioral_determinism_fingerprints_present,
            "behavioral_continuity_status": self.behavioral_continuity_status,
            "diagnostic_aspects": [item.canonical_payload() for item in self.diagnostic_aspects],
            "golden_regeneration_conformance_gate": (
                self.conformance_gate.canonical_payload()
                if self.conformance_gate is not None
                else None
            ),
        }

    def conformance_payload(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "golden_regeneration_status": self.status,
            "golden_regeneration_hash_present": bool(self.golden_regeneration_hash),
            "replay_canonicalization_hash_present": self.replay_canonicalization_hash_present,
            "replay_continuity_matrix_hash_present": self.replay_continuity_matrix_hash_present,
            "behavioral_equivalence_class_present": self.behavioral_equivalence_class_present,
            "replay_behavioral_equivalence_class_present": self.replay_behavioral_equivalence_class_present,
            "replay_to_golden_continuity_status": self.replay_to_golden_continuity_status,
            "replay_determinism_fingerprints_present": self.replay_determinism_fingerprints_present,
            "determinism_fingerprints_present": self.determinism_fingerprints_present,
            "governance_conformance_status": self.governance_conformance_status,
            "governance_divergence_aspects": list(self.governance_divergence_aspects),
            "behavioral_determinism_fingerprints_present": self.behavioral_determinism_fingerprints_present,
            "behavioral_continuity_status": self.behavioral_continuity_status,
            "binding_status": self.status,
            "replay_binding": {
                "status": "pass"
                if self.replay_canonicalization_hash_present
                and self.replay_continuity_matrix_hash_present
                and self.replay_to_golden_continuity_status == "pass"
                and self.replay_behavioral_equivalence_class_present
                and self.replay_determinism_fingerprints_present
                else "fail",
                "replay_canonicalization_hash_present": self.replay_canonicalization_hash_present,
                "replay_continuity_matrix_hash_present": self.replay_continuity_matrix_hash_present,
                "replay_to_golden_continuity_status": self.replay_to_golden_continuity_status,
                "replay_behavioral_equivalence_class_present": self.replay_behavioral_equivalence_class_present,
                "replay_determinism_fingerprints_present": self.replay_determinism_fingerprints_present,
            },
            "governance_binding": {
                "status": "pass" if self.governance_conformance_status == "pass" else "fail",
                "governance_conformance_status": self.governance_conformance_status,
                "governance_divergence_aspects": list(self.governance_divergence_aspects),
            },
            "behavioral_binding": {
                "status": "pass"
                if self.behavioral_equivalence_class_present
                and self.behavioral_determinism_fingerprints_present
                and self.behavioral_continuity_status == "pass"
                else "fail",
                "behavioral_equivalence_class_present": self.behavioral_equivalence_class_present,
                "behavioral_determinism_fingerprints_present": self.behavioral_determinism_fingerprints_present,
                "behavioral_continuity_status": self.behavioral_continuity_status,
            },
            "diagnostic_aspects": [item.canonical_payload() for item in self.diagnostic_aspects],
            "golden_regeneration_hash": self.golden_regeneration_hash,
            "golden_regeneration_conformance_gate": (
                self.conformance_gate.conformance_payload()
                if self.conformance_gate is not None
                else {}
            ),
            "golden_regeneration_gate_status": (
                self.conformance_gate.status
                if self.conformance_gate is not None
                else "fail"
            ),
            "golden_regeneration_gate_hash_present": (
                bool(self.conformance_gate.gate_hash)
                if self.conformance_gate is not None
                else False
            ),
        }


def evaluate_golden_regeneration_conformance_gate(
    stage: GoldenRegenerationCanonicalizationResult,
) -> GoldenRegenerationConformanceGateResult:
    """Evaluate deterministic conformance gate over golden regeneration bindings."""
    failures: list[GoldenRegenerationConformanceGateFailure] = []

    if stage.status != "pass":
        if stage.diagnostic_aspects:
            failures.extend(
                GoldenRegenerationConformanceGateFailure(
                    phase="golden_canonicalization",
                    aspect=f"canonicalization.{item.aspect}",
                    divergence_classification=item.divergence_classification,
                )
                for item in stage.diagnostic_aspects
            )
        else:
            failures.append(
                GoldenRegenerationConformanceGateFailure(
                    phase="golden_canonicalization",
                    aspect="canonicalization.status",
                    divergence_classification="stage_failure",
                )
            )

    replay_checks = {
        "replay_canonicalization_hash_present": stage.replay_canonicalization_hash_present,
        "replay_continuity_matrix_hash_present": stage.replay_continuity_matrix_hash_present,
        "replay_to_golden_continuity_status": stage.replay_to_golden_continuity_status == "pass",
        "replay_behavioral_equivalence_class_present": stage.replay_behavioral_equivalence_class_present,
        "replay_determinism_fingerprints_present": stage.replay_determinism_fingerprints_present,
    }
    failures.extend(
        GoldenRegenerationConformanceGateFailure(
            phase="replay_binding",
            aspect=aspect,
            divergence_classification="missing" if value is False else "mismatch",
        )
        for aspect, value in replay_checks.items()
        if not value
    )

    if stage.governance_conformance_status != "pass":
        failures.append(
            GoldenRegenerationConformanceGateFailure(
                phase="governance_binding",
                aspect="governance_conformance_status",
                divergence_classification="policy_violation",
            )
        )
    failures.extend(
        GoldenRegenerationConformanceGateFailure(
            phase="governance_binding",
            aspect=f"governance_divergence.{aspect}",
            divergence_classification="policy_violation",
        )
        for aspect in stage.governance_divergence_aspects
    )

    behavioral_checks = {
        "behavioral_equivalence_class_present": stage.behavioral_equivalence_class_present,
        "behavioral_determinism_fingerprints_present": stage.behavioral_determinism_fingerprints_present,
        "behavioral_continuity_status": stage.behavioral_continuity_status == "pass",
    }
    failures.extend(
        GoldenRegenerationConformanceGateFailure(
            phase="behavioral_binding",
            aspect=aspect,
            divergence_classification="missing" if value is False else "mismatch",
        )
        for aspect, value in behavioral_checks.items()
        if not value
    )

    determinism_checks = {
        "determinism_fingerprints_present": stage.determinism_fingerprints_present,
        "replay_determinism_fingerprints_present": stage.replay_determinism_fingerprints_present,
        "behavioral_determinism_fingerprints_present": stage.behavioral_determinism_fingerprints_present,
    }
    failures.extend(
        GoldenRegenerationConformanceGateFailure(
            phase="determinism",
            aspect=aspect,
            divergence_classification="missing",
        )
        for aspect, value in determinism_checks.items()
        if not value
    )

    status = "pass" if not failures else "fail"
    gate_hash = canonical_hash(
        {
            "status": status,
            "failure_aspects": [item.canonical_payload() for item in failures],
            "golden_regeneration_hash": stage.golden_regeneration_hash,
            "replay_binding": {
                "replay_canonicalization_hash_present": stage.replay_canonicalization_hash_present,
                "replay_continuity_matrix_hash_present": stage.replay_continuity_matrix_hash_present,
                "replay_to_golden_continuity_status": stage.replay_to_golden_continuity_status,
                "replay_behavioral_equivalence_class_present": stage.replay_behavioral_equivalence_class_present,
                "replay_determinism_fingerprints_present": stage.replay_determinism_fingerprints_present,
            },
            "governance_binding": {
                "governance_conformance_status": stage.governance_conformance_status,
                "governance_divergence_aspects": list(stage.governance_divergence_aspects),
            },
            "behavioral_binding": {
                "behavioral_equivalence_class_present": stage.behavioral_equivalence_class_present,
                "behavioral_determinism_fingerprints_present": stage.behavioral_determinism_fingerprints_present,
                "behavioral_continuity_status": stage.behavioral_continuity_status,
            },
            "determinism": {
                "determinism_fingerprints_present": stage.determinism_fingerprints_present,
            },
        }
    )
    return GoldenRegenerationConformanceGateResult(
        status=status,
        gate_hash=gate_hash,
        failures=tuple(failures),
    )


class _DefaultStageProvider:
    def invoke(self, request, context):
        del request, context
        return {"output": "ok"}


class _DefaultStagePipe:
    def __call__(self, input, *, context=None):
        del context
        return input


def _build_default_golden_stage_inputs() -> tuple[Any, Any, dict[str, Any], str, str]:
    scena_metadata = {
        "governance_contract": {
            "workspace_id": "ws-x8134",
            "execution_allowed": True,
        },
        "security_contract": {
            # G3-T2 governance schema version convergence: golden stage scena
            # fixtures must carry canonical operational security metadata.
            "trust_level": "trusted",
            "asset_trust_levels": {},
            "workspace_id": "ws-x8134",
            "provenance_trust_minimum": "authorized",
            "immutable_subject": True,
            "allow_promotion": True,
            "allow_retrieval": True,
            "allow_replay": True,
            "allow_cross_workspace": False,
            "allow_remote_execution": False,
            "allowed_postures": ["restricted", "production"],
        },
        "precedence_contract": {
            "source_type_priority": {"workspace": 0},
        },
        "federation_contract": {
            "federation_boundary": "local",
        },
        "provenance_contract": {
            "source_type": "workspace",
            "source_id": "workspace:ws-x8134",
            "workspace_id": "ws-x8134",
        },
        "scena_lifecycle_contract": {
            "state": "ACTIVE",
            "storage_tier": "HOT",
        },
    }
    hub = (
        RuntimeRegistryHubBuilder()
        .with_provider("openai", _DefaultStageProvider(), identity_version="1.0")
        .with_persona("analyst@1.0", {"name": "analyst"})
        .with_pipe("sanitize", _DefaultStagePipe(), identity_version="1.0")
        .with_scena_entry(
            "run-x8134-env",
            ScenaConfig(
                run_id="run-x8134-env",
                assembly_id="asm.x8134",
                parameters_hash="sha256:x8134",
                created_at=datetime(2026, 5, 26, 14, 0, tzinfo=timezone.utc),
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
            metadata_extensions=scena_metadata,
        )
        .build()
    )
    envelope = build_scena_execution_envelope(
        "run-x8134-env",
        binding_context=RuntimeBindingContext(
            hub=hub,
            workspace_id="ws-x8134",
            posture="production",
            security_level="trusted",
            timestamp=datetime(2026, 5, 26, 14, 0, tzinfo=timezone.utc),
            environment={
                "runtime_version": "1.0.0",
                "timestamp_recorded": "2026-05-26T14:00:00+00:00",
            },
        ),
    )
    golden_payload = {
        "golden_version": "1.0.0",
        "canonical_runtime": {
            "envelope_hash": envelope.envelope_hash,
            "scena_hash": envelope.provenance.scena_hash,
            "registry_hash": envelope.provenance.registry_hash,
        },
    }
    return envelope, hub, golden_payload, envelope.provenance.scena_hash, envelope.provenance.registry_hash


def run_golden_regeneration_canonicalization_stage(
    *,
    envelope: Any | None = None,
    hub: Any | None = None,
    golden_payload: Mapping[str, Any] | None = None,
    cache_store: RuntimeExecutionCacheStore | None = None,
    expected_scena_hash: str | None = None,
    expected_registry_hash: str | None = None,
    replay_stage: Any | None = None,
) -> GoldenRegenerationCanonicalizationResult:
    """Run deterministic golden regeneration canonicalization stage for conformance pipelines."""
    if envelope is None or hub is None or golden_payload is None:
        envelope, hub, golden_payload, expected_scena_hash, expected_registry_hash = _build_default_golden_stage_inputs()

    runtime_divergence_aspects: tuple[str, ...] = ()
    artifact_hash_present = False
    continuity_hash_present = False
    gate_hash_present = False
    try:
        artifact = run_runtime_golden_regeneration(
            envelope=envelope,
            hub=hub,
            golden_payload=golden_payload,
            cache_store=cache_store,
            expected_scena_hash=expected_scena_hash,
            expected_registry_hash=expected_registry_hash,
        )
        continuity_status = str(artifact.handoff.get("continuity_status") or "")
        behavioral_equivalence_class_present = bool(artifact.handoff.get("behavioral_equivalence_class"))
        determinism_fingerprints_present = all(
            bool(artifact.handoff.get(field))
            for field in (
                "behavioral_determinism_hash",
                "behavioral_replay_hash",
                "behavioral_golden_hash",
            )
        )
        gate_status = str((artifact.conformance_gate or {}).get("gate_status") or "")
        gate_failures = tuple(str(item) for item in (artifact.conformance_gate or {}).get("gate_failures", ()))
        artifact_hash_present = bool(artifact.artifact_hash)
        continuity_hash_present = bool(artifact.continuity_hash)
        gate_hash_present = bool((artifact.conformance_gate or {}).get("gate_hash"))
    except RuntimeReplayDivergenceError as exc:
        continuity_status = "fail"
        behavioral_equivalence_class_present = False
        determinism_fingerprints_present = False
        gate_status = "fail"
        gate_failures = tuple(
            str((item.get("aspect") if isinstance(item, dict) else "") or "")
            for item in (exc.divergences or [])
        )
        runtime_divergence_aspects = tuple(
            str((item.get("aspect") if isinstance(item, dict) else "") or "")
            for item in (exc.divergences or [])
        )

    if replay_stage is None:
        from chorais.execution.replay_engine import run_replay_canonicalization_stage

        replay_stage = run_replay_canonicalization_stage()

    replay_canonicalization_hash_present = bool(getattr(replay_stage, "replay_canonicalization_hash", ""))
    replay_continuity_matrix_hash_present = bool(getattr(replay_stage, "continuity_matrix_hash", ""))
    replay_to_golden_continuity_status = str(getattr(replay_stage, "replay_to_golden_continuity_status", ""))
    replay_behavioral_equivalence_class_present = bool(getattr(replay_stage, "behavioral_equivalence_class", ""))
    replay_determinism_fingerprints_present = bool(getattr(replay_stage, "replay_determinism_fingerprint", "")) and all(
        bool(getattr(item, "determinism_fingerprint", ""))
        for item in tuple(getattr(getattr(replay_stage, "continuity_matrix", None), "entries", ()) or ())
    )

    governance_conformance_status = str(getattr(replay_stage, "governance_conformance_status", "fail"))
    governance_divergence_aspects = tuple(str(item) for item in getattr(replay_stage, "governance_divergence_aspects", ()))

    normalized_replay_continuity_binding_hash = canonical_hash(
        {
            "matrix_hash_present": replay_continuity_matrix_hash_present,
            "matrix_summary": dict(getattr(getattr(replay_stage, "continuity_matrix", None), "summary", {}) or {}),
            "entry_shape": [
                {
                    "scenario_id": str(getattr(item, "scenario_id", "")),
                    "continuity_status": str(getattr(item, "continuity_status", "")),
                    "diagnostic_count": int(getattr(item, "diagnostic_count", 0)),
                    "conformance_gate_status": str(getattr(item, "conformance_gate_status", "")),
                    "determinism_fingerprint_present": bool(getattr(item, "determinism_fingerprint", "")),
                }
                for item in tuple(getattr(getattr(replay_stage, "continuity_matrix", None), "entries", ()) or ())
            ],
        }
    )

    behavioral_determinism_fingerprints_present = determinism_fingerprints_present
    behavioral_continuity_status = continuity_status

    diagnostics: list[GoldenRegenerationCanonicalizationFailure] = []
    if not replay_canonicalization_hash_present:
        diagnostics.append(
            GoldenRegenerationCanonicalizationFailure(
                phase="replay_binding",
                aspect="replay_canonicalization_hash.present",
                divergence_classification="missing",
            )
        )
    if not replay_continuity_matrix_hash_present:
        diagnostics.append(
            GoldenRegenerationCanonicalizationFailure(
                phase="replay_binding",
                aspect="replay_continuity_matrix_hash.present",
                divergence_classification="missing",
            )
        )
    if replay_to_golden_continuity_status != "pass":
        diagnostics.append(
            GoldenRegenerationCanonicalizationFailure(
                phase="replay_binding",
                aspect="replay_to_golden_continuity_status",
                divergence_classification="mismatch",
            )
        )
    if not replay_behavioral_equivalence_class_present:
        diagnostics.append(
            GoldenRegenerationCanonicalizationFailure(
                phase="replay_binding",
                aspect="replay_behavioral_equivalence_class.present",
                divergence_classification="missing",
            )
        )
    if not replay_determinism_fingerprints_present:
        diagnostics.append(
            GoldenRegenerationCanonicalizationFailure(
                phase="replay_binding",
                aspect="replay_determinism_fingerprints.present",
                divergence_classification="missing",
            )
        )

    if governance_conformance_status != "pass":
        diagnostics.append(
            GoldenRegenerationCanonicalizationFailure(
                phase="governance_binding",
                aspect="governance_conformance_status",
                divergence_classification="policy_violation",
            )
        )
    if governance_divergence_aspects:
        diagnostics.extend(
            GoldenRegenerationCanonicalizationFailure(
                phase="governance_binding",
                aspect=f"governance_divergence.{aspect}",
                divergence_classification="policy_violation",
            )
            for aspect in governance_divergence_aspects
        )

    if behavioral_continuity_status != "pass":
        diagnostics.append(
            GoldenRegenerationCanonicalizationFailure(
                phase="behavioral_binding",
                aspect="behavioral_continuity_status",
                divergence_classification="mismatch",
            )
        )
    if not behavioral_equivalence_class_present:
        diagnostics.append(
            GoldenRegenerationCanonicalizationFailure(
                phase="behavioral_binding",
                aspect="behavioral_equivalence_class.present",
                divergence_classification="missing",
            )
        )
    if not behavioral_determinism_fingerprints_present:
        diagnostics.append(
            GoldenRegenerationCanonicalizationFailure(
                phase="behavioral_binding",
                aspect="behavioral_determinism_fingerprints.present",
                divergence_classification="missing",
            )
        )
    if runtime_divergence_aspects:
        diagnostics.extend(
            GoldenRegenerationCanonicalizationFailure(
                phase="behavioral_binding",
                aspect=f"runtime_divergence.{aspect}",
                divergence_classification="mismatch",
            )
            for aspect in runtime_divergence_aspects
            if aspect
        )
    if gate_status != "pass":
        diagnostics.append(
            GoldenRegenerationCanonicalizationFailure(
                phase="behavioral_conformance_gate",
                aspect="gate_status",
                divergence_classification="stage_failure",
            )
        )
    if gate_failures:
        diagnostics.extend(
            GoldenRegenerationCanonicalizationFailure(
                phase="behavioral_conformance_gate",
                aspect=f"gate_failure.{failure}",
                divergence_classification="stage_failure",
            )
            for failure in gate_failures
        )

    stable_projection = {
        "replay_canonicalization_hash": str(getattr(replay_stage, "replay_canonicalization_hash", "")),
        "replay_continuity_matrix_hash": normalized_replay_continuity_binding_hash,
        "replay_to_golden_continuity_status": replay_to_golden_continuity_status,
        "replay_canonicalization_hash_present": replay_canonicalization_hash_present,
        "replay_continuity_matrix_hash_present": replay_continuity_matrix_hash_present,
        "replay_behavioral_equivalence_class_present": replay_behavioral_equivalence_class_present,
        "replay_determinism_fingerprints_present": replay_determinism_fingerprints_present,
        "governance_conformance_status": governance_conformance_status,
        "governance_divergence_aspects": list(governance_divergence_aspects),
        "governance_divergence_aspects_present": bool(governance_divergence_aspects),
        "behavioral_continuity_status": behavioral_continuity_status,
        "behavioral_equivalence_class_present": behavioral_equivalence_class_present,
        "behavioral_determinism_fingerprints_present": behavioral_determinism_fingerprints_present,
        "determinism_fingerprints_present": determinism_fingerprints_present,
        "artifact_hash_present": artifact_hash_present,
        "continuity_hash_present": continuity_hash_present,
        "behavioral_conformance_gate_status": gate_status,
        "behavioral_conformance_gate_hash_present": gate_hash_present,
        "diagnostic_aspects": [item.canonical_payload() for item in diagnostics],
    }
    golden_regeneration_hash = canonical_hash(stable_projection)
    status = "pass" if not diagnostics else "fail"
    stage = GoldenRegenerationCanonicalizationResult(
        status=status,
        golden_regeneration_hash=golden_regeneration_hash,
        replay_canonicalization_hash_present=replay_canonicalization_hash_present,
        replay_continuity_matrix_hash_present=replay_continuity_matrix_hash_present,
        behavioral_equivalence_class_present=behavioral_equivalence_class_present,
        replay_behavioral_equivalence_class_present=replay_behavioral_equivalence_class_present,
        replay_to_golden_continuity_status=replay_to_golden_continuity_status,
        replay_determinism_fingerprints_present=replay_determinism_fingerprints_present,
        determinism_fingerprints_present=determinism_fingerprints_present,
        governance_conformance_status=governance_conformance_status,
        governance_divergence_aspects=governance_divergence_aspects,
        behavioral_determinism_fingerprints_present=behavioral_determinism_fingerprints_present,
        behavioral_continuity_status=behavioral_continuity_status,
        diagnostic_aspects=tuple(diagnostics),
    )
    gate = evaluate_golden_regeneration_conformance_gate(stage)
    return GoldenRegenerationCanonicalizationResult(
        status=stage.status,
        golden_regeneration_hash=stage.golden_regeneration_hash,
        replay_canonicalization_hash_present=stage.replay_canonicalization_hash_present,
        replay_continuity_matrix_hash_present=stage.replay_continuity_matrix_hash_present,
        behavioral_equivalence_class_present=stage.behavioral_equivalence_class_present,
        replay_behavioral_equivalence_class_present=stage.replay_behavioral_equivalence_class_present,
        replay_to_golden_continuity_status=stage.replay_to_golden_continuity_status,
        replay_determinism_fingerprints_present=stage.replay_determinism_fingerprints_present,
        determinism_fingerprints_present=stage.determinism_fingerprints_present,
        governance_conformance_status=stage.governance_conformance_status,
        governance_divergence_aspects=stage.governance_divergence_aspects,
        behavioral_determinism_fingerprints_present=stage.behavioral_determinism_fingerprints_present,
        behavioral_continuity_status=stage.behavioral_continuity_status,
        diagnostic_aspects=stage.diagnostic_aspects,
        conformance_gate=gate,
    )


def evaluate_runtime_behavioral_conformance_gate(
    *,
    replay_result: RuntimeReplayResult,
    handoff: Mapping[str, Any],
    continuity_hash: str,
    artifact_hash: str,
) -> RuntimeBehavioralConformanceGateResult:
    """Evaluate deterministic behavioral conformance gate checks."""
    checks = {
        "replay_succeeded": bool(replay_result.succeeded),
        "replay_phase_completed": replay_result.phase_completed == RuntimeReplayPhase.ENVELOPE.value,
        "handoff_continuity_pass": str(handoff.get("continuity_status") or "").strip().lower() == "pass",
        "handoff_behavioral_determinism_hash": bool(str(handoff.get("behavioral_determinism_hash") or "").strip()),
        "handoff_behavioral_replay_hash": bool(str(handoff.get("behavioral_replay_hash") or "").strip()),
        "handoff_behavioral_golden_hash": bool(str(handoff.get("behavioral_golden_hash") or "").strip()),
        "handoff_behavioral_equivalence_class": bool(str(handoff.get("behavioral_equivalence_class") or "").strip()),
        "continuity_hash_present": bool(str(continuity_hash).strip()),
        "artifact_hash_present": bool(str(artifact_hash).strip()),
    }
    failures = tuple(key for key, status in checks.items() if not status)
    gate_status = "pass" if not failures else "fail"
    gate_hash = canonical_hash(
        {
            "gate_status": gate_status,
            "checks": checks,
            "failure_count": len(failures),
        }
    )
    evidence = {
        "checks": checks,
        "failure_count": len(failures),
        "handoff_continuity_failures": list(handoff.get("continuity_failures") or []),
        "replay_envelope_hash": replay_result.envelope_hash,
    }
    return RuntimeBehavioralConformanceGateResult(
        gate_passed=gate_status == "pass",
        gate_status=gate_status,
        gate_failures=failures,
        gate_hash=gate_hash,
        evidence=evidence,
    )


def enforce_runtime_behavioral_conformance_gate(
    *,
    replay_result: RuntimeReplayResult,
    handoff: Mapping[str, Any],
    continuity_hash: str,
    artifact_hash: str,
) -> RuntimeBehavioralConformanceGateResult:
    """Enforce behavioral conformance gate with BLOCK semantics on failure."""
    gate_result = evaluate_runtime_behavioral_conformance_gate(
        replay_result=replay_result,
        handoff=handoff,
        continuity_hash=continuity_hash,
        artifact_hash=artifact_hash,
    )
    if gate_result.gate_passed:
        return gate_result

    divergences = [
        {
            "phase": RuntimeReplayPhase.ENVELOPE.value,
            "aspect": f"behavioral_conformance_gate.{failure}",
            "expected": True,
            "actual": False,
        }
        for failure in gate_result.gate_failures
    ]
    raise RuntimeReplayDivergenceError(
        f"Behavioral conformance gate failure: {gate_result.gate_failures[0]}",
        phase=RuntimeReplayPhase.ENVELOPE.value,
        divergences=divergences,
    )


def run_runtime_golden_regeneration(
    *,
    envelope: Any,
    hub: Any,
    golden_payload: Mapping[str, Any],
    cache_store: RuntimeExecutionCacheStore | None = None,
    expected_scena_hash: str | None = None,
    expected_registry_hash: str | None = None,
) -> RuntimeGoldenRegenerationArtifact:
    """Generate runtime golden artifact with hard continuity enforcement.

    Continuity checks are enforced during generation via
    replay->golden handoff validation and will raise
    ``RuntimeReplayDivergenceError`` on any mismatch.
    """
    replay_result = replay_scena_execution(
        envelope,
        hub=hub,
        cache_store=cache_store,
        expected_scena_hash=expected_scena_hash,
        expected_registry_hash=expected_registry_hash,
    )

    divergences = validate_replay_to_golden_continuity(
        envelope=envelope,
        replay_result=replay_result,
        golden_payload=golden_payload,
    )
    if divergences:
        raise RuntimeReplayDivergenceError(
            f"Golden regeneration continuity failure: {divergences[0].aspect}",
            phase=divergences[0].phase,
            divergences=[item.canonical_payload() for item in divergences],
        )

    handoff = build_replay_golden_handoff(
        envelope=envelope,
        replay_result=replay_result,
        golden_payload=golden_payload,
    )
    handoff_payload = handoff.canonical_payload()
    continuity_hash = canonical_hash(
        {
            "replay_hash": replay_result.envelope_hash,
            "behavioral_equivalence_class": handoff_payload.get("behavioral_equivalence_class"),
            "behavioral_determinism_hash": handoff_payload.get("behavioral_determinism_hash"),
            "behavioral_golden_hash": handoff_payload.get("behavioral_golden_hash"),
        }
    )
    artifact_payload = {
        "replay_result": replay_result.canonical_payload(),
        "handoff": handoff_payload,
        "golden_payload": dict(golden_payload),
        "continuity_hash": continuity_hash,
    }
    artifact_hash = canonical_hash(artifact_payload)
    gate_result = enforce_runtime_behavioral_conformance_gate(
        replay_result=replay_result,
        handoff=handoff_payload,
        continuity_hash=continuity_hash,
        artifact_hash=artifact_hash,
    )

    return RuntimeGoldenRegenerationArtifact(
        replay_result=replay_result,
        handoff=handoff_payload,
        golden_payload=dict(golden_payload),
        conformance_gate=gate_result.canonical_payload(),
        continuity_hash=continuity_hash,
        artifact_hash=artifact_hash,
    )
