# MCP Provider v1

MCPToolProviderV1 adapts the runtime tool invoker into an MCP-facing provider surface.

## Responsibilities

- list_tools(context): expose tools in capability profile with deterministic ordering.
- invoke_tool(envelope, context, state): validate MCP envelope, build ToolInvocationRequest, invoke DefaultToolInvoker, map to MCP envelope.

## Envelope Requirements

Required:

- tool_name (string)
- tool_input (object)

Optional:

- provider_id
- stage_id
- invocation_index
- persona_id
- policies

Invalid envelopes return runtime.schema.invalid_envelope errors.

## Provider Selection

- If provider_id is omitted for provider-backed tools, first non-intrinsic provider in capability profile is selected.
- If provider_id is omitted for intrinsic-only tools, intrinsic.local is selected.
