# Release v1.0 sutarti.engine.implementation.integration

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.implementation.integration
Theme: implementation
Semantic Name: engine.implementation.integration
Status: Authoritative Draft (Implementation Complete)
Date: 2026-06-01
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Engine Distributed Contract
- Sutarti Communication Contract
- Sutarti Engine Registry Contract Suite
- Sutarti Tool & Memory Substrate Contract
- Sutarti Execution Contract
- Sutarti Engine Safety Enforcement Contract
- Sutarti Engine Verification Contracts
- Sutarti Engine Golden/Dark/Fastlane Verification Suite
- Sutarti Engine Implementation Bootstrap
- Sutarti Engine Implementation Registry
- Sutarti Engine Implementation Communication
- Sutarti Engine Implementation Sync
- Sutarti Engine Implementation Substrate
- Sutarti Engine Implementation Execution
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche integrates existing deterministic subsystems into a single deterministic Sutarti engine runtime orchestrator.

This tranche implements:
- deterministic lifecycle orchestration (init -> load -> verify -> ready)
- deterministic subsystem wiring through public interfaces
- deterministic cross-subsystem routing
- deterministic cross-instance routing
- global safety orchestration
- global verification orchestration
- deterministic engine-level failure envelopes
- Golden, Dark, and Fastlane integration tests

This tranche does not implement:
- subsystem internal logic reimplementation
- provider behavior
- persona/scena/IR semantics

## 2. Lifecycle Implementation

Implemented in:
- sutarti/engine/runtime/engine.py
- sutarti/engine/runtime/state.py

Lifecycle phases:
- init_engine
- load_registry
- load_communication
- load_sync
- load_substrate
- load_execution
- verify_engine
- ready

Behavior:
- deterministic load ordering aligned with subsystem dependency graph
- fail-closed lifecycle transition checks
- deterministic lifecycle history and logical lifecycle clock
- safety and verification orchestration on each subsystem load/verify operation

## 3. Subsystem Wiring

Implemented in:
- sutarti/engine/runtime/engine.py

Wired subsystems:
- registry hub
- communication runtime
- sync runtime
- substrate runtime
- execution runtime

Behavior:
- public interfaces only
- deterministic wiring verification of required surfaces
- deterministic route table construction
- deterministic metadata flow via canonical envelopes and hook contexts

## 4. Cross-Subsystem Routing

Implemented in:
- sutarti/engine/runtime/engine.py

Deterministic route surfaces:
- registry_to_sync
- sync_to_registry
- sync_to_communication
- communication_to_sync
- execution_to_substrate
- execution_to_registry
- execution_to_communication
- substrate_to_registry
- substrate_to_communication

Behavior:
- deterministic route dispatch map
- canonical communication envelope wrapping where applicable
- fail-closed malformed route payload rejection
- global safety and verification orchestration around each routed operation

## 5. Cross-Instance Routing

Implemented in:
- sutarti/engine/runtime/engine.py

Deterministic cross-instance route surfaces:
- remote_registry_sync
- remote_execution_envelope
- remote_substrate_access
- remote_communication_envelope

Cross-instance checks:
- remote identity validation
- remote version validation
- hash/signature validation (via subsystem verifiers)
- metadata/capability/privacy/export validation (via execution/substrate/communication surfaces)
- fail-closed deterministic mismatch envelopes

## 6. Global Safety Enforcement

Implemented in:
- sutarti/engine/runtime/engine.py
- sutarti/engine/runtime/errors.py

Behavior:
- global + subsystem safety hook orchestration at pre and post phases
- deterministic fail-closed safety errors
- deterministic logical_time safety checks
- enforcement wrapped around lifecycle load/verify and routing calls

## 7. Global Verification Orchestration

Implemented in:
- sutarti/engine/runtime/engine.py
- sutarti/engine/runtime/errors.py

Behavior:
- global + subsystem pre/post verification hooks
- deterministic verification failure envelopes
- canonical envelope verification in communication and routing surfaces
- deterministic cross-instance verification routing

## 8. Deterministic Engine-Level Failure Envelopes

Implemented in:
- sutarti/engine/runtime/errors.py

Families:
- EngineContractError
- EngineBootstrapError
- EngineLifecycleError
- EngineRoutingError
- EngineSafetyError
- EngineVerificationError
- EngineCrossInstanceError

Each family emits deterministic FailureEnvelope code/message/details.

## 9. Golden/Dark/Fastlane Integration Tests

Implemented tests:
- tests/golden/test_sutarti_integration_golden.py
- tests/unit/test_sutarti_integration_dark.py
- tests/fastlane/test_sutarti_integration_fastlane.py

Golden coverage:
- deterministic lifecycle
- deterministic subsystem wiring
- deterministic routing
- deterministic cross-instance routing
- deterministic safety/verification orchestration

Dark coverage:
- tampered subsystem metadata
- tampered communication envelope
- unknown/nondeterministic route
- missing safety hooks
- missing verification hooks
- cross-instance mismatch

Fastlane coverage:
- minimal lifecycle check
- minimal routing check
- minimal safety/verification check

## 10. Verification

Validation performed:
- static diagnostics on changed runtime and integration test files
- targeted integration Golden/Dark/Fastlane pytest run

Result:
- 14 passed

## 11. Next Tranches

This tranche provides integrated deterministic runtime foundations for:
- sutarti.engine.implementation.safety
- sutarti.engine.implementation.verification-runtime
