"""Governance Incident Workflow — Phase 7B.

Generates governance incident envelopes when SLO violations,
drift detection, or determinism failures occur.

Integrates with:
- Runtime error router
- Distributed governance endpoint
- CLI governance commands
- Observability dashboards

Produces output.governance_incident envelopes.

Phase 7B: Governance Substrate Integration
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
from datetime import datetime
from enum import Enum


class IncidentSeverity(Enum):
    """Incident severity levels."""
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"


class IncidentType(Enum):
    """Incident types."""
    SLO_VIOLATION = "slo_violation"
    DRIFT_DETECTED = "drift_detected"
    DETERMINISM_FAILURE = "determinism_failure"
    ABYSS_INTEGRITY_FAILURE = "abyss_integrity_failure"
    GOVERNANCE_POLICY_VIOLATION = "governance_policy_violation"
    RATE_LIMIT_EXCEEDED = "rate_limit_exceeded"
    ENVELOPE_SIZE_VIOLATION = "envelope_size_violation"
    STREAM_ORDERING_VIOLATION = "stream_ordering_violation"


@dataclass
class IncidentContext:
    """Context information for an incident."""
    envelope_id: str
    envelope_type: str
    command: str
    timestamp: str = "2026-09-09T00:00:00Z"
    node_id: Optional[str] = None
    execution_id: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "envelope_id": self.envelope_id,
            "envelope_type": self.envelope_type,
            "command": self.command,
            "timestamp": self.timestamp,
            "node_id": self.node_id,
            "execution_id": self.execution_id,
            "metadata": self.metadata,
        }


@dataclass
class GovernanceIncidentEnvelope:
    """Output envelope for governance incidents."""

    incident_id: str
    incident_time: str
    incident_type: str  # IncidentType value
    severity: str  # IncidentSeverity value
    
    context: Dict[str, Any] = field(default_factory=dict)
    description: str = ""
    affected_envelope_id: str = ""
    affected_envelope_type: str = ""
    
    # Violation details
    violation_details: Dict[str, Any] = field(default_factory=dict)
    expected_value: Optional[Any] = None
    actual_value: Optional[Any] = None
    
    # Recommended actions
    recommended_actions: List[str] = field(default_factory=list)
    remediation_script: str = ""
    escalation_contact: str = ""
    
    # Tracking
    acknowledged: bool = False
    acknowledgment_timestamp: str = ""
    resolution_timestamp: str = ""
    
    timestamp: str = "2026-09-09T00:00:00Z"

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict for envelope payload."""
        return {
            "incident_id": self.incident_id,
            "incident_time": self.incident_time,
            "incident_type": self.incident_type,
            "severity": self.severity,
            "context": self.context,
            "description": self.description,
            "affected_envelope_id": self.affected_envelope_id,
            "affected_envelope_type": self.affected_envelope_type,
            "violation_details": self.violation_details,
            "expected_value": self.expected_value,
            "actual_value": self.actual_value,
            "recommended_actions": self.recommended_actions,
            "remediation_script": self.remediation_script,
            "escalation_contact": self.escalation_contact,
            "acknowledged": self.acknowledged,
            "acknowledgment_timestamp": self.acknowledgment_timestamp,
            "resolution_timestamp": self.resolution_timestamp,
            "timestamp": self.timestamp,
        }


