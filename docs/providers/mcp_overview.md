# MCP Overview

MCP-backed execution uses the runtime MCP integration layer:
- `MCPClientV1`
- `MCPProviderBackedWorkspaceAdapter`
- `MCPToolDescriptor`
- envelope/error mapping helpers

## Runtime position
MCP is a provider lane behind the same `DefaultToolInvoker` contract used by intrinsic/provider-backed lanes.

## Provider IDs
MCP providers use dotted IDs with `mcp.` prefix (for example `mcp.default`).

## Descriptor contract
`MCPToolDescriptor.from_mapping(...)` requires:
- `name` non-empty string
- `capability` non-empty string

Required/optional parameters are normalized to sorted tuples.

## Scena usage
See X.14.2 MCP example:
- `examples/chord/mcp.chord`
- `tests/examples/test_mcp_scena_x142.py`
