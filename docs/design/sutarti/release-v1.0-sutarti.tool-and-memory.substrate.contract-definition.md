# Release v1.0 sutarti.tool-and-memory.substrate.contract-definition Contract

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.tool-and-memory.substrate.contract-definition
Theme: substrate
Semantic Name: tool-and-memory.substrate.contract-definition
Status: Authoritative Draft (Design Complete)
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Engine Distributed Contract
- Sutarti Communication Contract
- Sutarti Engine Registry Contract Suite
- Sutarti Engine Registry Verification Contract
- Sutarti Engine Registry Safety Enforcement Contract
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche defines deterministic substrate contracts for tools and memory surfaces in Sutarti.

This tranche defines:
- tool identity, metadata, capability surfaces, and versioning
- memory surface identity, metadata, access rules, and versioning
- compatibility rules between tools, providers, and memory providers
- privacy/export rules for tools and memory surfaces
- hashing, signatures, and tamper detection for tool/memory envelopes
- deterministic invocation metadata and substrate-level safety surfaces
- cross-instance tool and memory resolution semantics

This tranche defines contract semantics only.

This tranche does not define:
- execution semantics
- provider behavior implementation
- persona, scena, or IR semantics
- transport implementation details
- registry implementation details

## 2. Tool Substrate Contract

### 2.1 Tool Identity Schema

The canonical tool identity schema MUST include:
- tool_id
- tool_version
- namespace
- contract_version
- instance_id

Identity invariants:
- tool_id is stable across instances
- namespace is immutable
- contract_version governs decoding compatibility

### 2.2 Tool Metadata

Tool metadata MUST include:
- provenance
- ownership
- lifecycle
- visibility
- export policy
- precedence
- integrity metadata
- capability descriptors
- invocation eligibility markers

### 2.3 Tool Capability Surfaces

Tool capability surfaces MUST include:
- capability_id
- capability_version
- capability_metadata
- compatibility markers for provider families

### 2.4 Tool Versioning Rules

Versioning rules:
- major version incompatibility fails closed
- minor version compatibility is allowed only when canonical decoding is preserved

### 2.5 Tool Privacy and Export Rules

Tools are private by default.

Explicit export metadata is required for distributed visibility.

### 2.6 Tool Hashing and Signature Rules

Tool hashing MUST use the canonical tool envelope composed of identity, metadata, and capability surfaces.

Tool signatures MUST cover the canonical tool envelope.

### 2.7 Tool Failure Envelopes

Deterministic tool failures:
- E-SUT-TM-TOOL-IDENTITY
- E-SUT-TM-TOOL-VERSION
- E-SUT-TM-TOOL-HASH
- E-SUT-TM-TOOL-SIGNATURE
- E-SUT-TM-TOOL-PRIVACY

## 3. Memory Substrate Contract

### 3.1 Memory Surface Identity

The canonical memory surface identity MUST include:
- memory_surface_id
- memory_surface_version
- namespace
- contract_version
- instance_id

### 3.2 Memory Metadata

Memory metadata MUST include:
- memory type (short-term, long-term, episodic, audit, distributed)
- lifecycle
- visibility
- export policy
- retention policy
- privacy class
- provenance
- integrity metadata

### 3.3 Memory Access Rules

Memory access rules MUST define:
- read eligibility
- write eligibility
- cross-instance read/write rules
- privacy constraints
- deterministic access envelopes

### 3.4 Memory Versioning Rules

Versioning rules:
- major version incompatibility fails closed
- minor version compatibility is allowed only when canonical decoding is preserved

### 3.5 Memory Privacy and Export Rules

Memory surfaces are private by default.

Explicit export metadata is required for distributed visibility.

### 3.6 Memory Hashing and Signature Rules

Memory hashing MUST use the canonical memory envelope composed of identity, metadata, and access rules.

Memory signatures MUST cover the canonical memory envelope.

### 3.7 Memory Failure Envelopes

Deterministic memory failures:
- E-SUT-TM-MEMORY-IDENTITY
- E-SUT-TM-MEMORY-VERSION
- E-SUT-TM-MEMORY-HASH
- E-SUT-TM-MEMORY-SIGNATURE
- E-SUT-TM-MEMORY-PRIVACY
- E-SUT-TM-MEMORY-ACCESS

## 4. Tool ↔ Provider Compatibility Contract

### 4.1 Compatibility Rules

Tool capability surfaces MUST match provider capability surfaces.

