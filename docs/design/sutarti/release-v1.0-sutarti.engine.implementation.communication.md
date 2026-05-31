# Release v1.0 sutarti.engine.implementation.communication

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.implementation.communication
Theme: implementation
Semantic Name: engine.implementation.communication
Status: Authoritative Draft (Implementation Complete)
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
- Sutarti Engine Golden/Dark/Fastlane Verification Suite
- Sutarti Engine Implementation Bootstrap
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche implements deterministic, contract-aligned Sutarti communication behavior on top of the bootstrap skeleton.

This tranche implements:
- canonical serialization and canonical envelope projection
- canonical communication envelope building and validation
- deterministic hashing and signature generation/verification
- transport abstraction with metadata leakage protection
- communication safety enforcement integration
- communication verification hook integration
- deterministic cross-transport equivalence checks
- tamper detection and fail-closed behavior
- Golden, Dark, and Fastlane communication tests

This tranche does not implement:
- sync semantics
- registry behavior
- execution semantics

## 2. Serialization Implementation

Implemented in:
- sutarti/engine/communication/serializer.py

Behavior:
- canonical JSON serialization with sorted keys and stable separators
- deterministic normalization for strings and numeric values
- canonical redaction rules based on privacy/export metadata
- canonical envelope projection helper for hash/signature inputs
- strict non-canonical input rejection during deserialize when enabled
- deterministic failure envelopes on malformed input and unsupported value types

## 3. Envelope Implementation

Implemented in:
- sutarti/engine/communication/envelope.py

Envelope structure:
- envelope_id
- envelope_version
- payload
- metadata
- provenance
- timing_metadata
- safety_metadata
- signature_block

Behavior:
- deterministic envelope_id derived from canonical projection
- deterministic provenance defaults
- deterministic logical timing metadata defaults
- canonical validation with fail-closed malformed envelope rejection
- canonical message/projection helpers for downstream signing and verification

## 4. Hashing and Signature Implementation

Implemented in:
- sutarti/engine/communication/signer.py
- sutarti/engine/communication/verifier.py

Behavior:
- canonical SHA-256 hashing over canonical projection
- deterministic signature generation (canonical hash-aligned)
- deterministic signature verification
- tamper detection for payload and metadata changes
- missing signature rejection when required
- freshness/replay token validation when replay tracking set is provided

## 5. Transport Implementation

Implemented in:
- sutarti/engine/communication/transport.py

Behavior:
- transport abstraction protocol for send and receive
- local transport via LoopbackTransport
- remote transport abstraction via RemoteTransport
- transport metadata redaction/leakage enforcement
- deterministic transport equivalence helper
- fail-closed rejection on transport metadata leakage

## 6. Safety Enforcement Integration

Implemented in:
- sutarti/engine/communication/errors.py
- sutarti/engine/communication/transport.py
- sutarti/engine/communication/signer.py
- sutarti/engine/communication/verifier.py

Safety behavior:
- deterministic failure envelopes for serialization, envelope, hash/signature, and transport failures
- fail-closed validation for malformed or tampered envelopes
- fail-closed transport metadata leakage checks

## 7. Verification Hook Integration

Implemented in:
- sutarti/engine/communication/verifier.py

Verification behavior:
- pre and post verification hook registration and execution
- hook execution around full envelope verification
- canonical serialization and envelope validation during verification
- hash/signature and privacy/export checks in verification flow
- transport equivalence verification for cross-instance/cross-transport consistency

## 8. Golden, Dark, and Fastlane Test Surfaces

Implemented tests:
- tests/golden/test_sutarti_communication_golden.py
- tests/unit/test_sutarti_communication_dark.py
- tests/fastlane/test_sutarti_communication_fastlane.py

Golden surfaces:
- canonical serialization determinism
- deterministic envelope construction
- identical hashes across runtime instances
- identical envelopes across transports
- valid signatures and hook execution

Dark surfaces:
- tampered payload rejection
- tampered metadata rejection
- tampered signature rejection
- non-canonical serialization rejection
- transport metadata leakage rejection
- missing required signature rejection

Fastlane surfaces:
- minimal canonicalization checks
- minimal hash/signature checks
- minimal envelope integrity and transport-equivalence checks

## 9. Runtime Integration Notes

Bootstrap compatibility update:
- sutarti/engine/runtime/engine.py communication loader now uses CommunicationEnvelope.build(...) to align with canonical envelope construction.

## 10. Next Implementation Tranches

This tranche defines prerequisites for:
- sutarti.engine.implementation.sync
- sutarti.engine.implementation.execution
- sutarti.engine.implementation.safety
- sutarti.engine.implementation.verification-runtime

## 11. Verification

Validation performed:
- static diagnostics (get_errors) on communication implementation files
- targeted test execution:
  - tests/golden/test_sutarti_communication_golden.py
  - tests/unit/test_sutarti_communication_dark.py
  - tests/fastlane/test_sutarti_communication_fastlane.py

Result:
- 14 passed, 0 failed
