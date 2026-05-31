# Release v1.0 sutarti.engine.verification.golden-dark-fastlane Contract

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.verification.golden-dark-fastlane
Theme: verification
Semantic Name: engine.verification.golden-dark-fastlane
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
- Sutarti Execution Contract
- Sutarti Execution Verification Contract
- Sutarti Engine Safety Enforcement Contract
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche defines the canonical Golden, adversarial Dark, and minimal Fastlane verification suite for Sutarti.

This tranche verifies:
- registry, substrate, communication, safety, and execution layers
- cross-instance behavior across all layers
- deterministic hashing, signatures, metadata, and envelopes
- deterministic scheduling, retries, backoff, and failure semantics
- deterministic failure envelope emission

This tranche defines verification contracts only.

This tranche does not define:
- implementation details
- execution semantics
- provider behavior
- persona, scena, or IR semantics

## 2. Golden, Dark, and Fastlane Structure

### 2.1 Golden Tier

Golden tests MUST verify:
- canonical correctness
- deterministic behavior
- cross-instance equivalence
- contract conformance

### 2.2 Dark Tier

Dark tests MUST verify and reject:
- tampering
- corruption
- privacy violations
- signature/hash mismatches
- nondeterminism
- cross-instance incompatibility
- precedence violations

### 2.3 Fastlane Tier

Fastlane tests MUST verify:
- minimal CI gating
- identity/version sanity checks
- hash/signature sanity checks
- privacy/export sanity checks
- deterministic scheduling sanity checks

## 3. Registry Layer Verification

### 3.1 Golden Registry Tests

Golden registry tests MUST include:
- identity/version correctness
- metadata canonicalization
- hashing/signatures
- privacy/export
- sync (push, pull, gossip, event-driven)
- precedence/conflict resolution
- cross-instance resolution

Golden registry tests MUST include:
- canonical registry envelopes
- deterministic sync propagation
- deterministic conflict resolution

### 3.2 Dark Registry Tests

Dark registry tests MUST include:
- hash mismatch
- signature mismatch
- privacy leak
- stale revocation
- nondeterministic sync ordering

### 3.3 Fastlane Registry Tests

Fastlane registry tests MUST include:
- identity/version/hash/signature sanity checks

### 3.4 Registry Failure Envelopes

Registry verification failures map to the registry suite envelope families, including:
- E-SUT-REG-IDENTITY
- E-SUT-REG-TYPE
- E-SUT-REG-VERSION
- E-SUT-REG-SCHEMA
- E-SUT-REG-ENVELOPE
- E-SUT-REG-METADATA
- E-SUT-REG-METADATA-ORDER
- E-SUT-REG-METADATA-TRANSIENT
- E-SUT-REG-METADATA-REQUIRED
- E-SUT-REG-HASH-MISMATCH
- E-SUT-REG-SIGNATURE-MISMATCH
- E-SUT-REG-MISSING-SIGNATURE
- E-SUT-REG-PRIVACY-LEAK
- E-SUT-REG-PRIVACY-MISSING-EXPORT
- E-SUT-REG-PRIVACY-UNAUTHORIZED
- E-SUT-REG-SYNC-NETWORK
- E-SUT-REG-SYNC-TIMEOUT
- E-SUT-REG-SYNC-DROP
- E-SUT-REG-SYNC-CONFLICT
- E-SUT-REG-SYNC-REVOCATION
- E-SUT-REG-PRECEDENCE
- E-SUT-REG-PRECEDENCE-DOWNGRADE
- E-SUT-REG-PRECEDENCE-CONFLICT
- E-SUT-REG-XI-UNRESOLVED
- E-SUT-REG-XI-VERSION
- E-SUT-REG-XI-HASH
- E-SUT-REG-XI-SIGNATURE
- E-SUT-REG-XI-COMPAT

## 4. Tool and Memory Substrate Verification

### 4.1 Golden Substrate Tests

Golden substrate tests MUST include:
- tool identity/version/metadata
- memory identity/version/metadata
- capability/access rules
- privacy/export
- hashing/signatures
- provider compatibility
- cross-instance resolution

Golden substrate tests MUST include:
- canonical tool/memory envelopes
- deterministic capability/access compatibility

### 4.2 Dark Substrate Tests

Dark substrate tests MUST include:
- tampered capability surfaces
- tampered access rules
- privacy violations
- incompatible provider claims

### 4.3 Fastlane Substrate Tests

Fastlane substrate tests MUST include:
- minimal substrate identity + hash/signature checks

### 4.4 Substrate Failure Envelopes

