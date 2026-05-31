# Release v1.0 sutarti.engine.execution.contract-definition Contract

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.execution.contract-definition
Theme: execution
Semantic Name: engine.execution.contract-definition
Status: Authoritative Draft (Design Complete)
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Engine Distributed Contract
- Sutarti Communication Contract
- Sutarti Engine Registry Contract Suite
- Sutarti Tool & Memory Substrate Contract
- Sutarti Engine Safety Enforcement Contract
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche defines deterministic distributed execution contracts for Sutarti.

This tranche defines:
- deterministic execution semantics
- execution graph identity, metadata, and versioning
- execution envelopes, lineage, and provenance
- scheduling, retries, backoff, and failure semantics
- cross-instance execution rules
- execution privacy/export rules
- hashing, signatures, and tamper detection for execution envelopes

This tranche defines contract semantics only.

This tranche does not define:
- provider behavior
- persona, scena, or IR semantics
- transport implementation details
- registry implementation details

## 2. Execution Graph Contract

### 2.1 Execution Graph Identity

The canonical execution graph identity MUST include:
- execution_id
- execution_version
- namespace
- contract_version
- instance_id

Identity invariants:
- execution_id is stable for the lifetime of the execution graph
- namespace is immutable
- contract_version governs decoding compatibility

### 2.2 Execution Graph Metadata

Execution graph metadata MUST include:
- provenance
- ownership
- lifecycle
- visibility
- export policy
- precedence
- integrity metadata
- execution topology
- dependency metadata

### 2.3 Execution Versioning Rules

Versioning rules:
- major version incompatibility fails closed
- minor version compatibility is allowed only when canonical decoding is preserved

## 3. Execution Envelope Contract

### 3.1 Canonical Execution Envelope

The canonical execution envelope MUST include:
- envelope_id
- envelope_version
- execution_id
- step_id
- step_version
- step_metadata
- input_metadata
- output_metadata
- lineage_metadata
- safety_metadata
- timing_metadata
- retry_metadata

### 3.2 Envelope Invariants

Envelope invariants:
- envelope MUST be canonicalized before hashing/signing
- envelope MUST include lineage and provenance
- envelope MUST include deterministic timing metadata (logical time)

### 3.3 Envelope Hashing and Signature Rules

Hashing MUST use canonical envelope identity plus metadata.

Signatures MUST cover the canonical execution envelope.

## 4. Scheduling Contract

### 4.1 Scheduling Semantics

Scheduling semantics MUST be deterministic:
- deterministic scheduling
- deterministic ordering
- deterministic concurrency rules
- deterministic dependency resolution

### 4.2 Scheduling Invariants

- no nondeterministic ordering
- no nondeterministic concurrency
- no nondeterministic dependency resolution

### 4.3 Scheduling Metadata

Scheduling metadata MUST include:
- scheduling class
- scheduling priority
- scheduling constraints

## 5. Retry and Backoff Contract

### 5.1 Retry Semantics

Retry semantics MUST be deterministic:
- deterministic retry intervals
- deterministic retry limits
- deterministic retry envelopes

### 5.2 Backoff Semantics

Backoff semantics MUST be deterministic:
- deterministic backoff curves
- deterministic backoff metadata
- deterministic backoff failure envelopes

### 5.3 Retry/Backoff Invariants

- no nondeterministic retry behavior
- no nondeterministic backoff behavior

## 6. Failure Semantics Contract

### 6.1 Deterministic Failure Envelopes

Deterministic execution failures:
- E-SUT-EXEC-IDENTITY
- E-SUT-EXEC-VERSION
- E-SUT-EXEC-HASH
- E-SUT-EXEC-SIGNATURE
- E-SUT-EXEC-TAMPER
- E-SUT-EXEC-SCHEDULING
- E-SUT-EXEC-RETRY
- E-SUT-EXEC-BACKOFF
- E-SUT-EXEC-DEPENDENCY
- E-SUT-EXEC-PRIVACY
- E-SUT-EXEC-XI

### 6.2 Failure Invariants

Failures MUST be:
- deterministic
- reproducible
- provenance-preserving
- lineage-preserving

## 7. Cross-Instance Execution Contract

### 7.1 Cross-Instance Identity

Cross-instance execution identity MUST include:
- remote_instance_id
- remote_execution_id
- remote_step_id
- remote_claim_hash
- remote_signature

### 7.2 Cross-Instance Rules

Cross-instance execution MUST enforce:
- identity verification
- version compatibility
- hash verification
- signature verification
- metadata compatibility
- capability compatibility
- privacy/export compatibility

### 7.3 Cross-Instance Invariants

- remote execution MUST be verified before invocation
- remote execution MUST fail closed on mismatch

## 8. Execution Privacy and Export Contract

### 8.1 Privacy Modes

The contract defines:
- private (default)
- public
- explicit export

### 8.2 Enforcement Rules

- private executions MUST remain local
- exported executions MUST carry explicit export metadata
- remote consumers MUST NOT infer hidden fields

### 8.3 Privacy Failure Envelopes

Deterministic privacy failures:
- E-SUT-EXEC-PRIVACY-LEAK
- E-SUT-EXEC-PRIVACY-MISSING-EXPORT
- E-SUT-EXEC-PRIVACY-UNAUTHORIZED

## 9. Execution Integrity and Security Contract

### 9.1 Integrity Rules

Execution envelopes MUST be hashed canonically and signed canonically.

Tamper detection is fail-closed.

### 9.2 Signature Verification Rules

Signatures MUST verify canonical execution envelopes and MUST be rejected when missing if required.

### 9.3 Integrity Failure Envelopes

Deterministic integrity failures:
- E-SUT-EXEC-HASH-MISMATCH
- E-SUT-EXEC-SIGNATURE-MISMATCH
- E-SUT-EXEC-MISSING-SIGNATURE

## 10. Preconditions for Downstream Sutarti Tranches

This tranche defines prerequisites for the following future contracts:

- sutarti.engine.execution.verification.contract-definition
  - requires deterministic execution envelopes, lineage, provenance, scheduling, and retry/backoff metadata
- sutarti.engine.verification.golden-dark-fastlane
  - requires execution failure envelopes and canonical execution safety surfaces for Golden/Dark/Fastlane verification

## 11. Verification

This tranche is design complete and requires no runtime implementation to validate the contract definition itself.

Expected downstream checks when implementation begins:
- execution graph identity and version conformance tests
- execution envelope canonicalization tests
- scheduling determinism tests
- retry/backoff determinism tests
- failure semantics tests
- cross-instance execution tests
- privacy/export verification tests
- integrity and tamper-detection tests
