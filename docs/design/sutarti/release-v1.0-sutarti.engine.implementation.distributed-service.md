# Release v1.0 sutarti.engine.implementation.distributed-service

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.implementation.distributed-service
Theme: implementation
Semantic Name: engine.implementation.distributed-service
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
- Sutarti Engine Implementation Local Service
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche implements a deterministic distributed service API facade over the integrated Sutarti engine runtime.

This tranche implements:
- deterministic distributed API methods
- canonical remote request/response envelope handling
- deterministic cross-instance routing via integrated engine APIs
- deterministic distributed lifecycle management
- remote-only safety and export/privacy enforcement
- distributed verification orchestration
- deterministic distributed failure envelopes
- Golden, Dark, and Fastlane distributed-service tests

This tranche does not implement:
- reimplementation of local-service logic
- direct bypass of integrated engine cross-instance routes

## 2. Distributed Service API

Implemented in:
- sutarti/engine/distributed_service/service.py

Exposed deterministic API methods:
- start
- stop
- status
- reload
- receive_remote_envelope
- send_remote_envelope
- remote_registry_sync
- remote_execution
- remote_substrate_access

Behavior:
- deterministic API surface
- fail-closed lifecycle and routing checks
- integrated engine usage only (no subsystem bypass)

## 3. Remote Request/Response Envelope Handling

Implemented in:
- sutarti/engine/distributed_service/service.py

Behavior:
- canonical request envelope verification using communication verifier
- signer identity enforcement for distributed client requests
- remote policy enforcement: exported + public/explicit_export + remote transport
- canonical response envelope construction + signing
- canonical metadata propagation (request_id, operation, source_instance)
- canonical timing propagation using logical_time and deterministic replay counter increment

## 4. Deterministic Cross-Instance Routing

Implemented in:
- sutarti/engine/distributed_service/service.py

Routing behavior:
- remote_registry_sync routes through engine.route_cross_instance("remote_registry_sync", ...)
- remote_execution routes through engine.route_cross_instance("remote_execution_envelope", ...)
- remote_substrate_access routes through engine.route_cross_instance("remote_substrate_access", ...)
- receive_remote_envelope dispatches deterministic operation envelopes including remote_communication_envelope
- send_remote_envelope emits deterministic canonical remote envelopes via RemoteTransport

Routing guarantees:
- deterministic route operation
- fail-closed malformed input rejection
- canonicalized response payloads (no non-canonical runtime object leakage)

## 5. Distributed Lifecycle Management

Implemented in:
- sutarti/engine/distributed_service/service.py

Behavior:
- start bootstraps integrated engine deterministically
- stop transitions deterministic service state
- status returns deterministic lifecycle and binding snapshot
- reload performs deterministic stop/reset/start cycle

## 6. Distributed Safety Enforcement

Implemented in:
- sutarti/engine/distributed_service/service.py
- sutarti/engine/distributed_service/errors.py

Safety checks include:
- remote-only transport kind enforcement
- exported and public/explicit_export request visibility requirements
- version checks on request envelope
- logical_time safety checks
- cross-instance identity separation checks (remote instance must differ from local)
- per-call pre/post safety hook orchestration

## 7. Distributed Verification Orchestration

Implemented in:
- sutarti/engine/distributed_service/service.py

Behavior:
- per-call pre/post verification hook orchestration
- canonical request envelope verification
- canonical response envelope verification
- fail-closed deterministic verification errors

## 8. Deterministic Failure Envelopes

Implemented in:
- sutarti/engine/distributed_service/errors.py

Deterministic error families:
- DistributedServiceError
- DistributedServiceLifecycleError
- DistributedServiceSafetyError
- DistributedServiceVerificationError
- DistributedServiceRoutingError

Failure categories covered:
- malformed request
- routing failure
- safety failure
- verification failure
- cross-instance route contract violations

## 9. Package Exports

Implemented in:
- sutarti/engine/distributed_service/__init__.py
- sutarti/engine/__init__.py

Behavior:
- distributed service and error families exported from distributed_service package
- DistributedEngineService exported at sutarti.engine package surface

## 10. Golden/Dark/Fastlane Tests

Implemented tests:
- tests/golden/test_sutarti_distributed_service_golden.py
- tests/unit/test_sutarti_distributed_service_dark.py
- tests/fastlane/test_sutarti_distributed_service_fastlane.py

Golden coverage:
- deterministic distributed API behavior
- deterministic cross-instance envelope routing
- deterministic lifecycle
- deterministic remote execution + substrate access behavior
- deterministic distributed safety/verification orchestration

Dark coverage:
- tampered request signatures
- tampered metadata privacy/export
- missing signatures
- unknown remote operation routing
- missing safety hooks
- missing verification hooks
- cross-instance identity mismatch

Fastlane coverage:
- minimal lifecycle check
- minimal remote registry sync routing check
- minimal envelope/safety canonicalization check

## 11. Verification

Validation performed:
- static diagnostics on distributed-service runtime and tests
- targeted distributed-service Golden/Dark/Fastlane execution

Result:
- 15 passed

## 12. Next Tranches

This tranche provides deterministic distributed service foundations for:
- broader multi-node orchestration policies
- distributed observability and governance hardening
- transport adapter expansion beyond in-process deterministic remote transport
