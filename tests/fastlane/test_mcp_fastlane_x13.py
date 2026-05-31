from __future__ import annotations

import unittest

from chorais.runtime import (
    CapabilityProfile,
    DefaultProviderAdapter,
    DefaultToolGovernanceEnforcer,
    DefaultToolInvoker,
    InMemoryMCPTransport,
    MCPClientV1,
    MCPProviderBackedWorkspaceAdapter,
    MCPProviderConfig,
    MCPToolProviderV1,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationRequest,
    chorais_to_mcp_envelope,
)


class _UnifiedMCPWorkspace:
    def __init__(self, mcp_workspace: MCPProviderBackedWorkspaceAdapter) -> None:
        self.mcp_workspace = mcp_workspace

    def discover_provider(self, provider_id: str, *, context: PersonaRuntimeContext):
        return self.mcp_workspace.discover_provider(provider_id, context=context)

    def execute_tool(self, *, tool_id: str, provider_id: str, arguments, context: PersonaRuntimeContext):
        return self.mcp_workspace.execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


class TestMCPFastlaneX13(unittest.TestCase):
    def _context(self) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Fastlane",
            correlation_id="corr-fastlane-mcp",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=("llm_generate",), providers=("mcp.default",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-fastlane",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-fastlane",
        )

    def _build_transport(self, *, mode: str = "success", capability: str = "llm.generate") -> InMemoryMCPTransport:
        transport = InMemoryMCPTransport()

        def handler(request):
            if mode == "success":
                return {
                    "result": {"text": f"echo:{request['tool_input']['prompt']}"},
                    "metadata": {
                        "replay_metadata": {
                            "tool_input": request["tool_input"],
                            "tool_output": {"text": f"echo:{request['tool_input']['prompt']}"},
                            "tool_error": None,
                        }
                    },
                }
            if mode == "tool_not_found":
                return {"error": {"code": "tool_not_found", "message": "missing"}}
            if mode == "malformed":
                return {"metadata": {"x": 1}}
            return {"error": {"code": "execution_failed", "message": "failed"}}

        transport.register_provider(
            provider_id="mcp.default",
            tools=[{"name": "mcp_llm_generate", "capability": capability, "required_parameters": ["prompt"]}],
            handler=handler,
        )
        return transport

    def test_mcp_client_provider_and_mapping_determinism(self) -> None:
        client = MCPClientV1(transport=self._build_transport(mode="success"), strict_replay_metadata=True)
        result, metadata = client.invoke_tool(
            provider_id="mcp.default",
            tool_name="mcp_llm_generate",
            tool_input={"prompt": "hello"},
            capability="llm.generate",
        )
        self.assertEqual(result["text"], "echo:hello")
        self.assertIn("replay_metadata", metadata)

        mcp_workspace = MCPProviderBackedWorkspaceAdapter(
            client=client,
            providers={
                "mcp.default": MCPProviderConfig(
                    provider_id="mcp.default",
                    provider_name="MCP Default",
                    provider_version="1.0.0",
                )
            },
        )
        invoker = DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=_UnifiedMCPWorkspace(mcp_workspace)),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
            enforce_tool_replay_metadata=True,
        )
        tool_result = invoker.invoke(
            ToolInvocationRequest(
                tool_id="llm_generate",
                provider_id="mcp.default",
                arguments={"prompt": "hello"},
                stage_id="stage-1",
                invocation_index=0,
                call_kind="tool",
                persona_id="Persona@Fastlane",
                policies={"stage": {}, "tool": {"allowed": True}},
                redaction_metadata=None,
            ),
            context=self._context(),
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertTrue(tool_result.success)
        mapped_one = chorais_to_mcp_envelope(tool_result)
        mapped_two = chorais_to_mcp_envelope(tool_result)
        self.assertEqual(mapped_one, mapped_two)

        provider = MCPToolProviderV1(invoker=invoker)
        exposed = provider.list_tools(context=self._context())
        self.assertEqual(exposed[0]["name"], "llm_generate")

    def test_mcp_error_mapping_and_strict_replay_dark_paths(self) -> None:
        tool_not_found_client = MCPClientV1(transport=self._build_transport(mode="tool_not_found"), strict_replay_metadata=True)
        with self.assertRaises(Exception) as mapped:
            tool_not_found_client.invoke_tool(
                provider_id="mcp.default",
                tool_name="mcp_llm_generate",
                tool_input={"prompt": "hello"},
                capability="llm.generate",
            )
        self.assertEqual(getattr(mapped.exception, "error_code", ""), "runtime.binding.capability_mismatch")

        malformed_client = MCPClientV1(transport=self._build_transport(mode="malformed"), strict_replay_metadata=True)
        with self.assertRaises(Exception) as malformed:
            malformed_client.invoke_tool(
                provider_id="mcp.default",
                tool_name="mcp_llm_generate",
                tool_input={"prompt": "hello"},
                capability="llm.generate",
            )
        self.assertEqual(getattr(malformed.exception, "error_code", ""), "runtime.schema.invalid_envelope")

        mismatch_client = MCPClientV1(transport=self._build_transport(mode="success", capability="embed"), strict_replay_metadata=True)
        mcp_workspace = MCPProviderBackedWorkspaceAdapter(
            client=mismatch_client,
            providers={
                "mcp.default": MCPProviderConfig(
                    provider_id="mcp.default",
                    provider_name="MCP Default",
                    provider_version="1.0.0",
                )
            },
        )
        invoker = DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=_UnifiedMCPWorkspace(mcp_workspace)),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
            enforce_tool_replay_metadata=True,
        )
        failed = invoker.invoke(
            ToolInvocationRequest(
                tool_id="llm_generate",
                provider_id="mcp.default",
                arguments={"prompt": "hello"},
                stage_id="stage-1",
                invocation_index=0,
                call_kind="tool",
                persona_id="Persona@Fastlane",
                policies={"stage": {}, "tool": {"allowed": True}},
                redaction_metadata=None,
            ),
            context=self._context(),
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertFalse(failed.success)
        self.assertEqual(failed.error["code"], "runtime.binding.capability_mismatch")


if __name__ == "__main__":
    unittest.main()
