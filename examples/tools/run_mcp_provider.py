from __future__ import annotations

import sys

from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from chorais.runtime.intrinsic_tools import IntrinsicWorkspaceAdapter
from chorais.runtime.mcp.provider import MCPToolProviderV1
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter
from chorais.runtime.runtime_classes import CapabilityProfile, PersonaRuntimeContext, RuntimeClock, RuntimeState, to_canonical_json
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker


class Workspace:
    def __init__(self) -> None:
        self.intrinsic = IntrinsicWorkspaceAdapter()
        self.provider_backed = ProviderBackedWorkspaceAdapter()

    def discover_provider(self, provider_id: str, *, context: PersonaRuntimeContext):
        if provider_id.startswith("intrinsic"):
            return self.intrinsic.discover_provider(provider_id, context=context)
        return self.provider_backed.discover_provider(provider_id, context=context)

    def execute_tool(self, *, tool_id: str, provider_id: str, arguments, context: PersonaRuntimeContext):
        if provider_id.startswith("intrinsic"):
            return self.intrinsic.execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)
        return self.provider_backed.execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


def build_context() -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Examples",
        correlation_id="corr-mcp-provider",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(
            tools=("file_read", "llm_generate"),
            providers=("intrinsic.local", "provider.default"),
        ),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-mcp-provider",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-mcp-provider",
    )


def main() -> None:
    invoker = DefaultToolInvoker(
        provider_adapter=DefaultProviderAdapter(workspace_adapter=Workspace()),
        governance_enforcer=DefaultToolGovernanceEnforcer(),
    )
    provider = MCPToolProviderV1(invoker=invoker)
    context = build_context()

    print("## MCP provider list tools")
    print(to_canonical_json(provider.list_tools(context=context)))

    success = provider.invoke_tool(
        envelope={
            "tool_name": "llm_generate",
            "provider_id": "provider.default",
            "tool_input": {"prompt": "hello"},
        },
        context=context,
        state=RuntimeState(current_stage_id="stage-1"),
    )
    print("\n## Golden path")
    print(to_canonical_json(success))

    dark = provider.invoke_tool(
        envelope={"tool_input": {}},
        context=context,
        state=RuntimeState(current_stage_id="stage-1"),
    )
    print("\n## Dark path malformed envelope")
    print(to_canonical_json(dark))

    print("\n## Replay metadata inspection")
    print(to_canonical_json(success.get("metadata", {}).get("replay_metadata", {})))


if __name__ == "__main__":
    main()
