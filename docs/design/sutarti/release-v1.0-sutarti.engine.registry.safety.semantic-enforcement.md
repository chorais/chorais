# Release v1.0 sutarti.engine.registry.safety.semantic-enforcement Contract

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.registry.safety.semantic-enforcement
Theme: safety
Semantic Name: registry.safety.semantic-enforcement
Status: Authoritative Draft (Design Complete)
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Engine Distributed Contract
- Sutarti Communication Contract
- Sutarti Engine Registry Contract Suite
- Sutarti Engine Registry Verification Contract
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche defines deterministic safety enforcement rules for the Sutarti registry contract suite.

This tranche enforces:
- identity, versioning, metadata, hashing, and signatures for all registry families
- privacy/export behavior for all registry entries
- sync safety for push, pull, gossip, and event-driven modes
- precedence and conflict resolution safety
- cross-instance registry resolution safety
- deterministic failure envelopes for all safety violations

This tranche defines enforcement contracts only.

This tranche does not define:
- execution semantics
- provider/tool/memory behavior
- persona, scena, or IR semantics
- transport or registry implementation details
- consensus or replication internals

## 2. Enforcement Scope Across Registry Families

### 2.1 Execution Family

Safety enforcement MUST cover:
- personas
- scenas
- pipes
- pipe_chains
- workspace

### 2.2 Provider Family

Safety enforcement MUST cover:
- providers
- memory providers
- ingress providers
- governor providers

### 2.3 Infrastructure Family

Safety enforcement MUST cover:
- clusters
- safety

### 2.4 Family-Wide Enforcement Rules

For every registry type, safety enforcement MUST include:
- identity enforcement
- versioning enforcement
- metadata canonicalization enforcement
- hashing enforcement
- signature enforcement
- privacy/export enforcement
- precedence enforcement
- conflict resolution enforcement
- cross-instance resolution enforcement
- deterministic failure envelopes

## 3. Identity and Versioning Enforcement

### 3.1 Enforced Identity Surfaces

Safety enforcement MUST validate canonical identity fields defined by the registry suite:
- registry_id
- registry_type
- instance_id
- contract_version
- source

### 3.2 Enforced Version Surfaces

Safety enforcement MUST validate canonical version fields defined by the registry suite:
- registry_version
- contract_version
- schema_version
- envelope_version

### 3.3 Enforcement Rules

Enforcement MUST:
- reject incompatible major versions
- reject unknown or unsupported versions
- reject identity mismatches
- reject missing identity fields

### 3.4 Deterministic Failure Envelopes

Identity/version enforcement failures map to safety envelopes:
- E-SUT-REG-SAFE-IDENTITY
- E-SUT-REG-SAFE-VERSION
- E-SUT-REG-SAFE-INCOMPATIBLE-VERSION

## 4. Metadata Safety Enforcement

### 4.1 Enforced Metadata Surfaces

Safety enforcement MUST validate canonical metadata surfaces:
- provenance
- ownership
- lifecycle
- visibility
- precedence
- integrity
- export policy

Family-specific metadata such as governance, routing, and topology MUST also satisfy the registry suite contract.

### 4.2 Enforcement Rules

Enforcement MUST:
- reject non-canonical metadata
- reject missing required metadata
- reject metadata that violates privacy/export rules
- reject transient runtime-local fields when they are not contract-bound

### 4.3 Deterministic Failure Envelopes

Metadata enforcement failures map to safety envelopes:
- E-SUT-REG-SAFE-METADATA
- E-SUT-REG-SAFE-METADATA-NONCANONICAL
- E-SUT-REG-SAFE-METADATA-MISSING

## 5. Hashing and Signature Enforcement

### 5.1 Enforced Hashing and Signature Surfaces

Safety enforcement MUST validate canonical hashing and signature material over registry envelopes.

### 5.2 Enforcement Rules

Enforcement MUST:
- reject hash mismatches
- reject invalid signatures
- reject missing signatures when required
- reject replayed or stale signatures when freshness metadata is present

### 5.3 Tamper Detection Rules

Tamper detection is fail-closed:
- tampered identity rejects
- tampered metadata rejects
- tampered family surfaces rejects
- tampered hash or signature material rejects

### 5.4 Deterministic Failure Envelopes

Hash/signature enforcement failures map to safety envelopes:
- E-SUT-REG-SAFE-HASH-MISMATCH
- E-SUT-REG-SAFE-SIGNATURE-MISMATCH
- E-SUT-REG-SAFE-MISSING-SIGNATURE
- E-SUT-REG-SAFE-TAMPER

