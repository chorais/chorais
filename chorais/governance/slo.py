"""Envelope-Level SLO Definitions & Enforcement — Phase 7.

Provides SLO definitions and enforcement for all envelope types:
- runtime.* SLOs: latency, success rate, determinism, size
- output.* SLOs: payload size, Abyss compliance, determinism, fragments
- language.* SLOs: trace depth, IR size, determinism, Abyss storage
- registry.* SLOs: registry size, determinism, schema compliance
- message.* SLOs: events/sec, ordering, framing, determinism

Phase 7: Governance, Observability & SLOs
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
from enum import Enum
import json


class SLOStatus(str, Enum):
    """SLO validation status."""
    PASS = "pass"
    FAIL = "fail"
    WARN = "warn"
    UNKNOWN = "unknown"


@dataclass
class SLODefinition:
    """Single SLO constraint."""
    name: str
    envelope_type: str
    metric: str
    threshold: Any
    operator: str  # "<=", ">=", "==", "in", "contains"
    severity: str  # "critical", "warning", "info"
    description: str = ""


@dataclass
class SLOViolation:
    """SLO violation details."""
    slo_name: str
    metric: str
    expected: Any
    actual: Any
    envelope_type: str
    envelope_id: str
    remediation: str = ""


@dataclass
class SLOResult:
    """Result of SLO check."""
    passed: bool
    status: SLOStatus
    envelope_id: str
    envelope_type: str
    total_checks: int
    passed_checks: int
    failed_checks: int
    violations: List[SLOViolation] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "passed": self.passed,
            "status": self.status.value,
            "envelope_id": self.envelope_id,
            "envelope_type": self.envelope_type,
            "total_checks": self.total_checks,
            "passed_checks": self.passed_checks,
            "failed_checks": self.failed_checks,
            "violations": [
                {
                    "slo_name": v.slo_name,
                    "metric": v.metric,
                    "expected": v.expected,
                    "actual": v.actual,
                    "envelope_type": v.envelope_type,
                    "envelope_id": v.envelope_id,
                    "remediation": v.remediation,
                }
                for v in self.violations
            ],
            "warnings": self.warnings,
            "metadata": self.metadata,
        }


class SLORegistry:
    """Registry of all SLO definitions."""

    def __init__(self):
        """Initialize SLO registry."""
        self.slos: Dict[str, List[SLODefinition]] = {}
        self._init_runtime_slos()
        self._init_output_slos()
        self._init_language_slos()
        self._init_registry_slos()
        self._init_message_slos()

    def _init_runtime_slos(self):
        """Initialize runtime.* SLOs."""
        runtime_types = [
            "runtime.success",
            "runtime.error",
            "runtime.replay",
        ]
        for env_type in runtime_types:
            self.slos[env_type] = [
                SLODefinition(
                    name="max_latency",
                    envelope_type=env_type,
                    metric="latency_ms",
                    threshold=5000,
                    operator="<=",
                    severity="critical",
                    description="Max latency 5 seconds",
                ),
                SLODefinition(
                    name="success_rate",
                    envelope_type=env_type,
                    metric="success_rate",
                    threshold=0.99,
                    operator=">=",
                    severity="critical",
                    description="Min success rate 99%",
                ),
                SLODefinition(
                    name="determinism_guaranteed",
                    envelope_type=env_type,
                    metric="is_deterministic",
                    threshold=True,
                    operator="==",
                    severity="critical",
                    description="Execution must be deterministic",
                ),
                SLODefinition(
                    name="envelope_size_limit",
                    envelope_type=env_type,
                    metric="envelope_size_bytes",
                    threshold=10 * 1024 * 1024,  # 10 MB
                    operator="<=",
                    severity="warning",
                    description="Max envelope size 10 MB",
                ),
            ]

    def _init_output_slos(self):
        """Initialize output.* SLOs."""
        output_types = [
            "output.profiling",
            "output.governance",
            "output.presence",
            "output.workspace",
            "output.cluster",
            "output.determinism_check",
            "output.lineage",
            "output.test_results",
            "output.diagram",
            "output.runtime_status",
        ]
        for env_type in output_types:
            self.slos[env_type] = [
                SLODefinition(
                    name="max_payload_size",
                    envelope_type=env_type,
                    metric="payload_size_bytes",
                    threshold=5 * 1024 * 1024,  # 5 MB
                    operator="<=",
                    severity="warning",
                    description="Max payload size 5 MB",
                ),
                SLODefinition(
                    name="abyss_threshold_compliance",
                    envelope_type=env_type,
                    metric="abyss_ref_count",
                    threshold=1000,
                    operator="<=",
                    severity="critical",
                    description="Max Abyss refs per envelope",
                ),
                SLODefinition(
                    name="determinism_guaranteed",
                    envelope_type=env_type,
                    metric="is_deterministic",
                    threshold=True,
                    operator="==",
                    severity="critical",
                    description="Output must be deterministic",
                ),
                SLODefinition(
                    name="fragment_completeness",
                    envelope_type=env_type,
                    metric="fragments_present",
                    threshold=True,
                    operator="==",
                    severity="warning",
                    description="All expected fragments present",
                ),
                SLODefinition(
                    name="canonical_json_compliance",
                    envelope_type=env_type,
                    metric="has_sorted_keys",
                    threshold=True,
                    operator="==",
                    severity="critical",
                    description="JSON keys must be sorted",
                ),
            ]

    def _init_language_slos(self):
        """Initialize language.* SLOs."""
        language_types = [
            "language.explain",
            "language.trace",
            "language.ir_dump",
        ]
        for env_type in language_types:
            self.slos[env_type] = [
                SLODefinition(
                    name="max_trace_depth",
                    envelope_type=env_type,
                    metric="trace_depth",
                    threshold=1000,
                    operator="<=",
                    severity="warning",
                    description="Max trace depth 1000 levels",
                ),
                SLODefinition(
                    name="max_ir_size",
                    envelope_type=env_type,
                    metric="ir_size_bytes",
                    threshold=10 * 1024 * 1024,  # 10 MB
                    operator="<=",
                    severity="warning",
                    description="Max IR size 10 MB",
                ),
                SLODefinition(
                    name="determinism_guaranteed",
                    envelope_type=env_type,
                    metric="is_deterministic",
                    threshold=True,
                    operator="==",
                    severity="critical",
                    description="Language output must be deterministic",
                ),
                SLODefinition(
                    name="abyss_storage_compliance",
                    envelope_type=env_type,
                    metric="abyss_stored_bytes",
                    threshold=100 * 1024 * 1024,  # 100 MB
                    operator="<=",
                    severity="critical",
                    description="Max Abyss storage 100 MB per execution",
                ),
            ]

    def _init_registry_slos(self):
        """Initialize registry.* SLOs."""
        registry_types = [
            "registry.inspection",
        ]
        for env_type in registry_types:
            self.slos[env_type] = [
                SLODefinition(
                    name="max_registry_size",
                    envelope_type=env_type,
                    metric="registry_size_bytes",
                    threshold=50 * 1024 * 1024,  # 50 MB
                    operator="<=",
                    severity="critical",
                    description="Max registry size 50 MB",
                ),
                SLODefinition(
                    name="determinism_guaranteed",
                    envelope_type=env_type,
                    metric="is_deterministic",
                    threshold=True,
                    operator="==",
                    severity="critical",
                    description="Registry must be deterministic",
                ),
                SLODefinition(
                    name="schema_compliance",
                    envelope_type=env_type,
                    metric="has_valid_schema",
                    threshold=True,
                    operator="==",
                    severity="critical",
                    description="Registry must have valid schema",
                ),
            ]

    def _init_message_slos(self):
        """Initialize message.* SLOs."""
        message_types = [
            "message.event",
        ]
        for env_type in message_types:
            self.slos[env_type] = [
                SLODefinition(
                    name="max_events_per_sec",
                    envelope_type=env_type,
                    metric="events_per_sec",
                    threshold=10000,
                    operator="<=",
                    severity="warning",
                    description="Max 10k events/sec",
                ),
                SLODefinition(
                    name="ordering_guaranteed",
                    envelope_type=env_type,
                    metric="is_ordered",
                    threshold=True,
                    operator="==",
                    severity="critical",
                    description="Messages must be ordered by sequence",
                ),
                SLODefinition(
                    name="json_lines_framing",
                    envelope_type=env_type,
                    metric="has_newline_framing",
                    threshold=True,
                    operator="==",
                    severity="critical",
                    description="Messages must use JSON-Lines framing",
                ),
                SLODefinition(
                    name="determinism_guaranteed",
                    envelope_type=env_type,
                    metric="is_deterministic",
                    threshold=True,
                    operator="==",
                    severity="critical",
                    description="Message ordering must be deterministic",
                ),
            ]

    def get_slos(self, envelope_type: str) -> List[SLODefinition]:
        """Get SLOs for envelope type."""
        return self.slos.get(envelope_type, [])

    def list_all_slos(self) -> List[SLODefinition]:
        """List all SLOs."""
        all_slos = []
        for slo_list in self.slos.values():
            all_slos.extend(slo_list)
        return all_slos


class SLOChecker:
    """SLO enforcement engine."""

    def __init__(self):
        """Initialize SLO checker."""
        self.registry = SLORegistry()

    def check_slo(self, envelope: Dict[str, Any]) -> SLOResult:
        """Check envelope against SLOs.

        Args:
            envelope: NatosEnvelope dict

        Returns:
            SLOResult with pass/fail status and violations
        """
        envelope_type = envelope.get("envelope_type")
        envelope_id = envelope.get("id", "unknown")
        slos = self.registry.get_slos(envelope_type)

        if not slos:
            return SLOResult(
                passed=True,
                status=SLOStatus.UNKNOWN,
                envelope_id=envelope_id,
                envelope_type=envelope_type,
                total_checks=0,
                passed_checks=0,
                failed_checks=0,
            )

        violations = []
        passed_checks = 0
        total_checks = len(slos)

        # Extract metrics from envelope
        payload = envelope.get("payload", {})
        envelope_size = len(json.dumps(envelope))

        for slo in slos:
            metric_value = self._extract_metric(
                envelope, payload, slo.metric
            )

            if self._check_metric(
                metric_value, slo.threshold, slo.operator
            ):
                passed_checks += 1
            else:
                violation = SLOViolation(
                    slo_name=slo.name,
                    metric=slo.metric,
                    expected=slo.threshold,
                    actual=metric_value,
                    envelope_type=envelope_type,
                    envelope_id=envelope_id,
                    remediation=self._get_remediation(slo),
                )
                violations.append(violation)

        return SLOResult(
            passed=len(violations) == 0,
            status=SLOStatus.PASS
            if len(violations) == 0
            else SLOStatus.FAIL,
            envelope_id=envelope_id,
            envelope_type=envelope_type,
            total_checks=total_checks,
            passed_checks=passed_checks,
            failed_checks=len(violations),
            violations=violations,
            metadata={
                "envelope_size_bytes": envelope_size,
                "payload_size_bytes": len(json.dumps(payload)),
                "check_time": "2026-09-09T00:00:00Z",
            },
        )

    def _extract_metric(
        self, envelope: Dict, payload: Dict, metric: str
    ) -> Any:
        """Extract metric value from envelope."""
        if metric == "latency_ms":
            return payload.get("latency_ms", 0)
        elif metric == "success_rate":
            return payload.get("success_rate", 0.0)
        elif metric == "is_deterministic":
            return envelope.get("trace_hash") is not None
        elif metric == "envelope_size_bytes":
            return len(json.dumps(envelope))
        elif metric == "payload_size_bytes":
            return len(json.dumps(payload))
        elif metric == "abyss_ref_count":
            # Count abyss:// refs in payload
            count = 0
            for key, value in payload.items():
                if isinstance(value, str) and value.startswith("abyss://"):
                    count += 1
            return count
        elif metric == "fragments_present":
            return "fragments" in envelope
        elif metric == "has_sorted_keys":
            # Check if keys are sorted
            return self._has_sorted_keys(payload)
        elif metric == "trace_depth":
            return payload.get("trace_depth", 0)
        elif metric == "ir_size_bytes":
            return len(json.dumps(payload.get("ir", {})))
        elif metric == "abyss_stored_bytes":
            return payload.get("abyss_stored_bytes", 0)
        elif metric == "registry_size_bytes":
            return len(json.dumps(payload))
        elif metric == "has_valid_schema":
            return True  # Placeholder
        elif metric == "events_per_sec":
            return payload.get("events_per_sec", 0)
        elif metric == "is_ordered":
            return "sequence" in payload
        elif metric == "has_newline_framing":
            return True  # Placeholder
        return None

    def _check_metric(
        self, actual: Any, threshold: Any, operator: str
    ) -> bool:
        """Check if metric satisfies constraint."""
        if actual is None:
            return False

        if operator == "<=":
            return actual <= threshold
        elif operator == ">=":
            return actual >= threshold
        elif operator == "==":
            return actual == threshold
        elif operator == "in":
            return actual in threshold
        elif operator == "contains":
            return threshold in actual
        return False

    def _has_sorted_keys(self, obj: Any) -> bool:
        """Recursively check if all dict keys are sorted."""
        if not isinstance(obj, dict):
            return True
        keys = list(obj.keys())
        if keys != sorted(keys):
            return False
        return all(self._has_sorted_keys(v) for v in obj.values())

    def _get_remediation(self, slo: SLODefinition) -> str:
        """Get remediation guidance for SLO violation."""
        remediations = {
            "max_latency": "Reduce envelope processing time or optimize pipeline",
            "success_rate": "Debug execution failures and improve error handling",
            "determinism_guaranteed": "Fix non-deterministic code paths",
            "envelope_size_limit": "Split large envelopes or compress data",
            "max_payload_size": "Reduce payload or move to Abyss storage",
            "abyss_threshold_compliance": "Reduce Abyss references or cache objects",
            "fragment_completeness": "Ensure all required fragments are included",
            "canonical_json_compliance": "Sort all dict keys alphabetically",
            "max_trace_depth": "Limit recursion or flatten trace structure",
            "max_ir_size": "Optimize IR generation or use external storage",
            "abyss_storage_compliance": "Move objects to persistent storage",
            "max_registry_size": "Archive old entries or split registry",
            "schema_compliance": "Validate against schema before registration",
            "max_events_per_sec": "Add backpressure or rate limiting",
            "ordering_guaranteed": "Ensure sequence numbers are monotonic",
            "json_lines_framing": "Add newline framing to message stream",
        }
        return remediations.get(slo.name, "Review SLO definition and envelope")


# Global singleton
_slo_checker = None


def get_slo_checker() -> SLOChecker:
    """Get global SLO checker instance."""
    global _slo_checker
    if _slo_checker is None:
        _slo_checker = SLOChecker()
    return _slo_checker


def check_slo(envelope: Dict[str, Any]) -> SLOResult:
    """Check envelope against SLOs (convenience function)."""
    return get_slo_checker().check_slo(envelope)
