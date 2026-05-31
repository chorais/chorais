# MCP Scena Example (X.14.2C)

Category: [Examples](README.md)
Related: [Start Here](../start-here.md) | [For Developers](../for-developers.md)

Source file:
- `examples/chord/mcp.chord`

Validated by:
- `tests/examples/test_mcp_scena_x142.py`

## What it demonstrates
- MCP-backed provider lane with dotted provider IDs (`mcp.default`, `mcp.mismatch`)
- capability namespace matching (`llm.generate`, `embed`)
- MCP envelope and error mapping through frozen runtime contract

## Stage flow
1. `MCPHappyPath`: invoke `llm_generate` on `mcp.default`.
2. `MCPDarkPath`: invoke mismatch scenario on `mcp.mismatch`.
3. `on_error` routes to `Complete`.

## Envelope behavior
- MCP responses are parsed by `parse_mcp_tool_response`.
- Success responses map into runtime success envelope shape.
- Errors map through `map_mcp_error` into frozen runtime dotted codes.
