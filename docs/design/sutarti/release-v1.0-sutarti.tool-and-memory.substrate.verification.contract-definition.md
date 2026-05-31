# Release v1.0 sutarti.tool-and-memory.substrate.verification.contract-definition Contract

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.tool-and-memory.substrate.verification.contract-definition
Theme: verification
Semantic Name: tool-and-memory.substrate.verification.contract-definition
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
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche defines deterministic verification rules for the Sutarti tool and memory substrate contract.

This tranche verifies:
- tool identity, versioning, metadata, hashing, and signatures
- memory identity, metadata, access rules, hashing, and signatures
- privacy/export correctness for tools and memory surfaces
- compatibility between tools and providers
- compatibility between memory surfaces and memory providers
- deterministic substrate-level safety surfaces
- cross-instance tool and memory resolution
- Golden, Dark, and Fastlane verification surfaces

This tranche defines verification contracts only.

This tranche does not define:
- execution semantics
- provider behavior
- persona, scena, or IR semantics
- transport implementation details
- registry implementation details

## 2. Tool Verification

### 2.1 Tool Identity and Versioning Verification

Verification MUST cover:
- tool_id
- tool_version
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
- E-SUT-TM-VERIFY-TOOL-IDENTITY
- E-SUT-TM-VERIFY-TOOL-VERSION

### 2.2 Tool Metadata Canonicalization Verification

Verification MUST cover:
- provenance
- ownership
- lifecycle
- visibility
- export policy
- precedence
- capability descriptors

Golden verification MUST include:
- canonical lexical ordering
- absence of optional metadata preserved
- exclusion of transient fields

Dark verification MUST include:
- non-canonical ordering
- injected transient fields
- missing required metadata

Fastlane verification MUST include a minimal canonicalization check.

Failure envelopes:
- E-SUT-TM-VERIFY-TOOL-METADATA
- E-SUT-TM-VERIFY-TOOL-METADATA-NONCANONICAL
- E-SUT-TM-VERIFY-TOOL-METADATA-MISSING

### 2.3 Tool Hashing and Signature Verification

Verification MUST cover canonical hashing, signature verification, and tamper detection for tool envelopes.

Golden verification MUST include:
- identical hashes across runtimes
- valid signatures verify

Dark verification MUST include:
- tampered identity
- tampered metadata
- tampered capability surfaces
- hash mismatch
- invalid signature
- missing signature when required

Fastlane verification MUST include minimal hash + signature equivalence.

Failure envelopes:
- E-SUT-TM-VERIFY-TOOL-HASH
- E-SUT-TM-VERIFY-TOOL-SIGNATURE
- E-SUT-TM-VERIFY-TOOL-TAMPER

## 3. Memory Verification

### 3.1 Memory Identity and Versioning Verification

Verification MUST cover:
- memory_surface_id
- memory_surface_version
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

Fastlane verification MUST include minimal identity + version sanity checks.

Failure envelopes:
- E-SUT-TM-VERIFY-MEMORY-IDENTITY
- E-SUT-TM-VERIFY-MEMORY-VERSION

### 3.2 Memory Metadata and Access Rule Verification

Verification MUST cover:
- memory type
- lifecycle
- visibility
- export policy
- retention policy
- privacy class
- access rules (read/write eligibility)

Golden verification MUST include:
- canonical metadata
- valid access rules

Dark verification MUST include:
- invalid access rules
- privacy violations
- missing required metadata

Fastlane verification MUST include minimal metadata + access rule checks.

Failure envelopes:
- E-SUT-TM-VERIFY-MEMORY-METADATA
- E-SUT-TM-VERIFY-MEMORY-ACCESS
- E-SUT-TM-VERIFY-MEMORY-PRIVACY

### 3.3 Memory Hashing and Signature Verification

Verification MUST cover canonical hashing, signature verification, and tamper detection for memory envelopes.

Golden verification MUST include:
- identical hashes across runtimes
- valid signatures verify

Dark verification MUST include:
- tampered identity
- tampered metadata
- tampered access rules
- hash mismatch
- invalid signature
- missing signature

Fastlane verification MUST include minimal hash + signature equivalence.

Failure envelopes:
- E-SUT-TM-VERIFY-MEMORY-HASH
- E-SUT-TM-VERIFY-MEMORY-SIGNATURE
- E-SUT-TM-VERIFY-MEMORY-TAMPER

## 4. Compatibility Verification

### 4.1 Tool ↔ Provider Compatibility Verification

Verification MUST cover:
- capability compatibility
- version compatibility
- metadata compatibility