## 6. Privacy and Export Enforcement

### 6.1 Privacy Modes

Safety enforcement MUST validate:
- private mode (default)
- public mode
- explicit export metadata

### 6.2 Enforcement Rules

Enforcement MUST:
- reject unauthorized export
- reject privacy leaks
- reject missing export metadata for exported entries
- reject remote visibility of private entries

### 6.3 Deterministic Failure Envelopes

Privacy/export enforcement failures map to safety envelopes:
- E-SUT-REG-SAFE-PRIVACY-LEAK
- E-SUT-REG-SAFE-PRIVACY-MISSING-EXPORT
- E-SUT-REG-SAFE-PRIVACY-UNAUTHORIZED

## 7. Sync Safety Enforcement

### 7.1 Sync Modes

Safety enforcement MUST validate:
- push
- pull
- gossip
- event-driven

### 7.2 Enforcement Rules

Enforcement MUST:
- reject malformed sync messages
- reject partial updates without segmented commit authorization
- reject stale revocations
- reject conflicting updates that violate precedence rules

### 7.3 Deterministic Failure Envelopes

Sync safety failures map to safety envelopes:
- E-SUT-REG-SAFE-SYNC-NETWORK
- E-SUT-REG-SAFE-SYNC-TIMEOUT
- E-SUT-REG-SAFE-SYNC-DROP
- E-SUT-REG-SAFE-SYNC-CONFLICT
- E-SUT-REG-SAFE-SYNC-REVOCATION

## 8. Precedence and Conflict Resolution Enforcement

### 8.1 Enforced Precedence Surfaces

Safety enforcement MUST validate:
- version precedence
- metadata precedence
- capability precedence
- cluster precedence
- safety precedence
- deterministic fallback rules

### 8.2 Enforcement Rules

Enforcement MUST:
- reject silent downgrades of safety
- reject silent downgrades of privacy
- reject incorrect precedence application

### 8.3 Deterministic Failure Envelopes

Precedence/conflict enforcement failures map to safety envelopes:
- E-SUT-REG-SAFE-PRECEDENCE
- E-SUT-REG-SAFE-PRECEDENCE-DOWNGRADE
- E-SUT-REG-SAFE-PRECEDENCE-CONFLICT

## 9. Cross-Instance Resolution Safety Enforcement

### 9.1 Enforced Cross-Instance Surfaces

Safety enforcement MUST validate:
- identity verification
- version compatibility
- hash verification
- signature verification
- metadata compatibility
- capability compatibility

### 9.2 Enforcement Rules

Enforcement MUST:
- reject unresolved references
- reject incompatible versions
- reject mismatched hashes
- reject mismatched signatures
- reject incompatible metadata or capabilities

### 9.3 Deterministic Failure Envelopes

Cross-instance enforcement failures map to safety envelopes:
- E-SUT-REG-SAFE-XI-UNRESOLVED
- E-SUT-REG-SAFE-XI-VERSION
- E-SUT-REG-SAFE-XI-HASH
- E-SUT-REG-SAFE-XI-SIGNATURE
- E-SUT-REG-SAFE-XI-COMPAT

## 10. Diagnostic Surfaces

Implementation surface for future use:
- registry safety enforcement remains a contract-only surface and emits deterministic machine-readable violation envelopes when enforced by downstream runtimes

Determinism requirements:
- safety violations must be stable across runs
- safety violation families must be canonical
- failure ordering must be deterministic

## 11. Preconditions for Downstream Sutarti Tranches

This tranche defines prerequisites for the following future contracts:

- sutarti.tool-and-memory.substrate.safety.semantic-enforcement
  - requires deterministic registry safety envelopes and family-scoped enforcement rules for provider/memory/export pathways
- sutarti.engine.safety.semantic-enforcement
  - requires registry safety enforcement outputs to be consumable by the engine-level safety layer without semantic drift
- sutarti.engine.verification.golden-dark-fastlane
  - requires deterministic safety failure envelopes and canonical enforcement surfaces for Golden/Dark/Fastlane verification

## 12. Verification

This tranche is design complete and requires no runtime implementation to validate the contract definition itself.

Expected downstream checks when implementation begins:
- identity and version enforcement tests
- metadata safety tests
- hash and signature enforcement tests
- privacy/export enforcement tests
- sync safety enforcement tests
- precedence/conflict enforcement tests
- cross-instance resolution safety tests
- deterministic failure envelope tests
