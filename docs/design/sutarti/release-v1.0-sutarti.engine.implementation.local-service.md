# Release v1.0 sutarti.engine.implementation.local-service

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.implementation.local-service
Theme: implementation
Semantic Name: engine.implementation.local-service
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
- Sutarti Engine Implementation Integration
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche implements a deterministic local service API facade over the integrated Sutarti engine runtime.

This tranche implements:
- deterministic local API methods
- canonical request/response envelope handling
- deterministic routing into execution/registry/sync/substrate surfaces
- deterministic local lifecycle management
- local-only safety and privacy enforcement
- local verification orchestration
- deterministic local failure envelopes
- Golden, Dark, and Fastlane local-service tests

This tranche does not implement:
- distributed networking
- subsystem logic reimplementation

## 2. Local Service API

Implemented in:
- sutarti/engine/local_service/service.py

Exposed deterministic API methods:
- start
- stop
- status
- reload
- execute_step
- resolve_registry
- run_sync_cycle
- invoke_tool
- read_memory
- write_memory

Behavior:
- deterministic API surface
- fail-closed lifecycle and routing checks
- integrated engine usage only (no bypass)

## 3. Request/Response Envelope Handling

Implemented in:
- sutarti/engine/local_service/service.py

Behavior:
- canonical request envelope verification using communication verifier
- signer identity enforcement for local client requests
- canonical response envelope construction + signing
- canonical metadata propagation (request_id, operation, source_instance)
- canonical timing propagation using logical_time and deterministic replay counter increment

## 4. Deterministic Routing Into Subsystems

Implemented in:
- sutarti/engine/local_service/service.py

Routing behavior:
- execution requests route to integrated engine execution surface
- registry resolution routes through integrated engine registry route
- sync cycle routes through registry_to_sync or sync_to_registry
- tool invocation routes through substrate tool runtime resolve
- memory read/write routes through substrate memory runtime resolve

Routing guarantees:
- deterministic route operation
- fail-closed malformed input rejection
- canonicalized response payloads (no non-canonical runtime object leakage)

## 5. Local Lifecycle Management

Implemented in:
- sutarti/engine/local_service/service.py

Behavior:
- start bootstraps integrated engine deterministically
- stop transitions deterministic service state
- status returns deterministic lifecycle snapshot
- reload performs deterministic stop/reset/start cycle

## 6. Local Safety Enforcement

Implemented in:
- sutarti/engine/local_service/service.py
- sutarti/engine/local_service/errors.py

Safety checks include:
- local-only transport kind enforcement (local)
- private, non-exported envelope visibility requirement
- version checks on request envelope
- logical_time safety checks
- per-call pre/post safety hook orchestration

## 7. Local Verification Orchestration

Implemented in:
- sutarti/engine/local_service/service.py

Behavior:
- per-call pre/post verification hook orchestration
- canonical request envelope verification
- canonical response envelope verification
- fail-closed deterministic verification errors

## 8. Deterministic Failure Envelopes

Implemented in:
- sutarti/engine/local_service/errors.py

Deterministic error families:
- LocalServiceError
- LocalServiceLifecycleError
- LocalServiceSafetyError
- LocalServiceVerificationError
- LocalServiceRoutingError

Failure categories covered:
- malformed request
- routing failure
- safety failure
- verification failure
- execution/registry/sync/substrate routed failure

## 9. Package Exports

Implemented in:
- sutarti/engine/local_service/__init__.py
- sutarti/engine/__init__.py

Behavior:
- local service and error families exported from local_service package
- LocalEngineService exported at sutarti.engine package surface

## 10. Golden/Dark/Fastlane Tests

Implemented tests:
- tests/golden/test_sutarti_local_service_golden.py
- tests/unit/test_sutarti_local_service_dark.py
- tests/fastlane/test_sutarti_local_service_fastlane.py

Golden coverage:
- deterministic local API behavior
- deterministic routing
- deterministic envelope handling
- deterministic lifecycle
- deterministic safety/verification orchestration

Dark coverage:
- tampered request signatures
- tampered metadata privacy/export
- missing signatures
- malformed routing inputs
- missing safety hooks
- missing verification hooks

Fastlane coverage:
- minimal lifecycle check
- minimal routing check
- minimal envelope/safety canonicalization check

## 11. Verification

Validation performed:
- static diagnostics on local-service runtime and tests
- targeted local-service Golden/Dark/Fastlane execution

Result:
- 14 passed

## 12. Next Tranches

This tranche provides local deterministic API foundations for:
- sutarti.engine.implementation.distributed-service
- additional service-level observability and policy hardening tranches
