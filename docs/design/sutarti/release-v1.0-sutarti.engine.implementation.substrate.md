# Release v1.0 sutarti.engine.implementation.substrate

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.implementation.substrate
Theme: implementation
Semantic Name: engine.implementation.substrate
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
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche implements deterministic, contract-aligned substrate runtime behavior for tool and memory surfaces on top of bootstrap/runtime wiring.

This tranche implements:
- substrate envelope canonicalization for tools and memories
- deterministic identity/version/metadata/privacy/export validation
- canonical hash/signature validation with fail-closed behavior
- deterministic tool runtime load/resolve/verify flows
- deterministic memory runtime load/resolve/verify flows
- compatibility checks for tool-provider and memory-provider claims
- cross-instance reference validation
- safety and verification pre/post hook execution phases
- Golden, Dark, and Fastlane substrate tests

This tranche does not implement:
- provider execution behavior
- execution semantics
- persona/scena/IR language semantics

## 2. Substrate Contract Canonicalization

Implemented in:
- sutarti/engine/substrate/contracts.py

Contract behavior includes:
- deterministic canonical mapping projection
- strict substrate type families: tool and memory
- deterministic identity and version normalization into canonical substrate envelope fields
- required metadata key enforcement (provenance, lifecycle, visibility, export_policy)
- version parsing and compatibility checks
- deterministic privacy and explicit-export validation

## 3. Integrity and Signature Validation

Implemented in:
- sutarti/engine/substrate/contracts.py

Integrity behavior:
- canonical hash derived from deterministic projection excluding claim_hash/signature
- signature-required policy based on visibility mode and cross-instance scope
- fail-closed hash mismatch rejection
- fail-closed signature missing/mismatch rejection when required

## 4. Tool Runtime Implementation

Implemented in:
- sutarti/engine/substrate/tool_runtime.py

Behavior:
- deterministic load canonicalization and identity matching
- deterministic resolve path with privacy, hash/signature, version, capability, metadata, provider, and cross-instance checks
- invocation eligibility surface
- explicit verify surface for tool payload validation
- pre/post safety hooks
- pre/post verification hooks

## 5. Memory Runtime Implementation

Implemented in:
- sutarti/engine/substrate/memory_runtime.py

Behavior:
- deterministic load canonicalization and identity matching
- deterministic resolve path with privacy, hash/signature, version, access-mode, metadata, provider, and cross-instance checks
- read/write eligibility surfaces
- explicit verify surface for memory payload validation
- pre/post safety hooks
- pre/post verification hooks

## 6. Compatibility Implementation

Implemented in:
- sutarti/engine/substrate/compatibility.py

Behavior:
- tool-provider compatibility on version, capability coverage, and optional provider metadata alignment
- memory-provider compatibility on version, access capability, and privacy alignment
- deterministic compatibility error envelope emission

## 7. Error Envelope Family

Implemented in:
- sutarti/engine/substrate/errors.py

Behavior:
- deterministic FailureEnvelope model with code/message/details
- SubstrateContractError as fail-closed contract error base
- explicit compatibility/safety/verification error families

## 8. Runtime Wiring

Updated in:
- sutarti/engine/runtime/engine.py
- sutarti/engine/substrate/__init__.py
- sutarti/engine/substrate/substrate_state.py

Behavior:
- substrate runtime bootstrap now receives shared compatibility checker
- tool and memory runtimes initialized with local instance identity and registry hub context
- substrate runtime surface now exports communication signer/verifier/transport references
- substrate state expanded to include cross-instance, safety, and verification state partitions

## 9. Golden/Dark/Fastlane Test Surfaces

Implemented tests:
- tests/golden/test_sutarti_substrate_golden.py
- tests/unit/test_sutarti_substrate_dark.py
- tests/fastlane/test_sutarti_substrate_fastlane.py

Golden surfaces:
- deterministic tool/memory canonical behavior across runtimes
- deterministic provider compatibility pass path
- deterministic cross-instance reference validation pass path
- deterministic hook execution order

Dark surfaces:
- tampered hash rejection
- privacy unauthorized remote access rejection
- incompatible provider claim rejection
- cross-instance reference mismatch rejection
- missing required metadata rejection
- disallowed memory access rejection
- explicit-export contract violation rejection

Fastlane surfaces:
- minimal tool resolve correctness
- minimal memory resolve correctness
- minimal eligibility correctness
- minimal provider compatibility correctness
- minimal verify path correctness

## 10. Verification

Validation performed:
- static diagnostics across substrate implementation and tests
- targeted substrate Golden/Dark/Fastlane pytest execution

Result:
- target suites pass (17 passed)

## 11. Next Implementation Tranches

This tranche defines prerequisites for:
- sutarti.engine.implementation.execution
- sutarti.engine.implementation.safety
- sutarti.engine.implementation.verification-runtime
