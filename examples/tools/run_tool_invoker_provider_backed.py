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
    to_canonical_json,
)
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker


class MalformedProviderOutputWorkspaceAdapter(ProviderBackedWorkspaceAdapter):
    def execute_tool(
        self,
        *,
        tool_id: str,
        provider_id: str,
        arguments: dict[str, Any],
        context: PersonaRuntimeContext,
    ) -> Any:
        if tool_id == "llm_generate":
            return {"unexpected": True}
        return super().execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


def build_context() -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Examples",
        correlation_id="corr-invoker-provider",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(
            tools=("llm_generate",),
            providers=("provider.default", "provider.embedding-only", "provider.disabled"),
        ),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-invoker-provider",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-invoker-provider",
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

    success_invoker = DefaultToolInvoker(
        provider_adapter=DefaultProviderAdapter(workspace_adapter=ProviderBackedWorkspaceAdapter()),
        governance_enforcer=DefaultToolGovernanceEnforcer(),
    )
    success = success_invoker.invoke_envelope(
        {
            "tool_name": "llm_generate",
            "provider_id": "provider.default",
            "tool_input": {"prompt": "hello from invoke_envelope"},
            "stage_id": "stage-1",
        },
        context=context,
        state=RuntimeState(current_stage_id="stage-1"),
    )
    print_result("ToolInvoker provider-backed success", success)

    binding_error = success_invoker.invoke_envelope(
        {
            "tool_name": "llm_generate",
            "provider_id": "provider.embedding-only",
            "tool_input": {"prompt": "x"},
            "stage_id": "stage-1",
        },
        context=context,
        state=RuntimeState(current_stage_id="stage-1"),
    )
    print_result("ToolInvoker provider-backed dark path binding_error", binding_error)

    malformed_invoker = DefaultToolInvoker(
        provider_adapter=DefaultProviderAdapter(workspace_adapter=MalformedProviderOutputWorkspaceAdapter()),
        governance_enforcer=DefaultToolGovernanceEnforcer(),
    )
    provider_error = malformed_invoker.invoke_envelope(
        {
            "tool_name": "llm_generate",
            "provider_id": "provider.default",
            "tool_input": {"prompt": "x"},
            "stage_id": "stage-1",
        },
        context=context,
        state=RuntimeState(current_stage_id="stage-1"),
    )
    print_result("ToolInvoker provider-backed dark path provider_error", provider_error)

    print("\n## Replay inspection")
    print(to_canonical_json(success.output["replay_metadata"]))


if __name__ == "__main__":
    main()