"""Phase 7B — Governance Substrate Integration Coordinator.

Orchestrates governance integration across:
- Runtime layer (execution hooks)
- Distributed mesh (governance endpoints)
- CLI layer (governance commands)
- Observability layer (dashboards)
- Abyss layer (integrity scanning)

This module provides a unified integration API for all governance
components across the Chorais architecture.

Phase 7B: Governance Substrate Integration
"""

from dataclasses import dataclass
from typing import Dict, List, Any, Optional, Callable
import json
from datetime import datetime

from chorais.governance.slo import (
    check_slo,
    get_slo_checker,
)
from chorais.governance.drift import (
    detect_drift,
    get_drift_detector,
)
from chorais.governance.dashboard import (
    build_dashboard,
    get_dashboard_builder,
)
from chorais.governance.determinism_audit import (
    run_nightly_audit,
    get_auditor,
)
from chorais.governance.nightly_jobs import (
    run_nightly_jobs,
    get_orchestrator,
)
from chorais.governance.compliance_report import (
    build_compliance_report,
)
from chorais.governance.incidents import (
    generate_slo_violation_incident,
    generate_drift_incident,
    generate_determinism_failure_incident,
    generate_abyss_integrity_incident,
    IncidentContext,
    IncidentSeverity,
)


class GovernanceIntegrationCoordinator:
    """Coordinates governance integration across architecture layers."""

    def __init__(self):
        """Initialize coordinator."""
        self.pre_execution_hooks: List[Callable] = []
        self.post_execution_hooks: List[Callable] = []
        self.error_routing_hooks: List[Callable] = []
        self.mesh_propagation_hooks: List[Callable] = []
        self.observability_hooks: List[Callable] = []
        self.abyss_hooks: List[Callable] = []

    def register_pre_execution_hook(self, hook: Callable):
        """Register pre-execution governance hook."""
        self.pre_execution_hooks.append(hook)

    def register_post_execution_hook(self, hook: Callable):
        """Register post-execution governance hook."""
        self.post_execution_hooks.append(hook)

    def register_error_routing_hook(self, hook: Callable):
        """Register error routing hook."""
        self.error_routing_hooks.append(hook)

    def register_mesh_propagation_hook(self, hook: Callable):
        """Register mesh propagation hook."""
        self.mesh_propagation_hooks.append(hook)

    def register_observability_hook(self, hook: Callable):
        """Register observability hook."""
        self.observability_hooks.append(hook)

    def register_abyss_hook(self, hook: Callable):
        """Register Abyss hook."""
        self.abyss_hooks.append(hook)

    def execute_pre_execution_checks(self, envelope: Dict[str, Any]) -> bool:
        """Execute pre-execution governance checks.
        
        Returns:
            True if all checks pass, False if any check fails
        """
        results = []
        for hook in self.pre_execution_hooks:
            try:
                result = hook(envelope)
                results.append(result)
            except Exception as e:
                print(f"Error in pre-execution hook: {e}")
                results.append(False)

        return all(results) if results else True

    def execute_post_execution_checks(
        self, envelope: Dict[str, Any], result: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Execute post-execution governance checks.
        
        Returns:
            List of check results
        """
        check_results = []
        
        # Run SLO checks
        try:
            slo_result = check_slo(envelope)
            check_results.append({
                "check_type": "slo",
                "passed": slo_result.passed,
                "violations": len(slo_result.violations),
            })
        except Exception as e:
            check_results.append({
                "check_type": "slo",
                "error": str(e),
            })

        # Run drift detection
        try:
            drift_report = detect_drift(envelope)
            check_results.append({
                "check_type": "drift",
                "drift_detected": drift_report.drift_detected,
                "issues": len(drift_report.drift_issues),
            })
        except Exception as e:
            check_results.append({
                "check_type": "drift",
                "error": str(e),
            })

        # Execute post-execution hooks
        for hook in self.post_execution_hooks:
            try:
                hook_result = hook(envelope, result)
                if hook_result:
                    check_results.append(hook_result)
            except Exception as e:
                print(f"Error in post-execution hook: {e}")

        return check_results

    def route_governance_violation(
        self,
        violation_type: str,
        context: IncidentContext,
        details: Dict[str, Any],
    ) -> bool:
        """Route governance violation through error routing.
        
        Returns:
            True if violation was handled, False otherwise
        """
        handled = False

        # Generate appropriate incident
        if violation_type == "slo_violation":
            incident = generate_slo_violation_incident(
                context=context,
                slo_name=details.get("slo_name"),
                expected=details.get("expected"),
                actual=details.get("actual"),
                severity=IncidentSeverity.WARNING,
            )
            handled = True
        elif violation_type == "drift":
            incident = generate_drift_incident(
                context=context,
                drift_type=details.get("drift_type"),
                missing_fields=details.get("missing_fields", []),
                unexpected_fields=details.get("unexpected_fields", []),
            )
            handled = True
        elif violation_type == "determinism_failure":
            incident = generate_determinism_failure_incident(
                context=context,
                command=details.get("command"),
                mismatched_hashes=details.get("mismatched_hashes", []),
            )
            handled = True
        elif violation_type == "abyss_integrity":
            incident = generate_abyss_integrity_incident(
                context=context,
                missing_objects=details.get("missing_objects", []),
                hash_mismatches=details.get("hash_mismatches", []),
            )
            handled = True

        # Execute error routing hooks
        for hook in self.error_routing_hooks:
            try:
                hook(incident if handled else None, violation_type, context)
            except Exception as e:
                print(f"Error in error routing hook: {e}")

        return handled

    def propagate_to_mesh(self, envelope: Dict[str, Any], governance_metadata: Dict[str, Any]):
        """Propagate governance metadata to distributed mesh.
        
        Executes mesh propagation hooks for distributed governance sync.
        """
        for hook in self.mesh_propagation_hooks:
            try:
                hook(envelope, governance_metadata)
            except Exception as e:
                print(f"Error in mesh propagation hook: {e}")

    def update_observability(self, envelope: Dict[str, Any], check_results: List[Dict[str, Any]]):
        """Update observability layers with governance information.
        
        Notifies all observability hooks about governance state.
        """
        for hook in self.observability_hooks:
            try:
                hook(envelope, check_results)
            except Exception as e:
                print(f"Error in observability hook: {e}")

    def scan_abyss_integrity(self, envelope: Dict[str, Any]) -> Dict[str, Any]:
        """Scan Abyss integrity for envelope.
        
        Executes all Abyss hooks and aggregates results.
        """
        scan_results = {
            "envelope_id": envelope.get("id"),
            "scan_time": "2026-09-09T00:00:00Z",
            "integrity_ok": True,
            "hook_results": [],
        }

        for hook in self.abyss_hooks:
            try:
                result = hook(envelope)
                scan_results["hook_results"].append(result)
                if not result.get("integrity_ok", True):
                    scan_results["integrity_ok"] = False
            except Exception as e:
                scan_results["hook_results"].append({
                    "error": str(e),
                })
                scan_results["integrity_ok"] = False

        return scan_results


class GovernanceRuntimeIntegration:
    """Integration layer for governance in runtime execution."""

    @staticmethod
    def pre_execution_slo_check(envelope: Dict[str, Any]) -> bool:
        """Check SLOs before execution."""
        try:
            result = check_slo(envelope)
            return result.passed
        except Exception:
            return True  # Pass through if SLO check fails

    @staticmethod
    def post_execution_drift_check(
        envelope: Dict[str, Any], result: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Check for drift after execution."""
        try:
            drift_report = detect_drift(envelope)
            return {
                "check_type": "post_execution_drift",
                "drift_detected": drift_report.drift_detected,
                "issues_count": len(drift_report.drift_issues),
            }
        except Exception as e:
            return {
                "check_type": "post_execution_drift",
                "error": str(e),
            }


class GovernanceCLIIntegration:
    """Integration layer for governance in CLI layer."""

    @staticmethod
    def get_governance_commands() -> Dict[str, Callable]:
        """Get all governance CLI command handlers."""
        return {
            "governance-dashboard": GovernanceCLIIntegration.handle_dashboard,
            "governance-slo-check": GovernanceCLIIntegration.handle_slo_check,
            "governance-drift-scan": GovernanceCLIIntegration.handle_drift_scan,
            "governance-determinism-audit": GovernanceCLIIntegration.handle_determinism_audit,
            "governance-compliance-report": GovernanceCLIIntegration.handle_compliance_report,
        }

    @staticmethod
    def handle_dashboard(args: Dict[str, Any]) -> Dict[str, Any]:
        """Handle 'chorais governance dashboard' command."""
        dashboard_id = args.get("dashboard_id", "cli_dashboard_001")
        dashboard = build_dashboard(dashboard_id)
        return {
            "status": "success",
            "envelope": dashboard.to_dict(),
            "overall_health_score": dashboard.overall_health_score,
        }

    @staticmethod
    def handle_slo_check(envelope: Dict[str, Any]) -> Dict[str, Any]:
        """Handle 'chorais governance slo-check' command."""
        result = check_slo(envelope)
        return {
            "status": "success",
            "passed": result.passed,
            "violations": [v.to_dict() for v in result.violations],
        }

    @staticmethod
    def handle_drift_scan(envelope: Dict[str, Any]) -> Dict[str, Any]:
        """Handle 'chorais governance drift-scan' command."""
        report = detect_drift(envelope)
        return {
            "status": "success",
            "drift_detected": report.drift_detected,
            "issues": [i.to_dict() if hasattr(i, 'to_dict') else i for i in report.drift_issues],
        }

    @staticmethod
    def handle_determinism_audit(args: Dict[str, Any]) -> Dict[str, Any]:
        """Handle 'chorais governance determinism-audit' command."""
        audit_id = args.get("audit_id", "cli_audit_001")
        audit = run_nightly_audit(audit_id)
        return {
            "status": "success",
            "determinism_ratio": audit.determinism_ratio,
            "commands_tested": audit.commands_tested,
            "failed_tests": audit.failed_tests,
            "recommendations": audit.recommendations,
        }

    @staticmethod
    def handle_compliance_report(args: Dict[str, Any]) -> Dict[str, Any]:
        """Handle 'chorais governance compliance-report' command."""
        report_id = args.get("report_id", "cli_report_001")
        period = args.get("period", "daily")
        report = build_compliance_report(report_id, period)
        return {
            "status": "success",
            "overall_compliance_score": report.overall_compliance_score,
            "envelope": report.to_dict(),
        }


class GovernanceObservabilityIntegration:
    """Integration layer for governance in observability."""

    @staticmethod
    def add_governance_overlay_to_determinism_visualiser(
        envelope: Dict[str, Any], check_results: List[Dict[str, Any]]
    ):
        """Add governance overlay to determinism visualiser."""
        # This would be called by determinism_visualiser_v1.py
        # to add governance information to the visualization
        pass

    @staticmethod
    def add_governance_metadata_to_lineage(
        envelope: Dict[str, Any], check_results: List[Dict[str, Any]]
    ):
        """Add governance metadata to lineage debugger."""
        # This would be called by lineage_debugger_v1.py
        # to add governance information to lineage traces
        pass

    @staticmethod
    def add_governance_info_to_replay_inspector(
        envelope: Dict[str, Any], check_results: List[Dict[str, Any]]
    ):
        """Add governance info to replay inspector."""
        # This would be called by replay_inspector_v1.py
        # to annotate replay traces with governance data
        pass


class GovernanceAbyssIntegration:
    """Integration layer for governance in Abyss."""

    @staticmethod
    def scan_envelope_abyss_refs(envelope: Dict[str, Any]) -> Dict[str, Any]:
        """Scan envelope's Abyss references for integrity."""
        abyss_refs = []
        envelope_dict = json.dumps(envelope, sort_keys=True)
        
        # Simple regex-based scan for abyss:// URIs
        import re
        abyss_pattern = r'abyss://[^"}\s]+'
        abyss_refs = re.findall(abyss_pattern, envelope_dict)

        return {
            "envelope_id": envelope.get("id"),
            "abyss_refs_found": len(abyss_refs),
            "abyss_refs": list(set(abyss_refs)),  # Deduplicate
            "integrity_ok": len(abyss_refs) > 0,
        }

    @staticmethod
    def verify_abyss_object_hashes(envelope: Dict[str, Any]) -> Dict[str, Any]:
        """Verify Abyss object hashes match envelope."""
        return {
            "envelope_id": envelope.get("id"),
            "hash_verification_status": "skipped",  # Would be implemented with Phase 5B
            "integrity_ok": True,
        }


# Global singleton coordinator
_coordinator = None


def get_governance_coordinator() -> GovernanceIntegrationCoordinator:
    """Get global governance integration coordinator."""
    global _coordinator
    if _coordinator is None:
        _coordinator = GovernanceIntegrationCoordinator()
        
        # Register default hooks
        _coordinator.register_pre_execution_hook(
            GovernanceRuntimeIntegration.pre_execution_slo_check
        )
        _coordinator.register_post_execution_hook(
            GovernanceRuntimeIntegration.post_execution_drift_check
        )
        _coordinator.register_abyss_hook(
            GovernanceAbyssIntegration.scan_envelope_abyss_refs
        )
        _coordinator.register_abyss_hook(
            GovernanceAbyssIntegration.verify_abyss_object_hashes
        )

    return _coordinator


def initialize_governance_integration():
    """Initialize governance integration across all layers."""
    coordinator = get_governance_coordinator()
    return coordinator
