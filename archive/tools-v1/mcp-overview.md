# MCP Integration v1 Overview

MCP Integration v1 connects the runtime tool system to MCP-style transports while preserving governed tool invocation, deterministic envelope shaping, and replay sealing.

## Scope

- Runtime-side MCP client and provider helpers under chorais.runtime.mcp.
- MCP wrapper adapter for provider IDs prefixed with mcp.
- Deterministic envelope mapping between MCP responses and tool invocation envelopes.
- Governed error mapping to runtime.binding.*, runtime.schema.*, runtime.provider.*, runtime.execution.*, and runtime.replay.*.

## Runtime Flow

DefaultToolInvoker -> DefaultProviderAdapter -> MCPProviderBackedWorkspaceAdapter -> MCPClientV1 -> MCP transport

MCP provider mode flow:

MCPToolProviderV1 -> DefaultToolInvoker -> chorais_to_mcp_envelope

## Determinism

- Tool descriptors are sorted by name.
- Stream chunks are buffered in deterministic index order.
- MCP mapped envelopes are canonicalized before return.
- Replay metadata is preserved in deterministic keys through canonicalization.

## Governance and Replay

- Tool invocations still pass tool governance preflight/postflight via DefaultToolInvoker.
- Replay metadata is sealed in replay_metadata and replay_sealing_contract.
- strict_replay_metadata in MCPClientV1 validates replay metadata shape returned from transport metadata.