Provider version MUST satisfy tool capability version requirements.

Provider metadata MUST satisfy tool invocation metadata requirements.

### 4.2 Compatibility Failure Envelopes

Deterministic compatibility failures:
- E-SUT-TM-COMPAT-PROVIDER
- E-SUT-TM-COMPAT-CAPABILITY
- E-SUT-TM-COMPAT-VERSION

## 5. Memory ↔ Provider Compatibility Contract

### 5.1 Compatibility Rules

Memory provider MUST support memory type.

Memory provider MUST satisfy read/write eligibility.

Memory provider MUST satisfy privacy/export constraints.

### 5.2 Compatibility Failure Envelopes

Deterministic memory compatibility failures:
- E-SUT-TM-COMPAT-MEMORY-PROVIDER
- E-SUT-TM-COMPAT-MEMORY-TYPE
- E-SUT-TM-COMPAT-MEMORY-PRIVACY

## 6. Tool & Memory Privacy and Export Contract

### 6.1 Privacy Modes

The contract defines:
- private (default)
- public
- explicit export

### 6.2 Enforcement Rules

- private tools and memory MUST remain local
- exported tools and memory MUST carry explicit export metadata
- remote consumers MUST NOT infer hidden fields

### 6.3 Privacy Failure Envelopes

Deterministic privacy failures:
- E-SUT-TM-PRIVACY-LEAK
- E-SUT-TM-PRIVACY-MISSING-EXPORT
- E-SUT-TM-PRIVACY-UNAUTHORIZED

## 7. Tool & Memory Integrity and Security Contract

### 7.1 Hashing Rules

Hashes MUST be computed from canonical tool or memory envelopes.

### 7.2 Signature Rules

Signatures MUST verify canonical envelopes and MUST be rejected if missing when required.

### 7.3 Tamper Detection Rules

Tamper detection is fail-closed.

### 7.4 Signature Verification Rules

Verification order:
1. version compatibility
2. canonical hash
3. signature
4. replay/freshness when present

### 7.5 Integrity Failure Envelopes

Deterministic integrity failures:
- E-SUT-TM-HASH-MISMATCH
- E-SUT-TM-SIGNATURE-MISMATCH
- E-SUT-TM-MISSING-SIGNATURE

## 8. Cross-Instance Tool & Memory Resolution Contract

### 8.1 Reference Schema

Cross-instance references MUST include:
- substrate_type (tool or memory)
- substrate_id
- substrate_version
- instance_id
- claim_hash
- signature
- export_mode

### 8.2 Resolution Rules

Verification MUST cover:
- identity verification
- version compatibility
- hash verification
- signature verification
- metadata compatibility
- capability compatibility for tools
- access compatibility for memory

### 8.3 Deterministic Failure Envelopes

Deterministic cross-instance failures:
- E-SUT-TM-XI-UNRESOLVED
- E-SUT-TM-XI-VERSION
- E-SUT-TM-XI-HASH
- E-SUT-TM-XI-SIGNATURE
- E-SUT-TM-XI-COMPAT

## 9. Deterministic Invocation Metadata and Safety Surfaces

Invocation metadata MUST remain canonical and deterministic.

Substrate-level safety surfaces MUST preserve:
- identity stability
- version compatibility
- privacy constraints
- export policy
- tamper resistance
- cross-instance provenance

## 10. Preconditions for Downstream Sutarti Tranches

This tranche defines prerequisites for the following future contracts:

- sutarti.tool-and-memory.substrate.verification.contract-definition
  - requires deterministic tool and memory envelopes, compatibility metadata, and failure families
- sutarti.tool-and-memory.substrate.safety.semantic-enforcement
  - requires enforceable tool/memory identity, privacy, compatibility, integrity, and resolution rules
- sutarti.engine.safety.semantic-enforcement
  - requires substrate safety outputs to be consumable by engine-level safety enforcement without semantic drift
- sutarti.engine.execution.contract-definition
  - requires substrate identity, compatibility, and resolution semantics for execution-facing tool and memory integration

## 11. Verification

This tranche is design complete and requires no runtime implementation to validate the contract definition itself.

Expected downstream checks when implementation begins:
- tool identity and version conformance tests
- memory identity and version conformance tests
- compatibility tests between tools, providers, and memory providers
- privacy/export verification tests
- hashing and signature verification tests
- cross-instance tool and memory resolution tests
- deterministic failure envelope tests
