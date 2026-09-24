import importlib

# Names whose submodules participate in the chorais.execution <-> chorais.runtime
# import cycle (execution_engine imports chorais.execution.hub; scena_executor
# imports scena_invocation -> provider_runtime -> chorais.execution.provider).
# Resolving them lazily via __getattr__ keeps `import chorais.execution.hub`
# safe even when it triggers chorais.runtime package initialization first.
_DEFERRED_EXPORTS: dict[str, str] = {
    "ExecutionEngine": ".execution_engine",
    "ExecutionEngineContextError": ".execution_engine",
    "ExecutionEngineDispatchError": ".execution_engine",
    "ExecutionEngineError": ".execution_engine",
    "ScenaExecutionContractError": ".scena_executor",
    "ScenaExecutionResult": ".scena_executor",
    "ScenaExecutor": ".scena_executor",
}


def __getattr__(name: str):
    deferred_module = _DEFERRED_EXPORTS.get(name)
    if deferred_module is not None:
        module = importlib.import_module(deferred_module, __name__)
        value = getattr(module, name)
        globals()[name] = value
        return value

    # Lazy compatibility fallback for legacy orchestration runtime symbols.
    _legacy_surface_runtime = importlib.import_module(f"{__name__}.orchestration_surface_compatibility")

    if hasattr(_legacy_surface_runtime, name):
        value = getattr(_legacy_surface_runtime, name)
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
from .runtime_loop import (
    DefaultRuntimeLoop,
    RuntimeErrorPropagationSpec,
    RuntimeExecutionContract,
    RuntimeExecutionContractProtocol,
    RuntimeLoopConfig,
    RuntimeLoopProtocol,
    RuntimeResult,
    StepExecutionSpec,
)
from .runtime_classes import (
    CapabilityProfile,
    CanonicalError,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    RuntimeStep,
    RuntimeTraceEvent,
    StageResult,
    ToolInvocationRequest,
    ToolInvocationResult,
    ToolInvocationStatus,
    sort_runtime_trace_events,
    to_canonical_dict,
    to_canonical_json,
)
from .stage_executor import DefaultStageExecutor, StageExecutor
from .transition_router import DefaultTransitionRouter, TransitionRouter
from .predicate_evaluator import DefaultPredicateEvaluator, PredicateEvaluationResult
from .tool_invoker import DefaultToolInvoker, ToolInvokerProtocol, WorkspaceToolingProtocol

# Stability Envelope & SLO Enforcement
from .stability_envelope import (
    EnvelopeValue,
    EnvelopeBreachSeverity,
    PerformanceProfile,
    PerformanceProfileType,
    SubsystemEnvelope,
    StabilityEnvelope,
    SubsystemName,
    MetricCategory,
    EnvelopeContext,
    create_default_stability_envelope,
)
from .stability_envelope_engine import (
    StabilityEnvelopeEnforcementEngine,
    EnvelopeBreach,
    EnvelopeEvaluationResult,
    ActionHandler,
)
from .stability_envelope_registry import (
    StabilityEnvelopeRegistryEntry,
    StabilityEnvelopeRegistryStore,
)
from .stability_envelope_drift_detection import (
    DriftDetectionResult,
    DriftType,
    DriftSeverity,
    DriftDetectionCoordinator,
    SchemaVersionDriftDetector,
    RoutingPlanDriftDetector,
    CertificationDriftDetector,
    ProvenanceDriftDetector,
    FastlaneDriftDetector,
    DistributedConsistencyDriftDetector,
)

# Drift Detection Framework (Enhanced V1)
from .drift_detection_framework import (
    DriftObservation,
    DriftContext,
    DriftDetectionResult as DriftDetectionResultV1,
    DriftType as DriftTypeV1,
    DriftSeverity as DriftSeverityV1,
    DriftCategory,
    SchemaVersionDriftDetector as SchemaVersionDriftDetectorV1,
    RoutingPlanDriftDetector as RoutingPlanDriftDetectorV1,
    CertificationDriftDetector as CertificationDriftDetectorV1,
    ProvenanceDriftDetector as ProvenanceDriftDetectorV1,
    FastlaneDriftDetector as FastlaneDriftDetectorV1,
    DistributedConsistencyDriftDetector as DistributedConsistencyDriftDetectorV1,
    StabilityEnvelopeDriftDetector,
    DriftDetectionCoordinator as DriftDetectionCoordinatorV1,
    DistributedDriftConsensus,
    DriftGovernanceEscalation,
    DriftDetectionRegistryEntry,
    DriftDetectionManifestFields,
)

