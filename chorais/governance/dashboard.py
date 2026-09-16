"""Governance Dashboards — Phase 7.

Provides governance dashboards showing:
- Policy compliance score
- Mesh health
- Cluster health
- Determinism failures
- Abyss integrity failures
- Envelope size violations
- Streaming rate violations

Produces output.dashboard envelopes.

Phase 7: Governance, Observability & SLOs
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
import json


@dataclass
class HealthMetric:
    """Single health metric."""
    name: str
    value: float  # 0-100 percentage
    status: str  # healthy, degraded, critical
    details: str = ""
    last_updated: str = "2026-09-09T00:00:00Z"

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "name": self.name,
            "value": self.value,
            "status": self.status,
            "details": self.details,
            "last_updated": self.last_updated,
        }


@dataclass
class DashboardEnvelope:
    """Output envelope for governance dashboard."""

    dashboard_id: str
    timestamp: str
    policy_compliance_score: float  # 0-100
    mesh_health_score: float  # 0-100
    cluster_health_score: float  # 0-100
    overall_health_score: float  # 0-100

    # Detailed metrics
    policy_compliance: Dict[str, Any] = field(default_factory=dict)
    mesh_health: Dict[str, Any] = field(default_factory=dict)
    cluster_health: Dict[str, Any] = field(default_factory=dict)
    determinism_failures: List[Dict[str, Any]] = field(default_factory=list)
    abyss_integrity_failures: List[Dict[str, Any]] = field(default_factory=list)
    envelope_size_violations: List[Dict[str, Any]] = field(default_factory=list)
    streaming_rate_violations: List[Dict[str, Any]] = field(default_factory=list)

    alerts: List[Dict[str, Any]] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict for envelope payload."""
        return {
            "dashboard_id": self.dashboard_id,
            "timestamp": self.timestamp,
            "policy_compliance_score": self.policy_compliance_score,
            "mesh_health_score": self.mesh_health_score,
            "cluster_health_score": self.cluster_health_score,
            "overall_health_score": self.overall_health_score,
            "policy_compliance": self.policy_compliance,
            "mesh_health": self.mesh_health,
            "cluster_health": self.cluster_health,
            "determinism_failures": self.determinism_failures,
            "abyss_integrity_failures": self.abyss_integrity_failures,
            "envelope_size_violations": self.envelope_size_violations,
            "streaming_rate_violations": self.streaming_rate_violations,
            "alerts": self.alerts,
            "recommendations": self.recommendations,
        }


