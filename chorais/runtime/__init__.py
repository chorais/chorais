import importlib


def __getattr__(name: str):
    # Lazy compatibility fallback for legacy orchestration runtime symbols.
    _legacy_surface_runtime = importlib.import_module(f"{__name__}.orchestration_legacy_surface")

    if hasattr(_legacy_surface_runtime, name):
        value = getattr(_legacy_surface_runtime, name)
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


from .execution_engine import (
    ExecutionEngine,
    ExecutionEngineContextError,
    ExecutionEngineDispatchError,
    ExecutionEngineError,
)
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
from .scena_executor import ScenaExecutionContractError, ScenaExecutionResult, ScenaExecutor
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