class IncidentGenerator:
    """Generates governance incident envelopes."""

    def __init__(self):
        """Initialize incident generator."""
        self.incident_counter = 0
        self.incidents = []

    def generate_slo_violation_incident(
        self,
        context: IncidentContext,
        slo_name: str,
        expected: Any,
        actual: Any,
        severity: IncidentSeverity = IncidentSeverity.WARNING,
    ) -> GovernanceIncidentEnvelope:
        """Generate SLO violation incident."""
        self.incident_counter += 1
        incident_id = f"incident_{self.incident_counter:06d}"

        recommended_actions = [
            f"Review {slo_name} constraint",
            f"Check actual value: {actual}",
            f"Compare with expected: {expected}",
            "Run governance dashboard for analysis",
            "Escalate to SRE team if critical",
        ]

        incident = GovernanceIncidentEnvelope(
            incident_id=incident_id,
            incident_time="2026-09-09T00:00:00Z",
            incident_type=IncidentType.SLO_VIOLATION.value,
            severity=severity.value,
            context=context.to_dict(),
            description=f"SLO violation: {slo_name} failed for {context.envelope_type}",
            affected_envelope_id=context.envelope_id,
            affected_envelope_type=context.envelope_type,
            violation_details={
                "slo_name": slo_name,
                "envelope_id": context.envelope_id,
                "envelope_type": context.envelope_type,
            },
            expected_value=expected,
            actual_value=actual,
            recommended_actions=recommended_actions,
            remediation_script=f"chorais governance slo-check --envelope-id {context.envelope_id}",
            escalation_contact="sre-oncall@company.com",
        )

        self.incidents.append(incident)
        return incident

    def generate_drift_incident(
        self,
        context: IncidentContext,
        drift_type: str,
        missing_fields: List[str],
        unexpected_fields: List[str],
        severity: IncidentSeverity = IncidentSeverity.WARNING,
    ) -> GovernanceIncidentEnvelope:
        """Generate drift detection incident."""
        self.incident_counter += 1
        incident_id = f"incident_{self.incident_counter:06d}"

        recommended_actions = [
            "Validate envelope schema",
            f"Update schema or fix envelope structure",
            "Run drift scan for full analysis",
            "Check version compatibility",
        ]

        incident = GovernanceIncidentEnvelope(
            incident_id=incident_id,
            incident_time="2026-09-09T00:00:00Z",
            incident_type=IncidentType.DRIFT_DETECTED.value,
            severity=severity.value,
            context=context.to_dict(),
            description=f"Schema drift detected: {drift_type} in {context.envelope_type}",
            affected_envelope_id=context.envelope_id,
            affected_envelope_type=context.envelope_type,
            violation_details={
                "drift_type": drift_type,
                "missing_fields": missing_fields,
                "unexpected_fields": unexpected_fields,
            },
            recommended_actions=recommended_actions,
            remediation_script=f"chorais governance drift-scan --envelope-id {context.envelope_id}",
            escalation_contact="architecture-team@company.com",
        )

        self.incidents.append(incident)
        return incident

    def generate_determinism_failure_incident(
        self,
        context: IncidentContext,
        command: str,
        mismatched_hashes: List[str],
        severity: IncidentSeverity = IncidentSeverity.CRITICAL,
    ) -> GovernanceIncidentEnvelope:
        """Generate determinism failure incident."""
        self.incident_counter += 1
        incident_id = f"incident_{self.incident_counter:06d}"

        recommended_actions = [
            f"Investigate non-determinism in {command}",
            "Enable determinism tracing",
            "Check for timestamp/random number usage",
            "Review recent changes to code",
            "Run full determinism audit",
        ]

        incident = GovernanceIncidentEnvelope(
            incident_id=incident_id,
            incident_time="2026-09-09T00:00:00Z",
            incident_type=IncidentType.DETERMINISM_FAILURE.value,
            severity=severity.value,
            context=context.to_dict(),
            description=f"Determinism failure in {command} - output non-reproducible",
            affected_envelope_id=context.envelope_id,
            affected_envelope_type=context.envelope_type,
            violation_details={
                "command": command,
                "mismatched_hashes": mismatched_hashes,
                "determinism_ratio": 0.0,
            },
            recommended_actions=recommended_actions,
            remediation_script=f"chorais governance determinism-audit --command {command}",
            escalation_contact="platform-reliability@company.com",
        )

        self.incidents.append(incident)
        return incident

    def generate_abyss_integrity_incident(
        self,
        context: IncidentContext,
        missing_objects: List[str],
        hash_mismatches: List[str],
        severity: IncidentSeverity = IncidentSeverity.CRITICAL,
    ) -> GovernanceIncidentEnvelope:
        """Generate Abyss integrity failure incident."""
        self.incident_counter += 1
        incident_id = f"incident_{self.incident_counter:06d}"

        recommended_actions = [
            "Scan Abyss for missing objects",
            "Verify object hashes",
            "Check distributed mesh connectivity",
            "Review Abyss replication status",
            "Trigger data integrity recovery",
        ]

        incident = GovernanceIncidentEnvelope(
            incident_id=incident_id,
            incident_time="2026-09-09T00:00:00Z",
            incident_type=IncidentType.ABYSS_INTEGRITY_FAILURE.value,
            severity=severity.value,
            context=context.to_dict(),
            description=f"Abyss integrity failure: {len(missing_objects)} missing objects",
            affected_envelope_id=context.envelope_id,
            affected_envelope_type=context.envelope_type,
            violation_details={
                "missing_objects": missing_objects,
                "hash_mismatches": hash_mismatches,
                "total_objects_affected": len(missing_objects) + len(hash_mismatches),
            },
            recommended_actions=recommended_actions,
            remediation_script="chorais governance abyss-integrity-scan --repair",
            escalation_contact="data-reliability@company.com",
        )

        self.incidents.append(incident)
        return incident

    def get_incidents(self) -> List[GovernanceIncidentEnvelope]:
        """Get all generated incidents."""
        return self.incidents

    def clear_incidents(self):
        """Clear incident history."""
        self.incidents = []


# Global singleton
_generator = None


def get_incident_generator() -> IncidentGenerator:
    """Get global incident generator instance."""
    global _generator
    if _generator is None:
        _generator = IncidentGenerator()
    return _generator


def generate_slo_violation_incident(
    context: IncidentContext,
    slo_name: str,
    expected: Any,
    actual: Any,
    severity: IncidentSeverity = IncidentSeverity.WARNING,
) -> GovernanceIncidentEnvelope:
    """Generate SLO violation incident (convenience function)."""
    return get_incident_generator().generate_slo_violation_incident(
        context, slo_name, expected, actual, severity
    )


def generate_drift_incident(
    context: IncidentContext,
    drift_type: str,
    missing_fields: List[str],
    unexpected_fields: List[str],
    severity: IncidentSeverity = IncidentSeverity.WARNING,
) -> GovernanceIncidentEnvelope:
    """Generate drift incident (convenience function)."""
    return get_incident_generator().generate_drift_incident(
        context, drift_type, missing_fields, unexpected_fields, severity
    )


def generate_determinism_failure_incident(
    context: IncidentContext,
    command: str,
    mismatched_hashes: List[str],
    severity: IncidentSeverity = IncidentSeverity.CRITICAL,
) -> GovernanceIncidentEnvelope:
    """Generate determinism failure incident (convenience function)."""
    return get_incident_generator().generate_determinism_failure_incident(
        context, command, mismatched_hashes, severity
    )


def generate_abyss_integrity_incident(
    context: IncidentContext,
    missing_objects: List[str],
    hash_mismatches: List[str],
    severity: IncidentSeverity = IncidentSeverity.CRITICAL,
) -> GovernanceIncidentEnvelope:
    """Generate Abyss integrity incident (convenience function)."""
    return get_incident_generator().generate_abyss_integrity_incident(
        context, missing_objects, hash_mismatches, severity
    )
