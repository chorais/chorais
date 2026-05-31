# Scena Runtime Pipeline

End-to-end execution path:
1. Parse and build IR.
2. Validate IR.
3. Build EffectiveIR.
4. Build semantic scena model (`ScenaAST.from_effective_ir(...)`, validation API).
5. Execute invocations via runtime adapters.

## Invocation lifecycle
Per invocation:
1. Build frozen invocation envelope.
2. Validate envelope in `DefaultToolInvoker`.
3. Governance preflight.
4. Provider discovery and (if needed) provider binding v1.
5. Tool execution (intrinsic/provider/MCP lane).
6. Governance postflight.
7. Normalize payload, metadata, replay metadata, replay sealing contract.
8. Emit deterministic trace events and result envelope.

## Scena registry semantics
- Scena runtime registry stores scena configuration/identity keyed by run id.
- At IR level, scena registry overlay keys are strict identifiers and paths are validated for safety.

## Lifecycle behavior
- Stage transitions select next stage on success or error (`on_error`).
- Invocation metadata is deterministic for replay/audit.
- Strict replay mode rejects malformed replay payloads early.
