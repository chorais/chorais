# Release v1.0 sutarti.engine.implementation.execution

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.implementation.execution
Theme: implementation
Semantic Name: engine.implementation.execution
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
- Sutarti Engine Implementation Communication
- Sutarti Engine Implementation Sync
- Sutarti Engine Implementation Substrate
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche implements deterministic, contract-aligned Sutarti execution runtime behavior using the bootstrap execution skeleton.

This tranche implements:
- deterministic scheduling and dependency resolution
- deterministic retry and backoff policies
- canonical deterministic execution envelope construction and verification
- deterministic lineage and provenance chains
- cross-instance execution claim verification
- execution safety and verification pre/post hooks
- deterministic failure envelope families
- Golden, Dark, and Fastlane execution tests

This tranche does not implement:
- provider behavior
- persona/scena/IR semantics

## 2. Deterministic Scheduling and Dependency Resolution

Implemented in:
- sutarti/engine/execution/scheduler.py

Behavior:
- canonical step normalization (identity/version/priority/dependencies)
- deterministic topological ordering with stable tie-breakers
- deterministic batch planning under max_concurrency
- fail-closed rejection for unknown dependencies, cycles, and nondeterministic concurrency flags

## 3. Deterministic Retry and Backoff

Implemented in:
- sutarti/engine/execution/retry.py
- sutarti/engine/execution/backoff.py

Behavior:
- deterministic retry decisioning by attempt index and retryable error codes
- deterministic retry envelope generation
- deterministic backoff curves (none, linear, exponential)
- explicit rejection of jitter and unsupported curves

## 4. Canonical Execution Envelope Builder

Implemented in:
- sutarti/engine/execution/envelope_builder.py

Envelope fields include:
- envelope_id
- envelope_version
- execution_id
- step_id
- step_version
- input_metadata
- output_metadata
- lineage_metadata
- safety_metadata
- timing_metadata
- retry_metadata
- payload
- metadata/visibility
- instance_id
- contract_version/source
- claim_hash/signature

Behavior:
- canonicalized projection before hashing/signing
- deterministic envelope_id derivation from canonical hash
- fail-closed malformed envelope rejection
- fail-closed hash/signature mismatch rejection

## 5. Deterministic Lineage and Provenance

Implemented in:
- sutarti/engine/execution/lineage.py

Behavior:
- deterministic lineage records per ordered step
- deterministic parent/child lineage edges from dependencies
- deterministic provenance metadata
- deterministic chain hash
- fail-closed tampered or missing lineage metadata rejection

## 6. Cross-Instance Execution Correctness

Implemented in:
- sutarti/engine/execution/executor.py

Behavior:
- remote identity, version, envelope hash/signature checks
- remote capability compatibility checks
- remote metadata compatibility checks
- remote privacy/export compatibility checks
- deterministic fail-closed cross-instance mismatch envelopes

## 7. Execution Safety and Verification Hooks

Implemented in:
- sutarti/engine/execution/executor.py

Behavior:
- pre/post safety hook registration and execution
- pre/post verification hook registration and execution
- deterministic fail-closed rejection on hook violations

## 8. Deterministic Failure Envelopes

Implemented in:
- sutarti/engine/execution/errors.py

Failure envelope families include deterministic codes/messages/details for:
- identity mismatches
- version mismatches
- hash/signature mismatches
- scheduling nondeterminism
- retry/backoff nondeterminism
- lineage/provenance mismatches
- cross-instance mismatches
- privacy/export violations

## 9. Layer Integration

Integrated in:
- sutarti/engine/execution/executor.py
- sutarti/engine/runtime/engine.py

Behavior:
- execution runtime integrates registry/substrate dependency resolution surfaces
- execution runtime receives communication signer/verifier and sync runtime references through bootstrap wiring
- deterministic dependency projections are instance-agnostic for cross-instance identical execution envelopes

## 10. Golden/Dark/Fastlane Test Surfaces

Implemented tests:
- tests/golden/test_sutarti_execution_golden.py
- tests/unit/test_sutarti_execution_dark.py
- tests/fastlane/test_sutarti_execution_fastlane.py

Golden surfaces:
- deterministic scheduling/dependency behavior
- deterministic retry/backoff behavior
- deterministic envelope and lineage behavior
- identical execution behavior across runtimes and instances
- safety/verification hook phase behavior

Dark surfaces:
- tampered lineage rejection
- tampered hash/signature rejection
- nondeterministic scheduling rejection
- nondeterministic retry/backoff rejection
- cross-instance mismatch rejection
- malformed envelope rejection

Fastlane surfaces:
- minimal scheduling determinism check
- minimal retry/backoff determinism check
- minimal envelope canonicalization check
- minimal lineage correctness check

## 11. Verification

Validation performed:
- static diagnostics across execution runtime files and tests
- targeted execution Golden/Dark/Fastlane pytest execution

Result:
- target suites pass (16 passed)

## 12. Next Implementation Tranches

This tranche defines prerequisites for:
- sutarti.engine.implementation.safety
- sutarti.engine.implementation.verification-runtime
