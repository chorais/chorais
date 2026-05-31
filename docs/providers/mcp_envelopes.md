# MCP Envelope Mapping

Implementation: `chorais.runtime.mcp.envelopes`.

## Runtime -> MCP success
`chorais_to_mcp_envelope(result)` maps success to:
- `result.tool_output`
- `metadata.status = "success"`
- `metadata.tool_name`
- `metadata.replay_metadata`

## Runtime -> MCP error
Maps error to:
- `error.code`
- `error.message`
- `error.error_type`
- `error.metadata`
- `metadata.status = "error"`
- `metadata.tool_name`

## MCP -> runtime success envelope
`mcp_to_chorais_success(...)` produces runtime success envelope fields including:
- `execution_status`
- `tool_name`
- `provider_binding`
- `tool_invocation`
- `output_payload`
- `output_metadata`
- `replay_metadata`
- `replay_sealing_contract`

## Envelope validation
`parse_mcp_tool_response(...)` requires object responses and a `result` object for success paths. Invalid shapes raise mapped MCP integration errors.
