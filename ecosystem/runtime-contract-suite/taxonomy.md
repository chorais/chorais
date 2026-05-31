# Runtime Contract Suite Taxonomy

## Domain Model

- scena-evaluator: request contract and routing invariants
- evaluator-runtime: invocation contract and binding invariants
- runtime-provider: provider invocation, schema, determinism, and errors
- runtime-capability: capability invocation, schema, determinism, and errors
- persona-enforcement: isolation, routing, and metadata invariants
- metadata: contract metadata schemas and governance markers
- determinism: stable ordering and invariant definitions
- error-handling: propagation, fallback, retry, and compensation semantics
- replay-debug: replay, snapshot, trace contracts and determinism
- governance: review, approval, release gate, and audit policies
- examples: reference contract payloads and mappings

## Determinism Rules

- lexical ordering for contract and entry discovery
- stable field and key naming across contract metadata surfaces
- explicit persona-safe and invocation-safe invariant declarations
- stable replay/debug and error semantics across repeated runs
