from __future__ import annotations

import sys
from typing import Any

from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter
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


class ReplayMissingWorkspaceAdapter(ProviderBackedWorkspaceAdapter):
    def execute_tool(
        self,
        *,
        tool_id: str,
        provider_id: str,
        arguments: dict[str, Any],
        context: PersonaRuntimeContext,
    ) -> Any:
        if tool_id == "llm_generate":
            return {
                "execution_status": "success",
                "output_payload": {"text": "ok"},
                "output_metadata": {"tool_name": "llm_generate"},
            }
        return super().execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


class ReplayMalformedWorkspaceAdapter(ProviderBackedWorkspaceAdapter):
    def execute_tool(
        self,
        *,
        tool_id: str,
        provider_id: str,
        arguments: dict[str, Any],
        context: PersonaRuntimeContext,
    ) -> Any:
        if tool_id == "llm_generate":
            return {
                "execution_status": "success",
                "output_payload": {"text": "ok"},
                "output_metadata": {"tool_name": "llm_generate"},
                "replay_metadata": {"tool_input": {"prompt": "x"}},
            }
        return super().execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


def build_context() -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Examples",
        correlation_id="corr-replay",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(tools=("llm_generate",), providers=("provider.default",)),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-replay",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-replay",
    )


def build_request() -> ToolInvocationRequest:
    return ToolInvocationRequest(
        tool_id="llm_generate",
        provider_id="provider.default",
        arguments={"prompt": "replay me"},
        stage_id="stage-1",
        invocation_index=0,
        call_kind="tool",
        persona_id="Persona@Examples",
        policies={"stage": {}, "tool": {"allowed": True}},
        redaction_metadata=None,
    )


def print_result(label: str, result) -> None:
    print(f"\n## {label}")
    print(
        to_canonical_json(
            {
                "success": result.success,
                "status": result.status,
                "output": result.output,
                "error": result.error,
            }
        )
    )


def main() -> None:
    context = build_context()
    request = build_request()

    normal_invoker = DefaultToolInvoker(
        provider_adapter=DefaultProviderAdapter(workspace_adapter=ProviderBackedWorkspaceAdapter()),
        governance_enforcer=DefaultToolGovernanceEnforcer(),
        enforce_tool_replay_metadata=True,
    )
    success = normal_invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
    print_result("Replay success envelope", success)
    print("\n## Replay inspection")
    print(to_canonical_json(success.output["replay_metadata"]))

    missing_invoker = DefaultToolInvoker(
        provider_adapter=DefaultProviderAdapter(workspace_adapter=ReplayMissingWorkspaceAdapter()),
        governance_enforcer=DefaultToolGovernanceEnforcer(),
        enforce_tool_replay_metadata=True,
    )
    missing = missing_invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
    print_result("Replay dark path missing metadata", missing)

    malformed_invoker = DefaultToolInvoker(
        provider_adapter=DefaultProviderAdapter(workspace_adapter=ReplayMalformedWorkspaceAdapter()),
        governance_enforcer=DefaultToolGovernanceEnforcer(),
        enforce_tool_replay_metadata=True,
    )
    malformed = malformed_invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
    print_result("Replay dark path malformed metadata", malformed)


if __name__ == "__main__":
    main()