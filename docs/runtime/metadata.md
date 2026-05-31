# Runtime Metadata

Frozen metadata fields are enforced by freeze tests and manifest.

## output_metadata (frozen required fields)
- `tool_name`
- `tool_version`
- `invocation_id`
- `invocation_timestamp`
- `input_schema_version`
- `output_schema_version`
- `execution_status`
- `replay_metadata_version`

## replay_metadata (frozen required fields)
- `tool_name`
- `provider_name`
- `provider_version`
- `tool_input`
- `tool_output`
- `tool_error`

## canonical_error (frozen required fields)
- `code`
- `message`
- `error_type`

## Deterministic metadata behavior
- metadata is canonicalized before emission (`to_canonical_dict`)
- invocation ids are deterministic per request identity
- invocation timestamp is deterministic from invocation index

## Provider Binding v1 metadata interaction
Provider binding contributes:
- `provider_name`
- `provider_version`
- `capability`

These values flow into replay fields and provider-binding payloads for provider-backed and MCP-backed execution.

## Strict replay mode
With strict mode enabled in `DefaultToolInvoker`, replay metadata must be present and structurally complete, preventing silent drift in replay payloads.
