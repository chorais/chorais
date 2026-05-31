# Release v1.0 sutarti.tool-and-memory.substrate.safety.semantic-enforcement Contract

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.tool-and-memory.substrate.safety.semantic-enforcement
Theme: safety
Semantic Name: tool-and-memory.substrate.safety.semantic-enforcement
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
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche defines deterministic safety enforcement rules for the Sutarti tool and memory substrate contract.

This tranche enforces:
- identity, versioning, metadata, hashing, and signatures for tools and memory surfaces
- privacy/export rules for tools and memory surfaces
- deterministic access rules for memory surfaces
- compatibility rules between tools and providers
- compatibility rules between memory surfaces and memory providers
- cross-instance tool and memory resolution safety
- deterministic failure envelopes for all substrate safety violations

This tranche defines enforcement contracts only.

This tranche does not define:
- execution semantics
- provider behavior
- persona, scena, or IR semantics
- transport or registry implementation details
- consensus or replication internals

## 2. Enforcement Scope Across Substrate Surfaces

### 2.1 Tool Substrate Safety Enforcement

Safety enforcement MUST cover:
- identity
- versioning
- metadata
- capability surfaces
- hashing/signatures
- privacy/export
- provider compatibility
- cross-instance resolution

### 2.2 Memory Substrate Safety Enforcement

Safety enforcement MUST cover:
- identity
- versioning
- metadata
- access rules
- privacy/export
- hashing/signatures
- memory-provider compatibility
- cross-instance resolution

### 2.3 Enforcement Principles

Enforcement MUST include:
- fail-closed behavior
- deterministic safety envelopes
- cross-instance safety invariants

## 3. Tool Identity and Versioning Enforcement

### 3.1 Enforced Tool Identity Surfaces

Safety enforcement MUST validate:
- tool_id
- tool_version
- namespace
- contract_version
- instance_id

### 3.2 Enforcement Rules

Enforcement MUST:
- reject incompatible major versions
- reject unknown or unsupported versions
- reject identity mismatches
- reject missing identity fields

### 3.3 Deterministic Failure Envelopes

Tool identity/version enforcement failures map to:
- E-SUT-TM-SAFE-TOOL-IDENTITY
- E-SUT-TM-SAFE-TOOL-VERSION
- E-SUT-TM-SAFE-TOOL-INCOMPATIBLE-VERSION

## 4. Tool Metadata Safety Enforcement

### 4.1 Enforced Tool Metadata Surfaces

Safety enforcement MUST validate:
- provenance
- ownership
- lifecycle
- visibility
- export policy
- precedence
- capability descriptors

### 4.2 Enforcement Rules

Enforcement MUST:
- reject non-canonical metadata
- reject missing required metadata
- reject metadata that violates privacy/export rules
- reject transient runtime-local fields when they are not contract-bound

### 4.3 Deterministic Failure Envelopes

Tool metadata enforcement failures map to:
- E-SUT-TM-SAFE-TOOL-METADATA
- E-SUT-TM-SAFE-TOOL-METADATA-NONCANONICAL
- E-SUT-TM-SAFE-TOOL-METADATA-MISSING

## 5. Tool Hashing and Signature Enforcement

### 5.1 Enforcement Rules

Safety enforcement MUST reject:
- hash mismatches
- invalid signatures
- missing signatures when required
- replayed or stale signatures when freshness metadata is present

### 5.2 Tamper Detection Rules

Tamper detection is fail-closed.

### 5.3 Deterministic Failure Envelopes

Tool hash/signature enforcement failures map to:
- E-SUT-TM-SAFE-TOOL-HASH-MISMATCH
- E-SUT-TM-SAFE-TOOL-SIGNATURE-MISMATCH
- E-SUT-TM-SAFE-TOOL-MISSING-SIGNATURE
- E-SUT-TM-SAFE-TOOL-TAMPER

## 6. Tool Privacy and Export Enforcement

### 6.1 Enforcement Rules

Safety enforcement MUST:
- reject unauthorized export
- reject privacy leaks
- reject missing export metadata for exported tools
- reject remote visibility of private tools

### 6.2 Deterministic Failure Envelopes

Tool privacy/export enforcement failures map to:
- E-SUT-TM-SAFE-TOOL-PRIVACY-LEAK
- E-SUT-TM-SAFE-TOOL-PRIVACY-MISSING-EXPORT
- E-SUT-TM-SAFE-TOOL-PRIVACY-UNAUTHORIZED

## 7. Memory Identity and Versioning Enforcement

### 7.1 Enforced Memory Identity Surfaces

Safety enforcement MUST validate:
- memory_surface_id
- memory_surface_version
- namespace
- contract_version
- instance_id

