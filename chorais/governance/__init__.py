"""Chorais Governance Layer — Phase 7.

Provides envelope-level governance, observability, and SLOs:
- SLO definitions and enforcement
- Schema drift detection
- Governance dashboards
- Determinism audits
- Nightly jobs orchestration
- Compliance report generation

Phase 7: Governance, Observability & SLOs

Public API:
- check_slo(envelope) -> SLOResult
- detect_drift(envelope) -> DriftReportEnvelope
- build_dashboard(dashboard_id) -> DashboardEnvelope
- run_nightly_audit(audit_id) -> DeterminismAuditEnvelope
- run_nightly_jobs(report_id) -> NightlyJobsReport
- build_compliance_report(report_id, period) -> ComplianceReportEnvelope
"""

from chorais.governance.slo import (
    check_slo,
    get_slo_checker,
    SLOChecker,
    SLORegistry,
    SLOResult,
    SLOViolation,
)

from chorais.governance.drift import (
    detect_drift,
    get_drift_detector,
    DriftDetector,
    DriftReportEnvelope,
    DriftIssue,
    DriftType,
)

from chorais.governance.dashboard import (
    build_dashboard,
    get_dashboard_builder,
    DashboardBuilder,
    DashboardEnvelope,
    HealthMetric,
)

from chorais.governance.determinism_audit import (
    run_nightly_audit,
    get_auditor,
    DeterminismAuditor,
    DeterminismAuditEnvelope,
)

from chorais.governance.nightly_jobs import (
    run_nightly_jobs,
    get_orchestrator,
    NightlyJobOrchestrator,
    NightlyJobsReport,
    NightlyJobResult,
)

from chorais.governance.compliance_report import (
    build_compliance_report,
    get_builder,
    ComplianceReportBuilder,
    ComplianceReportEnvelope,
)

from chorais.governance.incidents import (
    generate_slo_violation_incident,
    generate_drift_incident,
    generate_determinism_failure_incident,
    generate_abyss_integrity_incident,
    get_incident_generator,
    IncidentGenerator,
    GovernanceIncidentEnvelope,
    IncidentContext,
    IncidentSeverity,
    IncidentType,
)

from chorais.governance.integration import (
    initialize_governance_integration,
    get_governance_coordinator,
    GovernanceIntegrationCoordinator,
    GovernanceRuntimeIntegration,
    GovernanceCLIIntegration,
    GovernanceObservabilityIntegration,
    GovernanceAbyssIntegration,
)

from chorais.governance.integration_bridges import (
    RuntimeGovernanceHooks,
    get_runtime_hooks,
    MeshGovernanceEndpoint,
    get_mesh_governance,
    MeshGovernanceMetadata,
    CLIGovernanceIntegration,
    get_cli_governance,
    ObservabilityGovernanceIntegration,
    get_observability_governance,
    AbyssGovernanceIntegration,
    get_abyss_governance,
    GovernanceSubstrateOrchestrator,
    get_orchestrator as get_integration_orchestrator,
)

from chorais.governance.cli_commands import (
    execute_governance_command,
    get_command_registry,
    GovernanceCommandRegistry,
    GovernanceDashboardCommand,
    GovernanceSLOCheckCommand,
    GovernanceDriftScanCommand,
    GovernanceDeterminismAuditCommand,
    GovernanceComplianceReportCommand,
    GovernanceCommandResult,
)

from chorais.governance.observability_handlers import (
    enhance_trace_with_governance,
    get_observability_integration,
    ObservabilityGovernanceIntegration as ObservabilityHandlers,
    DeterminismVisualizerHandler,
    DriftDetectionHandler,
    SLOVisualizationHandler,
    IncidentVisualizationHandler,
    GovernanceMetadataHandler,
)

from chorais.governance.distributed_endpoint import (
    broadcast_slo_violation,
    broadcast_drift_detection,
    broadcast_determinism_audit,
    broadcast_compliance_report,
    broadcast_governance_incident,
    get_distributed_governance_endpoint,
    set_node_id,
    DistributedGovernanceEndpoint,
    GovernanceMessage,
    GovernanceMessageType,
)

from chorais.governance.deprecation_policy import (
    DeprecationState,
    DeprecationInfo,
    DeprecationWarningEnvelope,
    DeprecationRegistry,
    DeprecationEnforcer,
    get_deprecation_registry,
    get_deprecation_enforcer,
    register_deprecated_envelope,
    check_deprecation,
    is_envelope_deprecated,
    is_envelope_blocked,
)

