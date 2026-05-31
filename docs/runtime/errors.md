# Runtime Error Taxonomy

Runtime uses dotted error namespaces.

## Frozen namespace groups
- `runtime.binding.*`
- `runtime.execution.*`
- `runtime.provider.*`
- `runtime.replay.*`
- `runtime.schema.*`
- `runtime.tool.*`

Authoritative frozen list is in `chorais/runtime/api_freeze_manifest.json` (`frozen_error_codes`).

## Representative errors
Binding and provider selection:
- `runtime.binding.schema_error`
- `runtime.binding.provider_not_found`
- `runtime.binding.provider_disabled`
- `runtime.binding.capability_mismatch`

Schema and envelope:
- `runtime.schema.invalid_envelope`
- `runtime.schema.invalid_arguments`
- `runtime.tool.schema_error`

Tool execution and replay:
- `runtime.tool.invocation_failed`
- `runtime.tool.malformed_provider_output`
- `runtime.tool.replay_metadata_missing`
- `runtime.execution.invocation_failed`
- `runtime.replay.malformed_metadata`

Intrinsic tool lane examples:
- `runtime.tool.file_not_found`
- `runtime.tool.invalid_json`
- `runtime.tool.invalid_csv`
- `runtime.tool.io_error`

## MCP mapping
`map_mcp_error(...)` maps MCP domain errors into frozen runtime dotted codes.
Examples:
- `tool_not_found` -> `runtime.binding.capability_mismatch`
- `provider_not_found` -> `runtime.binding.provider_not_found`
- `server_unreachable` -> `runtime.provider.unreachable`
- `execution_failed` -> `runtime.execution.invocation_failed`
