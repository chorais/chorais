"""X.8.13.3 Delta 01 - Authoritative runtime replay engine.

Provides a first-class replay API that normalizes replay ingress,
reconstructs canonical execution envelopes, executes replay through
authoritative runtime surfaces, and compares continuity against live/golden
baselines with structured diagnostics.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Any, Mapping

from chorais.execution.golden_regeneration_runner import (
    RuntimeGoldenRegenerationArtifact,
    run_runtime_golden_regeneration,
)
from chorais.execution.runtime_security_enforcement import enforce_security_posture
from chorais.execution.runtime_replay import (
    RuntimeReplayDivergenceError,
    RuntimeReplayResult,
    replay_scena_execution,
)
from chorais.runtime.replay_contract import canonical_hash
from chorais.scena.execution_envelope import (
    RuntimeBindingContext,
    ScenaExecutionEnvelope,
    build_scena_execution_envelope,
)
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig
from chorais.execution.admission import RuntimeRegistryHubBuilder


@dataclass(frozen=True, slots=True)
class ReplayEngineDiagnostic:
    """Structured replay engine divergence diagnostic."""

    phase: str
    aspect: str
    expected: Any
    actual: Any
    severity: str = "error"

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "phase": self.phase,
            "aspect": self.aspect,
            "expected": self.expected,
            "actual": self.actual,
            "severity": self.severity,
        }


@dataclass(frozen=True, slots=True)
class ReplayEngineRequest:
    """First-class replay engine request payload."""

    run_id: str
    binding_context: RuntimeBindingContext
    replay_signal: str = "replay"
    replay_metadata: Mapping[str, Any] = MappingProxyType({})
    replay_posture: Mapping[str, Any] = MappingProxyType({})
    replay_governance: Mapping[str, Any] = MappingProxyType({})
    golden_payload: Mapping[str, Any] | None = None
    live_baseline: Mapping[str, Any] | None = None
    golden_baseline: Mapping[str, Any] | None = None
    enforce_baselines: bool = False

    def __post_init__(self) -> None:
        object.__setattr__(self, "replay_metadata", MappingProxyType(dict(self.replay_metadata)))
        object.__setattr__(self, "replay_posture", MappingProxyType(dict(self.replay_posture)))
        object.__setattr__(self, "replay_governance", MappingProxyType(dict(self.replay_governance)))
        if self.golden_payload is not None:
            object.__setattr__(self, "golden_payload", MappingProxyType(dict(self.golden_payload)))
        if self.live_baseline is not None:
            object.__setattr__(self, "live_baseline", MappingProxyType(dict(self.live_baseline)))
        if self.golden_baseline is not None:
            object.__setattr__(self, "golden_baseline", MappingProxyType(dict(self.golden_baseline)))


@dataclass(frozen=True, slots=True)
class ReplayEngineResult:
    """Replay engine execution result with continuity evidence."""

    ingress: Mapping[str, Any]
    envelope: ScenaExecutionEnvelope
    replay_result: RuntimeReplayResult
    golden_artifact: RuntimeGoldenRegenerationArtifact
    diagnostics: tuple[ReplayEngineDiagnostic, ...]
    continuity_status: str
    behavioral_equivalence_match: bool
    determinism_fingerprint: str
    governance_conformance_status: str
    security_posture_status: str
    governance_divergence_aspects: tuple[str, ...] = ()
    security_divergence_aspects: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "ingress", MappingProxyType(dict(self.ingress)))
        object.__setattr__(self, "diagnostics", tuple(self.diagnostics))
        object.__setattr__(self, "governance_divergence_aspects", tuple(self.governance_divergence_aspects))
        object.__setattr__(self, "security_divergence_aspects", tuple(self.security_divergence_aspects))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "ingress": dict(self.ingress),
            "envelope_hash": self.envelope.envelope_hash,
            "replay_result": self.replay_result.canonical_payload(),
            "golden_artifact": self.golden_artifact.canonical_payload(),
            "diagnostics": [item.canonical_payload() for item in self.diagnostics],
            "continuity_status": self.continuity_status,
            "behavioral_equivalence_match": self.behavioral_equivalence_match,
            "determinism_fingerprint": self.determinism_fingerprint,
            "governance_conformance_status": self.governance_conformance_status,
            "security_posture_status": self.security_posture_status,
            "governance_divergence_aspects": list(self.governance_divergence_aspects),
            "security_divergence_aspects": list(self.security_divergence_aspects),
        }


@dataclass(frozen=True, slots=True)
class ReplayEngineScenario:
    """Named replay scenario entry for matrix execution."""

    scenario_id: str
    request: ReplayEngineRequest


@dataclass(frozen=True, slots=True)
class ReplayContinuityMatrixEntry:
    """Single continuity matrix row for a replay scenario."""

    scenario_id: str
    continuity_status: str
    diagnostic_count: int
    behavioral_equivalence_match: bool
    replay_phase_completed: str
    conformance_gate_status: str
    determinism_fingerprint: str
    governance_conformance_status: str
    security_posture_status: str

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "scenario_id": self.scenario_id,
            "continuity_status": self.continuity_status,
            "diagnostic_count": self.diagnostic_count,
            "behavioral_equivalence_match": self.behavioral_equivalence_match,
            "replay_phase_completed": self.replay_phase_completed,
            "conformance_gate_status": self.conformance_gate_status,
            "determinism_fingerprint": self.determinism_fingerprint,
            "governance_conformance_status": self.governance_conformance_status,
            "security_posture_status": self.security_posture_status,
        }


@dataclass(frozen=True, slots=True)
class ReplayContinuityMatrixResult:
    """Deterministic multi-scenario replay continuity matrix output."""

    entries: tuple[ReplayContinuityMatrixEntry, ...]
    diagnostics: tuple[ReplayEngineDiagnostic, ...]
    summary: Mapping[str, Any]
    matrix_hash: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "entries", tuple(self.entries))
        object.__setattr__(self, "diagnostics", tuple(self.diagnostics))
        object.__setattr__(self, "summary", MappingProxyType(dict(self.summary)))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "entries": [item.canonical_payload() for item in self.entries],
            "diagnostics": [item.canonical_payload() for item in self.diagnostics],
            "summary": dict(self.summary),
            "matrix_hash": self.matrix_hash,
        }


@dataclass(frozen=True, slots=True)
class ReplayCanonicalizationStageResult:
    """Replay canonicalization stage output for conformance pipelines."""

    replay_result: ReplayEngineResult
    continuity_matrix: ReplayContinuityMatrixResult
    replay_diagnostics: tuple[ReplayEngineDiagnostic, ...]
    replay_to_golden_continuity_status: str
    behavioral_equivalence_class: str
    replay_determinism_fingerprint: str
    continuity_matrix_hash: str
    golden_regeneration_hash: str
    golden_continuity_hash: str
    replay_canonicalization_hash: str
    governance_conformance_status: str
    security_posture_status: str
    governance_divergence_aspects: tuple[str, ...] = ()
    security_divergence_aspects: tuple[str, ...] = ()
    replay_conformance_gate: ReplayConformanceGateResult | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "replay_diagnostics", tuple(self.replay_diagnostics))
        object.__setattr__(self, "governance_divergence_aspects", tuple(self.governance_divergence_aspects))
        object.__setattr__(self, "security_divergence_aspects", tuple(self.security_divergence_aspects))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "replay_result": self.replay_result.canonical_payload(),
            "continuity_matrix": self.continuity_matrix.canonical_payload(),
            "replay_diagnostics": [item.canonical_payload() for item in self.replay_diagnostics],
            "replay_to_golden_continuity_status": self.replay_to_golden_continuity_status,
            "behavioral_equivalence_class": self.behavioral_equivalence_class,
            "replay_determinism_fingerprint": self.replay_determinism_fingerprint,
            "continuity_matrix_hash": self.continuity_matrix_hash,
            "golden_regeneration_hash": self.golden_regeneration_hash,
            "golden_continuity_hash": self.golden_continuity_hash,
            "replay_canonicalization_hash": self.replay_canonicalization_hash,
            "governance_conformance_status": self.governance_conformance_status,
            "security_posture_status": self.security_posture_status,
            "governance_divergence_aspects": list(self.governance_divergence_aspects),
            "security_divergence_aspects": list(self.security_divergence_aspects),
            "replay_conformance_gate": (
                self.replay_conformance_gate.canonical_payload()
                if self.replay_conformance_gate is not None
                else None
            ),
        }

    def conformance_payload(self) -> dict[str, Any]:
        """Reduced payload intended for conformance summary hashing."""
        return {
            "status": "pass" if self.replay_to_golden_continuity_status == "pass" else "fail",
            "replay_to_golden_continuity_status": self.replay_to_golden_continuity_status,
            "diagnostic_count": len(self.replay_diagnostics),
            "replay_determinism_fingerprint_present": bool(self.replay_determinism_fingerprint),
            "continuity_matrix_hash_present": bool(self.continuity_matrix_hash),
            "continuity_matrix_summary": dict(self.continuity_matrix.summary),
            "behavioral_equivalence_class_present": bool(self.behavioral_equivalence_class),
            "golden_regeneration_hash_present": bool(self.golden_regeneration_hash),
            "golden_continuity_hash_present": bool(self.golden_continuity_hash),
            "replay_canonicalization_hash": self.replay_canonicalization_hash,
            "governance_conformance_status": self.governance_conformance_status,
            "security_posture_status": self.security_posture_status,
            "governance_divergence_aspects": list(self.governance_divergence_aspects),
            "security_divergence_aspects": list(self.security_divergence_aspects),
            "replay_conformance_gate": (
                self.replay_conformance_gate.conformance_payload()
                if self.replay_conformance_gate is not None
                else {}
            ),
        }


@dataclass(frozen=True, slots=True)
class ReplayConformanceGateFailure:
    """Structured failure row for replay conformance gating."""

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
class ReplayConformanceGateResult:
    """Replay conformance gate outcome for canonicalization pipeline enforcement."""

    gate_status: str
    continuity_matrix_summary: Mapping[str, Any]
    governance_conformance_status: str
    security_posture_status: str
    replay_canonicalization_hash_present: bool
    replay_to_golden_continuity_status: str
    behavioral_equivalence_class_present: bool
    replay_determinism_fingerprint_present: bool
    matrix_determinism_fingerprint_present: bool
    divergence_aspects: tuple[str, ...] = ()
    failures: tuple[ReplayConformanceGateFailure, ...] = ()
    gate_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "continuity_matrix_summary", MappingProxyType(dict(self.continuity_matrix_summary)))
        object.__setattr__(self, "divergence_aspects", tuple(self.divergence_aspects))
        object.__setattr__(self, "failures", tuple(self.failures))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "gate_status": self.gate_status,
            "continuity_matrix_summary": dict(self.continuity_matrix_summary),
            "governance_conformance_status": self.governance_conformance_status,
            "security_posture_status": self.security_posture_status,
            "replay_canonicalization_hash_present": self.replay_canonicalization_hash_present,
            "replay_to_golden_continuity_status": self.replay_to_golden_continuity_status,
            "behavioral_equivalence_class_present": self.behavioral_equivalence_class_present,
            "replay_determinism_fingerprint_present": self.replay_determinism_fingerprint_present,
            "matrix_determinism_fingerprint_present": self.matrix_determinism_fingerprint_present,
            "divergence_aspects": list(self.divergence_aspects),
            "failures": [item.canonical_payload() for item in self.failures],
            "gate_hash": self.gate_hash,
        }

    def conformance_payload(self) -> dict[str, Any]:
        return self.canonical_payload()


def evaluate_replay_conformance_gate(
    stage: ReplayCanonicalizationStageResult,
) -> ReplayConformanceGateResult:
    """Evaluate hard replay conformance requirements for canonicalization pipelines."""
    failures: list[ReplayConformanceGateFailure] = []
    divergence_aspects: list[str] = []

    if not stage.replay_result.replay_result.succeeded or stage.replay_result.continuity_status != "pass":
        divergence_aspects.append("replay_stage.succeeded")
        failures.append(
            ReplayConformanceGateFailure(
                phase="replay_canonicalization",
                aspect="replay_stage.succeeded",
                divergence_classification="stage_failure",
            )
        )

    diverged_count = int(stage.continuity_matrix.summary.get("scenarios_diverged", 0))
    if diverged_count != 0:
        divergence_aspects.append("continuity_matrix.scenarios_diverged")
        failures.append(
            ReplayConformanceGateFailure(
                phase="replay_conformance_gate",
                aspect="continuity_matrix.scenarios_diverged",
                divergence_classification="scenario_divergence",
            )
        )
        for index, entry in enumerate(stage.continuity_matrix.entries):
            if entry.continuity_status != "pass":
                failures.append(
                    ReplayConformanceGateFailure(
                        phase="replay_conformance_gate",
                        aspect=f"continuity_matrix.entry.{entry.scenario_id}",
                        divergence_classification="scenario_divergence",
                        scenario_index=index,
                    )
                )

    if stage.governance_conformance_status != "pass":
        divergence_aspects.append("governance_conformance_status")
        failures.append(
            ReplayConformanceGateFailure(
                phase="governance_ingress",
                aspect="governance_conformance_status",
                divergence_classification="policy_violation",
            )
        )

    if stage.security_posture_status != "pass":
        divergence_aspects.append("security_posture_status")
        failures.append(
            ReplayConformanceGateFailure(
                phase="security_posture",
                aspect="security_posture_status",
                divergence_classification="policy_violation",
            )
        )

    if not bool(stage.replay_canonicalization_hash):
        divergence_aspects.append("replay_canonicalization_hash.present")
        failures.append(
            ReplayConformanceGateFailure(
                phase="replay_conformance_gate",
                aspect="replay_canonicalization_hash.present",
                divergence_classification="missing",
            )
        )

    if stage.replay_to_golden_continuity_status != "pass":
        divergence_aspects.append("replay_to_golden_continuity_status")
        failures.append(
            ReplayConformanceGateFailure(
                phase="continuity_comparison",
                aspect="replay_to_golden_continuity_status",
                divergence_classification="mismatch",
            )
        )

    if not bool(stage.behavioral_equivalence_class):
        divergence_aspects.append("behavioral_equivalence_class.present")
        failures.append(
            ReplayConformanceGateFailure(
                phase="continuity_comparison",
                aspect="behavioral_equivalence_class.present",
                divergence_classification="missing",
            )
        )

    if not bool(stage.replay_determinism_fingerprint):
        divergence_aspects.append("replay_determinism_fingerprint.present")
        failures.append(
            ReplayConformanceGateFailure(
                phase="continuity_comparison",
                aspect="replay_determinism_fingerprint.present",
                divergence_classification="missing",
            )
        )

    matrix_fingerprint_missing = any(not bool(item.determinism_fingerprint) for item in stage.continuity_matrix.entries)
    if matrix_fingerprint_missing:
        divergence_aspects.append("continuity_matrix.determinism_fingerprint.present")
        failures.append(
            ReplayConformanceGateFailure(
                phase="replay_conformance_gate",
                aspect="continuity_matrix.determinism_fingerprint.present",
                divergence_classification="missing",
            )
        )

    gate_status = "pass" if not failures else "fail"
    gate_projection = {
        "gate_status": gate_status,
        "continuity_matrix_summary": dict(stage.continuity_matrix.summary),
        "governance_conformance_status": stage.governance_conformance_status,
        "security_posture_status": stage.security_posture_status,
        "replay_canonicalization_hash_present": bool(stage.replay_canonicalization_hash),
        "replay_to_golden_continuity_status": stage.replay_to_golden_continuity_status,
        "behavioral_equivalence_class_present": bool(stage.behavioral_equivalence_class),
        "replay_determinism_fingerprint_present": bool(stage.replay_determinism_fingerprint),
        "matrix_determinism_fingerprint_present": not matrix_fingerprint_missing,
        "divergence_aspects": sorted(set(divergence_aspects)),
        "failures": [item.canonical_payload() for item in failures],
    }
    gate_hash = canonical_hash(gate_projection)

    return ReplayConformanceGateResult(
        gate_status=gate_status,
        continuity_matrix_summary=dict(stage.continuity_matrix.summary),
        governance_conformance_status=stage.governance_conformance_status,
        security_posture_status=stage.security_posture_status,
        replay_canonicalization_hash_present=bool(stage.replay_canonicalization_hash),
        replay_to_golden_continuity_status=stage.replay_to_golden_continuity_status,
        behavioral_equivalence_class_present=bool(stage.behavioral_equivalence_class),
        replay_determinism_fingerprint_present=bool(stage.replay_determinism_fingerprint),
        matrix_determinism_fingerprint_present=not matrix_fingerprint_missing,
        divergence_aspects=tuple(sorted(set(divergence_aspects))),
        failures=tuple(failures),
        gate_hash=gate_hash,
    )


class RuntimeReplayEngine:
    """Authoritative deterministic replay engine (X.8.13.3)."""

    def normalize_replay_ingress(self, request: ReplayEngineRequest) -> dict[str, Any]:
        """Canonicalize replay ingress using live execution shaping semantics."""
        envelope_inputs = {
            "run_id": request.run_id,
            "workspace_id": request.binding_context.workspace_id,
            "posture": request.binding_context.posture,
            "security_level": request.binding_context.security_level,
            "parameters": dict(request.binding_context.parameters),
            "environment": dict(request.binding_context.environment),
        }
        ingress = {
            "signal": str(request.replay_signal or "replay").strip().lower() or "replay",
            "scena": {
                "run_id": request.run_id,
                "workspace_id": request.binding_context.workspace_id,
            },
            "metadata": dict(request.replay_metadata),
            "posture": dict(request.replay_posture),
            "governance": dict(request.replay_governance),
            "live_shaping_hash": canonical_hash(envelope_inputs),
        }
        ingress["ingress_hash"] = canonical_hash(ingress)
        return ingress

    def reconstruct_envelope(self, request: ReplayEngineRequest) -> ScenaExecutionEnvelope:
        """Rebuild canonical execution envelope with deterministic bindings."""
        return build_scena_execution_envelope(request.run_id, binding_context=request.binding_context)

    def run(self, request: ReplayEngineRequest) -> ReplayEngineResult:
        """Execute full authoritative replay path with continuity comparison."""
        ingress = self.normalize_replay_ingress(request)
        envelope = self.reconstruct_envelope(request)

        diagnostics: list[ReplayEngineDiagnostic] = []
        diagnostics.extend(
            self._validate_governance_ingress(
                request=request,
                envelope=envelope,
            )
        )
        security_diagnostics, security_blocked = self._enforce_replay_security_posture(
            request=request,
            envelope=envelope,
        )
        diagnostics.extend(security_diagnostics)

        replay_result = replay_scena_execution(
            envelope,
            hub=request.binding_context.hub,
            expected_scena_hash=envelope.provenance.scena_hash,
            expected_registry_hash=envelope.provenance.registry_hash,
        )

        golden_payload = dict(request.golden_payload or self._default_golden_payload(envelope))
        golden_artifact = run_runtime_golden_regeneration(
            envelope=envelope,
            hub=request.binding_context.hub,
            golden_payload=golden_payload,
            expected_scena_hash=envelope.provenance.scena_hash,
            expected_registry_hash=envelope.provenance.registry_hash,
        )

        self._compare_live_baseline(
            live_baseline=request.live_baseline,
            envelope=envelope,
            replay_result=replay_result,
            diagnostics=diagnostics,
        )
        self._compare_golden_baseline(
            golden_baseline=request.golden_baseline,
            golden_artifact=golden_artifact,
            diagnostics=diagnostics,
        )

        recorded_equivalence = str((envelope.runtime_metadata.get("behavioral_matrix") or {}).get("equivalence_class") or "")
        handoff_equivalence = str(golden_artifact.handoff.get("behavioral_equivalence_class") or "")
        behavioral_equivalence_match = bool(recorded_equivalence) and recorded_equivalence == handoff_equivalence
        if not behavioral_equivalence_match:
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="continuity_comparison",
                    aspect="behavioral_equivalence_class",
                    expected=recorded_equivalence,
                    actual=handoff_equivalence,
                )
            )

        determinism_fingerprint = canonical_hash(
            {
                "ingress_hash": ingress.get("ingress_hash"),
                "envelope_hash": envelope.envelope_hash,
                "replay_hash": replay_result.envelope_hash,
                "continuity_hash": golden_artifact.continuity_hash,
                "artifact_hash": golden_artifact.artifact_hash,
                "behavioral_equivalence_class": handoff_equivalence,
            }
        )

        if request.live_baseline is not None:
            expected_fingerprint = str(request.live_baseline.get("determinism_fingerprint") or "").strip()
            if expected_fingerprint and expected_fingerprint != determinism_fingerprint:
                diagnostics.append(
                    ReplayEngineDiagnostic(
                        phase="continuity_comparison",
                        aspect="live_baseline.determinism_fingerprint",
                        expected=expected_fingerprint,
                        actual=determinism_fingerprint,
                    )
                )

        governance_divergence_aspects = tuple(
            sorted(
                {
                    item.aspect
                    for item in diagnostics
                    if item.phase == "governance_ingress"
                }
            )
        )
        security_divergence_aspects = tuple(
            sorted(
                {
                    item.aspect
                    for item in diagnostics
                    if item.phase == "security_posture"
                }
            )
        )
        governance_conformance_status = "pass" if not governance_divergence_aspects else "fail"
        security_conformance_failures = [
            item
            for item in diagnostics
            if item.phase == "security_posture" and item.severity.lower() in {"block", "error"}
        ]
        security_posture_status = "fail" if security_blocked or security_conformance_failures else "pass"

        if diagnostics and request.enforce_baselines:
            raise RuntimeReplayDivergenceError(
                f"Replay engine continuity failure: {diagnostics[0].aspect}",
                phase=diagnostics[0].phase,
                divergences=[item.canonical_payload() for item in diagnostics],
            )

        return ReplayEngineResult(
            ingress=ingress,
            envelope=envelope,
            replay_result=replay_result,
            golden_artifact=golden_artifact,
            diagnostics=tuple(diagnostics),
            continuity_status="pass" if not diagnostics else "diverged",
            behavioral_equivalence_match=behavioral_equivalence_match,
            determinism_fingerprint=determinism_fingerprint,
            governance_conformance_status=governance_conformance_status,
            security_posture_status=security_posture_status,
            governance_divergence_aspects=governance_divergence_aspects,
            security_divergence_aspects=security_divergence_aspects,
        )

    def run_multi_scenario(
        self,
        scenarios: tuple[ReplayEngineScenario, ...] | list[ReplayEngineScenario],
        *,
        enforce_matrix: bool = False,
    ) -> ReplayContinuityMatrixResult:
        """Run replay across multiple scenarios and emit continuity matrix."""
        entries: list[ReplayContinuityMatrixEntry] = []
        matrix_diagnostics: list[ReplayEngineDiagnostic] = []

        for scenario in scenarios:
            try:
                result = self.run(scenario.request)
            except RuntimeReplayDivergenceError as exc:
                divergence_payload = list(exc.divergences)
                diag_count = len(divergence_payload)
                entries.append(
                    ReplayContinuityMatrixEntry(
                        scenario_id=scenario.scenario_id,
                        continuity_status="diverged",
                        diagnostic_count=diag_count,
                        behavioral_equivalence_match=False,
                        replay_phase_completed=exc.phase,
                        conformance_gate_status="fail",
                        determinism_fingerprint="",
                        governance_conformance_status="fail",
                        security_posture_status="fail",
                    )
                )
                for item in divergence_payload:
                    matrix_diagnostics.append(
                        ReplayEngineDiagnostic(
                            phase=str(item.get("phase") or exc.phase),
                            aspect=f"{scenario.scenario_id}.{item.get('aspect')}",
                            expected=item.get("expected"),
                            actual=item.get("actual"),
                        )
                    )
                continue

            entries.append(
                ReplayContinuityMatrixEntry(
                    scenario_id=scenario.scenario_id,
                    continuity_status=result.continuity_status,
                    diagnostic_count=len(result.diagnostics),
                    behavioral_equivalence_match=result.behavioral_equivalence_match,
                    replay_phase_completed=result.replay_result.phase_completed,
                    conformance_gate_status=str((result.golden_artifact.conformance_gate or {}).get("gate_status") or ""),
                    determinism_fingerprint=result.determinism_fingerprint,
                    governance_conformance_status=result.governance_conformance_status,
                    security_posture_status=result.security_posture_status,
                )
            )
            for item in result.diagnostics:
                matrix_diagnostics.append(
                    ReplayEngineDiagnostic(
                        phase=item.phase,
                        aspect=f"{scenario.scenario_id}.{item.aspect}",
                        expected=item.expected,
                        actual=item.actual,
                        severity=item.severity,
                    )
                )

        pass_count = sum(1 for item in entries if item.continuity_status == "pass")
        diverged_count = len(entries) - pass_count
        summary = {
            "scenarios_total": len(entries),
            "scenarios_pass": pass_count,
            "scenarios_diverged": diverged_count,
            "diagnostic_count": len(matrix_diagnostics),
        }
        stable_entries = [
            {
                "scenario_id": item.scenario_id,
                "continuity_status": item.continuity_status,
                "diagnostic_count": item.diagnostic_count,
                "behavioral_equivalence_match": item.behavioral_equivalence_match,
                "replay_phase_completed": item.replay_phase_completed,
                "conformance_gate_status": item.conformance_gate_status,
                "determinism_fingerprint_present": bool(item.determinism_fingerprint),
                "governance_conformance_status": item.governance_conformance_status,
                "security_posture_status": item.security_posture_status,
            }
            for item in entries
        ]
        matrix_hash = canonical_hash(
            {
                "entries": stable_entries,
                "summary": summary,
            }
        )

        if diverged_count and enforce_matrix:
            first = matrix_diagnostics[0] if matrix_diagnostics else ReplayEngineDiagnostic(
                phase="continuity_comparison",
                aspect="matrix.diverged",
                expected="pass",
                actual="diverged",
            )
            raise RuntimeReplayDivergenceError(
                f"Replay continuity matrix failure: {first.aspect}",
                phase=first.phase,
                divergences=[item.canonical_payload() for item in matrix_diagnostics],
            )

        return ReplayContinuityMatrixResult(
            entries=tuple(entries),
            diagnostics=tuple(matrix_diagnostics),
            summary=summary,
            matrix_hash=matrix_hash,
        )

    @staticmethod
    def _default_golden_payload(envelope: ScenaExecutionEnvelope) -> dict[str, Any]:
        return {
            "golden_version": "1.0.0",
            "canonical_runtime": {
                "envelope_hash": envelope.envelope_hash,
                "scena_hash": envelope.provenance.scena_hash,
                "registry_hash": envelope.provenance.registry_hash,
            },
        }

    @staticmethod
    def _compare_live_baseline(
        *,
        live_baseline: Mapping[str, Any] | None,
        envelope: ScenaExecutionEnvelope,
        replay_result: RuntimeReplayResult,
        diagnostics: list[ReplayEngineDiagnostic],
    ) -> None:
        if live_baseline is None:
            return

        expected_envelope_hash = str(live_baseline.get("envelope_hash") or "").strip()
        if expected_envelope_hash and expected_envelope_hash != envelope.envelope_hash:
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="continuity_comparison",
                    aspect="live_baseline.envelope_hash",
                    expected=expected_envelope_hash,
                    actual=envelope.envelope_hash,
                )
            )

        expected_replay_hash = str(live_baseline.get("replay_hash") or "").strip()
        if expected_replay_hash and expected_replay_hash != replay_result.envelope_hash:
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="continuity_comparison",
                    aspect="live_baseline.replay_hash",
                    expected=expected_replay_hash,
                    actual=replay_result.envelope_hash,
                )
            )

    @staticmethod
    def _compare_golden_baseline(
        *,
        golden_baseline: Mapping[str, Any] | None,
        golden_artifact: RuntimeGoldenRegenerationArtifact,
        diagnostics: list[ReplayEngineDiagnostic],
    ) -> None:
        if golden_baseline is None:
            return

        expected_continuity_status = str(golden_baseline.get("continuity_status") or "").strip().lower()
        actual_continuity_status = str(golden_artifact.handoff.get("continuity_status") or "").strip().lower()
        if expected_continuity_status and expected_continuity_status != actual_continuity_status:
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="continuity_comparison",
                    aspect="golden_baseline.continuity_status",
                    expected=expected_continuity_status,
                    actual=actual_continuity_status,
                )
            )

        expected_gate_status = str(golden_baseline.get("conformance_gate_status") or "").strip().lower()
        actual_gate_status = str((golden_artifact.conformance_gate or {}).get("gate_status") or "").strip().lower()
        if expected_gate_status and expected_gate_status != actual_gate_status:
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="continuity_comparison",
                    aspect="golden_baseline.conformance_gate_status",
                    expected=expected_gate_status,
                    actual=actual_gate_status,
                )
            )

    @staticmethod
    def _validate_governance_ingress(
        *,
        request: ReplayEngineRequest,
        envelope: ScenaExecutionEnvelope,
    ) -> list[ReplayEngineDiagnostic]:
        diagnostics: list[ReplayEngineDiagnostic] = []
        posture_governance = dict(
            (dict(envelope.runtime_metadata).get("posture") or {}).get("governance") or {}
        )
        governance_payload = {**posture_governance, **dict(request.replay_governance)}

        if not governance_payload:
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="governance_ingress",
                    aspect="governance.metadata.present",
                    expected="present",
                    actual="missing",
                )
            )
            return diagnostics

        governance_mode = str(governance_payload.get("governance_mode") or "").strip().lower()
        if governance_mode not in {"strict", "standard", "permissive"}:
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="governance_ingress",
                    aspect="governance.metadata.governance_mode",
                    expected="strict|standard|permissive",
                    actual=governance_mode or "missing",
                )
            )

        workspace_level = governance_payload.get("workspace_governance_level")
        scena_level = governance_payload.get("scena_governance_level")
        workspace_level_int = None
        scena_level_int = None

        try:
            workspace_level_int = int(workspace_level)
        except (TypeError, ValueError):
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="governance_ingress",
                    aspect="governance.metadata.workspace_governance_level",
                    expected="integer",
                    actual=workspace_level,
                )
            )

        try:
            scena_level_int = int(scena_level)
        except (TypeError, ValueError):
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="governance_ingress",
                    aspect="governance.metadata.scena_governance_level",
                    expected="integer",
                    actual=scena_level,
                )
            )

        if (
            workspace_level_int is not None
            and scena_level_int is not None
            and scena_level_int > workspace_level_int
        ):
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="governance_ingress",
                    aspect="governance.ingress.scena_vs_workspace_level",
                    expected=f"<={workspace_level_int}",
                    actual=scena_level_int,
                )
            )

        execution_allowed = governance_payload.get("execution_allowed")
        if execution_allowed is False:
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="governance_ingress",
                    aspect="governance.ingress.execution_allowed",
                    expected=True,
                    actual=False,
                )
            )

        expected_workspace = str(request.binding_context.workspace_id or "").strip()
        governance_workspace = str(governance_payload.get("workspace_id") or "").strip()
        if expected_workspace and governance_workspace and governance_workspace != expected_workspace:
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="governance_ingress",
                    aspect="governance.ingress.workspace_id",
                    expected=expected_workspace,
                    actual=governance_workspace,
                )
            )

        return diagnostics

    @staticmethod
    def _enforce_replay_security_posture(
        *,
        request: ReplayEngineRequest,
        envelope: ScenaExecutionEnvelope,
    ) -> tuple[list[ReplayEngineDiagnostic], bool]:
        runtime_metadata_payload = dict(envelope.runtime_metadata)
        runtime_context_payload = dict(envelope.runtime_context)

        posture_payload = dict(runtime_metadata_payload.get("posture") or {})
        if request.replay_posture:
            merged_security = {
                **dict(posture_payload.get("security") or {}),
                **dict(request.replay_posture.get("security") or {}),
            }
            merged_trust = {
                **dict(posture_payload.get("trust") or {}),
                **dict(request.replay_posture.get("trust") or {}),
            }
            posture_payload.update(dict(request.replay_posture))
            posture_payload["security"] = merged_security
            posture_payload["trust"] = merged_trust

        security_domain = dict(posture_payload.get("security") or {})
        if not str(security_domain.get("security_level") or "").strip():
            security_domain["security_level"] = request.binding_context.security_level

        provenance = security_domain.get("provenance")
        if isinstance(provenance, str):
            security_domain["provenance"] = [provenance] if provenance.strip() else [f"runtime:{request.run_id}"]
        elif isinstance(provenance, Mapping) or provenance is None:
            security_domain["provenance"] = [f"runtime:{request.run_id}"]
        else:
            normalized = [str(item).strip() for item in provenance if str(item).strip()]
            security_domain["provenance"] = normalized or [f"runtime:{request.run_id}"]

        posture_payload["security"] = security_domain

        subject_payload = {
            "run_id": request.run_id,
            "required_providers": sorted(str(name) for name in envelope.bound_providers.keys()),
            "required_personas": sorted(str(name) for name in envelope.bound_personas.keys()),
            "required_pipes": sorted(str(name) for name in envelope.bound_pipes.keys()),
            "remote_execution": bool(request.binding_context.allow_remote_execution),
        }

        enforcement = enforce_security_posture(
            subject_payload,
            runtime_metadata_payload,
            runtime_context_payload,
            posture_payload,
        )

        diagnostics: list[ReplayEngineDiagnostic] = []
        for item in enforcement.diagnostics:
            severity = str(item.severity or "").strip().lower()
            if severity not in {"block", "error"}:
                continue
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="security_posture",
                    aspect=f"security_posture.{item.code}",
                    expected="policy_compliant",
                    actual=item.message,
                    severity=severity,
                )
            )

        if enforcement.blocked and not diagnostics:
            diagnostics.append(
                ReplayEngineDiagnostic(
                    phase="security_posture",
                    aspect="security_posture.blocked",
                    expected="policy_compliant",
                    actual="blocked",
                    severity="block",
                )
            )

        return diagnostics, bool(enforcement.blocked)


def build_default_replay_engine_request() -> ReplayEngineRequest:
    """Build deterministic default replay request for canonical pipeline use."""

    class _StubProvider:
        def invoke(self, request, context):
            del request, context
            return {"output": "ok"}

    class _StubPipe:
        def __call__(self, input, *, context=None):
            del context
            return input

    scena_metadata = {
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
            # G3-T2 governance schema version convergence: replay/matrix scena
            # fixtures must use the canonical operational security contract
            # shape expected by registry-resolution evaluators.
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

    hub = (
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
            metadata_extensions=scena_metadata,
        )
        .build()
    )

    binding_context = RuntimeBindingContext(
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

    return ReplayEngineRequest(
        run_id="run-x8133-env",
        binding_context=binding_context,
        replay_governance={
            "governance_mode": "standard",
            "workspace_governance_level": 1,
            "scena_governance_level": 1,
            "workspace_id": "ws-x8133",
            "execution_allowed": True,
        },
        replay_posture={
            "security": {
                "security_level": "trusted",
                "loader_trust": 2,
                "provider_trust": 2,
                "persona_trust": 2,
                "pipe_trust": 2,
                "federated_trust": 2,
                "allowed_providers": ["openai"],
                "allowed_personas": ["analyst@1.0"],
                "allowed_pipes": ["sanitize"],
            },
            "trust": {
                "scena_trust": "trusted",
                "binding_trust": "trusted",
                "registry_trust": "trusted",
                "federated_trust": "trusted",
            },
        },
    )


def build_default_replay_engine_scenarios(
    *,
    base_request: ReplayEngineRequest,
) -> tuple[ReplayEngineScenario, ...]:
    """Build deterministic default scenario matrix for replay continuity."""
    return (
        ReplayEngineScenario(
            scenario_id="baseline_primary",
            request=ReplayEngineRequest(
                run_id=base_request.run_id,
                binding_context=base_request.binding_context,
                replay_signal="replay",
                replay_governance=base_request.replay_governance,
                replay_posture=base_request.replay_posture,
            ),
        ),
        ReplayEngineScenario(
            scenario_id="baseline_signal_normalization",
            request=ReplayEngineRequest(
                run_id=base_request.run_id,
                binding_context=base_request.binding_context,
                replay_signal="RePlay",
                replay_governance=base_request.replay_governance,
                replay_posture=base_request.replay_posture,
            ),
        ),
        ReplayEngineScenario(
            scenario_id="baseline_metadata_posture",
            request=ReplayEngineRequest(
                run_id=base_request.run_id,
                binding_context=base_request.binding_context,
                replay_metadata={"mode": "canonicalization"},
                replay_governance=base_request.replay_governance,
                replay_posture=base_request.replay_posture,
            ),
        ),
    )


def run_replay_canonicalization_stage(
    *,
    request: ReplayEngineRequest | None = None,
    scenarios: tuple[ReplayEngineScenario, ...] | list[ReplayEngineScenario] | None = None,
) -> ReplayCanonicalizationStageResult:
    """Run the Replay Canonicalization Stage for canonical pipelines."""
    engine = RuntimeReplayEngine()
    stage_request = request or build_default_replay_engine_request()
    stage_scenarios = tuple(scenarios or build_default_replay_engine_scenarios(base_request=stage_request))

    replay_result = engine.run(stage_request)
    continuity_matrix = engine.run_multi_scenario(stage_scenarios)
    replay_diagnostics = tuple(list(replay_result.diagnostics) + list(continuity_matrix.diagnostics))

    replay_to_golden_continuity_status = str(replay_result.golden_artifact.handoff.get("continuity_status") or "")
    behavioral_equivalence_class = str(replay_result.golden_artifact.handoff.get("behavioral_equivalence_class") or "")
    replay_determinism_fingerprint = replay_result.determinism_fingerprint
    continuity_matrix_hash = continuity_matrix.matrix_hash
    golden_regeneration_hash = replay_result.golden_artifact.artifact_hash
    golden_continuity_hash = replay_result.golden_artifact.continuity_hash
    stable_stage_projection = {
        "replay_determinism_fingerprint_present": bool(replay_determinism_fingerprint),
        "continuity_matrix_hash_present": bool(continuity_matrix_hash),
        "behavioral_equivalence_class_present": bool(behavioral_equivalence_class),
        "golden_regeneration_hash_present": bool(golden_regeneration_hash),
        "golden_continuity_hash_present": bool(golden_continuity_hash),
        "replay_to_golden_continuity_status": replay_to_golden_continuity_status,
        "continuity_matrix_summary": dict(continuity_matrix.summary),
        "replay_diagnostic_count": len(replay_diagnostics),
        "governance_conformance_status": replay_result.governance_conformance_status,
        "security_posture_status": replay_result.security_posture_status,
        "governance_divergence_aspects": list(replay_result.governance_divergence_aspects),
        "security_divergence_aspects": list(replay_result.security_divergence_aspects),
    }
    replay_canonicalization_hash = canonical_hash(
        stable_stage_projection
    )

    stage = ReplayCanonicalizationStageResult(
        replay_result=replay_result,
        continuity_matrix=continuity_matrix,
        replay_diagnostics=replay_diagnostics,
        replay_to_golden_continuity_status=replay_to_golden_continuity_status,
        behavioral_equivalence_class=behavioral_equivalence_class,
        replay_determinism_fingerprint=replay_determinism_fingerprint,
        continuity_matrix_hash=continuity_matrix_hash,
        golden_regeneration_hash=golden_regeneration_hash,
        golden_continuity_hash=golden_continuity_hash,
        replay_canonicalization_hash=replay_canonicalization_hash,
        governance_conformance_status=replay_result.governance_conformance_status,
        security_posture_status=replay_result.security_posture_status,
        governance_divergence_aspects=replay_result.governance_divergence_aspects,
        security_divergence_aspects=replay_result.security_divergence_aspects,
    )

    gate = evaluate_replay_conformance_gate(stage)
    return ReplayCanonicalizationStageResult(
        replay_result=stage.replay_result,
        continuity_matrix=stage.continuity_matrix,
        replay_diagnostics=stage.replay_diagnostics,
        replay_to_golden_continuity_status=stage.replay_to_golden_continuity_status,
        behavioral_equivalence_class=stage.behavioral_equivalence_class,
        replay_determinism_fingerprint=stage.replay_determinism_fingerprint,
        continuity_matrix_hash=stage.continuity_matrix_hash,
        golden_regeneration_hash=stage.golden_regeneration_hash,
        golden_continuity_hash=stage.golden_continuity_hash,
        replay_canonicalization_hash=stage.replay_canonicalization_hash,
        governance_conformance_status=stage.governance_conformance_status,
        security_posture_status=stage.security_posture_status,
        governance_divergence_aspects=stage.governance_divergence_aspects,
        security_divergence_aspects=stage.security_divergence_aspects,
        replay_conformance_gate=gate,
    )
