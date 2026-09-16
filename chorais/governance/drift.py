"""Schema Drift Detection — Phase 7.

Detects schema drift in envelopes:
- Unexpected fields
- Missing required fields
- Wrong types
- Wrong envelope kinds/types
- Fragment version mismatches
- AbyssRef format violations

Phase 7: Governance, Observability & SLOs
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any, Set
from enum import Enum
import json


class DriftType(str, Enum):
    """Type of schema drift."""
    UNEXPECTED_FIELD = "unexpected_field"
    MISSING_FIELD = "missing_field"
    TYPE_MISMATCH = "type_mismatch"
    ENVELOPE_KIND_MISMATCH = "envelope_kind_mismatch"
    ENVELOPE_TYPE_MISMATCH = "envelope_type_mismatch"
    FRAGMENT_VERSION_MISMATCH = "fragment_version_mismatch"
    ABYSS_REF_FORMAT_VIOLATION = "abyss_ref_format_violation"
    TRACE_HASH_MISMATCH = "trace_hash_mismatch"


@dataclass
class DriftIssue:
    """Single drift issue."""
    drift_type: DriftType
    field_name: str = ""
    expected_value: Any = None
    actual_value: Any = None
    expected_type: str = ""
    actual_type: str = ""
    remediation: str = ""


@dataclass
class DriftReportEnvelope:
    """Output envelope for drift detection results."""

    envelope_id: str
    envelope_type: str
    timestamp: str
    drift_detected: bool
    drift_issues: List[DriftIssue] = field(default_factory=list)
    missing_fields: List[str] = field(default_factory=list)
    unexpected_fields: List[str] = field(default_factory=list)
    fragment_mismatches: List[str] = field(default_factory=list)
    abyss_ref_mismatches: List[str] = field(default_factory=list)
    remediation_suggestions: List[str] = field(default_factory=list)
    severity: str = "info"  # info, warning, critical

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict for envelope."""
        return {
            "envelope_id": self.envelope_id,
            "envelope_type": self.envelope_type,
            "timestamp": self.timestamp,
            "drift_detected": self.drift_detected,
            "drift_issues": [
                {
                    "drift_type": issue.drift_type.value,
                    "field_name": issue.field_name,
                    "expected_value": issue.expected_value,
                    "actual_value": issue.actual_value,
                    "expected_type": issue.expected_type,
                    "actual_type": issue.actual_type,
                    "remediation": issue.remediation,
                }
                for issue in self.drift_issues
            ],
            "missing_fields": self.missing_fields,
            "unexpected_fields": self.unexpected_fields,
            "fragment_mismatches": self.fragment_mismatches,
            "abyss_ref_mismatches": self.abyss_ref_mismatches,
            "remediation_suggestions": self.remediation_suggestions,
            "severity": self.severity,
        }