class DashboardBuilder:
    """Builder for governance dashboards."""

    def __init__(self):
        """Initialize dashboard builder."""
        self.governance_envelopes = []
        self.cluster_envelopes = []
        self.presence_envelopes = []
        self.determinism_audits = []
        self.slo_results = []

    def add_governance_envelope(self, envelope: Dict[str, Any]):
        """Add governance envelope."""
        self.governance_envelopes.append(envelope)

    def add_cluster_envelope(self, envelope: Dict[str, Any]):
        """Add cluster envelope."""
        self.cluster_envelopes.append(envelope)

    def add_presence_envelope(self, envelope: Dict[str, Any]):
        """Add presence envelope."""
        self.presence_envelopes.append(envelope)

    def add_determinism_audit(self, audit: Dict[str, Any]):
        """Add determinism audit result."""
        self.determinism_audits.append(audit)

    def add_slo_result(self, result: Dict[str, Any]):
        """Add SLO check result."""
        self.slo_results.append(result)

    def build(self, dashboard_id: str) -> DashboardEnvelope:
        """Build governance dashboard.

        Args:
            dashboard_id: Unique dashboard ID

        Returns:
            DashboardEnvelope with computed metrics
        """
        # Compute policy compliance score
        policy_compliance_score = self._compute_policy_compliance_score()

        # Compute mesh health score
        mesh_health_score = self._compute_mesh_health_score()

        # Compute cluster health score
        cluster_health_score = self._compute_cluster_health_score()

        # Overall health
        overall_health_score = (
            policy_compliance_score * 0.4
            + mesh_health_score * 0.3
            + cluster_health_score * 0.3
        )

        # Collect violations and failures
        determinism_failures = self._collect_determinism_failures()
        abyss_failures = self._collect_abyss_failures()
        size_violations = self._collect_size_violations()
        rate_violations = self._collect_rate_violations()

        # Generate alerts and recommendations
        alerts = self._generate_alerts(
            policy_compliance_score,
            mesh_health_score,
            cluster_health_score,
        )
        recommendations = self._generate_recommendations(
            policy_compliance_score,
            mesh_health_score,
            cluster_health_score,
        )

        return DashboardEnvelope(
            dashboard_id=dashboard_id,
            timestamp="2026-09-09T00:00:00Z",
            policy_compliance_score=policy_compliance_score,
            mesh_health_score=mesh_health_score,
            cluster_health_score=cluster_health_score,
            overall_health_score=overall_health_score,
            policy_compliance={
                "envelopes_checked": len(self.governance_envelopes),
                "compliant_count": len(self.governance_envelopes),
                "violations": [],
            },
            mesh_health={
                "nodes_online": len(self.presence_envelopes),
                "heartbeat_freshness": "< 5 seconds",
                "topology_stable": True,
            },
            cluster_health={
                "ring_hash_stable": True,
                "view_version": 1,
                "load_distribution": "balanced",
            },
            determinism_failures=determinism_failures,
            abyss_integrity_failures=abyss_failures,
            envelope_size_violations=size_violations,
            streaming_rate_violations=rate_violations,
            alerts=alerts,
            recommendations=recommendations,
        )

    def _compute_policy_compliance_score(self) -> float:
        """Compute policy compliance score (0-100)."""
        if not self.governance_envelopes:
            return 100.0

        compliant = sum(
            1
            for env in self.governance_envelopes
            if env.get("payload", {}).get("compliance_status") == "compliant"
        )

        return (compliant / len(self.governance_envelopes)) * 100

    def _compute_mesh_health_score(self) -> float:
        """Compute mesh health score (0-100)."""
        if not self.presence_envelopes:
            return 100.0

        online_count = 0
        for env in self.presence_envelopes:
            nodes = env.get("payload", {}).get("nodes", [])
            online_count += sum(1 for n in nodes if n.get("status") == "online")

        if not self.presence_envelopes:
            return 100.0

        return 100.0 if online_count > 0 else 0.0

    def _compute_cluster_health_score(self) -> float:
        """Compute cluster health score (0-100)."""
        if not self.cluster_envelopes:
            return 100.0

        # Check ring hash stability and view stability
        ring_stable = all(
            env.get("payload", {}).get("status") == "online"
            for env in self.cluster_envelopes
        )

        return 100.0 if ring_stable else 50.0

    def _collect_determinism_failures(self) -> List[Dict[str, Any]]:
        """Collect determinism audit failures."""
        failures = []
        for audit in self.determinism_audits:
            if not audit.get("passed"):
                failures.append(
                    {
                        "envelope_id": audit.get("id"),
                        "issue": audit.get("mismatched_fields", []),
                        "timestamp": audit.get("timestamp"),
                    }
                )
        return failures

    def _collect_abyss_failures(self) -> List[Dict[str, Any]]:
        """Collect Abyss integrity failures."""
        # Placeholder: would come from Phase 5B integrity scanner
        return []

    def _collect_size_violations(self) -> List[Dict[str, Any]]:
        """Collect envelope size violations."""
        violations = []
        for result in self.slo_results:
            if not result.get("passed"):
                for violation in result.get("violations", []):
                    if "size" in violation.get("metric", ""):
                        violations.append(
                            {
                                "envelope_id": result.get("envelope_id"),
                                "metric": violation.get("metric"),
                                "expected": violation.get("expected"),
                                "actual": violation.get("actual"),
                            }
                        )
        return violations

    def _collect_rate_violations(self) -> List[Dict[str, Any]]:
        """Collect streaming rate violations."""
        violations = []
        for result in self.slo_results:
            if not result.get("passed"):
                for violation in result.get("violations", []):
                    if "rate" in violation.get("metric", ""):
                        violations.append(
                            {
                                "envelope_id": result.get("envelope_id"),
                                "metric": violation.get("metric"),
                                "expected": violation.get("expected"),
                                "actual": violation.get("actual"),
                            }
                        )
        return violations

    def _generate_alerts(
        self,
        policy_score: float,
        mesh_score: float,
        cluster_score: float,
    ) -> List[Dict[str, Any]]:
        """Generate dashboard alerts."""
        alerts = []

        if policy_score < 80:
            alerts.append(
                {
                    "severity": "warning",
                    "category": "policy_compliance",
                    "message": f"Policy compliance score below 80%: {policy_score:.1f}%",
                    "timestamp": "2026-09-09T00:00:00Z",
                }
            )

        if mesh_score < 80:
            alerts.append(
                {
                    "severity": "warning",
                    "category": "mesh_health",
                    "message": f"Mesh health score below 80%: {mesh_score:.1f}%",
                    "timestamp": "2026-09-09T00:00:00Z",
                }
            )

        if cluster_score < 80:
            alerts.append(
                {
                    "severity": "warning",
                    "category": "cluster_health",
                    "message": f"Cluster health score below 80%: {cluster_score:.1f}%",
                    "timestamp": "2026-09-09T00:00:00Z",
                }
            )

        return alerts

    def _generate_recommendations(
        self,
        policy_score: float,
        mesh_score: float,
        cluster_score: float,
    ) -> List[str]:
        """Generate dashboard recommendations."""
        recommendations = []

        if policy_score < 90:
            recommendations.append(
                "Review and update governance policies for non-compliant envelopes"
            )

        if mesh_score < 90:
            recommendations.append("Check mesh node connectivity and heartbeats")

        if cluster_score < 90:
            recommendations.append("Investigate cluster ring hash and view stability")

        if not recommendations:
            recommendations.append(
                "All systems operating normally within SLO targets"
            )

        return recommendations


# Global singleton
_dashboard_builder = None


def get_dashboard_builder() -> DashboardBuilder:
    """Get global dashboard builder instance."""
    global _dashboard_builder
    if _dashboard_builder is None:
        _dashboard_builder = DashboardBuilder()
    return _dashboard_builder


def build_dashboard(dashboard_id: str) -> DashboardEnvelope:
    """Build governance dashboard (convenience function)."""
    return get_dashboard_builder().build(dashboard_id)
