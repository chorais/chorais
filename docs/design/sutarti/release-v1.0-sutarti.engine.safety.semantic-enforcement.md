# Release v1.0 sutarti.engine.safety.semantic-enforcement Contract

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.safety.semantic-enforcement
Theme: safety
Semantic Name: engine.safety.semantic-enforcement
Status: Authoritative Draft (Design Complete)
Date: 2026-05-31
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
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche defines global deterministic safety enforcement rules across all Sutarti subsystems.

This tranche enforces:
- registry safety
- tool and memory substrate safety
- communication safety
- distributed execution safety
- cross-instance safety
- privacy, integrity, and determinism
- tamper detection and fail-closed behavior

This tranche defines enforcement contracts only.

This tranche does not define:
- execution semantics
- provider behavior
- persona, scena, or IR semantics
- transport or registry implementation details
- consensus or replication internals

## 2. Global Safety Enforcement Scope

### 2.1 Registry Layer Safety

Global safety MUST enforce registry invariants over:
- identity
- versioning
- metadata
- hashing
- signatures
- privacy/export
- sync safety
- precedence and conflict resolution
- cross-instance resolution

### 2.2 Tool and Memory Substrate Safety

Global safety MUST enforce substrate invariants over:
- identity
- versioning
- metadata
- capability/access rules
- privacy/export
- hashing/signatures
- provider compatibility
- cross-instance resolution

### 2.3 Communication Layer Safety

Global safety MUST enforce communication invariants over:
- canonical serialization
- hashing/signatures
- envelope integrity
- transport equivalence
- sync protocol safety

### 2.4 Distributed Execution Layer Safety

Global safety MUST enforce distributed execution invariants over:
- deterministic scheduling
- deterministic retries
- deterministic failure envelopes
- cross-instance execution safety

### 2.5 Global Safety Principles

Safety enforcement MUST be:
- deterministic
- cross-instance consistent
- fail-closed
- privacy-preserving
- tamper-resistant

## 3. Global Identity and Versioning Safety Enforcement

### 3.1 Enforcement Rules

Safety enforcement MUST validate identity correctness and version compatibility across all Sutarti surfaces.

Safety enforcement MUST reject:
- incompatible major versions
- unknown or unsupported versions
- identity mismatches
- missing identity fields

### 3.2 Deterministic Failure Envelopes

Global identity/version failures map to:
- E-SUT-SAFE-IDENTITY
- E-SUT-SAFE-VERSION
- E-SUT-SAFE-INCOMPATIBLE-VERSION

## 4. Global Metadata Safety Enforcement

### 4.1 Enforcement Rules

Safety enforcement MUST validate:
- canonical ordering of metadata
- exclusion of transient runtime-local fields
- presence of required metadata
- absence of forbidden metadata

Safety enforcement MUST reject:
- non-canonical metadata
- missing required metadata
- metadata that violates privacy/export rules

### 4.2 Deterministic Failure Envelopes

Global metadata failures map to:
- E-SUT-SAFE-METADATA
- E-SUT-SAFE-METADATA-NONCANONICAL
- E-SUT-SAFE-METADATA-MISSING

## 5. Global Hashing and Signature Safety Enforcement

### 5.1 Enforcement Rules

Safety enforcement MUST validate canonical hashing, signature verification, and tamper detection across all Sutarti surfaces.

Safety enforcement MUST reject:
- hash mismatches
- invalid signatures
- missing signatures when required
- replayed or stale signatures

### 5.2 Deterministic Failure Envelopes

Global hashing/signature failures map to:
- E-SUT-SAFE-HASH-MISMATCH
- E-SUT-SAFE-SIGNATURE-MISMATCH
- E-SUT-SAFE-MISSING-SIGNATURE
- E-SUT-SAFE-TAMPER

## 6. Global Privacy and Export Safety Enforcement

### 6.1 Enforcement Rules

Safety enforcement MUST validate:
- private mode (default)
- public mode
- explicit export metadata

Safety enforcement MUST reject:
- unauthorized export
- privacy leaks
- missing export metadata
- remote visibility of private entries

### 6.2 Deterministic Failure Envelopes

Global privacy/export failures map to:
- E-SUT-SAFE-PRIVACY-LEAK
- E-SUT-SAFE-PRIVACY-MISSING-EXPORT
- E-SUT-SAFE-PRIVACY-UNAUTHORIZED

## 7. Registry Safety Enforcement

### 7.1 Enforcement Rules

Registry safety enforcement MUST validate:
- identity, versioning, metadata, hashing, signatures
- privacy/export
- sync safety
- precedence and conflict resolution
- cross-instance resolution

Registry safety enforcement MUST reject:
- registry violations that would bypass the registry safety contract

### 7.2 Deterministic Failure Envelopes