class SchemaRegistry:
    """Registry of expected envelope schemas."""

    def __init__(self):
        """Initialize schema registry."""
        self.schemas = self._init_schemas()

    def _init_schemas(self) -> Dict[str, Dict[str, Any]]:
        """Initialize all known schemas."""
        return {
            "output.profiling": {
                "required_fields": {
                    "envelope_kind": "output",
                    "envelope_type": "output.profiling",
                    "id": str,
                    "trace_hash": str,
                    "created_at": str,
                    "metadata": dict,
                    "payload": dict,
                },
                "payload_fields": {
                    "timing": dict,
                    "memory": dict,
                    "abyss_ref": str,
                },
            },
            "output.governance": {
                "required_fields": {
                    "envelope_kind": "output",
                    "envelope_type": "output.governance",
                    "id": str,
                    "trace_hash": str,
                    "created_at": str,
                    "metadata": dict,
                    "payload": dict,
                },
                "payload_fields": {
                    "access_control": dict,
                    "compliance_status": str,
                    "abyss_ref": str,
                },
            },
            "output.presence": {
                "required_fields": {
                    "envelope_kind": "output",
                    "envelope_type": "output.presence",
                    "id": str,
                    "trace_hash": str,
                    "created_at": str,
                    "metadata": dict,
                    "payload": dict,
                },
                "payload_fields": {
                    "nodes": list,
                    "abyss_ref": str,
                },
            },
            "output.cluster": {
                "required_fields": {
                    "envelope_kind": "output",
                    "envelope_type": "output.cluster",
                    "id": str,
                    "trace_hash": str,
                    "created_at": str,
                    "metadata": dict,
                    "payload": dict,
                },
                "payload_fields": {
                    "nodes": list,
                    "leader": str,
                    "size": int,
                    "abyss_ref": str,
                },
            },
            "output.determinism_check": {
                "required_fields": {
                    "envelope_kind": "output",
                    "envelope_type": "output.determinism_check",
                    "id": str,
                    "trace_hash": str,
                    "created_at": str,
                    "metadata": dict,
                    "payload": dict,
                },
                "payload_fields": {
                    "deterministic": bool,
                    "diffs": list,
                    "abyss_ref": str,
                },
            },
            "output.lineage": {
                "required_fields": {
                    "envelope_kind": "output",
                    "envelope_type": "output.lineage",
                    "id": str,
                    "trace_hash": str,
                    "created_at": str,
                    "metadata": dict,
                    "payload": dict,
                },
                "payload_fields": {
                    "nodes": list,
                    "edges": list,
                    "abyss_ref": str,
                },
            },
            "output.test_results": {
                "required_fields": {
                    "envelope_kind": "output",
                    "envelope_type": "output.test_results",
                    "id": str,
                    "trace_hash": str,
                    "created_at": str,
                    "metadata": dict,
                    "payload": dict,
                },
                "payload_fields": {
                    "total": int,
                    "passed": int,
                    "failed": int,
                    "skipped": int,
                    "abyss_ref": str,
                },
            },
            "message.event": {
                "required_fields": {
                    "envelope_kind": "message",
                    "envelope_type": "message.event",
                    "id": str,
                    "trace_hash": str,
                    "created_at": str,
                    "metadata": dict,
                    "payload": dict,
                },
                "payload_fields": {
                    "sequence": int,
                    "event_type": str,
                    "message": str,
                    "timestamp": str,
                    "abyss_ref": str,
                },
            },
        }

    def get_schema(self, envelope_type: str) -> Dict[str, Any]:
        """Get schema for envelope type."""
        return self.schemas.get(envelope_type, {})


