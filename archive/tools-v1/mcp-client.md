# MCP Client v1

MCPClientV1 is the runtime MCP client abstraction.

## Public Types

- MCPTransportProtocol
- InMemoryMCPTransport
- MCPClientV1

## Core Methods

- list_tools(provider_id): returns sorted MCPToolDescriptor tuples.
- invoke_tool(provider_id, tool_name, tool_input, capability): invokes transport and returns canonical result + metadata.

## Error Mapping

- Transport connectivity errors map to runtime.provider.unreachable.
- Execution failures map to runtime.execution.invocation_failed.
- Invalid response envelope maps to runtime.schema.invalid_envelope.
- Strict replay violations map to runtime.replay.malformed_metadata.

## Strict Replay Behavior

When strict_replay_metadata is true, if metadata.replay_metadata exists it must be an object containing:

- tool_input
- tool_output
- tool_error

Missing fields produce runtime.replay.malformed_metadata.
