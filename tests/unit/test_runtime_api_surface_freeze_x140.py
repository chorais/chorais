from __future__ import annotations

import unittest

import chorais.runtime as runtime


EXPECTED_PUBLIC_API = {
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
}


class TestRuntimeAPISurfaceFreezeX140(unittest.TestCase):
    def test_surface_exact_match(self) -> None:
        public_api = set(runtime.__all__)
        self.assertEqual(public_api, EXPECTED_PUBLIC_API)

    def test_surface_symbols_resolve(self) -> None:
        for name in sorted(EXPECTED_PUBLIC_API):
            self.assertTrue(hasattr(runtime, name), msg=f"Missing symbol: {name}")

    def test_unexpected_symbols_not_exported(self) -> None:
        not_expected = {
            "ChorusRuntime",
            "ClusterExecutor",
            "ClusterResult",
            "ScenaRuntime",
        }
        for name in sorted(not_expected):
            self.assertNotIn(name, runtime.__all__)

    def test_surface_version_pinned(self) -> None:
        self.assertEqual(runtime.API_SURFACE_VERSION, "1.0.0-beta")


if __name__ == "__main__":
    unittest.main()
