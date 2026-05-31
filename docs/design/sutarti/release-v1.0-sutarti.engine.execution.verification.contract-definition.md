# Release v1.0 sutarti.engine.execution.verification.contract-definition Contract

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.execution.verification.contract-definition
Theme: verification
Semantic Name: engine.execution.verification.contract-definition
Status: Authoritative Draft (Design Complete)
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Engine Distributed Contract
- Sutarti Communication Contract
- Sutarti Engine Registry Contract Suite
- Sutarti Tool & Memory Substrate Contract
- Sutarti Engine Safety Enforcement Contract
- Sutarti Execution Contract
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche defines deterministic verification rules for the Sutarti execution contract.

This tranche verifies:
- execution graph identity, metadata, and versioning
- execution envelopes, lineage, and provenance
- scheduling, ordering, and concurrency rules
- retry and backoff semantics
- deterministic failure envelopes
- cross-instance execution correctness
- execution privacy/export correctness
- hashing, signatures, and tamper detection for execution envelopes
- Golden, Dark, and Fastlane verification surfaces

This tranche defines verification contracts only.

This tranche does not define:
- execution semantics
- provider behavior
- persona, scena, or IR semantics
- transport implementation details
- registry implementation details

## 2. Execution Graph Verification

### 2.1 Execution Graph Identity and Versioning Verification

Verification MUST cover:
- execution_id
- execution_version
- namespace
- contract_version
- instance_id

Golden verification MUST include:
- valid identity surfaces
- valid version combinations

Dark verification MUST include:
- missing identity fields
- mismatched namespace
- incompatible versions
- unknown versions that must fail closed

Fastlane verification MUST include minimal identity + version sanity checks.

Verification MUST assert:
- identity invariants are preserved
- major version incompatibility fails closed
- minor compatibility is accepted only when canonical decoding is preserved

Failure envelopes:
- E-SUT-EXEC-VERIFY-IDENTITY
- E-SUT-EXEC-VERIFY-VERSION

## 3. Execution Envelope Verification

### 3.1 Envelope Surfaces

Verification MUST cover:
- envelope_id
- envelope_version
- step_id
- step_version
- step_metadata
- input_metadata
- output_metadata
- lineage_metadata
- safety_metadata
- timing_metadata
- retry_metadata

### 3.2 Golden Verification Surface

Golden verification MUST include:
- canonical envelope construction
- deterministic lineage
- deterministic timing metadata (logical time)

### 3.3 Dark Verification Surface

Dark verification MUST include:
- tampered lineage
- missing metadata
- nondeterministic timing metadata

### 3.4 Fastlane Verification Surface

Fastlane verification MUST include a minimal envelope canonicalization check.

### 3.5 Verification Assertions

Verification MUST assert:
- envelope is canonicalized before hashing/signing
- envelope includes lineage and provenance
- envelope includes deterministic timing metadata

Failure envelopes:
- E-SUT-EXEC-VERIFY-ENVELOPE
- E-SUT-EXEC-VERIFY-LINEAGE
- E-SUT-EXEC-VERIFY-TIMING

## 4. Scheduling Verification

### 4.1 Scheduling Rules

Verification MUST cover:
- deterministic scheduling
- deterministic ordering
- deterministic concurrency rules
- deterministic dependency resolution

### 4.2 Golden Verification Surface

Golden verification MUST include:
- identical scheduling results across runtimes
- identical dependency resolution across runtimes

### 4.3 Dark Verification Surface

Dark verification MUST include:
- nondeterministic ordering
- nondeterministic concurrency
- nondeterministic dependency resolution

### 4.4 Fastlane Verification Surface

Fastlane verification MUST include a minimal scheduling determinism check.

Failure envelopes:
- E-SUT-EXEC-VERIFY-SCHEDULING
- E-SUT-EXEC-VERIFY-DEPENDENCY

## 5. Retry and Backoff Verification

### 5.1 Retry and Backoff Rules

Verification MUST cover:
- deterministic retry intervals
- deterministic retry limits
- deterministic retry envelopes
- deterministic backoff curves
- deterministic backoff metadata

### 5.2 Golden Verification Surface

Golden verification MUST include:
- identical retry/backoff behavior across runtimes

### 5.3 Dark Verification Surface

Dark verification MUST include:
- nondeterministic retry intervals
- nondeterministic backoff curves
- missing retry/backoff metadata

### 5.4 Fastlane Verification Surface

Fastlane verification MUST include a minimal retry/backoff determinism check.

