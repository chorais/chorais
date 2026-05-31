# Release v1.0 sutarti.engine.communication.verification.contract-definition Contract

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.communication.verification.contract-definition
Theme: verification
Semantic Name: communication.verification.contract-definition
Status: Authoritative Draft (Design Complete)
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Engine Distributed Contract
- Sutarti Communication Contract
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche defines deterministic verification rules for the Sutarti communication contract.

This tranche verifies:
- canonical serialization across languages and runtimes
- deterministic hashing and tamper detection
- signature correctness and signature failure envelopes
- transport-agnostic message equivalence
- sync protocol correctness
- privacy/export rules in communication
- cross-instance persona resolution communication
- deterministic failure modes and retry semantics
- golden, dark, and fastlane verification surfaces

This tranche defines verification contracts only.

This tranche does not define:
- execution semantics
- provider, tool, or memory semantics
- persona, scena, or IR semantics
- transport implementation details
- registry implementation details

## 2. Canonical Serialization Verification

### 2.1 Supported Formats

Verification MUST cover these canonical serialization families:
- JSON
- CBOR
- MessagePack
- Protobuf
- Cap’n Proto

### 2.2 Canonicalization Rules

Verification assumes canonical serialization rules from the communication contract and checks them against language/runtime outputs.

Verification rules:
- map keys must be lexically ordered when the format permits ordering
- field ordering must match the canonical envelope order
- whitespace must be semantically insignificant and must not alter canonical output
- numeric representations must normalize to the contract-defined encoding
- string encodings must preserve Unicode normalization policy defined by the contract
- absent optional fields must remain absent, not replaced by language-default placeholders

### 2.3 Cross-Language Equivalence Rules

For equivalent logical input, Python, Go, and Rust implementations MUST produce identical canonical serialized bytes or equivalent canonical encodings when the format is structural rather than byte-identical.

Verification criteria:
- canonicalized payload digest is identical across languages
- canonicalized envelope digest is identical across languages
- canonicalized metadata digest is identical across languages

### 2.4 Golden Verification Surface

Golden verification MUST include:
- same payload serialized in Python, Go, Rust -> identical canonical form
- same envelope canonicalized in Python, Go, Rust -> identical canonical form
- same metadata canonicalized in Python, Go, Rust -> identical canonical form

### 2.5 Dark Verification Surface

Dark verification MUST detect:
- field reordering
- whitespace tampering
- numeric formatting changes
- missing fields
- extra fields
- language/runtime-specific default insertion

### 2.6 Fastlane Verification Surface

Fastlane verification MUST include a minimal canonicalization check that confirms canonical serialization produces a stable digest for a representative payload-envelope pair.

## 3. Deterministic Hashing Verification

### 3.1 Hash Algorithm Class

Verification MUST use a cryptographic hash algorithm in the SHA-256 family or a contract-equivalent digest family with identical collision-resistance and deterministic encoding behavior.

### 3.2 Hash Input Rules

Verification MUST hash canonicalized surfaces only:
- canonicalized payloads
- canonicalized envelopes
- canonicalized metadata maps

Hash inputs MUST exclude:
- raw in-memory object identity
- transport-specific transient fields unless explicitly hash-bound
- runtime-local default placeholders that are not part of the canonical contract surface

### 3.3 Cross-Language Hash Equivalence

Equivalent canonical inputs from Python, Go, and Rust MUST produce identical hash values.

### 3.4 Golden Verification Surface

Golden verification MUST include:
- Python canonical -> hash
- Go canonical -> hash
- Rust canonical -> hash
- all hashes identical

### 3.5 Dark Verification Surface

Dark verification MUST detect:
- tampered payload
- tampered metadata
- tampered envelope
- mismatched hash

### 3.6 Fastlane Verification Surface

Fastlane verification MUST include a minimal hash equivalence test on one canonical payload-envelope pair.

## 4. Signature Verification

### 4.1 Signature Algorithms

Verification MUST support Ed25519 or ECDSA signatures as defined by the communication contract.

### 4.2 Signature Verification Rules

Verification MUST confirm:
- signature is present when required
- signature input bytes are canonical
- signature matches the canonical envelope bytes
- signature is associated with an authorized signing key or certificate identity
- nonce and timestamp replay guards are satisfied before acceptance

### 4.3 Signature Failure Envelopes

Signature failure verification MUST emit deterministic failure envelopes that include:
- failure_code
- failure_family
- signature_algorithm
- signing_key_id
- message_id
- correlation_id
- receiver_instance
- deterministic remediation hint

### 4.4 Golden Verification Surface

Golden verification MUST include:
- valid signature -> accepted

### 4.5 Dark Verification Surface

Dark verification MUST include:
- invalid signature -> rejected
- missing signature -> rejected
- signature mismatch -> rejected

### 4.6 Fastlane Verification Surface

Fastlane verification MUST include a minimal signature acceptance check for one known-good signed envelope.

## 5. Transport-Agnostic Message Equivalence Verification

### 5.1 Transport Families

Verification MUST cover equivalence across:
- HTTP/REST
- message queues
- peer-to-peer channels
- local IPC

### 5.2 Equivalence Rules

Equivalent logical messages transmitted through different transport families MUST verify to the same canonical envelope identity and the same canonical payload/hash identity.

Verification criteria:
- transport metadata must not change canonical envelope identity
- transport-specific routing hints must be excluded from equivalence unless contract-bound
- timestamps must not drift outside the contract-defined deterministic window