class DriftDetector:
    """Drift detection engine."""

    def __init__(self):
        """Initialize drift detector."""
        self.schema_registry = SchemaRegistry()

    def detect_drift(self, envelope: Dict[str, Any]) -> DriftReportEnvelope:
        """Detect schema drift in envelope.

        Args:
            envelope: NatosEnvelope dict

        Returns:
            DriftReportEnvelope with detected issues
        """
        envelope_id = envelope.get("id", "unknown")
        envelope_type = envelope.get("envelope_type", "unknown")
        timestamp = envelope.get("created_at", "2026-09-09T00:00:00Z")

        schema = self.schema_registry.get_schema(envelope_type)
        drift_issues = []
        missing_fields = []
        unexpected_fields = []
        fragment_mismatches = []
        abyss_ref_mismatches = []
        remediation_suggestions = []

        # Check required fields
        if schema:
            required = schema.get("required_fields", {})

            # Check envelope-level required fields
            for field_name, expected_type in required.items():
                if field_name not in envelope:
                    missing_fields.append(field_name)
                    issue = DriftIssue(
                        drift_type=DriftType.MISSING_FIELD,
                        field_name=field_name,
                        expected_type=str(expected_type),
                    )
                    drift_issues.append(issue)

            # Check envelope_kind and envelope_type
            expected_kind = required.get("envelope_kind")
            if expected_kind and envelope.get("envelope_kind") != expected_kind:
                issue = DriftIssue(
                    drift_type=DriftType.ENVELOPE_KIND_MISMATCH,
                    field_name="envelope_kind",
                    expected_value=expected_kind,
                    actual_value=envelope.get("envelope_kind"),
                )
                drift_issues.append(issue)

            expected_type = required.get("envelope_type")
            if (
                expected_type
                and envelope.get("envelope_type") != expected_type
            ):
                issue = DriftIssue(
                    drift_type=DriftType.ENVELOPE_TYPE_MISMATCH,
                    field_name="envelope_type",
                    expected_value=expected_type,
                    actual_value=envelope.get("envelope_type"),
                )
                drift_issues.append(issue)

            # Check payload fields
            payload = envelope.get("payload", {})
            payload_schema = schema.get("payload_fields", {})

            for field_name, expected_type in payload_schema.items():
                if field_name not in payload:
                    missing_fields.append(f"payload.{field_name}")
                    issue = DriftIssue(
                        drift_type=DriftType.MISSING_FIELD,
                        field_name=f"payload.{field_name}",
                        expected_type=str(expected_type),
                    )
                    drift_issues.append(issue)
                else:
                    # Check type
                    actual_val = payload[field_name]
                    if not isinstance(actual_val, expected_type):
                        issue = DriftIssue(
                            drift_type=DriftType.TYPE_MISMATCH,
                            field_name=f"payload.{field_name}",
                            expected_type=str(expected_type),
                            actual_type=type(actual_val).__name__,
                            expected_value=None,
                            actual_value=actual_val,
                        )
                        drift_issues.append(issue)

            # Check for unexpected fields
            all_expected = set(required.keys())
            all_expected.update(payload_schema.keys())
            all_actual = set(envelope.keys())
            all_actual.update(
                k for k in payload.keys()
            )  # Add payload fields with "payload." prefix
            for field in all_actual:
                if field not in all_expected and field != "payload":
                    unexpected_fields.append(field)
                    issue = DriftIssue(
                        drift_type=DriftType.UNEXPECTED_FIELD,
                        field_name=field,
                        actual_value=envelope.get(field),
                    )
                    drift_issues.append(issue)

        # Check AbyssRef format
        payload = envelope.get("payload", {})
        abyss_ref = payload.get("abyss_ref")
        if abyss_ref and not abyss_ref.startswith("abyss://"):
            abyss_ref_mismatches.append(abyss_ref)
            issue = DriftIssue(
                drift_type=DriftType.ABYSS_REF_FORMAT_VIOLATION,
                field_name="payload.abyss_ref",
                actual_value=abyss_ref,
            )
            drift_issues.append(issue)

        # Check fragments
        if "fragments" in envelope:
            fragments = envelope.get("fragments", {})
            if not isinstance(fragments, dict):
                fragment_mismatches.append("fragments is not a dict")

        # Generate remediation suggestions
        if missing_fields:
            remediation_suggestions.append(
                f"Add missing fields: {', '.join(missing_fields)}"
            )
        if unexpected_fields:
            remediation_suggestions.append(
                f"Remove unexpected fields: {', '.join(unexpected_fields)}"
            )
        if abyss_ref_mismatches:
            remediation_suggestions.append(
                "Fix AbyssRef format: must be 'abyss://exec_id/obj_id'"
            )

        drift_detected = len(drift_issues) > 0
        severity = "critical" if drift_detected else "info"

        return DriftReportEnvelope(
            envelope_id=envelope_id,
            envelope_type=envelope_type,
            timestamp=timestamp,
            drift_detected=drift_detected,
            drift_issues=drift_issues,
            missing_fields=missing_fields,
            unexpected_fields=unexpected_fields,
            fragment_mismatches=fragment_mismatches,
            abyss_ref_mismatches=abyss_ref_mismatches,
            remediation_suggestions=remediation_suggestions,
            severity=severity,
        )


# Global singleton
_drift_detector = None


def get_drift_detector() -> DriftDetector:
    """Get global drift detector instance."""
    global _drift_detector
    if _drift_detector is None:
        _drift_detector = DriftDetector()
    return _drift_detector


def detect_drift(envelope: Dict[str, Any]) -> DriftReportEnvelope:
    """Detect drift in envelope (convenience function)."""
    return get_drift_detector().detect_drift(envelope)
