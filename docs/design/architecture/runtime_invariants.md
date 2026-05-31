# Runtime Invariants (X.5.4.0)

Category: [Architecture](README.md)
Related: [Diagrams](../diagrams/README.md) | [Specifications](../../spec/README.md)

Status: Locked for data-model governance

## Context Invariants

- `PersonaRuntimeContext` is immutable (`frozen=True`).
- `initial_payload` and policy maps are frozen to read-only mappings.
- `initial_memory_handles` are normalized to immutable tuples.
- `RuntimeClock.logical_time` is always `>= 0`.
- Context construction must start at `RuntimeClock(logical_time=0)`.
- `PersonaRuntimeContextBuilder` must reject unknown governance profiles.
- Bound providers must be both governance-allowed and registry-resolvable.
- Bound memory scopes must be both governance-allowed and registry-resolvable.
- Context ids (`persona_id`, `correlation_id`, `trace_id`) and `randomness_seed` must be non-empty strings.

## Plan Invariants

- `ExecutablePlan.entry_stage_id` must exist in `stages_by_id`.
- Plan collections are immutable after construction.
- Plan structures are canonical-serializable without code execution.

## State Invariants

- `RuntimeState.current_stage_id` is non-empty.
- `stage_counter` and `tool_invocation_counter` are always `>= 0`.
- `terminated` is an explicit boolean terminal flag.

## Routing Invariants

- `NextStep.kind == "next_stage"` requires `next_stage_id`.
- `NextStep.kind in {"terminate_success", "terminate_error"}` requires `next_stage_id is None`.

## Tool Invariants

- `ToolInvocationRequest` is immutable and fully attributable (`tool_id`, `provider_id`, `persona_id`).
- `ToolInvocationResult.status == "success"` implies `error is None`.
- `ToolInvocationResult.status == "error"` implies `error is present`.

## Trace Invariants

- Runtime trace event kinds are fixed by `RUNTIME_TRACE_EVENT_KINDS`.
- Trace ordering is deterministic by `(logical_time, event_id)`.
- `logical_time` is monotonic at runtime policy level (enforced by runtime loop in future tickets).

## Serialization Invariants

- Canonical JSON format is produced by `to_canonical_json`.
- Object keys are sorted.
- Indentation is exactly 2 spaces.
- Output contains no non-deterministic field ordering.
