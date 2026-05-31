# Tools Pack v1 Overview

Tools Pack v1 is the runtime-facing tool surface for Chorais X.13.5. It contains two executable tool families, a single governed invocation layer, deterministic provider binding, and replay sealing.

This documentation set is authoritative for the current implementation in `chorais.runtime.*`.

## Components

- Intrinsic tools
  - Local deterministic tools executed through `IntrinsicWorkspaceAdapter`.
  - Examples: `file_search`, `file_read`, `json_validate`, `csv_parse`, `retry`, `rate_limit`.
- Provider-backed tools
  - Capability-routed tools executed through `ProviderBackedWorkspaceAdapter`.
  - Examples: `llm_generate`, `embed`, `retrieve`, `hybrid_search`, `rerank`, `http_fetch`.
- Tool Invoker
  - `DefaultToolInvoker` performs envelope validation, governance preflight/postflight, provider binding, metadata injection, replay sealing, and canonical error shaping.
- Provider Binding v1
  - `DefaultProviderBindingV1` converts tool IDs to capability IDs and selects providers deterministically.
- Replay sealing
  - Every successful tool invocation carries `replay_metadata` and `replay_sealing_contract`.

## Deterministic guarantees

Tools Pack v1 is deterministic at the envelope and ordering level.

- Binding selection is ordered by `provider_name`, then `provider_version`, then `provider_id`.
- `file_search` returns sorted relative paths.
- `retrieve`, `hybrid_search`, `rerank`, and `vector_store_query` return deterministic orderings.
- Metadata is canonicalized before it is returned.
- `DefaultToolInvoker` computes `invocation_id` from a canonical UUIDv5 seed built from:
  - `tool_id`
  - `provider_id`
  - `invocation_index`
  - `call_kind`
  - `stage_id`
- `invocation_timestamp` is deterministic: `1970-01-01T00:00:00Z + invocation_index seconds`.

## Canonical runtime flow

```text
ToolInvocationRequest or invoke_envelope(...) payload
  -> DefaultToolInvoker
  -> governance preflight
  -> DefaultProviderAdapter
  -> DefaultProviderBindingV1 (provider-backed only)
  -> workspace adapter
  -> governance postflight
  -> metadata injection
  -> replay sealing
  -> ToolInvocationResult
```

## Minimal intrinsic example

```python
from chorais.runtime.intrinsic_tools import IntrinsicWorkspaceAdapter
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.runtime_classes import CapabilityProfile, PersonaRuntimeContext, RuntimeClock, RuntimeState, ToolInvocationRequest
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker

workspace = IntrinsicWorkspaceAdapter()
invoker = DefaultToolInvoker(
    provider_adapter=DefaultProviderAdapter(workspace_adapter=workspace),
    governance_enforcer=DefaultToolGovernanceEnforcer(),
)

context = PersonaRuntimeContext(
    persona_id="Persona@Docs",
    correlation_id="corr-docs",
    governance_profile_id="gov-default",
    capability_profile=CapabilityProfile(tools=("json_validate",), providers=("intrinsic.local",)),
    provider_registry_ref="providers:v1",
    randomness_seed="seed-docs",
    runtime_clock=RuntimeClock(logical_time=0),
    trace_id="trace-docs",
)

request = ToolInvocationRequest(
    tool_id="json_validate",
    provider_id="intrinsic.local",
    arguments={"json_text": '{"ok": true}'},
    stage_id="stage-1",
    invocation_index=0,
    call_kind="tool",
    persona_id=context.persona_id,
    policies={"stage": {}, "tool": {"allowed": True}},
)

result = invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
assert result.success
```

## Minimal provider-backed example

```python
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter
from chorais.runtime.runtime_classes import CapabilityProfile, PersonaRuntimeContext, RuntimeClock, RuntimeState, ToolInvocationRequest
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker

workspace = ProviderBackedWorkspaceAdapter()
invoker = DefaultToolInvoker(
    provider_adapter=DefaultProviderAdapter(workspace_adapter=workspace),
    governance_enforcer=DefaultToolGovernanceEnforcer(),
)

context = PersonaRuntimeContext(
    persona_id="Persona@Docs",
    correlation_id="corr-docs",
    governance_profile_id="gov-default",
    capability_profile=CapabilityProfile(
        tools=("llm_generate",),
        providers=("provider.default", "provider.disabled", "provider.embedding-only"),
    ),
    provider_registry_ref="providers:v1",
    randomness_seed="seed-docs",
    runtime_clock=RuntimeClock(logical_time=0),
    trace_id="trace-docs",
)

request = ToolInvocationRequest(
    tool_id="llm_generate",
    provider_id="provider.default",
    arguments={"prompt": "hello"},
    stage_id="stage-1",
    invocation_index=0,
    call_kind="tool",
    persona_id=context.persona_id,
    policies={"stage": {}, "tool": {"allowed": True}},
)

result = invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
assert result.success
```

## Golden and dark path coverage in the implementation

The current implementation includes explicit tests for:

- Golden paths
  - intrinsic success
  - provider-backed success
  - binding success
  - envelope entrypoint success
  - replay metadata success
- Dark paths
  - schema errors
  - unknown tool and invalid envelope errors
  - provider binding errors
  - execution failures
  - malformed provider output
  - strict replay missing metadata
  - strict replay malformed envelope

## Reading guide

- `intrinsic-tools.md`: tool list, schemas, ordering, intrinsic examples
- `provider-backed-tools.md`: capabilities, provider-backed tool list, success and failure behavior
- `tool-invoker.md`: request models, metadata injection, strict replay mode
- `provider-binding-v1.md`: capability matching and deterministic selection
- `replay-sealing.md`: replay field semantics and strict-mode failure behavior
- `envelope-shapes.md`: concrete success and error envelope examples
- `error-codes.md`: code and `error_type` reference
- `mcp-overview.md`: MCP Integration v1 architecture and deterministic runtime flow
- `mcp-client.md`: MCP client behavior and strict replay validation
- `mcp-provider.md`: MCP provider surface backed by DefaultToolInvoker
- `mcp-error-mapping.md`: governed MCP error code mapping
- `mcp-envelope-mapping.md`: runtime <-> MCP envelope transformation rules