from .stability_envelope_slo_enforcement import (
    SLODefinition,
    SLOViolation,
    SLOViolationSeverity,
    SLOThresholdType,
    SLOEnforcer,
    create_default_slos,
)

# SLO Definition & Enforcement Framework (V1)
from .slo_enforcement import (
    SLODefinition,
    SLOThresholdType,
    SLOTier,
    SLOSeverity,
    SLOScope,
    SLOCategory,
    SLOMeasurementWindow,
    SLOViolation,
    SLOComplianceReport,
    SLOEnforcer,
    create_default_slos,
)

# SLO Integration
from .slo_integration import (
    SLOEnvelopeIntegration,
    SLODriftIntegration,
    SLOConsistencyIntegration,
    SLOEcosystemIntegrator,
    SLOGovernanceBridge,
    SLORegistryIntegration,
    SLOManifestIntegration,
    SLORCFreezeIntegration,
)

# Release Manifest Framework
from .release_manifest import (
    ReleaseManifest,
    ReleaseMetadata,
    ReleaseComponentEntry,
    ReleaseCertificationManifest,
    ReleaseProvenanceManifest,
    ReleaseCompatibilityMatrix,
    ReleaseStabilityEnvelopeProfile,
    ReleaseDriftDetectionProfile,
    ReleaseConsistencyProfile,
    ReleaseGovernanceMetadata,
    ReleaseDistributionRules,
    ReleaseManifestAssembler,
    ReleaseType,
    CertificationLevel,
    ReleaseStatus,
    create_default_manifest,
)

# Release Manifest Integration
from .release_manifest_integration import (
    ManifestEnvelopeIntegration,
    ManifestDriftIntegration,
    ManifestConsistencyIntegration,
    ManifestSLOIntegration,
    ManifestPackagingIntegration,
    ManifestGovernanceIntegration,
    ManifestRCFreezeIntegration,
    ReleaseManifestEcosystemIntegrator,
)

# Distributed Consistency Framework
from .distributed_consistency import (
    ConsistencyCheckResult,
    ConsistencyViolation,
    PartitionConsistencySnapshot,
    ClusterConsistencySnapshot,
    ConsistencySeverity,
    ConsistencyType,
    ConsistencyLevel,
    RoutingConsistencyChecker,
    SchemaConsistencyChecker,
    CertificationConsistencyChecker,
    ProvenanceConsistencyChecker,
    FastlaneConsistencyChecker,
    RegistryConsistencyChecker,
    EnvelopeConsistencyChecker,
    DistributedConsistencyCoordinator,
)

from .tool_governance import (
    DefaultToolGovernanceEnforcer,
    GovernanceDecision,
    SanitizedResponse,
    ToolGovernanceEnforcerProtocol,
)
from .provider_adapter import (
    DefaultProviderAdapter,
    ProviderAdapterProtocol,
    ProviderCapabilities,
    ProviderInvocationEnvelope,
    ProviderTarget,
    ProviderWorkspaceProtocol,
)
from .provider_binding_v1 import (
    DefaultProviderBindingV1,
    ProviderBindingEnvelopeV1,
    ProviderBindingErrorV1,
    ProviderBindingResultV1,
    ProviderRegistryRecordV1,
    capability_for_tool_id,
    is_mcp_provider_id,
)
from .intrinsic_tools import IntrinsicToolError, IntrinsicToolExecutor, IntrinsicWorkspaceAdapter
from .provider_backed_tools import (
    ProviderBackedToolError,
    ProviderBackedToolExecutor,
    ProviderBackedWorkspaceAdapter,
    ProviderRegistryEntry,
)
from .mcp import (
    InMemoryMCPTransport,
    MCPClientV1,
    MCPIntegrationError,
    MCPProviderBackedWorkspaceAdapter,
    MCPProviderConfig,
    MCPToolDescriptor,
    MCPToolProviderV1,
    MCPTransportProtocol,
    build_mcp_error,
    chorais_to_mcp_envelope,
    map_mcp_error,
    mcp_to_chorais_success,
    parse_mcp_tool_response,
)

