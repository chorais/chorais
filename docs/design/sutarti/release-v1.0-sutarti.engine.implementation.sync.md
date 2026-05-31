# Release v1.0 sutarti.engine.implementation.sync

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.implementation.sync
Theme: implementation
Semantic Name: engine.implementation.sync
Status: Authoritative Draft (Implementation Complete)
Date: 2026-06-01
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Engine Distributed Contract
- Sutarti Communication Contract
- Sutarti Engine Registry Contract Suite
- Sutarti Engine Registry Verification Contract
- Sutarti Engine Registry Safety Enforcement Contract
- Sutarti Tool & Memory Substrate Contract
- Sutarti Tool & Memory Substrate Verification Contract
- Sutarti Tool & Memory Substrate Safety Enforcement Contract
- Sutarti Execution Contract
- Sutarti Execution Verification Contract
- Sutarti Engine Safety Enforcement Contract
- Sutarti Engine Golden/Dark/Fastlane Verification Suite
- Sutarti Engine Implementation Bootstrap
- Sutarti Engine Implementation Registry
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche implements deterministic, contract-aligned sync engine behavior on top of the bootstrap runtime structure.

This tranche implements:
- sync message construction, canonicalization, and validation
- deterministic push, pull, gossip, and event-driven flows
- snapshot, delta, ack, revocation, conflict, and checkpoint message flows
- deterministic conflict-resolution triggering and revocation propagation controls
- sync safety enforcement and verification hooks
- cross-instance sync correctness checks
- Golden, Dark, and Fastlane sync tests

This tranche does not implement:
- registry contract logic
- communication contract logic
- execution semantics

## 2. Sync Message Implementation

Implemented in:
- sutarti/engine/sync/sync_messages.py
- sutarti/engine/sync/sync_protocol.py

Message structure includes:
- mode
- message_type
- source/target
- family
- entries
- registry_id
- payload
- provenance
- timing_metadata
- metadata
- claim_hash/signature

Behavior:
- deterministic canonical projection
- deterministic entry ordering
- canonical provenance and timing metadata
- deterministic hash/signature fields per message
- fail-closed malformed message rejection

## 3. Push, Pull, Gossip, and Event-Driven Implementation

Implemented in:
- sutarti/engine/sync/sync_engine.py
- sutarti/engine/sync/sync_scheduler.py

Push:
- explicit push
- periodic push with cadence checkpoints
- threshold-triggered push

Pull:
- explicit pull
- scheduled pull with deterministic cadence enforcement

Gossip:
- bounded fanout selection
- bounded hop validation
- deterministic scheduling order

Event-driven:
- event queue
- deterministic event ordering
- duplicate-token rejection

## 4. Snapshot, Delta, Ack, Revocation, Conflict, and Checkpoint Flows

Implemented via protocol message builders and engine dispatch:
- registry_snapshot
- registry_delta
- registry_ack
- registry_revocation
- registry_conflict
- registry_checkpoint

Dispatch behavior:
- message canonicalization and integrity verification
- communication-envelope conversion, signing, verification, and transport send
- registry-hub sync application
- deterministic ack emission

## 5. Conflict Resolution Implementation

Implemented in:
- sutarti/engine/sync/sync_engine.py

Behavior:
- conflict message emitted deterministically
- resolution application delegated to registry hub contract surface
- fail-closed behavior on malformed conflict input

Resolution priority remains contract-aligned:
1. explicit revocation
2. authoritative local claim
3. latest valid signed claim
4. canonical tie-break by registry_id then claim_hash

## 6. Revocation Propagation Implementation

Implemented in:
- sutarti/engine/sync/sync_engine.py

Behavior:
- deterministic revocation envelope emission
- tombstone metadata propagation with retention metadata
- stale revocation rejection using monotonic revocation clock per family/registry_id
- no resurrection of revoked claims

## 7. Safety Enforcement Integration

Implemented in:
- sutarti/engine/sync/errors.py
- sutarti/engine/sync/sync_engine.py
- sutarti/engine/sync/sync_scheduler.py

Safety behavior:
- fail-closed deterministic checks for identity/version/metadata/integrity/sync ordering/cross-instance constraints
- safety hooks at pre and post dispatch phases
- deterministic failure-envelope emission on safety failures

## 8. Verification Hook Integration

Implemented in:
- sutarti/engine/sync/sync_engine.py

Verification behavior:
- pre and post verification hook registration and execution
- canonicalization, integrity, and message-envelope checks in dispatch path
- deterministic verification failure envelopes

## 9. Cross-Instance Sync Correctness

Implemented in:
- sutarti/engine/sync/sync_engine.py

Behavior:
- source/target consistency checks
- communication-envelope signature and freshness verification
- deterministic behavior independent of runtime instance id

## 10. Golden/Dark/Fastlane Test Surfaces

Implemented tests:
- tests/golden/test_sutarti_sync_golden.py
- tests/unit/test_sutarti_sync_dark.py
- tests/fastlane/test_sutarti_sync_fastlane.py

Golden surfaces:
- deterministic snapshot/delta construction
- deterministic conflict resolution behavior
- deterministic revocation propagation
- identical sync behavior across runtimes and instances

Dark surfaces:
- tampered delta/snapshot/revocation
- nondeterministic event ordering
- stale revocation resurrection attempts
- invalid conflict resolution
- malformed sync messages

Fastlane surfaces:
- minimal delta correctness
- minimal snapshot correctness
- minimal revocation correctness
- minimal conflict-resolution correctness

## 11. Runtime Wiring

Bootstrap integration updated in:
- sutarti/engine/runtime/engine.py

Behavior:
- sync runtime now receives registry hub and communication transport/signer/verifier dependencies

## 12. Next Implementation Tranches

This tranche defines prerequisites for:
- sutarti.engine.implementation.substrate
- sutarti.engine.implementation.execution
- sutarti.engine.implementation.safety
- sutarti.engine.implementation.verification-runtime

## 13. Verification

Validation performed:
- static diagnostics across sync implementation files
- targeted sync Golden/Dark/Fastlane test execution

Result:
- target suites pass
