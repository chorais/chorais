# MCP Error Mapping

Implementation: `chorais.runtime.mcp.errors.map_mcp_error`.

MCP-side error codes are normalized to frozen runtime dotted error codes with an `error_type`.

## Mapping table
- `invalid_envelope` or `malformed_envelope` -> `runtime.schema.invalid_envelope` (`schema_error`)
- `invalid_arguments` or `schema_error` -> `runtime.schema.invalid_arguments` (`schema_error`)
- `tool_not_found` or `capability_mismatch` -> `runtime.binding.capability_mismatch` (`binding_error`)
- `provider_not_found` -> `runtime.binding.provider_not_found` (`binding_error`)
- `provider_disabled` -> `runtime.binding.provider_disabled` (`binding_error`)
- `server_unreachable`, `connection_error`, `timeout` -> `runtime.provider.unreachable` (`provider_error`)
- `replay_malformed`, `replay_metadata_missing` -> `runtime.replay.malformed_metadata` (`execution_error`)
- `execution_failed`, `invocation_failed` -> `runtime.execution.invocation_failed` (`execution_error`)
- unknown code -> `runtime.execution.invocation_failed` (`execution_error`)

This preserves freeze compatibility and keeps MCP dark-path behavior aligned with runtime error taxonomy.
