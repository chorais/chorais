"""
Observability Surfaces for Phase 7 — End-to-End Pipeline Monitoring.

Provides determinism confidence reports, replay equivalence reports, registry consistency
reports, governance/provenance audit summaries, and envelope hash summaries.

All reports are deterministic and canonical-JSON formatted.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True, slots=True)
class DeterminismConfidenceReport:
    """Real-time determinism confidence across distributed partitions."""

    run_id: str
    confidence_score: float
    """0.0-1.0, where 1.0 = perfect determinism, 0.0 = total divergence."""

    partition_count: int
    consistent_partitions: int
    divergent_partitions: int

    drift_detected: bool
    drift_severity: str  # "none", "minor", "moderate", "severe"
    drift_percentage: float  # 0.0-100.0

    decision_ordering_hash: str
    """SHA256 of canonical governance decision ordering."""

    governance_chain_hash: str
    """SHA256 of merged governance chains."""

    replay_equivalence_confidence: float
    """0.0-1.0 for replay consistency."""

    determinism_gates_passed: bool
    """True if all determinism gates passed (confidence >= threshold)."""

    gate_failures: list[str] = field(default_factory=list)
    """List of gate failures (e.g., "confidence < 0.95", "drift detected")."""

    timestamp_utc: str = ""
    """ISO8601 UTC timestamp of report generation."""

    def to_canonical_dict(self) -> dict[str, Any]:
        """Return canonical JSON-serializable dict (sorted keys)."""
        return {
            "run_id": self.run_id,
            "confidence_score": self.confidence_score,
            "partition_count": self.partition_count,
            "consistent_partitions": self.consistent_partitions,
            "divergent_partitions": self.divergent_partitions,
            "drift_detected": self.drift_detected,
            "drift_severity": self.drift_severity,
            "drift_percentage": self.drift_percentage,
            "decision_ordering_hash": self.decision_ordering_hash,
            "governance_chain_hash": self.governance_chain_hash,
            "replay_equivalence_confidence": self.replay_equivalence_confidence,
            "determinism_gates_passed": self.determinism_gates_passed,
            "gate_failures": sorted(self.gate_failures),
            "timestamp_utc": self.timestamp_utc,
        }

    def canonical_hash(self) -> str:
        """SHA256 of canonical representation."""
        canonical_json = json.dumps(self.to_canonical_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        return hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class ReplayEquivalenceReport:
    """Replay execution equivalence validation across partitions."""

    run_id: str
    partition_id: int

    original_execution_hash: str
    """SHA256 of original execution trace."""

    replay_execution_hash: str
    """SHA256 of replay execution trace."""

    hashes_match: bool
    """True if original_execution_hash == replay_execution_hash."""

    equivalence_confidence: float
    """0.0-1.0 where 1.0 = perfect equivalence."""

    identity_chain_match: bool
    governance_chain_match: bool
    operational_chain_match: bool
    restart_chain_match: bool
    lowering_chain_match: bool
    provider_chain_match: bool
    final_outcome_match: bool

    total_mismatches: int
    mismatch_details: list[str] = field(default_factory=list)

    timestamp_utc: str = ""

    def to_canonical_dict(self) -> dict[str, Any]:
        """Return canonical dict."""
        return {
            "run_id": self.run_id,
            "partition_id": self.partition_id,
            "original_execution_hash": self.original_execution_hash,
            "replay_execution_hash": self.replay_execution_hash,
            "hashes_match": self.hashes_match,
            "equivalence_confidence": self.equivalence_confidence,
            "identity_chain_match": self.identity_chain_match,
            "governance_chain_match": self.governance_chain_match,
            "operational_chain_match": self.operational_chain_match,
            "restart_chain_match": self.restart_chain_match,
            "lowering_chain_match": self.lowering_chain_match,
            "provider_chain_match": self.provider_chain_match,
            "final_outcome_match": self.final_outcome_match,
            "total_mismatches": self.total_mismatches,
            "mismatch_details": sorted(self.mismatch_details),
            "timestamp_utc": self.timestamp_utc,
        }

    def canonical_hash(self) -> str:
        """SHA256 of canonical representation."""
        canonical_json = json.dumps(self.to_canonical_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        return hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class RegistryConsistencyReport:
    """Registry state consistency across partitions."""

    run_id: str
    partition_count: int
    consistent_partitions: int
    divergent_partitions: int

    consistency_achieved: bool
    """True if all partitions have identical registry state."""

    consistency_confidence: float
    """0.0-1.0 where 1.0 = all partitions identical."""

    registry_state_hash: str
    """SHA256 of merged/canonical registry state."""

    conflict_count: int
    """Number of conflicts detected."""

    conflict_resolution_strategy_applied: str
    """Strategy used: first-write-wins, last-write-wins, consensus-required, abort."""

    resolution_successful: bool
    """True if conflicts were resolved successfully."""

    conflicts_detected: list[str] = field(default_factory=list)
    """List of detected conflicts (key, mismatch type)."""

    timestamp_utc: str = ""

    def to_canonical_dict(self) -> dict[str, Any]:
        """Return canonical dict."""
        return {
            "run_id": self.run_id,
            "partition_count": self.partition_count,
            "consistent_partitions": self.consistent_partitions,
            "divergent_partitions": self.divergent_partitions,
            "consistency_achieved": self.consistency_achieved,
            "consistency_confidence": self.consistency_confidence,
            "registry_state_hash": self.registry_state_hash,
            "conflict_count": self.conflict_count,
            "conflicts_detected": sorted(self.conflicts_detected),
            "conflict_resolution_strategy_applied": self.conflict_resolution_strategy_applied,
            "resolution_successful": self.resolution_successful,
            "timestamp_utc": self.timestamp_utc,
        }

    def canonical_hash(self) -> str:
        """SHA256 of canonical representation."""
        canonical_json = json.dumps(self.to_canonical_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        return hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class GovernanceAuditSummary:
    """Governance decision audit trail summary."""

    run_id: str
    partition_count: int

    total_governance_decisions: int
    governance_chain_hash: str
    """SHA256 of merged governance chain."""

    all_chains_identical: bool
    """True if all partition governance chains match."""

    tamper_attempts_detected: int
    """Count of detected governance chain tampering attempts."""

    decision_stages: list[str] = field(default_factory=list)
    """List of stages where governance decisions occurred."""

    decisions_by_stage: dict[str, int] = field(default_factory=dict)
    """Count of decisions per stage."""

    tamper_details: list[str] = field(default_factory=list)
    """Details of tamper attempts (partition, signature_mismatch, ordering_change)."""

    timestamp_utc: str = ""

    def to_canonical_dict(self) -> dict[str, Any]:
        """Return canonical dict."""
        return {
            "run_id": self.run_id,
            "partition_count": self.partition_count,
            "total_governance_decisions": self.total_governance_decisions,
            "decision_stages": sorted(self.decision_stages),
            "decisions_by_stage": dict(sorted(self.decisions_by_stage.items())),
            "governance_chain_hash": self.governance_chain_hash,
            "all_chains_identical": self.all_chains_identical,
            "tamper_attempts_detected": self.tamper_attempts_detected,
            "tamper_details": sorted(self.tamper_details),
            "timestamp_utc": self.timestamp_utc,
        }

    def canonical_hash(self) -> str:
        """SHA256 of canonical representation."""
        canonical_json = json.dumps(self.to_canonical_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        return hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class ProvenanceAuditSummary:
    """Provenance lineage audit trail summary."""

    run_id: str
    partition_count: int

    total_provenance_events: int
    identity_chain_hash: str
    governance_chain_hash: str
    operational_chain_hash: str
    restart_chain_hash: str
    lowering_chain_hash: str
    provider_chain_hash: str

    all_lineages_identical: bool
    """True if all partition lineages match."""

    bundle_hash: str
    """SHA256 of merged provenance bundle."""

    integrity_violations: int
    """Count of detected lineage integrity violations."""

    violation_details: list[str] = field(default_factory=list)
    """Details of violations (chain, event_hash_mismatch, ordering_issue)."""

    timestamp_utc: str = ""

    def to_canonical_dict(self) -> dict[str, Any]:
        """Return canonical dict."""
        return {
            "run_id": self.run_id,
            "partition_count": self.partition_count,
            "total_provenance_events": self.total_provenance_events,
            "identity_chain_hash": self.identity_chain_hash,
            "governance_chain_hash": self.governance_chain_hash,
            "operational_chain_hash": self.operational_chain_hash,
            "restart_chain_hash": self.restart_chain_hash,
            "lowering_chain_hash": self.lowering_chain_hash,
            "provider_chain_hash": self.provider_chain_hash,
            "all_lineages_identical": self.all_lineages_identical,
            "bundle_hash": self.bundle_hash,
            "integrity_violations": self.integrity_violations,
            "violation_details": sorted(self.violation_details),
            "timestamp_utc": self.timestamp_utc,
        }

    def canonical_hash(self) -> str:
        """SHA256 of canonical representation."""
        canonical_json = json.dumps(self.to_canonical_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        return hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class EnvelopeHashSummary:
    """Sealed envelope hash summary."""

    run_id: str
    partition_count: int

    total_envelopes_sealed: int

    result_envelope_hash: str
    """SHA256 of canonical merged result envelope."""

    replay_envelope_hash: str
    """SHA256 of canonical merged replay envelope."""

    debug_envelope_hash: str
    """SHA256 of canonical merged debug envelope."""

    governance_metadata_hash: str
    """SHA256 of governance metadata within envelopes."""

    provenance_metadata_hash: str
    """SHA256 of provenance metadata within envelopes."""

    all_envelope_signatures_valid: bool
    """True if all envelope signatures verified successfully."""

    signature_validation_failures: int
    """Number of signatures that failed validation."""

    validation_failure_details: list[str] = field(default_factory=list)
    """Details of signature failures (envelope_id, algorithm, reason)."""

    timestamp_utc: str = ""

    def to_canonical_dict(self) -> dict[str, Any]:
        """Return canonical dict."""
        return {
            "run_id": self.run_id,
            "partition_count": self.partition_count,
            "total_envelopes_sealed": self.total_envelopes_sealed,
            "result_envelope_hash": self.result_envelope_hash,
            "replay_envelope_hash": self.replay_envelope_hash,
            "debug_envelope_hash": self.debug_envelope_hash,
            "governance_metadata_hash": self.governance_metadata_hash,
            "provenance_metadata_hash": self.provenance_metadata_hash,
            "all_envelope_signatures_valid": self.all_envelope_signatures_valid,
            "signature_validation_failures": self.signature_validation_failures,
            "validation_failure_details": sorted(self.validation_failure_details),
            "timestamp_utc": self.timestamp_utc,
        }

    def canonical_hash(self) -> str:
        """SHA256 of canonical representation."""
        canonical_json = json.dumps(self.to_canonical_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        return hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class ObservabilityReport:
    """Master observability report integrating all surfaces."""

    run_id: str
    timestamp_utc: str = ""

    determinism_report: DeterminismConfidenceReport | None = None
    replay_reports: dict[int, ReplayEquivalenceReport] = field(default_factory=dict)  # partition_id -> report
    registry_report: RegistryConsistencyReport | None = None
    governance_summary: GovernanceAuditSummary | None = None
    provenance_summary: ProvenanceAuditSummary | None = None
    envelope_summary: EnvelopeHashSummary | None = None

    overall_health: str = "unknown"  # "healthy", "degraded", "critical", "failed"
    health_score: float = 0.5  # 0.0-1.0

    def to_canonical_dict(self) -> dict[str, Any]:
        """Return canonical dict."""
        result: dict[str, Any] = {
            "run_id": self.run_id,
            "timestamp_utc": self.timestamp_utc,
            "overall_health": self.overall_health,
            "health_score": self.health_score,
        }

        if self.determinism_report:
            result["determinism_report"] = self.determinism_report.to_canonical_dict()

        if self.replay_reports:
            result["replay_reports"] = {
                str(pid): report.to_canonical_dict() for pid, report in sorted(self.replay_reports.items())
            }

        if self.registry_report:
            result["registry_report"] = self.registry_report.to_canonical_dict()

        if self.governance_summary:
            result["governance_summary"] = self.governance_summary.to_canonical_dict()

        if self.provenance_summary:
            result["provenance_summary"] = self.provenance_summary.to_canonical_dict()

        if self.envelope_summary:
            result["envelope_summary"] = self.envelope_summary.to_canonical_dict()

        return result

    def canonical_hash(self) -> str:
        """SHA256 of canonical representation."""
        canonical_json = json.dumps(self.to_canonical_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        return hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()


def compute_health_score(
    determinism_confidence: float | None = None,
    registry_consistency: float | None = None,
    replay_equivalence: float | None = None,
    governance_integrity: float | None = None,
    provenance_integrity: float | None = None,
) -> tuple[float, str]:
    """
    Compute overall health score (0.0-1.0) and health status.

    Returns (health_score, health_status) where status is "healthy", "degraded", "critical", "failed".
    """
    scores: list[float] = []

    if determinism_confidence is not None:
        scores.append(determinism_confidence)
    if registry_consistency is not None:
        scores.append(registry_consistency)
    if replay_equivalence is not None:
        scores.append(replay_equivalence)
    if governance_integrity is not None:
        scores.append(governance_integrity)
    if provenance_integrity is not None:
        scores.append(provenance_integrity)

    if not scores:
        return 0.5, "unknown"

    avg_score = sum(scores) / len(scores)

    if avg_score >= 0.95:
        status = "healthy"
    elif avg_score >= 0.80:
        status = "degraded"
    elif avg_score >= 0.50:
        status = "critical"
    else:
        status = "failed"

    return avg_score, status
