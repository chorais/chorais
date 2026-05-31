from __future__ import annotations

import sys

from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter
from chorais.runtime.provider_binding_v1 import (
    DefaultProviderBindingV1,
    ProviderBindingErrorV1,
    ProviderRegistryRecordV1,
)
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


def build_context() -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Examples",
        correlation_id="corr-binding",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(
            tools=("llm_generate",),
            providers=("provider.default", "provider.disabled", "provider.embedding-only"),
        ),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-binding",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-binding",
    )


def build_request() -> ToolInvocationRequest:
    return ToolInvocationRequest(
        tool_id="llm_generate",
        provider_id="provider.default",
        arguments={"prompt": "binding example"},
        stage_id="stage-1",
        invocation_index=0,
        call_kind="tool",
        persona_id="Persona@Examples",
        policies={"stage": {}, "tool": {"allowed": True}},
        redaction_metadata=None,
    )


def main() -> None:
    binding = DefaultProviderBindingV1()
    providers = (
        ProviderRegistryRecordV1(
            provider_id="provider.default",
            provider_name="Provider Default",
            provider_version="1.0.0",
            capabilities=("llm.generate", "embed"),
            enabled=True,
            provider_parameters={"region": "global"},
        ),
        ProviderRegistryRecordV1(
            provider_id="provider.disabled",
            provider_name="Provider Disabled",
            provider_version="1.0.0",
            capabilities=("llm.generate",),
            enabled=False,
        ),
    )

    selected = binding.bind_provider(capability="llm.generate", providers=providers)
    print("\n## ProviderBindingV1 deterministic selection")
    print(to_canonical_json(selected.envelope.to_canonical_dict()))

    hinted = binding.bind_provider(
        capability="llm.generate",
        provider_hint="provider.default",
        provider_parameters={"timeout_ms": 1000},
        providers=providers,
    )
    print("\n## ProviderBindingV1 provider_hint override")
    print(to_canonical_json(hinted.envelope.to_canonical_dict()))

    try:
        binding.bind_provider(capability="llm.generate", provider_hint="provider.disabled", providers=providers)
    except ProviderBindingErrorV1 as exc:
        print("\n## ProviderBindingV1 dark path provider_disabled")
        print(to_canonical_json(exc.to_canonical_error(provider_id="provider.disabled")))

    workspace = ProviderBackedWorkspaceAdapter()
    invoker = DefaultToolInvoker(
        provider_adapter=DefaultProviderAdapter(workspace_adapter=workspace),
        governance_enforcer=DefaultToolGovernanceEnforcer(),
    )
    result = invoker.invoke(build_request(), context=build_context(), state=RuntimeState(current_stage_id="stage-1"))
    print("\n## Tool invocation using bound provider")
    print(to_canonical_json({"success": result.success, "output": result.output, "error": result.error}))
    print("\n## Replay inspection")
    print(to_canonical_json(result.output["replay_metadata"]))


if __name__ == "__main__":
    main()