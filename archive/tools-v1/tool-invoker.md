# Tool Invoker

`DefaultToolInvoker` is the canonical entrypoint for Tools Pack v1 execution.

## Responsibilities

- Validate request-envelope shape.
- Validate selected request schemas.
- Resolve provider capabilities.
- Enforce governance preflight and postflight.
- Bind providers for provider-backed tool IDs.
- Invoke the workspace adapter.
- Inject deterministic invocation metadata.
- Normalize replay metadata.
- Decorate canonical errors with `error_type`, `error_code`, and `error_message`.

## Entry points

### `invoke(...)`

Accepts a `ToolInvocationRequest`.

Required request fields:

- `tool_id`
- `provider_id`
- `persona_id`
- `arguments`
- `stage_id`
- `invocation_index`
- `call_kind`
- `policies`

### `invoke_envelope(...)`

Accepts a plain mapping with these required fields:

- `tool_name`
- `provider_id`
- `tool_input`

Optional envelope fields:

- `stage_id`
- `policies`

Missing envelope fields return `runtime.tool.schema_error`.

## Deterministic metadata injection

`DefaultToolInvoker` injects deterministic metadata after successful execution.

`invocation_id` rule:

- Build a canonical seed from:
  - `tool_id`
  - `provider_id`
  - `invocation_index`
  - `call_kind`
  - `stage_id`
- Compute UUIDv5 using `NAMESPACE_URL` and that canonical seed.

`invocation_timestamp` rule:

- Start from `1970-01-01T00:00:00Z`
- Add `invocation_index` seconds

Equivalent requests therefore yield the same invocation metadata.

## Success result model

`invoke(...)` returns `ToolInvocationResult`.

- `status="success"` exposes `result.output`
- `status="error"` exposes `result.error`

## Error typing

The invoker decorates canonical errors with `error_type`.

- `binding_error`
  - any `runtime.binding.*` code
- `provider_error`
  - provider lookup or provider-output contract failures
- `schema_error`
  - invalid envelopes and invalid arguments
- `execution_error`
  - execution failures not classified as schema or provider failures

## Strict replay mode

Set `enforce_tool_replay_metadata=True` to require replay metadata from workspace results.

Strict rules:

- If replay metadata is entirely absent after normalization, the invoker returns `runtime.tool.replay_metadata_missing`.
- If replay metadata exists but is not an object, the invoker returns `runtime.tool.schema_error`.
- If replay metadata exists but omits `tool_input`, `tool_output`, or `tool_error`, the invoker returns `runtime.tool.schema_error`.

## Malformed provider output handling

For mapped provider-backed tool IDs, the invoker requires an `execution_status` field in the normalized workspace response.

If it is missing, the invoker returns:

```json
{
  "code": "runtime.tool.malformed_provider_output",
  "error_type": "provider_error",
  "origin": "provider_adapter"
}
```

This check is intentionally scoped to mapped provider-backed tool IDs and does not apply to unrelated legacy generic adapter routes.

## Golden example

```python
envelope = {
    "tool_name": "llm_generate",
    "provider_id": "provider.default",
    "tool_input": {"prompt": "hello"},
    "stage_id": "stage-1",
}
result = invoker.invoke_envelope(envelope, context=context, state=RuntimeState(current_stage_id="stage-1"))
assert result.success
```

## Dark examples

Invalid envelope:

```python
result = invoker.invoke_envelope(
    {"provider_id": "provider.default", "tool_input": {"prompt": "x"}},
    context=context,
    state=RuntimeState(current_stage_id="stage-1"),
)
assert not result.success
assert result.error["code"] == "runtime.tool.schema_error"
```

Undeclared parameter:

```python
request = ToolInvocationRequest(
    tool_id="llm_generate",
    provider_id="provider.default",
    arguments={"prompt": "x", "undeclared": 1},
    stage_id="stage-1",
    invocation_index=0,
    call_kind="tool",
    persona_id=context.persona_id,
    policies={"stage": {}, "tool": {"allowed": True}},
)
result = invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
assert not result.success
assert result.error["code"] == "runtime.tool.invalid_arguments"
assert result.error["error_type"] == "schema_error"
```