# Runtime Overview

Chorais runtime API is frozen at `1.0.0-beta` (X.14.1).

Primary frozen modules:
- `chorais.runtime`
- `chorais.runtime.entrypoint`

Core runtime flow:
1. Chord source is parsed and lowered to IR.
2. IR is validated.
3. EffectiveIR resolution materializes references and runtime-ready structures.
4. Runtime invokes tools through `DefaultToolInvoker`.
5. Replay metadata and sealing contract are emitted in deterministic envelopes.

Key frozen components:
- Execution: `ExecutionEngine`, `DefaultRuntimeLoop`, `DefaultStageExecutor`, `DefaultTransitionRouter`
- Tool lane: `DefaultToolInvoker`, `DefaultProviderAdapter`, `DefaultProviderBindingV1`
- Workspaces: `IntrinsicWorkspaceAdapter`, `ProviderBackedWorkspaceAdapter`, `MCPProviderBackedWorkspaceAdapter`
- MCP bridge: `MCPClientV1`, `MCPToolDescriptor`, `map_mcp_error`, `chorais_to_mcp_envelope`

Determinism properties implemented by runtime:
- Canonical metadata serialization (`to_canonical_dict`, `to_canonical_json`)
- Deterministic invocation IDs (`uuid5` seed based on request identity)
- Deterministic invocation timestamps from logical invocation index
- Stable provider selection order in binding v1 (`provider_name`, `provider_version`, `provider_id`)

Related pages:
- `entrypoint.md`
- `api_freeze_contract.md`
- `envelopes.md`
- `errors.md`
- `metadata.md`
