# Replay Sealing

Replay sealing records the normalized tool invocation in a deterministic envelope.

## Canonical fields

Every successful tool invocation returns both:

- `replay_metadata`
- `replay_sealing_contract`

They contain the same canonical mapping.

Required fields:

- `tool_name`
- `provider_name`
- `provider_version`
- `tool_input`
- `tool_output`
- `tool_error`

Intrinsic tools set `provider_name` and `provider_version` to `null`.

Provider-backed tools set them from the binding envelope.

## Success semantics

On success:

- `tool_input` is the canonicalized request arguments
- `tool_output` is the canonicalized output payload
- `tool_error` is `null`

## Error semantics

When a workspace tool returns an error envelope, replay data still captures the invocation.

- `tool_input` remains present
- `tool_output` is `null` or omitted upstream and normalized to the canonical error response
- `tool_error` carries the runtime error code, message, and metadata

## Invoker normalization

If the workspace result does not include replay data, `DefaultToolInvoker` synthesizes it from:

- the request arguments
- the resolved provider binding
- the normalized output payload

## Strict replay mode

Set `DefaultToolInvoker(enforce_tool_replay_metadata=True)` to tighten replay validation.

Strict behavior:

- missing replay metadata after normalization -> `runtime.tool.replay_metadata_missing`
- replay metadata present but not an object -> `runtime.tool.schema_error`
- replay metadata present but missing `tool_input`, `tool_output`, or `tool_error` -> `runtime.tool.schema_error`

## Success example

```json
{
  "provider_name": "Provider Default",
  "provider_version": "1.0.0",
  "tool_error": null,
  "tool_input": {
    "prompt": "stable"
  },
  "tool_name": "llm_generate",
  "tool_output": {
    "text": "generated: stable"
  }
}
```

## Dark examples

Missing replay metadata in strict mode:

```json
{
  "code": "runtime.tool.replay_metadata_missing",
  "error_type": "execution_error",
  "origin": "tool_invoker"
}
```

Malformed replay metadata in strict mode:

```json
{
  "code": "runtime.tool.schema_error",
  "error_type": "schema_error",
  "message": "Malformed replay_metadata: missing tool_output, tool_error",
  "origin": "tool_invoker"
}
```

## Inspection pattern

```python
result = invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
replay = result.output["replay_metadata"]
print(replay["tool_input"])
print(replay["tool_output"])
print(replay["tool_error"])
```