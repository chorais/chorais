# MCP Error Mapping

MCP Integration v1 maps transport and tool errors into governed runtime error code families.

## Mapping Table

- invalid_envelope, malformed_envelope -> runtime.schema.invalid_envelope (schema_error)
- invalid_arguments, schema_error -> runtime.schema.invalid_arguments (schema_error)
- tool_not_found, capability_mismatch -> runtime.binding.capability_mismatch (binding_error)
- provider_not_found -> runtime.binding.provider_not_found (binding_error)
- provider_disabled -> runtime.binding.provider_disabled (binding_error)
- server_unreachable, connection_error, timeout -> runtime.provider.unreachable (provider_error)
- replay_malformed, replay_metadata_missing -> runtime.replay.malformed_metadata (execution_error)
- execution_failed, invocation_failed -> runtime.execution.invocation_failed (execution_error)

Unknown MCP error codes default to runtime.execution.invocation_failed.
