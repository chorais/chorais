# MCP Envelope Mapping

MCP envelope mapping is implemented in chorais.runtime.mcp.envelopes.

## MCP -> Runtime Success

mcp_to_chorais_success maps MCP result/metadata into:

- execution_status
- provider_binding
- tool_invocation
- output_payload
- output_metadata
- replay_metadata
- replay_sealing_contract

## Runtime -> MCP Success

chorais_to_mcp_envelope maps ToolInvocationResult success payload into:

- result.tool_output
- metadata.status=success
- metadata.tool_name
- metadata.replay_metadata

## Runtime -> MCP Error

ToolInvocationResult error payload maps into:

- error.code
- error.message
- error.error_type
- error.metadata
- metadata.status=error

## Malformed Responses

parse_mcp_tool_response requires response.result to be an object when response.error is absent.
If result is missing, runtime.schema.invalid_envelope is raised.
