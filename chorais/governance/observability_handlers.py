"""Observability Governance Handlers — Phase 7B Integration.

Integrates governance metrics into observability visualizers:
- Determinism audit overlays
- Drift detection overlays
- Governance metadata on traces
- Health metric visualization
- Incident dashboards

Integrates with: chorais/observability/*.py

Phase 7B: Governance Substrate Integration
"""

from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass


@dataclass
class GovernanceVisualizationOverlay:
    """Overlay for visualization with governance data."""
    
    overlay_type: str  # "determinism", "drift", "slo", "incident"
    data: Dict[str, Any]
    severity: str = "info"  # info, warning, critical
    timestamp: str = "2026-09-09T00:00:00Z"


class DeterminismVisualizerHandler:
    """Handler for determinism audit overlays in trace visualization."""
    
    def __init__(self):
        """Initialize handler."""
        self.overlay_enabled = True
    
    def create_determinism_overlay(
        self,
        audit_results: Dict[str, Any],
    ) -> GovernanceVisualizationOverlay:
        """Create determinism overlay for trace.
        
        Args:
            audit_results: Determinism audit results
        
        Returns:
            GovernanceVisualizationOverlay
        """
        return GovernanceVisualizationOverlay(
            overlay_type="determinism",
            data={
                "determinism_ratio": audit_results.get("determinism_ratio", 1.0),
                "mismatched_hashes": audit_results.get("mismatched_hashes", []),
                "mismatched_refs": audit_results.get("mismatched_refs", []),
                "mismatched_fields": audit_results.get("mismatched_fields", []),
                "commands_tested": audit_results.get("commands_tested", []),
            },
            severity="critical" if audit_results.get("determinism_ratio", 1.0) < 1.0 else "info",
        )
    
    def add_determinism_markers(
        self,
        trace_data: Dict[str, Any],
        audit_results: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Add determinism markers to trace.
        
        Args:
            trace_data: Trace data
            audit_results: Audit results
        
        Returns:
            Enhanced trace with markers
        """
        trace_data["__governance_determinism"] = {
            "deterministic": audit_results.get("determinism_ratio", 1.0) == 1.0,
            "audit_timestamp": audit_results.get("audit_time", ""),
        }
        return trace_data


class DriftDetectionHandler:
    """Handler for drift detection overlays."""
    
    def __init__(self):
        """Initialize handler."""
        self.overlay_enabled = True
    
    def create_drift_overlay(
        self,
        drift_report: Dict[str, Any],
    ) -> GovernanceVisualizationOverlay:
        """Create drift overlay.
        
        Args:
            drift_report: Drift report
        
        Returns:
            GovernanceVisualizationOverlay
        """
        severity = (
            "critical" if drift_report.get("drift_detected") else "info"
        )
        
        return GovernanceVisualizationOverlay(
            overlay_type="drift",
            data={
                "drift_detected": drift_report.get("drift_detected", False),
                "drift_issues": drift_report.get("drift_issues", []),
                "missing_fields": drift_report.get("missing_fields", []),
                "unexpected_fields": drift_report.get("unexpected_fields", []),
            },
            severity=severity,
        )
    
    def annotate_trace_with_drift(
        self,
        trace_data: Dict[str, Any],
        drift_report: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Annotate trace with drift information.
        
        Args:
            trace_data: Trace data
            drift_report: Drift report
        
        Returns:
            Annotated trace
        """
        trace_data["__governance_drift"] = {
            "drift_detected": drift_report.get("drift_detected", False),
            "drift_count": len(drift_report.get("drift_issues", [])),
        }
        return trace_data


class SLOVisualizationHandler:
    """Handler for SLO metric visualization."""
    
    def __init__(self):
        """Initialize handler."""
        self.metrics_enabled = True
    
    def create_slo_metrics_overlay(
        self,
        slo_result: Dict[str, Any],
    ) -> GovernanceVisualizationOverlay:
        """Create SLO metrics overlay.
        
        Args:
            slo_result: SLO check result
        
        Returns:
            GovernanceVisualizationOverlay
        """
        severity = "critical" if not slo_result.get("passed", True) else "info"
        
        return GovernanceVisualizationOverlay(
            overlay_type="slo",
            data={
                "passed": slo_result.get("passed", True),
                "violations": slo_result.get("violations", []),
                "total_checks": slo_result.get("total_checks", 0),
                "passed_checks": slo_result.get("passed_checks", 0),
            },
            severity=severity,
        )
    
    def annotate_with_slo_metrics(
        self,
        trace_data: Dict[str, Any],
        slo_result: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Annotate trace with SLO metrics.
        
        Args:
            trace_data: Trace data
            slo_result: SLO result
        
        Returns:
            Annotated trace
        """
        trace_data["__governance_slo"] = {
            "compliant": slo_result.get("passed", True),
            "violation_count": len(slo_result.get("violations", [])),
        }
        return trace_data


class IncidentVisualizationHandler:
    """Handler for incident visualization."""
    
    def __init__(self):
        """Initialize handler."""
        self.incident_dashboard_enabled = True
    
    def create_incident_overlay(
        self,
        incident: Dict[str, Any],
    ) -> GovernanceVisualizationOverlay:
        """Create incident overlay.
        
        Args:
            incident: Incident data
        
        Returns:
            GovernanceVisualizationOverlay
        """
        severity_map = {
            "info": "info",
            "warning": "warning",
            "critical": "critical",
        }
        
        return GovernanceVisualizationOverlay(
            overlay_type="incident",
            data={
                "incident_id": incident.get("incident_id", ""),
                "incident_type": incident.get("incident_type", ""),
                "severity": incident.get("severity", "info"),
                "affected_component": incident.get("affected_component", ""),
            },
            severity=severity_map.get(incident.get("severity", "info"), "info"),
        )
    
    def create_incident_dashboard(
        self,
        incidents: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """Create incident dashboard.
        
        Args:
            incidents: List of incidents
        
        Returns:
            Dashboard structure
        """
        critical_count = sum(
            1 for inc in incidents
            if inc.get("severity") == "critical"
        )
        warning_count = sum(
            1 for inc in incidents
            if inc.get("severity") == "warning"
        )
        
        return {
            "dashboard_type": "incident",
            "total_incidents": len(incidents),
            "critical_incidents": critical_count,
            "warning_incidents": warning_count,
            "incidents": incidents,
            "refresh_interval_ms": 5000,
        }


class GovernanceMetadataHandler:
    """Handler for adding governance metadata to traces."""
    
    def __init__(self):
        """Initialize handler."""
        self.metadata_enabled = True
    
    def add_governance_context(
        self,
        trace_data: Dict[str, Any],
        governance_context: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Add governance context to trace.
        
        Args:
            trace_data: Trace data
            governance_context: Governance context
        
        Returns:
            Enhanced trace
        """
        trace_data["__governance_context"] = {
            "slo_mode": governance_context.get("slo_mode", "strict"),
            "determinism_required": governance_context.get("determinism_required", True),
            "drift_detection_enabled": governance_context.get("drift_detection_enabled", True),
            "incident_collection_enabled": governance_context.get("incident_collection_enabled", True),
        }
        return trace_data
    
    def create_governance_trace_summary(
        self,
        trace_data: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Create governance summary for trace.
        
        Args:
            trace_data: Full trace data
        
        Returns:
            Governance summary
        """
        governance_data = trace_data.get("__governance_context", {})
        
        return {
            "trace_id": trace_data.get("id", ""),
            "governance_mode": governance_data.get("slo_mode", "unknown"),
            "determinism": trace_data.get("__governance_determinism", {}),
            "drift": trace_data.get("__governance_drift", {}),
            "slo": trace_data.get("__governance_slo", {}),
        }


class ObservabilityGovernanceIntegration:
    """Main integration point for observability governance."""
    
    def __init__(self):
        """Initialize integration."""
        self.determinism_handler = DeterminismVisualizerHandler()
        self.drift_handler = DriftDetectionHandler()
        self.slo_handler = SLOVisualizationHandler()
        self.incident_handler = IncidentVisualizationHandler()
        self.metadata_handler = GovernanceMetadataHandler()
    
    def enhance_trace_with_governance(
        self,
        trace_data: Dict[str, Any],
        audit_results: Optional[Dict[str, Any]] = None,
        drift_report: Optional[Dict[str, Any]] = None,
        slo_result: Optional[Dict[str, Any]] = None,
        governance_context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Enhance trace with all available governance data.
        
        Args:
            trace_data: Base trace data
            audit_results: Determinism audit results
            drift_report: Drift report
            slo_result: SLO check result
            governance_context: Governance context
        
        Returns:
            Enhanced trace
        """
        if audit_results:
            trace_data = self.determinism_handler.add_determinism_markers(
                trace_data, audit_results
            )
        
        if drift_report:
            trace_data = self.drift_handler.annotate_trace_with_drift(
                trace_data, drift_report
            )
        
        if slo_result:
            trace_data = self.slo_handler.annotate_with_slo_metrics(
                trace_data, slo_result
            )
        
        if governance_context:
            trace_data = self.metadata_handler.add_governance_context(
                trace_data, governance_context
            )
        
        return trace_data
    
    def create_governance_summary(
        self,
        trace_data: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Create governance summary for trace.
        
        Args:
            trace_data: Enhanced trace data
        
        Returns:
            Governance summary
        """
        return self.metadata_handler.create_governance_trace_summary(trace_data)


# Global singleton
_observability_integration = ObservabilityGovernanceIntegration()


def get_observability_integration() -> ObservabilityGovernanceIntegration:
    """Get global observability governance integration."""
    return _observability_integration


def enhance_trace_with_governance(
    trace_data: Dict[str, Any],
    **kwargs,
) -> Dict[str, Any]:
    """Enhance trace with governance data (convenience function)."""
    return get_observability_integration().enhance_trace_with_governance(
        trace_data, **kwargs
    )