### 5.3 Golden Verification Surface

Golden verification MUST include:
- same message over different transports -> identical canonical envelope

### 5.4 Dark Verification Surface

Dark verification MUST detect:
- transport-specific metadata leakage
- inconsistent timestamps
- inconsistent ordering

### 5.5 Fastlane Verification Surface

Fastlane verification MUST include a minimal equivalence check across two transport families.

## 6. Sync Protocol Verification

### 6.1 Sync Modes

Verification MUST cover:
- push
- pull
- gossip
- event-driven

### 6.2 Sync Verification Rules

Verification MUST confirm that the sync protocol preserves canonical registry state transitions and deterministic claim ordering.

Verification criteria:
- snapshots, deltas, acknowledgements, revocations, and conflicts are encoded deterministically
- sync order is stable for equivalent event sequences
- partial updates do not silently overwrite authoritative claims

### 6.3 Golden Verification Surface

Golden verification MUST include:
- correct propagation of registry entries
- correct revocation propagation
- correct version-diff propagation

### 6.4 Dark Verification Surface

Dark verification MUST detect:
- partial update corruption
- conflicting updates
- stale entries
- privacy violations

### 6.5 Fastlane Verification Surface

Fastlane verification MUST include a minimal sync propagation test for one entry plus one revocation.

## 7. Privacy and Export Verification

### 7.1 Privacy Modes

Verification MUST cover:
- private mode (default)
- public mode
- explicit export metadata

### 7.2 Privacy Verification Rules

Verification MUST confirm that export behavior respects the communication contract’s privacy and redaction requirements.

Verification criteria:
- private entries are never exported unless explicitly reclassified by contract metadata
- public/exported entries propagate only the fields permitted by the contract
- explicit export metadata must be present for cross-instance disclosure beyond private mode

### 7.3 Golden Verification Surface

Golden verification MUST include:
- private entries never exported
- exported entries propagate correctly

### 7.4 Dark Verification Surface

Dark verification MUST detect:
- private entry leaked
- exported entry missing

### 7.5 Fastlane Verification Surface

Fastlane verification MUST include a minimal privacy check for one private entry and one exported entry.

## 8. Cross-Instance Persona Resolution Communication Verification

### 8.1 Resolution Verification Rules

Verification MUST confirm that communication surfaces can safely resolve remote personas without mutating persona semantics.

Verification criteria:
- remote persona metadata is verified before stitching
- remote persona hashes are verified against canonical claims
- remote persona versions are verified against the contract version policy
- privacy mode permits the remote disclosure required for composition

### 8.2 Golden Verification Surface

Golden verification MUST include:
- correct remote persona resolution

### 8.3 Dark Verification Surface

Dark verification MUST detect:
- hash mismatch
- version mismatch
- signature mismatch
- privacy violation

### 8.4 Fastlane Verification Surface

Fastlane verification MUST include a minimal remote resolution check for one valid remote persona claim.

## 9. Deterministic Failure Mode Verification

### 9.1 Failure Families

Verification MUST cover deterministic failures for:
- network failures
- timeouts
- dropped messages
- signature failures
- hash mismatches
- version mismatches
- unreachable registries

### 9.2 Retry Semantics Verification

Verification MUST confirm:
- retry intervals are deterministic
- exponential backoff is bounded and reproducible
- fallback behavior is canonical and fail-closed
- terminal failures surface deterministic error envelopes

### 9.3 Golden Verification Surface

Golden verification MUST include deterministic terminal outcomes for the defined failure families.

### 9.4 Dark Verification Surface

Dark verification MUST detect nondeterministic retry timing, nondeterministic fallback, and incorrect error-envelope classification.

### 9.5 Fastlane Verification Surface

Fastlane verification MUST include one retryable failure and one terminal failure check.

## 10. Verification Surfaces: Golden, Dark, Fastlane

### 10.1 Golden Surface

The Golden surface verifies contract-positive cases across languages and runtimes.

Golden invariants:
- equivalent logical inputs produce equivalent canonical outputs
- equivalent canonical outputs produce equivalent hashes and signatures
- transport differences do not alter canonical identity

### 10.2 Dark Surface

The Dark surface verifies contract-negative cases and tamper detection.

Dark invariants:
- reordering, corruption, leakage, mismatch, and replay are rejected deterministically
- failures produce stable machine-readable envelopes

### 10.3 Fastlane Surface

The Fastlane surface verifies the minimum contract acceptance path necessary for CI gating.

Fastlane invariants:
- one canonical payload
- one canonical envelope
- one hash assertion
- one signature assertion
- one transport equivalence assertion
- one sync assertion
- one privacy assertion
- one remote resolution assertion
- one failure assertion

## 11. Preconditions for Downstream Sutarti Tranches

This tranche defines prerequisites for the following future contracts:

- sutarti.engine.safety.semantic-enforcement
  - requires deterministic verification envelopes, stable failure codes, and canonical audit digests
- sutarti.engine.verification.golden-dark-fastlane
  - requires this verification contract as the authoritative definition of canonical, dark, and fastlane communication checks

## 12. Verification

This tranche is design complete and requires no runtime implementation to validate the contract definition itself.

Expected downstream checks when implementation begins:
- cross-language canonicalization conformance tests
- hash equivalence tests across supported runtimes
- signature acceptance/rejection tests
- transport equivalence tests
- sync protocol verification tests
- privacy/export verification tests
- remote persona resolution verification tests
- deterministic failure and retry verification tests
