# Release v1.0 sutarti.scena.implementation.bootstrap

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.scena.implementation.bootstrap
Theme: implementation
Semantic Name: scena.implementation.bootstrap
Status: Authoritative Draft (Implementation Complete)
Date: 2026-06-01
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Persona Implementation Bootstrap
- Sutarti Persona Implementation Memory
- Sutarti Engine Execution Contract
- Sutarti Engine Telemetry Contract
- Sutarti Engine Governance Contract
- Sutarti Engine Implementation Integration
- Sutarti Engine Implementation Telemetry
- Chorais Engine Architecture Overview

## 1. Scope and Non-Goals

This tranche implements deterministic scena bootstrap for scena contracts, node definitions, metadata, registry loading, safety and verification, execution adaptation, persona integration, engine routing integration, deterministic failure envelopes, and focused validation.

This tranche implements:
- deterministic scena failure envelopes
- immutable scena metadata schema
- deterministic scena node definitions
- immutable scena contract schema with canonical hash validation
- deterministic scena registry with telemetry load events
- scena safety and verification enforcement
- scena execution adapter with deterministic node traversal
- scena transition, execution, and error telemetry events
- persona execution integration for optional scena invocation
- engine bootstrap and route integration for direct scena execution
- Golden/Dark/Fastlane scena bootstrap tests

This tranche does not implement:
- nondeterministic or time-based scena transitions
- parallel scena execution paths outside executor/runtime integration
- external IR execution beyond deterministic stubbed integration metadata
- multi-branch looping semantics in bootstrap scena contracts

## 2. Scena Contract Schema

Implemented in:
- sutarti/scena/contracts.py

Behavior:
- defines immutable `ScenaContract`
- requires `scena_id`, `scena_version`, `scena_type`, `scena_metadata`, `scena_nodes`, `scena_transitions`, and `scena_visibility`
- validates scena type and visibility against deterministic allowed sets
- validates exactly one start node and one end node
- validates transition targets against known node ids
- rejects malformed or nondeterministic transition keys
- computes deterministic `scena_hash`

## 3. Scena Node Types

Implemented in:
- sutarti/scena/nodes.py

Node types provided:
- `StartNode`
- `EndNode`
- `DecisionNode`
- `MapNode`
- `TransformNode`
- `PersonaInvokeNode`
- `IRInvokeNode`
- `ErrorNode`

Behavior:
- each node validates its own deterministic metadata requirements
- decision nodes require explicit deterministic decision inputs
- mapping and transform nodes apply canonical deterministic output mutations
- persona invoke nodes route through the existing persona execution adapter
- IR invoke nodes produce deterministic stubbed IR execution results
- error nodes emit deterministic failure envelopes

## 4. Scena Metadata Schema

Implemented in:
- sutarti/scena/metadata.py

Behavior:
- defines immutable `ScenaMetadata`
- requires `scena_description`
- canonicalizes `scena_tags`, `scena_capabilities`, `scena_constraints`, and `scena_telemetry_metadata`
- freezes metadata into deterministic immutable structures at load time

## 5. Scena Registry

Implemented in:
- sutarti/scena/registry.py

Behavior:
- loads scena contracts from memory and disk
- validates scena contracts before registry admission
- preserves deterministic lookup by `scena_id`
- rejects missing or conflicting scena ids fail-closed
- emits `scena_load` telemetry events through the existing telemetry runtime

## 6. Scena Safety

Implemented in:
- sutarti/scena/safety.py

Behavior:
- enforces bootstrap scena visibility constraints to `public` and `exported`
- rejects forbidden metadata tokens and nondeterministic artifacts
- rejects default transitions and self-loop transitions in bootstrap scena graphs
- enforces persona/scena compatibility when persona invoke nodes are present

## 7. Scena Verification

Implemented in:
- sutarti/scena/verification.py

Behavior:
- validates scena contract integrity and hash presence
- preserves scena safety failures rather than collapsing them into generic verification errors
- validates execution request identity and metadata shape
- emits deterministic scena verification failure envelopes

## 8. Scena Execution Adapter

Implemented in:
- sutarti/scena/execution_adapter.py

Behavior:
- resolves `scena_id` through the scena registry
- validates execution requests through scena verification and safety
- traverses scena nodes deterministically from the single start node to the single end node
- executes persona invoke nodes via the persona execution adapter when supplied
- executes IR invoke nodes as deterministic stubs
- builds execution envelopes through the existing executor runtime
- injects scena metadata into the final execution envelope and recomputes envelope identity deterministically

## 9. Persona Integration

Integrated in:
- sutarti/persona/execution_adapter.py

Behavior:
- persona execution accepts optional `scena_request`
- persona execution invokes scena deterministically before final persona envelope adaptation
- scena metadata and execution results are injected into persona envelopes
- malformed or unavailable scena runtime requests fail closed with deterministic persona execution errors

## 10. Engine Integration

Integrated in:
- sutarti/engine/runtime/state.py
- sutarti/engine/runtime/engine.py

Behavior:
- engine state now stores scena registry and scena adapter handles
- engine bootstrap loads a default deterministic bootstrap scena contract
- direct `execution_to_substrate` routing can execute scena when `scena_id` is present without creating a parallel execution runtime
- persona-aware execution can carry scena requests into the persona adapter
- engine emits high-level scena execution telemetry while preserving deterministic envelope identity

## 11. Scena Failure Envelopes

Implemented in:
- sutarti/scena/errors.py

Failure envelopes provided:
- `ScenaContractError`
- `ScenaRegistryError`
- `ScenaSafetyError`
- `ScenaVerificationError`
- `ScenaExecutionError`

Behavior:
- deterministic code/message/details structure
- cross-instance stable because details derive only from canonical request and contract inputs

## 12. Scena Telemetry

Implemented through:
- sutarti/scena/registry.py
- sutarti/scena/execution_adapter.py
- sutarti/engine/runtime/engine.py

Telemetry events emitted:
- scena load events
- scena execution events
- scena error events
- scena transition events

Notes:
- existing generic telemetry runtime already supports these operation families, so no new telemetry transport contract was required

## 13. Tests

Implemented tests:
- tests/golden/test_sutarti_scena_bootstrap_golden.py
- tests/unit/test_sutarti_scena_bootstrap_dark.py
- tests/fastlane/test_sutarti_scena_bootstrap_fastlane.py

Golden coverage:
- deterministic scena load and hash
- deterministic scena execution and telemetry
- deterministic scena to persona integration
- deterministic scena to IR stub integration
- deterministic engine scena execution

Dark coverage:
- invalid scena schema
- invalid scena transitions
- invalid scena nodes
- unsafe scena visibility
- tampered scena hash
- invalid decision input execution

Fastlane coverage:
- minimal scena execution
- minimal scena to persona invocation

## 14. Verification

Validation performed:
- `PYTHONPATH=/home/calum/dev/chorais pytest -q tests/golden/test_sutarti_scena_bootstrap_golden.py tests/unit/test_sutarti_scena_bootstrap_dark.py tests/fastlane/test_sutarti_scena_bootstrap_fastlane.py`
- Result: 13 passed

## 15. Determinism and Safety Notes

- scena graphs are single-start and single-end with explicit transitions only
- decision nodes require explicit input values and reject missing or unsupported outcomes
- bootstrap scena safety forbids self loops and default transition fallbacks
- persona integration reuses the existing persona adapter instead of opening a second execution path
- envelope mutation after scena metadata injection is always followed by deterministic claim-hash recomputation and verification