Registry safety failures MUST map to the registry safety envelope families defined by the registry safety contract, including:
- E-SUT-REG-SAFE-IDENTITY
- E-SUT-REG-SAFE-VERSION
- E-SUT-REG-SAFE-INCOMPATIBLE-VERSION
- E-SUT-REG-SAFE-METADATA
- E-SUT-REG-SAFE-METADATA-NONCANONICAL
- E-SUT-REG-SAFE-METADATA-MISSING
- E-SUT-REG-SAFE-HASH-MISMATCH
- E-SUT-REG-SAFE-SIGNATURE-MISMATCH
- E-SUT-REG-SAFE-MISSING-SIGNATURE
- E-SUT-REG-SAFE-TAMPER
- E-SUT-REG-SAFE-PRIVACY-LEAK
- E-SUT-REG-SAFE-PRIVACY-MISSING-EXPORT
- E-SUT-REG-SAFE-PRIVACY-UNAUTHORIZED
- E-SUT-REG-SAFE-SYNC-NETWORK
- E-SUT-REG-SAFE-SYNC-TIMEOUT
- E-SUT-REG-SAFE-SYNC-DROP
- E-SUT-REG-SAFE-SYNC-CONFLICT
- E-SUT-REG-SAFE-SYNC-REVOCATION
- E-SUT-REG-SAFE-PRECEDENCE
- E-SUT-REG-SAFE-PRECEDENCE-DOWNGRADE
- E-SUT-REG-SAFE-PRECEDENCE-CONFLICT
- E-SUT-REG-SAFE-XI-UNRESOLVED
- E-SUT-REG-SAFE-XI-VERSION
- E-SUT-REG-SAFE-XI-HASH
- E-SUT-REG-SAFE-XI-SIGNATURE
- E-SUT-REG-SAFE-XI-COMPAT

## 8. Tool and Memory Substrate Safety Enforcement

### 8.1 Enforcement Rules

Safety enforcement MUST validate:
- tool and memory identity, versioning, metadata, hashing, signatures
- capability/access rules
- privacy/export
- provider compatibility
- cross-instance resolution

Safety enforcement MUST reject substrate violations that bypass the substrate safety contract.

### 8.2 Deterministic Failure Envelopes

Tool and memory substrate safety failures MUST map to the substrate safety envelope families defined by the substrate safety contract, including:
- E-SUT-TM-SAFE-TOOL-IDENTITY
- E-SUT-TM-SAFE-TOOL-VERSION
- E-SUT-TM-SAFE-TOOL-INCOMPATIBLE-VERSION
- E-SUT-TM-SAFE-TOOL-METADATA
- E-SUT-TM-SAFE-TOOL-METADATA-NONCANONICAL
- E-SUT-TM-SAFE-TOOL-METADATA-MISSING
- E-SUT-TM-SAFE-TOOL-HASH-MISMATCH
- E-SUT-TM-SAFE-TOOL-SIGNATURE-MISMATCH
- E-SUT-TM-SAFE-TOOL-MISSING-SIGNATURE
- E-SUT-TM-SAFE-TOOL-TAMPER
- E-SUT-TM-SAFE-TOOL-PRIVACY-LEAK
- E-SUT-TM-SAFE-TOOL-PRIVACY-MISSING-EXPORT
- E-SUT-TM-SAFE-TOOL-PRIVACY-UNAUTHORIZED
- E-SUT-TM-SAFE-MEMORY-IDENTITY
- E-SUT-TM-SAFE-MEMORY-VERSION
- E-SUT-TM-SAFE-MEMORY-INCOMPATIBLE-VERSION
- E-SUT-TM-SAFE-MEMORY-METADATA
- E-SUT-TM-SAFE-MEMORY-ACCESS
- E-SUT-TM-SAFE-MEMORY-PRIVACY
- E-SUT-TM-SAFE-MEMORY-HASH-MISMATCH
- E-SUT-TM-SAFE-MEMORY-SIGNATURE-MISMATCH
- E-SUT-TM-SAFE-MEMORY-MISSING-SIGNATURE
- E-SUT-TM-SAFE-MEMORY-TAMPER
- E-SUT-TM-SAFE-COMPAT-PROVIDER
- E-SUT-TM-SAFE-COMPAT-CAPABILITY
- E-SUT-TM-SAFE-COMPAT-VERSION
- E-SUT-TM-SAFE-COMPAT-MEMORY-PROVIDER
- E-SUT-TM-SAFE-COMPAT-MEMORY-TYPE
- E-SUT-TM-SAFE-COMPAT-MEMORY-PRIVACY
- E-SUT-TM-SAFE-XI-UNRESOLVED
- E-SUT-TM-SAFE-XI-VERSION
- E-SUT-TM-SAFE-XI-HASH
- E-SUT-TM-SAFE-XI-SIGNATURE
- E-SUT-TM-SAFE-XI-COMPAT