Golden verification MUST include valid tool/provider compatibility.

Dark verification MUST include incompatible capabilities, versions, and metadata.

Fastlane verification MUST include a minimal compatibility check.

Failure envelopes:
- E-SUT-TM-VERIFY-COMPAT-PROVIDER
- E-SUT-TM-VERIFY-COMPAT-CAPABILITY
- E-SUT-TM-VERIFY-COMPAT-VERSION

### 4.2 Memory ↔ Provider Compatibility Verification

Verification MUST cover:
- memory type compatibility
- read/write eligibility
- privacy/export compatibility

Golden verification MUST include valid memory/provider compatibility.

Dark verification MUST include incompatible memory type, incompatible access rules, and privacy violations.

Fastlane verification MUST include a minimal compatibility check.

Failure envelopes:
- E-SUT-TM-VERIFY-COMPAT-MEMORY-PROVIDER
- E-SUT-TM-VERIFY-COMPAT-MEMORY-TYPE
- E-SUT-TM-VERIFY-COMPAT-MEMORY-PRIVACY

## 5. Privacy and Export Verification

### 5.1 Privacy Modes

Verification MUST cover:
- private mode
- public mode
- explicit export

### 5.2 Verification Rules

Golden verification MUST include:
- private entries remain local
- exported entries propagate correctly

Dark verification MUST include:
- privacy leaks
- missing export metadata
- unauthorized export

Fastlane verification MUST include a minimal privacy/export check.

Verification MUST assert:
- private/local surfaces do not leak hidden fields

Failure envelopes:
- E-SUT-TM-VERIFY-PRIVACY-LEAK
- E-SUT-TM-VERIFY-PRIVACY-MISSING-EXPORT
- E-SUT-TM-VERIFY-PRIVACY-UNAUTHORIZED

## 6. Integrity and Security Verification

### 6.1 Verification Rules

Verification MUST cover hashing, signature verification, and tamper detection for both tool and memory envelopes.

Verification MUST enforce:
- canonical hashing
- signature verification
- fail-closed tamper detection

### 6.2 Failure Envelope Mapping

Integrity/security verification failures map to the tool and memory failure envelopes listed above.

## 7. Cross-Instance Resolution Verification

### 7.1 Reference Schema

Cross-instance references MUST include:
- substrate_type (tool or memory)
- substrate_id
- substrate_version
- instance_id
- claim_hash
- signature
- export_mode

### 7.2 Resolution Rules

Verification MUST cover:
- identity verification
- version compatibility
- hash verification
- signature verification
- metadata compatibility
- capability compatibility for tools
- access compatibility for memory

Golden verification MUST include successful cross-instance resolution.

Dark verification MUST include unresolved references, version incompatibility, hash mismatch, signature mismatch, and compatibility failure.

Fastlane verification MUST include a minimal cross-instance resolution check.

Failure envelopes:
- E-SUT-TM-VERIFY-XI-UNRESOLVED
- E-SUT-TM-VERIFY-XI-VERSION
- E-SUT-TM-VERIFY-XI-HASH
- E-SUT-TM-VERIFY-XI-SIGNATURE
- E-SUT-TM-VERIFY-XI-COMPAT

## 8. Golden, Dark, and Fastlane Surfaces

### 8.1 Golden Surface

The Golden surface verifies positive, contract-conforming tool and memory substrate behavior across runtimes and instances.

### 8.2 Dark Surface

The Dark surface verifies tamper, mismatch, leak, downgrade, and compatibility failure behavior.

### 8.3 Fastlane Surface

The Fastlane surface verifies the minimum contract acceptance path necessary for CI gating.

## 9. Preconditions for Downstream Sutarti Tranches

This tranche defines prerequisites for the following future contracts:

- sutarti.tool-and-memory.substrate.safety.semantic-enforcement
  - requires deterministic substrate verification envelopes, compatibility checks, and canonical failure families
- sutarti.engine.safety.semantic-enforcement
  - requires substrate verification outputs to be consumable by engine-level safety enforcement without semantic drift
- sutarti.engine.verification.golden-dark-fastlane
  - requires this substrate verification contract as the authoritative definition of tool/memory Golden/Dark/Fastlane checks

## 10. Verification

This tranche is design complete and requires no runtime implementation to validate the contract definition itself.

Expected downstream checks when implementation begins:
- tool identity and version conformance tests
- memory identity and version conformance tests
- metadata canonicalization tests
- hash and signature verification tests
- compatibility verification tests
- privacy/export verification tests
- cross-instance resolution verification tests
- deterministic failure envelope tests
