from __future__ import annotations

import sys

from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from chorais.runtime.mcp.client import InMemoryMCPTransport, MCPClientV1
from chorais.runtime.mcp.tool_wrappers import MCPProviderBackedWorkspaceAdapter, MCPProviderConfig
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationRequest,
    to_canonical_json,
)
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker


class UnifiedWorkspace:
    def __init__(self, mcp_workspace: MCPProviderBackedWorkspaceAdapter) -> None:
        self.mcp_workspace = mcp_workspace

    def discover_provider(self, provider_id: str, *, context: PersonaRuntimeContext):
        _ = context
        return self.mcp_workspace.discover_provider(provider_id, context=context)

    def execute_tool(self, *, tool_id: str, provider_id: str, arguments, context: PersonaRuntimeContext):
        return self.mcp_workspace.execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


def build_context() -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Examples",
        correlation_id="corr-mcp-invoker",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(tools=("llm_generate",), providers=("mcp.default",)),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-mcp-invoker",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-mcp-invoker",
    )


def build_invoker(*, malformed: bool = False) -> DefaultToolInvoker:
    transport = InMemoryMCPTransport()
    if malformed:
        def handler(_request):
            return {"metadata": {"x": 1}}
    else:
        def handler(request):
            return {
                "result": {"text": f"ok:{request['tool_input']['prompt']}"},
                "metadata": {
                    "replay_metadata": {
                        "tool_input": request["tool_input"],
                        "tool_output": {"text": f"ok:{request['tool_input']['prompt']}"},
                        "tool_error": None,
                    }
                },
            }

    transport.register_provider(
        provider_id="mcp.default",
        tools=[{"name": "mcp_llm_generate", "capability": "llm.generate", "required_parameters": ["prompt"]}],
        handler=handler,
    )
    client = MCPClientV1(transport=transport, strict_replay_metadata=True)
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
    workspace = UnifiedWorkspace(mcp_workspace)
    return DefaultToolInvoker(
        provider_adapter=DefaultProviderAdapter(workspace_adapter=workspace),
        governance_enforcer=DefaultToolGovernanceEnforcer(),
        enforce_tool_replay_metadata=True,
    )


def main() -> None:
    context = build_context()
    request = ToolInvocationRequest(
        tool_id="llm_generate",
        provider_id="mcp.default",
        arguments={"prompt": "hello"},
        stage_id="stage-1",
        invocation_index=0,
        call_kind="tool",
        persona_id=context.persona_id,
        policies={"stage": {}, "tool": {"allowed": True}},
    )

    invoker = build_invoker(malformed=False)
    success = invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
    print("## Golden path")
    print(to_canonical_json({"success": success.success, "output": success.output, "error": success.error}))

    print("\n## Replay metadata inspection")
    print(to_canonical_json(success.output.get("replay_metadata", {})))

    dark_invoker = build_invoker(malformed=True)
    dark = dark_invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
    print("\n## Dark path malformed MCP envelope")
    print(to_canonical_json({"success": dark.success, "output": dark.output, "error": dark.error}))


if __name__ == "__main__":
    main()