from chorais.governance.design_review import (
    ReviewStatus,
    ReviewDecision,
    EnvelopeProposal,
    ReviewComment,
    DesignReviewLogEnvelope,
    DesignReviewManager,
    get_review_manager,
    submit_envelope_proposal,
)

__all__ = [
    # SLO API
    "check_slo",
    "get_slo_checker",
    "SLOChecker",
    "SLORegistry",
    "SLOResult",
    "SLOViolation",
    # Drift API
    "detect_drift",
    "get_drift_detector",
    "DriftDetector",
    "DriftReportEnvelope",
    "DriftIssue",
    "DriftType",
    # Dashboard API
    "build_dashboard",
    "get_dashboard_builder",
    "DashboardBuilder",
    "DashboardEnvelope",
    "HealthMetric",
    # Determinism Audit API
    "run_nightly_audit",
    "get_auditor",
    "DeterminismAuditor",
    "DeterminismAuditEnvelope",
    # Nightly Jobs API
    "run_nightly_jobs",
    "get_orchestrator",
    "NightlyJobOrchestrator",
    "NightlyJobsReport",
    "NightlyJobResult",
    # Compliance Report API
    "build_compliance_report",
    "get_builder",
    "ComplianceReportBuilder",
    "ComplianceReportEnvelope",
    # Governance Incidents API
    "generate_slo_violation_incident",
    "generate_drift_incident",
    "generate_determinism_failure_incident",
    "generate_abyss_integrity_incident",
    "get_incident_generator",
    "IncidentGenerator",
    "GovernanceIncidentEnvelope",
    "IncidentContext",
    "IncidentSeverity",
    "IncidentType",
    # Integration Coordination API
    "initialize_governance_integration",
    "get_governance_coordinator",
    "GovernanceIntegrationCoordinator",
    "GovernanceRuntimeIntegration",
    "GovernanceCLIIntegration",
    "GovernanceObservabilityIntegration",
    "GovernanceAbyssIntegration",
    # Integration Bridges API (Phase 7B)
    "RuntimeGovernanceHooks",
    "get_runtime_hooks",
    "MeshGovernanceEndpoint",
    "get_mesh_governance",
    "MeshGovernanceMetadata",
    "CLIGovernanceIntegration",
    "get_cli_governance",
    "ObservabilityGovernanceIntegration",
    "get_observability_governance",
    "AbyssGovernanceIntegration",
    "get_abyss_governance",
    "GovernanceSubstrateOrchestrator",
    "get_integration_orchestrator",
    # CLI Commands API (Phase 7B)
    "execute_governance_command",
    "get_command_registry",
    "GovernanceCommandRegistry",
    "GovernanceDashboardCommand",
    "GovernanceSLOCheckCommand",
    "GovernanceDriftScanCommand",
    "GovernanceDeterminismAuditCommand",
    "GovernanceComplianceReportCommand",
    "GovernanceCommandResult",
    # Observability Handlers API (Phase 7B)
    "enhance_trace_with_governance",
    "get_observability_integration",
    "ObservabilityHandlers",
    "DeterminismVisualizerHandler",
    "DriftDetectionHandler",
    "SLOVisualizationHandler",
    "IncidentVisualizationHandler",
    "GovernanceMetadataHandler",
    # Distributed Endpoint API (Phase 7B)
    "broadcast_slo_violation",
    "broadcast_drift_detection",
    "broadcast_determinism_audit",
    "broadcast_compliance_report",
    "broadcast_governance_incident",
    "get_distributed_governance_endpoint",
    "set_node_id",
    "DistributedGovernanceEndpoint",
    "GovernanceMessage",
    "GovernanceMessageType",
    # Deprecation Policy API (Phase 8)
    "DeprecationState",
    "DeprecationInfo",
    "DeprecationWarningEnvelope",
    "DeprecationRegistry",
    "DeprecationEnforcer",
    "get_deprecation_registry",
    "get_deprecation_enforcer",
    "register_deprecated_envelope",
    "check_deprecation",
    "is_envelope_deprecated",
    "is_envelope_blocked",
    # Design Review API (Phase 8)
    "ReviewStatus",
    "ReviewDecision",
    "EnvelopeProposal",
    "ReviewComment",
    "DesignReviewLogEnvelope",
    "DesignReviewManager",
    "get_review_manager",
    "submit_envelope_proposal",
]