Substrate verification failures map to the substrate suite envelope families, including:
- E-SUT-TM-VERIFY-TOOL-IDENTITY
- E-SUT-TM-VERIFY-TOOL-VERSION
- E-SUT-TM-VERIFY-TOOL-METADATA
- E-SUT-TM-VERIFY-TOOL-METADATA-NONCANONICAL
- E-SUT-TM-VERIFY-TOOL-METADATA-MISSING
- E-SUT-TM-VERIFY-TOOL-HASH
- E-SUT-TM-VERIFY-TOOL-SIGNATURE
- E-SUT-TM-VERIFY-TOOL-TAMPER
- E-SUT-TM-VERIFY-MEMORY-IDENTITY
- E-SUT-TM-VERIFY-MEMORY-VERSION
- E-SUT-TM-VERIFY-MEMORY-METADATA
- E-SUT-TM-VERIFY-MEMORY-ACCESS
- E-SUT-TM-VERIFY-MEMORY-PRIVACY
- E-SUT-TM-VERIFY-MEMORY-HASH
- E-SUT-TM-VERIFY-MEMORY-SIGNATURE
- E-SUT-TM-VERIFY-MEMORY-TAMPER
- E-SUT-TM-VERIFY-COMPAT-PROVIDER
- E-SUT-TM-VERIFY-COMPAT-CAPABILITY
- E-SUT-TM-VERIFY-COMPAT-VERSION
- E-SUT-TM-VERIFY-COMPAT-MEMORY-PROVIDER
- E-SUT-TM-VERIFY-COMPAT-MEMORY-TYPE
- E-SUT-TM-VERIFY-COMPAT-MEMORY-PRIVACY
- E-SUT-TM-VERIFY-PRIVACY-LEAK
- E-SUT-TM-VERIFY-PRIVACY-MISSING-EXPORT
- E-SUT-TM-VERIFY-PRIVACY-UNAUTHORIZED
- E-SUT-TM-VERIFY-XI-UNRESOLVED
- E-SUT-TM-VERIFY-XI-VERSION
- E-SUT-TM-VERIFY-XI-HASH
- E-SUT-TM-VERIFY-XI-SIGNATURE
- E-SUT-TM-VERIFY-XI-COMPAT

## 5. Communication Layer Verification

### 5.1 Golden Communication Tests

Golden communication tests MUST include:
- canonical serialization
- canonical hashing/signatures
- envelope integrity
- transport equivalence
- sync protocol safety

Golden communication tests MUST include:
- identical envelopes across transports
- deterministic serialization

### 5.2 Dark Communication Tests

Dark communication tests MUST include:
- malformed envelopes
- non-canonical serialization
- transport metadata leakage

### 5.3 Fastlane Communication Tests

Fastlane communication tests MUST include:
- minimal envelope canonicalization check

### 5.4 Communication Failure Envelopes

Communication verification failures map to:
- E-SUT-SAFE-COMM-SERIALIZATION
- E-SUT-SAFE-COMM-HASH
- E-SUT-SAFE-COMM-SIGNATURE
- E-SUT-SAFE-COMM-ENVELOPE
- E-SUT-SAFE-COMM-TRANSPORT

## 6. Execution Layer Verification

### 6.1 Golden Execution Tests

Golden execution tests MUST include:
- execution graph identity/metadata
- execution envelope correctness
- deterministic scheduling
- deterministic retries/backoff
- deterministic failure envelopes
- cross-instance execution

Golden execution tests MUST include:
- identical scheduling across runtimes
- identical retry/backoff behavior
- identical failure envelopes
- deterministic lineage/provenance

### 6.2 Dark Execution Tests

Dark execution tests MUST include:
- nondeterministic scheduling
- nondeterministic retries/backoff
- tampered lineage
- mismatched remote execution claims

### 6.3 Fastlane Execution Tests

Fastlane execution tests MUST include:
- minimal scheduling + envelope determinism checks

### 6.4 Execution Failure Envelopes

Execution verification failures map to:
- E-SUT-EXEC-VERIFY-IDENTITY
- E-SUT-EXEC-VERIFY-VERSION
- E-SUT-EXEC-VERIFY-ENVELOPE
- E-SUT-EXEC-VERIFY-LINEAGE
- E-SUT-EXEC-VERIFY-TIMING
- E-SUT-EXEC-VERIFY-SCHEDULING
- E-SUT-EXEC-VERIFY-DEPENDENCY
- E-SUT-EXEC-VERIFY-RETRY
- E-SUT-EXEC-VERIFY-BACKOFF
- E-SUT-EXEC-VERIFY-FAILURE
- E-SUT-EXEC-VERIFY-PROVENANCE
- E-SUT-EXEC-VERIFY-XI-UNRESOLVED
- E-SUT-EXEC-VERIFY-XI-VERSION
- E-SUT-EXEC-VERIFY-XI-HASH
- E-SUT-EXEC-VERIFY-XI-SIGNATURE
- E-SUT-EXEC-VERIFY-XI-COMPAT
- E-SUT-EXEC-VERIFY-PRIVACY-LEAK
- E-SUT-EXEC-VERIFY-PRIVACY-MISSING-EXPORT
- E-SUT-EXEC-VERIFY-PRIVACY-UNAUTHORIZED
- E-SUT-EXEC-VERIFY-HASH
- E-SUT-EXEC-VERIFY-SIGNATURE
- E-SUT-EXEC-VERIFY-TAMPER

