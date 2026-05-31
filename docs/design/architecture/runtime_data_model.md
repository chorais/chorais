# Runtime Data Model (X.5.4.0)

Category: [Architecture](README.md)
Related: [Diagrams](../diagrams/README.md) | [Specifications](../../spec/README.md)

Status: Locked for X.5.4.0 data-model baseline
Module: chorais/runtime

## Context Construction Layer (X.5.4.1.A)

`PersonaRuntimeContextBuilder` in `chorais/runtime/context.py` is the authoritative construction entry point for persona-scoped runtime contexts. It is responsible for:
- governance profile loading and validation
- capability profile resolution
- provider and memory adapter binding validation
- deterministic correlation/trace id and seed handling
- invariant checks before context return

## Canonical Serialization

All runtime model objects must serialize via deterministic JSON using:
- 2-space indentation
- sorted object keys
- JSON-compatible scalar/list/object values

Reference helpers:
- chorais.runtime.runtime_classes.to_canonical_dict
- chorais.runtime.runtime_classes.to_canonical_json

## Core Structures

### PersonaRuntimeContext

```python
PersonaRuntimeContext(
    persona_id: str,
    correlation_id: str,
    governance_profile_id: str,
    initial_payload: Mapping[str, Any],
    initial_memory_handles: tuple[str, ...],
    capability_profile: CapabilityProfile,
    provider_registry_ref: str,
    randomness_seed: str,
    runtime_clock: RuntimeClock,
    trace_id: str,
)
```

### ExecutablePlan

```python
ExecutablePlan(
    entry_stage_id: str,
    stages_by_id: Mapping[str, ExecutableStage],
    transition_graph: Mapping[str, tuple[Transition, ...]],
    stage_policies: Mapping[str, Any],
    tool_policies: Mapping[str, Any],
)
```

### RuntimeState

```python
RuntimeState(
    current_stage_id: str,
    stage_counter: int,
    tool_invocation_counter: int,
    accumulated_outputs: dict[str, Any],
    memory_deltas: list[dict[str, Any]],
    terminated: bool,
)
```

### StageResult

```python
StageResult(
    status: Literal["success", "error", "handled_error"],
    outputs: dict[str, Any],
    tool_results: list[ToolInvocationResult],
    errors: list[dict[str, Any]],
    events: list[RuntimeTraceEvent],
)
```

### NextStep

```python
NextStep(
    kind: Literal["next_stage", "terminate_success", "terminate_error"],
    next_stage_id: str | None,
    termination_payload: Mapping[str, Any] | None,
)
```

### ToolInvocationRequest / ToolInvocationResult

```python
ToolInvocationRequest(
    tool_id: str,
    provider_id: str,
    arguments: Mapping[str, Any],
    persona_id: str,
    policies: Mapping[str, Any],
)

ToolInvocationResult(
    tool_id: str,
    status: Literal["success", "error"],
    payload: Mapping[str, Any],
    error: Mapping[str, Any] | None,
)
```

### RuntimeTraceEvent

```python
RuntimeTraceEvent = TypedDict(
    "RuntimeTraceEvent",
    {
        "event_id": str,
        "event_kind": RuntimeTraceEventKind,
        "logical_time": int,
        "metadata": dict[str, Any],
    },
)
```

`RuntimeTraceEventKind` values:
- runtime_start
- runtime_end
- stage_start
- stage_end
- tool_invocation
- tool_result
- memory_read
- memory_write
- memory_search
- transition_decision
- policy_violation
- error_raised
- error_handled

### Adapters

```python
class ProviderAdapter(Protocol):
    def capabilities(self) -> list[str]: ...
    def invoke(self, capability_id: str, payload: Mapping[str, Any], context: PersonaRuntimeContext) -> ProviderResponse: ...

class MemoryAdapter(Protocol):
    def read(self, scope: str, query: Mapping[str, Any], context: PersonaRuntimeContext) -> MemoryReadResult: ...
    def write(self, scope: str, key: str, value: Mapping[str, Any], context: PersonaRuntimeContext) -> MemoryWriteResult: ...
    def search(self, scope: str, query: Mapping[str, Any], context: PersonaRuntimeContext) -> MemorySearchResult: ...
```
