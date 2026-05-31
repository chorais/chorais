# Runtime Envelopes

Frozen envelope field sets are defined in `chorais/runtime/api_freeze_manifest.json`.

## Tool Invocation Request Envelope
Required fields:
- `tool_name`
- `provider_id`
- `tool_input`
- `stage_id`
- `invocation_index`
- `persona_id`
- `policies`
- `redaction_metadata`

`DefaultToolInvoker.invoke_envelope(...)` validates and converts this envelope to `ToolInvocationRequest`.

## Tool Success Envelope
Required top-level fields:
- `execution_status`
- `tool_name`
- `output_payload`
- `output_metadata`
- `replay_metadata`
- `replay_sealing_contract`

## Tool Error Envelope
Required top-level fields:
- `execution_status`
- `tool_name`
- `error`
- `replay_metadata`
- `replay_sealing_contract`

## MCP Success Envelope
Required top-level fields:
- `result`
- `metadata`

## MCP Error Envelope
Required top-level fields:
- `error`
- `metadata`

## Replay Sealing
Runtime emits both `replay_metadata` and `replay_sealing_contract`. For successful invocations these are equivalent canonical payloads.

Strict replay mode (`enforce_tool_replay_metadata=True`) adds checks:
- missing replay metadata after normalization -> `runtime.tool.replay_metadata_missing`
- malformed replay metadata object -> `runtime.tool.schema_error`
- missing required replay fields (`tool_input`, `tool_output`, `tool_error`) -> `runtime.tool.schema_error`
