# Runtime Entrypoint

The frozen entrypoint module is `chorais.runtime.entrypoint`.

Frozen exports (from freeze manifest):
- `API_SURFACE_VERSION`
- `PersonaRuntimeContext`
- `DefaultToolInvoker`
- `DefaultProviderAdapter`
- `IntrinsicWorkspaceAdapter`
- `ProviderBackedWorkspaceAdapter`

Notes:
- `API_SURFACE_VERSION` is frozen to `1.0.0-beta`.
- Optional aliases (`run_scena`, `load_scena`) may be exported only if already callable on the runtime root. They are additive and do not replace the frozen required symbols.

Typical entrypoint composition:
```python
import chorais.runtime.entrypoint as entrypoint
import chorais.runtime as runtime

workspace = entrypoint.IntrinsicWorkspaceAdapter()
invoker = entrypoint.DefaultToolInvoker(
    provider_adapter=entrypoint.DefaultProviderAdapter(workspace_adapter=workspace),
    governance_enforcer=runtime.DefaultToolGovernanceEnforcer(),
    enforce_tool_replay_metadata=True,
)
```

`PersonaRuntimeContext` is the canonical execution context for runtime invocations. It carries:
- identity (`persona_id`, `correlation_id`, `trace_id`)
- governance profile id
- capability profile (`tools`, `providers`)
- provider registry ref
- deterministic runtime clock and seed