### 7.2 Enforcement Rules

Enforcement MUST:
- reject incompatible major versions
- reject unknown or unsupported versions
- reject identity mismatches
- reject missing identity fields

### 7.3 Deterministic Failure Envelopes

Memory identity/version enforcement failures map to:
- E-SUT-TM-SAFE-MEMORY-IDENTITY
- E-SUT-TM-SAFE-MEMORY-VERSION
- E-SUT-TM-SAFE-MEMORY-INCOMPATIBLE-VERSION

## 8. Memory Metadata and Access Rule Enforcement

### 8.1 Enforced Memory Metadata Surfaces

Safety enforcement MUST validate:
- memory type
- lifecycle
- visibility
- export policy
- retention policy
- privacy class
- access rules

### 8.2 Enforcement Rules

Enforcement MUST:
- reject invalid access rules
- reject privacy violations
- reject missing required metadata
- reject cross-instance access violations

### 8.3 Deterministic Failure Envelopes

Memory metadata/access enforcement failures map to:
- E-SUT-TM-SAFE-MEMORY-METADATA
- E-SUT-TM-SAFE-MEMORY-ACCESS
- E-SUT-TM-SAFE-MEMORY-PRIVACY

## 9. Memory Hashing and Signature Enforcement

### 9.1 Enforcement Rules

Safety enforcement MUST reject:
- hash mismatches
- invalid signatures
- missing signatures
- tampered access rules

### 9.2 Deterministic Failure Envelopes

Memory hash/signature enforcement failures map to:
- E-SUT-TM-SAFE-MEMORY-HASH-MISMATCH
- E-SUT-TM-SAFE-MEMORY-SIGNATURE-MISMATCH
- E-SUT-TM-SAFE-MEMORY-MISSING-SIGNATURE
- E-SUT-TM-SAFE-MEMORY-TAMPER

## 10. Tool ↔ Provider Compatibility Enforcement

### 10.1 Enforcement Rules

Safety enforcement MUST reject:
- incompatible capabilities
- incompatible versions
- incompatible metadata

### 10.2 Deterministic Failure Envelopes

Tool/provider compatibility enforcement failures map to:
- E-SUT-TM-SAFE-COMPAT-PROVIDER
- E-SUT-TM-SAFE-COMPAT-CAPABILITY
- E-SUT-TM-SAFE-COMPAT-VERSION

## 11. Memory ↔ Provider Compatibility Enforcement

### 11.1 Enforcement Rules

Safety enforcement MUST reject:
- incompatible memory types
- incompatible access rules
- privacy violations

### 11.2 Deterministic Failure Envelopes

Memory/provider compatibility enforcement failures map to:
- E-SUT-TM-SAFE-COMPAT-MEMORY-PROVIDER
- E-SUT-TM-SAFE-COMPAT-MEMORY-TYPE
- E-SUT-TM-SAFE-COMPAT-MEMORY-PRIVACY

## 12. Cross-Instance Tool and Memory Resolution Safety Enforcement

### 12.1 Enforcement Rules

Safety enforcement MUST validate:
- identity verification
- version compatibility
- hash verification
- signature verification
- metadata compatibility
- capability compatibility for tools
- access compatibility for memory

Enforcement MUST reject:
- unresolved references
- incompatible versions
- mismatched hashes
- mismatched signatures
- incompatible metadata or capabilities

### 12.2 Deterministic Failure Envelopes

Cross-instance substrate safety failures map to:
- E-SUT-TM-SAFE-XI-UNRESOLVED
- E-SUT-TM-SAFE-XI-VERSION
- E-SUT-TM-SAFE-XI-HASH
- E-SUT-TM-SAFE-XI-SIGNATURE
- E-SUT-TM-SAFE-XI-COMPAT

## 13. Diagnostic Surfaces

Safety violations MUST be deterministic, machine-readable, and stable across runs.

Violation families MUST remain canonical and fail closed.

## 14. Preconditions for Downstream Sutarti Tranches

This tranche defines prerequisites for the following future contracts:

- sutarti.engine.safety.semantic-enforcement
  - requires substrate safety envelopes for tool and memory surfaces
- sutarti.engine.verification.golden-dark-fastlane
  - requires deterministic substrate safety failure families for enforcement validation

## 15. Verification

This tranche is design complete and requires no runtime implementation to validate the contract definition itself.

Expected downstream checks when implementation begins:
- tool enforcement tests
- memory enforcement tests
- compatibility enforcement tests
- privacy/export enforcement tests
- integrity/security enforcement tests
- cross-instance resolution enforcement tests
- deterministic failure envelope tests
