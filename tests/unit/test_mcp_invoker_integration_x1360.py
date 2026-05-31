from __future__ import annotations

import unittest

from chorais.runtime.intrinsic_tools import IntrinsicWorkspaceAdapter
from chorais.runtime.mcp.client import InMemoryMCPTransport, MCPClientV1
from chorais.runtime.mcp.tool_wrappers import MCPProviderBackedWorkspaceAdapter, MCPProviderConfig
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationRequest,
)
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker


class _UnifiedWorkspace:
    def __init__(self, mcp_workspace: MCPProviderBackedWorkspaceAdapter) -> None:
        self.intrinsic = IntrinsicWorkspaceAdapter()
        self.provider_backed = ProviderBackedWorkspaceAdapter()
        self.mcp_workspace = mcp_workspace

    def discover_provider(self, provider_id: str, *, context: PersonaRuntimeContext):
        if provider_id.startswith("intrinsic"):
            return self.intrinsic.discover_provider(provider_id, context=context)
        if provider_id.startswith("mcp."):
            return self.mcp_workspace.discover_provider(provider_id, context=context)
        return self.provider_backed.discover_provider(provider_id, context=context)

    def execute_tool(self, *, tool_id: str, provider_id: str, arguments, context: PersonaRuntimeContext):
        if provider_id.startswith("intrinsic"):
            return self.intrinsic.execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)
        if provider_id.startswith("mcp."):
            return self.mcp_workspace.execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)
        return self.provider_backed.execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


class TestMCPInvokerIntegrationX1360(unittest.TestCase):
    def _context(self) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=("llm_generate",), providers=("mcp.default",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
        )

    def _request(self, *, provider_id: str = "mcp.default") -> ToolInvocationRequest:
        return ToolInvocationRequest(
            tool_id="llm_generate",
            provider_id=provider_id,
            arguments={"prompt": "hello"},
            stage_id="stage-1",
            invocation_index=0,
            call_kind="tool",
            persona_id="Persona@Test",
            policies={"stage": {}, "tool": {"allowed": True}},
            redaction_metadata=None,
        )

    def _build_invoker(
        self,
        *,
        tool_capability: str = "llm.generate",
        response_mode: str = "success",
        strict_client_replay: bool = False,
        enforce_tool_replay: bool = False,
    ) -> DefaultToolInvoker:
        transport = InMemoryMCPTransport()

        def handler(_request):
            if response_mode == "success":
                return {
                    "result": {"text": "ok"},
                    "metadata": {
                        "replay_metadata": {
                            "tool_input": {"prompt": "hello"},
                            "tool_output": {"text": "ok"},
                            "tool_error": None,
                        }
                    },
                }
            if response_mode == "tool_not_found":
                return {"error": {"code": "tool_not_found", "message": "missing"}}
            if response_mode == "malformed_envelope":
                return {"metadata": {"x": 1}}
            if response_mode == "malformed_replay":
                return {
                    "result": {"text": "ok"},
                    "metadata": {"replay_metadata": {"tool_input": {"prompt": "hello"}}},
                }
            raise AssertionError(f"Unknown mode: {response_mode}")

        transport.register_provider(
            provider_id="mcp.default",
            tools=[
                {
                    "name": "mcp_llm_generate",
                    "capability": tool_capability,
                    "required_parameters": ["prompt"],
                }
            ],
            handler=handler,
        )

        client = MCPClientV1(transport=transport, strict_replay_metadata=strict_client_replay)
        mcp_workspace = MCPProviderBackedWorkspaceAdapter(
            client=client,
            providers={
                "mcp.default": MCPProviderConfig(
                    provider_id="mcp.default",
                    provider_name="MCP Default",
                    provider_version="1.0.0",
                    enabled=True,
                )
            },
        )
        workspace = _UnifiedWorkspace(mcp_workspace)
        return DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=workspace),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
            enforce_tool_replay_metadata=enforce_tool_replay,
        )

    def test_golden_path_mcp_invocation(self) -> None:
        invoker = self._build_invoker()
        result = invoker.invoke(self._request(), context=self._context(), state=RuntimeState(current_stage_id="stage-1"))
        self.assertTrue(result.success)
        self.assertEqual(result.output["execution_status"], "success")
        self.assertEqual(result.output["provider_binding"]["provider_name"], "MCP Default")
        self.assertIn("replay_metadata", result.output)

    def test_dark_tool_not_found_from_mcp(self) -> None:
        invoker = self._build_invoker(response_mode="tool_not_found")
        result = invoker.invoke(self._request(), context=self._context(), state=RuntimeState(current_stage_id="stage-1"))
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.binding.capability_mismatch")
        self.assertEqual(result.error["error_type"], "binding_error")

    def test_dark_capability_mismatch(self) -> None:
        invoker = self._build_invoker(tool_capability="embed")
        result = invoker.invoke(self._request(), context=self._context(), state=RuntimeState(current_stage_id="stage-1"))
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.binding.capability_mismatch")

    def test_dark_malformed_mcp_envelope(self) -> None:
        invoker = self._build_invoker(response_mode="malformed_envelope")
        result = invoker.invoke(self._request(), context=self._context(), state=RuntimeState(current_stage_id="stage-1"))
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.schema.invalid_envelope")
        self.assertEqual(result.error["error_type"], "schema_error")

    def test_dark_strict_replay_mode_enforcement(self) -> None:
        invoker = self._build_invoker(
            response_mode="malformed_replay",
            strict_client_replay=True,
            enforce_tool_replay=True,
        )
        result = invoker.invoke(self._request(), context=self._context(), state=RuntimeState(current_stage_id="stage-1"))
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.replay.malformed_metadata")
        self.assertEqual(result.error["error_type"], "execution_error")


if __name__ == "__main__":
    unittest.main()