## 9. Communication Safety Enforcement

### 9.1 Enforcement Rules

Safety enforcement MUST validate:
- canonical serialization
- canonical hashing/signatures
- envelope integrity
- transport equivalence
- sync protocol safety

Safety enforcement MUST reject:
- malformed envelopes
- non-canonical serialization
- transport-specific metadata leakage
- inconsistent timestamps or ordering
- invalid sync messages

### 9.2 Deterministic Failure Envelopes

Communication safety failures map to:
- E-SUT-SAFE-COMM-SERIALIZATION
- E-SUT-SAFE-COMM-HASH
- E-SUT-SAFE-COMM-SIGNATURE
- E-SUT-SAFE-COMM-ENVELOPE
- E-SUT-SAFE-COMM-TRANSPORT

## 10. Sync Safety Enforcement

### 10.1 Enforcement Rules

Safety enforcement MUST validate:
- push safety
- pull safety
- gossip safety
- event-driven safety

Safety enforcement MUST reject:
- malformed sync messages
- partial updates without segmented commit authorization
- stale revocations
- conflicting updates that violate precedence rules

### 10.2 Deterministic Failure Envelopes

Sync safety failures map to:
- E-SUT-SAFE-SYNC-NETWORK
- E-SUT-SAFE-SYNC-TIMEOUT
- E-SUT-SAFE-SYNC-DROP
- E-SUT-SAFE-SYNC-CONFLICT
- E-SUT-SAFE-SYNC-REVOCATION

## 11. Precedence and Conflict Resolution Safety Enforcement

### 11.1 Enforcement Rules

Safety enforcement MUST validate:
- version precedence
- metadata precedence
- capability precedence
- cluster precedence
- safety precedence
- deterministic fallback rules

Safety enforcement MUST reject:
- silent downgrades of safety
- silent downgrades of privacy
- incorrect precedence application

### 11.2 Deterministic Failure Envelopes

Precedence/conflict failures map to:
- E-SUT-SAFE-PRECEDENCE
- E-SUT-SAFE-PRECEDENCE-DOWNGRADE
- E-SUT-SAFE-PRECEDENCE-CONFLICT

## 12. Cross-Instance Safety Enforcement

### 12.1 Enforcement Rules

Safety enforcement MUST validate:
- identity verification
- version compatibility
- hash verification
- signature verification
- metadata compatibility
- capability compatibility
- access compatibility

Safety enforcement MUST reject:
- unresolved references
- incompatible versions
- mismatched hashes
- mismatched signatures
- incompatible metadata or capabilities

### 12.2 Deterministic Failure Envelopes

Cross-instance failures map to:
- E-SUT-SAFE-XI-UNRESOLVED
- E-SUT-SAFE-XI-VERSION
- E-SUT-SAFE-XI-HASH
- E-SUT-SAFE-XI-SIGNATURE
- E-SUT-SAFE-XI-COMPAT

## 13. Distributed Execution Safety Enforcement

### 13.1 Enforcement Rules

Safety enforcement MUST validate:
- deterministic scheduling
- deterministic retries
- deterministic backoff
- deterministic failure envelopes
- cross-instance execution safety

Safety enforcement MUST reject:
- nondeterministic execution paths
- nondeterministic retry behavior
- nondeterministic failure envelopes
- unsafe cross-instance execution

### 13.2 Deterministic Failure Envelopes

Distributed execution safety failures map to:
- E-SUT-SAFE-EXEC-NONDETERMINISTIC
- E-SUT-SAFE-EXEC-RETRY
- E-SUT-SAFE-EXEC-FAILURE
- E-SUT-SAFE-EXEC-XI

## 14. Global Diagnostic Surfaces

All safety violations MUST be deterministic, machine-readable, and stable across runs.

Safety envelopes MUST remain canonical and fail closed.

## 15. Preconditions for Downstream Sutarti Tranches

This tranche defines prerequisites for the following future contracts:

- sutarti.engine.execution.contract-definition
  - requires deterministic safety envelopes for distributed execution, retries, and cross-instance safety gates
- sutarti.engine.verification.golden-dark-fastlane
  - requires deterministic engine-wide safety failure families and canonical enforcement surfaces for Golden/Dark/Fastlane verification

## 16. Verification

This tranche is design complete and requires no runtime implementation to validate the contract definition itself.

Expected downstream checks when implementation begins:
- registry safety enforcement tests
- substrate safety enforcement tests
- communication safety enforcement tests
- sync safety enforcement tests
- precedence safety enforcement tests
- cross-instance safety enforcement tests
- distributed execution safety enforcement tests
- deterministic failure envelope tests
