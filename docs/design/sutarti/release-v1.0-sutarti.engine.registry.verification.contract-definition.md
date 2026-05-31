# Release v1.0 sutarti.engine.registry.verification.contract-definition Contract

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.registry.verification.contract-definition
Theme: verification
Semantic Name: registry.verification.contract-definition
Status: Authoritative Draft (Design Complete)
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Engine Distributed Contract
- Sutarti Communication Contract
- Sutarti Engine Registry Contract Suite
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche defines deterministic verification rules for the Sutarti registry contract suite.

This tranche verifies:
- identity and versioning across all registry families
- metadata canonicalization across all registry families
- hashing and signature correctness for registry envelopes
- privacy/export behavior for registry entries
- sync behavior for registry data
- precedence and conflict resolution behavior
- cross-instance registry resolution behavior
- Golden, Dark, and Fastlane verification surfaces

This tranche defines verification contracts only.

This tranche does not define:
- execution semantics
- provider/tool/memory behavior
- persona, scena, or IR semantics
- transport implementation details
- registry implementation details

## 2. Verification Scope Across Registry Families

### 2.1 Execution Family

Verification MUST cover:
- personas
- scenas
- pipes
- pipe_chains
- workspace

### 2.2 Provider Family

Verification MUST cover:
- providers
- memory providers
- ingress providers
- governor providers

### 2.3 Infrastructure Family

Verification MUST cover:
- clusters
- safety

### 2.4 Family-Wide Verification Rules

For every registry type, verification MUST include:
- identity conformance
- versioning conformance
- metadata canonicalization
- hashing correctness
- signature correctness where required
- privacy/export correctness
- precedence and conflict resolution correctness
- cross-instance resolution correctness
- deterministic failure envelopes

## 3. Identity and Versioning Verification

### 3.1 Identity Surfaces

Verification MUST cover the canonical identity fields defined by the registry suite:
- registry_id
- registry_type
- instance_id
- contract_version
- source

### 3.2 Version Surfaces

Verification MUST cover the canonical version fields defined by the registry suite:
- registry_version
- contract_version
- schema_version
- envelope_version

### 3.3 Golden Verification Surface

Golden verification MUST include:
- valid identity surfaces for each registry type
- valid version combinations that satisfy compatibility rules

### 3.4 Dark Verification Surface

Dark verification MUST include:
- missing identity fields
- mismatched registry_type
- incompatible versions
- unknown versions that must fail closed

### 3.5 Fastlane Verification Surface

Fastlane verification MUST include minimal identity + version sanity checks for one representative entry in each registry family.

### 3.6 Verification Assertions

Verification MUST assert:
- identity invariants from the registry suite are preserved
- major version incompatibility fails closed
- minor compatibility is only accepted when canonical decoding is preserved

### 3.7 Deterministic Failure Envelopes

Identity/version verification failures map to registry suite envelopes including:
- E-SUT-REG-IDENTITY
- E-SUT-REG-TYPE
- E-SUT-REG-VERSION
- E-SUT-REG-SCHEMA
- E-SUT-REG-ENVELOPE

## 4. Metadata Canonicalization Verification

### 4.1 Metadata Surfaces

Verification MUST cover common registry metadata:
- provenance
- ownership
- lifecycle
- visibility
- precedence
- integrity
- export policy

Verification MUST also cover family-specific metadata such as:
- governance
- routing
- topology

### 4.2 Golden Verification Surface

Golden verification MUST include:
- canonical lexical ordering of metadata maps
- absence of optional metadata preserved as absence
- exclusion of runtime-local transient values

### 4.3 Dark Verification Surface

Dark verification MUST include:
- non-canonical ordering
- injected transient fields
- missing required metadata

### 4.4 Fastlane Verification Surface

Fastlane verification MUST include a minimal canonicalization check per family.

### 4.5 Verification Assertions

Verification MUST ensure:
- canonicalization is deterministic across runtimes
- equivalent logical entries produce identical canonical metadata projections

### 4.6 Deterministic Failure Envelopes

Metadata canonicalization failures map to registry suite envelopes including:
- E-SUT-REG-METADATA
- E-SUT-REG-METADATA-ORDER
- E-SUT-REG-METADATA-TRANSIENT
- E-SUT-REG-METADATA-REQUIRED

## 5. Hashing and Signature Verification

### 5.1 Hashing Rules

Verification MUST cover hashing of canonical registry envelopes composed from identity, metadata, and family surfaces.

### 5.2 Signature Rules

Verification MUST cover signature generation and verification over canonical hash material where signatures are required by the registry contract.

### 5.3 Golden Verification Surface

Golden verification MUST include:
- same logical entry hashed in different runtimes -> identical hash
- valid signatures verify successfully

### 5.4 Dark Verification Surface

Dark verification MUST include:
- tampered identity
- tampered metadata
- tampered family surfaces
- hash mismatch
- invalid signature
- missing signature when required

### 5.5 Fastlane Verification Surface

Fastlane verification MUST include minimal hash + signature equivalence checks for one representative entry per registry family.

### 5.6 Verification Assertions

Verification MUST enforce:
- tamper detection is fail-closed
- signature verification order is:
  1. version compatibility
  2. canonical hash
  3. signature
  4. replay/freshness when present

### 5.7 Deterministic Failure Envelopes

Hash/signature verification failures map to registry suite envelopes including:
- E-SUT-REG-HASH-MISMATCH
- E-SUT-REG-SIGNATURE-MISMATCH
- E-SUT-REG-MISSING-SIGNATURE

## 6. Privacy and Export Verification

### 6.1 Privacy Modes

