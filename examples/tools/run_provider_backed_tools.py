from __future__ import annotations

import sys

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


def build_context(*, tool_id: str) -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Examples",
        correlation_id="corr-provider",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(
            tools=(tool_id,),
            providers=("provider.default", "provider.disabled", "provider.embedding-only", "provider.unknown"),
        ),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-provider",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-provider",
    )


def build_request(*, tool_id: str, provider_id: str, arguments: dict[str, object]) -> ToolInvocationRequest:
    return ToolInvocationRequest(
        tool_id=tool_id,
        provider_id=provider_id,
        arguments=arguments,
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
    workspace = ProviderBackedWorkspaceAdapter()
    invoker = DefaultToolInvoker(
        provider_adapter=DefaultProviderAdapter(workspace_adapter=workspace),
        governance_enforcer=DefaultToolGovernanceEnforcer(),
    )

    llm = invoker.invoke(
        build_request(tool_id="llm_generate", provider_id="provider.default", arguments={"prompt": "hello world"}),
        context=build_context(tool_id="llm_generate"),
        state=RuntimeState(current_stage_id="stage-1"),
    )
    print_result("Provider-backed llm_generate success", llm)

    retrieve = invoker.invoke(
        build_request(
            tool_id="retrieve",
            provider_id="provider.default",
            arguments={
                "query": "alpha beta",
                "documents": [
                    {"id": "b", "text": "beta"},
                    {"id": "a", "text": "alpha beta"},
                ],
            },
        ),
        context=build_context(tool_id="retrieve"),
        state=RuntimeState(current_stage_id="stage-1"),
    )
    print_result("Provider-backed retrieve success", retrieve)

    binding_error = invoker.invoke(
        build_request(tool_id="llm_generate", provider_id="provider.embedding-only", arguments={"prompt": "x"}),
        context=build_context(tool_id="llm_generate"),
        state=RuntimeState(current_stage_id="stage-1"),
    )
    print_result("Provider-backed dark path binding_error", binding_error)

    schema_error = invoker.invoke(
        build_request(tool_id="github_issue_create", provider_id="provider.default", arguments={"title": "missing repo"}),
        context=build_context(tool_id="github_issue_create"),
        state=RuntimeState(current_stage_id="stage-1"),
    )
    print_result("Provider-backed dark path invalid_arguments", schema_error)

    print("\n## Replay inspection")
    print(to_canonical_json(llm.output["replay_metadata"]))


if __name__ == "__main__":
    main()