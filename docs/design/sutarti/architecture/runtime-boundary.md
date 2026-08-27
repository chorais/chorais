# Sutarti Runtime Boundary

## Intent

Define an execution/runtime boundary where Chorais is the local authoritative runtime and Sutarti is a deterministic distributed wrapper.

## Local Authority (Chorais)

The following local surfaces are delegated to Chorais:
- execution dispatch for persona/scena/ir local paths
- local registry lookups via RuntimeRegistryHub
- local governance precedence and evaluator pipeline
- canonical local identity metadata
- canonical replay and sealing metadata

## Distributed Wrapper (Sutarti)

Sutarti keeps these responsibilities:
- cross-instance projection and reconciliation
- distributed lineage, privacy, and conflict metadata
- deterministic cross-instance routing and sync wrappers
- distributed envelope adaptation for remote consumers

## Determinism Rules

- local-first delegation to Chorais must be deterministic and side-effect bounded
- distributed overlays must not mutate delegated local claims
- conflict winners are selected by deterministic rank tuples
- fallback behavior must be explicit and auditable

## Delegation Enforcement Modes

- strict mode: fail closed when Chorais delegation fails (raise structured delegation error)
- permissive mode: emit warning + delegation.failure telemetry then continue local fallback path
- all persona/scena/ir execution requests must attempt Chorais execution surfaces first
- all governance lookup paths must attempt Chorais RuntimeRegistryHub.get_entry first