Verification MUST cover:
- private mode (default)
- public mode
- explicit export

### 6.2 Golden Verification Surface

Golden verification MUST include:
- private entries remain local
- exported entries propagate only as allowed by export policy
- visibility derived correctly from privacy mode + export metadata

### 6.3 Dark Verification Surface

Dark verification MUST include:
- privacy leak (private entry exported)
- missing export metadata for exported entries
- unauthorized export

### 6.4 Fastlane Verification Surface

Fastlane verification MUST include a minimal privacy/export check per family.

### 6.5 Verification Assertions

Verification MUST assert:
- remote consumers cannot infer hidden fields from absent metadata

### 6.6 Deterministic Failure Envelopes

Privacy/export verification failures map to registry suite envelopes including:
- E-SUT-REG-PRIVACY-LEAK
- E-SUT-REG-PRIVACY-MISSING-EXPORT
- E-SUT-REG-PRIVACY-UNAUTHORIZED

## 7. Sync Verification

### 7.1 Sync Modes

Verification MUST cover:
- push
- pull
- gossip
- event-driven

### 7.2 Sync Message Types

Verification MUST cover registry sync message families:
- snapshot
- delta
- ack
- revocation
- conflict
- checkpoint

### 7.3 Golden Verification Surface

Golden verification MUST include:
- correct propagation of registry entries
- correct propagation of revocations
- correct application of deltas and checkpoints

### 7.4 Dark Verification Surface

Dark verification MUST include:
- network failures
- timeouts
- dropped messages
- conflicting updates
- stale revocations
- partial updates with invalid fragments

### 7.5 Fastlane Verification Surface

Fastlane verification MUST include a minimal sync propagation test per mode.

### 7.6 Verification Assertions

Verification MUST assert conflict resolution precedence is respected:
1. explicit revocation
2. authoritative local claim
3. latest valid signed claim
4. canonical tie-break (registry_id, claim_hash)

### 7.7 Deterministic Failure Envelopes

Sync verification failures map to registry suite envelopes including:
- E-SUT-REG-SYNC-NETWORK
- E-SUT-REG-SYNC-TIMEOUT
- E-SUT-REG-SYNC-DROP
- E-SUT-REG-SYNC-CONFLICT
- E-SUT-REG-SYNC-REVOCATION

## 8. Precedence and Conflict Resolution Verification

### 8.1 Precedence Rules

Verification MUST cover:
- version precedence
- metadata precedence
- capability precedence
- cluster precedence
- safety precedence
- deterministic fallback rules

### 8.2 Golden Verification Surface

Golden verification MUST include:
- newer compatible versions outrank older ones when allowed
- explicit authoritative metadata outranks inferred metadata
- stricter safety rules outrank weaker ones

### 8.3 Dark Verification Surface

Dark verification MUST include:
- silent downgrade of safety
- silent downgrade of privacy
- incorrect precedence application

### 8.4 Fastlane Verification Surface

Fastlane verification MUST include a minimal precedence check per family.

### 8.5 Verification Assertions

Verification MUST assert:
- fallback never silently downgrades privacy, integrity, or version checks
- precedence behavior matches the registry suite contract

### 8.6 Deterministic Failure Envelopes

Precedence/conflict verification failures map to registry suite envelopes including:
- E-SUT-REG-PRECEDENCE
- E-SUT-REG-CONFLICT
- E-SUT-REG-FALLBACK

## 9. Cross-Instance Registry Resolution Verification

### 9.1 Reference Schema

Verification MUST cover the canonical cross-instance reference schema:
- registry_type
- registry_id
- registry_version
- instance_id
- claim_hash
- signature
- export_mode

### 9.2 Resolution Rules

Verification MUST cover identity, version, hash, signature, and compatibility checks.

### 9.3 Golden Verification Surface

Golden verification MUST include:
- successful cross-instance resolution for each registry family

### 9.4 Dark Verification Surface

Dark verification MUST include:
- unresolved references
- version incompatibility
- hash mismatch
- signature mismatch
- compatibility failure

### 9.5 Fastlane Verification Surface

Fastlane verification MUST include a minimal cross-instance resolution check per family.

### 9.6 Verification Assertions

Verification MUST assert deterministic cross-instance failure envelopes:
- E-SUT-REG-XI-UNRESOLVED
- E-SUT-REG-XI-VERSION
- E-SUT-REG-XI-HASH
- E-SUT-REG-XI-SIGNATURE
- E-SUT-REG-XI-COMPAT

## 10. Golden, Dark, and Fastlane Surfaces

### 10.1 Golden Surface

The Golden surface verifies positive, contract-conforming registry behavior across families, instances, and runtimes.

### 10.2 Dark Surface

The Dark surface verifies tamper, mismatch, downgrade, and policy-violation behavior.

### 10.3 Fastlane Surface

The Fastlane surface verifies a minimal but complete contract acceptance path for CI gating.

## 11. Preconditions for Downstream Sutarti Tranches

This tranche defines prerequisites for the following future contracts:

- sutarti.engine.safety.semantic-enforcement
  - requires deterministic registry verification envelopes, stable failure families, and canonical audit digests
- sutarti.engine.verification.golden-dark-fastlane
  - requires this registry verification contract as the authoritative definition of registry Golden/Dark/Fastlane checks

## 12. Verification

This tranche is design complete and requires no runtime implementation to validate the contract definition itself.

Expected downstream checks when implementation begins:
- identity and version conformance tests
- metadata canonicalization tests
- hash and signature verification tests
- privacy/export verification tests
- sync verification tests
- precedence/conflict verification tests
- cross-instance resolution verification tests
- deterministic failure envelope tests