from .runtime_loop_v2 import RuntimeLoopV2, RuntimeLoopV2Error, RuntimeLoopV2Request, RuntimeLoopV2Result
from .persona_gate_v2 import PersonaGateDecisionV2, PersonaGateErrorV2, PersonaGateV2
from .routing_v2 import RouteEntryV2, RoutePlanV2, RoutingErrorV2, RoutingV2
from .invocation_planner_v2 import InvocationPlanEntryV2, InvocationPlanV2, InvocationPlannerV2, InvocationPlanningErrorV2
from .invocation_executor_v2 import (
    InvocationExecutionErrorV2,
    InvocationExecutionRecordV2,
    InvocationExecutionReportV2,
    InvocationExecutorV2,
    ProviderInvokerV2,
)
from .state_transition_v2 import StateTransitionEngineV2, StateTransitionSnapshotV2
from .sealing_v2 import SealedRuntimeArtifactsV2, SealingEngineV2
from .distributed_hooks_v2 import DistributedHooksResultV2, DistributedRuntimeHooksV2
from .runtime_debugger_v1 import (
    Breakpoint,
    BreakpointEngine,
    BreakpointHit,
    DebuggerPaneBundle,
    DistributedDebuggingEngine,
    DistributedLaneEvent,
    EnvelopeDiffEntry,
    EnvelopeInspectionEngine,
    EnvelopeInspectionReport,
    ReplayAlignmentEngine,
    ReplayAlignmentReport,
    RuntimeDebuggerSessionV1,
    SnapshotRecord,
    StateCaptureEngine,
    SteppingEngine,
)

API_SURFACE_VERSION = "1.0.0-beta"

__all__ = [
    "API_SURFACE_VERSION",
    "CapabilityProfile",
    "CanonicalError",
    "DefaultPredicateEvaluator",
    "DefaultProviderAdapter",
    "DefaultProviderBindingV1",
    "DefaultRuntimeLoop",
    "DefaultStageExecutor",
    "DefaultToolGovernanceEnforcer",
    "DefaultToolInvoker",
    "DefaultTransitionRouter",
    "ExecutionEngine",
    "ExecutionEngineContextError",
    "ExecutionEngineDispatchError",
    "ExecutionEngineError",
    "GovernanceDecision",
    "InMemoryMCPTransport",
    "IntrinsicToolError",
    "IntrinsicToolExecutor",
    "IntrinsicWorkspaceAdapter",
    "MCPClientV1",
    "MCPIntegrationError",
    "MCPProviderBackedWorkspaceAdapter",
    "MCPProviderConfig",
    "MCPToolDescriptor",
    "MCPToolProviderV1",
    "MCPTransportProtocol",
    "PersonaRuntimeContext",
    "PredicateEvaluationResult",
    "ProviderAdapterProtocol",
    "ProviderBackedToolError",
    "ProviderBackedToolExecutor",
    "ProviderBackedWorkspaceAdapter",
    "ProviderBindingEnvelopeV1",
    "ProviderBindingErrorV1",
    "ProviderBindingResultV1",
    "ProviderCapabilities",
    "ProviderInvocationEnvelope",
    "ProviderRegistryEntry",
    "ProviderRegistryRecordV1",
    "ProviderTarget",
    "ProviderWorkspaceProtocol",
    "RuntimeClock",
    "RuntimeErrorPropagationSpec",
    "RuntimeExecutionContract",
    "RuntimeExecutionContractProtocol",
    "RuntimeLoopConfig",
    "RuntimeLoopProtocol",
    "RuntimeResult",
    "RuntimeState",
    "RuntimeStep",
    "RuntimeTraceEvent",
    "SanitizedResponse",
    "ScenaExecutionContractError",
    "ScenaExecutionResult",
    "ScenaExecutor",
    "StageExecutor",
    "StageResult",
    "StepExecutionSpec",
    "ToolGovernanceEnforcerProtocol",
    "ToolInvocationRequest",
    "ToolInvocationResult",
    "ToolInvocationStatus",
    "ToolInvokerProtocol",
    "TransitionRouter",
    "WorkspaceToolingProtocol",
    "build_mcp_error",
    "capability_for_tool_id",
    "chorais_to_mcp_envelope",
    "is_mcp_provider_id",
    "map_mcp_error",
    "mcp_to_chorais_success",
    "parse_mcp_tool_response",
    "sort_runtime_trace_events",
    "to_canonical_dict",
    "to_canonical_json",
]