## 7. Global Safety Verification

### 7.1 Golden Safety Tests

Golden safety tests MUST include:
- correct enforcement of all safety rules

### 7.2 Dark Safety Tests

Dark safety tests MUST include:
- silent downgrade of safety
- silent downgrade of privacy
- incorrect precedence application
- cross-instance safety violations

### 7.3 Fastlane Safety Tests

Fastlane safety tests MUST include:
- minimal safety enforcement sanity checks

### 7.4 Global Safety Failure Envelopes

Global safety verification failures map to the safety envelope families defined by the engine safety contract, including:
- E-SUT-SAFE-IDENTITY
- E-SUT-SAFE-VERSION
- E-SUT-SAFE-INCOMPATIBLE-VERSION
- E-SUT-SAFE-METADATA
- E-SUT-SAFE-METADATA-NONCANONICAL
- E-SUT-SAFE-METADATA-MISSING
- E-SUT-SAFE-HASH-MISMATCH
- E-SUT-SAFE-SIGNATURE-MISMATCH
- E-SUT-SAFE-MISSING-SIGNATURE
- E-SUT-SAFE-TAMPER
- E-SUT-SAFE-PRIVACY-LEAK
- E-SUT-SAFE-PRIVACY-MISSING-EXPORT
- E-SUT-SAFE-PRIVACY-UNAUTHORIZED
- E-SUT-SAFE-COMM-SERIALIZATION
- E-SUT-SAFE-COMM-HASH
- E-SUT-SAFE-COMM-SIGNATURE
- E-SUT-SAFE-COMM-ENVELOPE
- E-SUT-SAFE-COMM-TRANSPORT
- E-SUT-SAFE-SYNC-NETWORK
- E-SUT-SAFE-SYNC-TIMEOUT
- E-SUT-SAFE-SYNC-DROP
- E-SUT-SAFE-SYNC-CONFLICT
- E-SUT-SAFE-SYNC-REVOCATION
- E-SUT-SAFE-PRECEDENCE
- E-SUT-SAFE-PRECEDENCE-DOWNGRADE
- E-SUT-SAFE-PRECEDENCE-CONFLICT
- E-SUT-SAFE-XI-UNRESOLVED
- E-SUT-SAFE-XI-VERSION
- E-SUT-SAFE-XI-HASH
- E-SUT-SAFE-XI-SIGNATURE
- E-SUT-SAFE-XI-COMPAT
- E-SUT-SAFE-EXEC-NONDETERMINISTIC
- E-SUT-SAFE-EXEC-RETRY
- E-SUT-SAFE-EXEC-FAILURE
- E-SUT-SAFE-EXEC-XI

## 8. Deterministic Failure Envelope Tests

### 8.1 Golden Failure Envelope Tests

Golden tests MUST verify correct failure envelope emission for each defined family.

### 8.2 Dark Failure Envelope Tests

Dark tests MUST verify incorrect or nondeterministic envelopes are rejected.

### 8.3 Fastlane Failure Envelope Tests

Fastlane tests MUST verify minimal envelope correctness.

### 8.4 Envelope Invariants

Failure envelopes MUST be:
- deterministic
- reproducible
- cross-instance consistent
- lineage-preserving

## 9. Preconditions for Implementation Bootstrap

This tranche defines prerequisites for the following future contracts:

- sutarti.engine.implementation.bootstrap
  - requires canonical Golden/Dark/Fastlane suite definitions across registry, substrate, communication, execution, and safety layers

## 10. Verification

This tranche is design complete and requires no runtime implementation to validate the contract definition itself.

Expected downstream checks when implementation begins:
- registry Golden/Dark/Fastlane conformance tests
- substrate Golden/Dark/Fastlane conformance tests
- communication Golden/Dark/Fastlane conformance tests
- execution Golden/Dark/Fastlane conformance tests
- global safety Golden/Dark/Fastlane conformance tests
- deterministic failure envelope conformance tests