Failure envelopes:
- E-SUT-EXEC-VERIFY-RETRY
- E-SUT-EXEC-VERIFY-BACKOFF

## 6. Failure Semantics Verification

### 6.1 Failure Rules

Verification MUST cover deterministic failure envelopes, failure metadata, provenance, and lineage.

### 6.2 Golden Verification Surface

Golden verification MUST include identical failure envelopes across runtimes.

### 6.3 Dark Verification Surface

Dark verification MUST include:
- nondeterministic failure envelopes
- missing provenance
- missing lineage

### 6.4 Fastlane Verification Surface

Fastlane verification MUST include a minimal failure determinism check.

Failure envelopes:
- E-SUT-EXEC-VERIFY-FAILURE
- E-SUT-EXEC-VERIFY-PROVENANCE

## 7. Cross-Instance Execution Verification

### 7.1 Cross-Instance Rules

Verification MUST cover:
- remote identity verification
- remote version compatibility
- remote hash verification
- remote signature verification
- remote metadata compatibility
- remote capability compatibility
- remote privacy/export compatibility

### 7.2 Golden Verification Surface

Golden verification MUST include successful cross-instance execution resolution.

### 7.3 Dark Verification Surface

Dark verification MUST include:
- unresolved remote execution
- incompatible versions
- mismatched hashes
- mismatched signatures
- incompatible metadata or capabilities

### 7.4 Fastlane Verification Surface

Fastlane verification MUST include a minimal cross-instance execution check.

Failure envelopes:
- E-SUT-EXEC-VERIFY-XI-UNRESOLVED
- E-SUT-EXEC-VERIFY-XI-VERSION
- E-SUT-EXEC-VERIFY-XI-HASH
- E-SUT-EXEC-VERIFY-XI-SIGNATURE
- E-SUT-EXEC-VERIFY-XI-COMPAT

## 8. Execution Privacy and Export Verification

### 8.1 Privacy Rules

Verification MUST cover:
- private mode
- public mode
- explicit export

### 8.2 Golden Verification Surface

Golden verification MUST include:
- private executions remain local
- exported executions propagate correctly

### 8.3 Dark Verification Surface

Dark verification MUST include:
- privacy leaks
- missing export metadata
- unauthorized export

### 8.4 Fastlane Verification Surface

Fastlane verification MUST include a minimal privacy/export check.

Failure envelopes:
- E-SUT-EXEC-VERIFY-PRIVACY-LEAK
- E-SUT-EXEC-VERIFY-PRIVACY-MISSING-EXPORT
- E-SUT-EXEC-VERIFY-PRIVACY-UNAUTHORIZED

## 9. Execution Integrity and Security Verification

### 9.1 Integrity Rules

Verification MUST cover canonical hashing, signature verification, and tamper detection for execution envelopes.

### 9.2 Golden Verification Surface

Golden verification MUST include:
- identical hashes across runtimes
- valid signatures verify

### 9.3 Dark Verification Surface

Dark verification MUST include:
- tampered identity
- tampered metadata
- tampered lineage
- hash mismatch
- invalid signature
- missing signature

### 9.4 Fastlane Verification Surface

Fastlane verification MUST include a minimal hash + signature equivalence check.

Failure envelopes:
- E-SUT-EXEC-VERIFY-HASH
- E-SUT-EXEC-VERIFY-SIGNATURE
- E-SUT-EXEC-VERIFY-TAMPER

## 10. Golden, Dark, and Fastlane Surfaces

### 10.1 Golden Surface

The Golden surface verifies positive, contract-conforming execution behavior across runtimes and instances.

### 10.2 Dark Surface

The Dark surface verifies tamper, mismatch, nondeterminism, and leak behavior.

### 10.3 Fastlane Surface

The Fastlane surface verifies the minimum contract acceptance path necessary for CI gating.

## 11. Preconditions for Downstream Sutarti Tranches

This tranche defines prerequisites for the following future contracts:

- sutarti.engine.verification.golden-dark-fastlane
  - requires deterministic execution verification envelopes and canonical execution failure families

## 12. Verification

This tranche is design complete and requires no runtime implementation to validate the contract definition itself.

Expected downstream checks when implementation begins:
- execution graph identity and version conformance tests
- execution envelope canonicalization tests
- scheduling determinism tests
- retry/backoff determinism tests
- failure semantics tests
- cross-instance execution verification tests
- privacy/export verification tests
- integrity and tamper-detection tests
