# Release v1.0 sutarti.persona.implementation.bootstrap

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.persona.implementation.bootstrap
Theme: implementation
Semantic Name: persona.implementation.bootstrap
Status: Authoritative Draft (Implementation Complete)
Date: 2026-06-01
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Persona Contract
- Sutarti Persona Safety Contract
- Sutarti Persona Verification Contract
- Sutarti Engine Distributed Contract
- Sutarti Engine Execution Contract
- Sutarti Engine Telemetry Contract
- Sutarti Engine Implementation Integration
- Sutarti Engine Implementation Local-Service
- Sutarti Engine Implementation Distributed-Service
- Sutarti Engine Implementation Telemetry
- Sutarti Engine Implementation Telemetry-Exporters
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche implements deterministic persona bootstrap for contract loading, registry resolution, safety and verification enforcement, persona-aware execution wrapping, and narrow engine execution integration.

This tranche implements:
- immutable deterministic persona contract schema
- deterministic persona registry for memory and disk loading
- persona safety enforcement for identity/version/capability/metadata/privacy rules
- persona verification hooks for contracts and execution requests
- persona execution adapter over engine execution runtime
- persona-aware execution integration in the engine routing path
- deterministic persona failure envelopes
- Golden/Dark/Fastlane persona bootstrap tests

This tranche does not implement:
- scena logic
- IR logic
- multi-persona orchestration
- nondeterministic persona selection or execution behavior

## 2. Persona Contract Schema

Implemented in:
- sutarti/persona/contracts.py

Behavior:
- requires `persona_id`, `persona_version`, `persona_name`, `persona_description`
- requires `capabilities`, `constraints`, `safety_rules`, `verification_rules`
- requires canonical metadata mapping
- computes deterministic `contract_hash`
- rejects malformed ids, versions, metadata, and hash mismatches
- freezes metadata and list-like contract fields for immutability after load

## 3. Persona Registry

Implemented in:
- sutarti/persona/registry.py

Behavior:
- loads persona contracts from memory and disk
- validates persona contracts before registry admission
- preserves deterministic lookup by `persona_id`
- rejects missing persona ids and contract hash mismatches fail-closed
- emits telemetry load events when telemetry runtime is present

## 4. Persona Safety Enforcement

Implemented in:
- sutarti/persona/safety.py

Behavior:
- enforces required execute capability
- enforces supported safety rules only
- enforces identity/version compatibility for execution requests
- enforces capability constraints on execution requests
- enforces metadata safety and privacy/export rules
- emits deterministic subtype error codes for contract, metadata, privacy, identity, version, and capability failures

## 5. Persona Verification Hooks

Implemented in:
- sutarti/persona/verification.py

Behavior:
- verifies contract validity and safety compliance
- verifies persona execution request structure and logical-time safety
- preserves safety failures instead of collapsing them into generic verification failures
- emits deterministic request-level verification errors

## 6. Persona Execution Adapter

Implemented in:
- sutarti/persona/execution_adapter.py

Behavior:
- wraps `ExecutorRuntime.execute(...)`
- resolves persona via registry
- enforces verification and safety before execution
- injects persona metadata into execution envelopes deterministically
- recomputes envelope id, claim hash, and signature deterministically after persona injection
- fails closed on malformed envelopes or unsafe persona execution

## 7. Engine Integration

Integrated in:
- sutarti/engine/runtime/engine.py
- sutarti/engine/runtime/state.py

Behavior:
- engine bootstrap now loads a default bootstrap persona into a persona registry
- engine state stores persona registry and persona adapter handles
- execution routes accept optional `persona_id`, `persona_version`, and `persona_metadata`
- when `persona_id` is present, execution routes flow through the persona adapter
- engine emits telemetry for `persona_execute`

## 8. Persona Failure Envelopes

Implemented in:
- sutarti/persona/errors.py

Failure envelopes provided:
- `PersonaContractError`
- `PersonaRegistryError`
- `PersonaSafetyError`
- `PersonaVerificationError`
- `PersonaExecutionError`

Behavior:
- deterministic code/message/details structure
- reproducible across repeated failing inputs
- cross-instance consistent because details derive from canonical inputs only

## 9. Tests

Implemented tests:
- tests/golden/test_sutarti_persona_bootstrap_golden.py
- tests/unit/test_sutarti_persona_bootstrap_dark.py
- tests/fastlane/test_sutarti_persona_bootstrap_fastlane.py

Golden coverage:
- deterministic persona load from memory and disk
- deterministic persona execution and engine integration
- deterministic persona safety and verification
- deterministic persona failure envelopes

Dark coverage:
- tampered persona contract
- invalid persona metadata
- unsafe persona safety rules
- invalid persona execution request
- missing persona_id

Fastlane coverage:
- minimal persona load
- minimal persona execution
- minimal persona safety check

## 10. Verification

Validation performed:
- `PYTHONPATH=/home/calum/dev/chorais pytest -q tests/golden/test_sutarti_persona_bootstrap_golden.py tests/unit/test_sutarti_persona_bootstrap_dark.py tests/fastlane/test_sutarti_persona_bootstrap_fastlane.py`
- Result: 12 passed

## 11. Determinism and Safety Notes

- persona bootstrap never performs dynamic persona selection
- default engine persona is fixed and loaded from deterministic in-memory definition
- persona execution envelope mutation is followed by deterministic claim-hash recomputation
- safety failures preserve subtype-specific deterministic error codes