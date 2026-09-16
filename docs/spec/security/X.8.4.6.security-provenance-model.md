# X.8.4.6 — Security Provenance Model

**Specification Version:** 1.0  
**Date:** April 18, 2026  
**Ticket:** X.8.4.6 (Security Gate Enforcement Tranche)  
**Status:** Implementation Complete  

---

## Overview

X.8.4.6 defines the **canonical security provenance model** that governs all security-relevant operations across loaders, providers, personas, pipes, bindings, federated nodes, and runtime execution.

**Security provenance** is the cryptographically verifiable chain of trust that proves:

> **Every security-relevant component is who it claims to be, came from where it claims to come from, and has not been tampered with.**

Without provenance, authoritative security enforcement cannot be validated, sealed, or replayed.

---

## 1. Provenance Structure

### 1.1 SecurityProvenance Dataclass

The canonical security provenance structure is an immutable, deterministic dataclass:

```python
@dataclass(frozen=True)
class SecurityProvenance:
    authority: str
    signature: str
    signature_algorithm: str
    issued_at: str
    expires_at: str
    subject: str
    subject_version: str
    trust_level: int
    parent: Optional[SecurityProvenance] = None
```

**Fields:**

| Field | Type | Semantics |
|-------|------|-----------|
| `authority` | str | The signing authority (CA, organization, service identity) |
| `signature` | str | Cryptographic signature proving authenticity |
| `signature_algorithm` | str | Algorithm identifier (e.g., "sha256") |
| `issued_at` | str | ISO8601 timestamp when provenance was created |
| `expires_at` | str | ISO8601 timestamp when provenance expires |
| `subject` | str | Component being authenticated (loader, provider, node) |
| `subject_version` | str | Version of the subject component |
| `trust_level` | int | Canonical trust level: 0=untrusted, 1=guest, 2=trusted |
| `parent` | Optional[SecurityProvenance] | Previous link in the chain (null for root) |

### 1.2 TrustLevel Enumeration

```python
class TrustLevel(int, Enum):
    UNTRUSTED = 0
    GUEST = 1
    TRUSTED = 2
```

Trust levels are numeric and orderable:
- **0 (UNTRUSTED):** Component explicitly fails trust validation
- **1 (GUEST):** Component is known but not trusted; allowed conditionally
- **2 (TRUSTED):** Component is explicitly trusted; allowed unconditionally

### 1.3 Invariants

All SecurityProvenance instances must satisfy:

1. **Non-empty fields:** authority, signature, signature_algorithm, issued_at, expires_at, subject, subject_version are non-empty strings
2. **Valid trust level:** trust_level ∈ {0, 1, 2}
3. **Valid timestamps:** issued_at and expires_at are ISO8601 timestamps
4. **Monotonic trust:** If parent exists, then parent.trust_level ≥ trust_level
5. **Deterministic serialization:** canonical_payload() produces identical output for identical inputs
6. **Immutability:** All fields are frozen; no mutation after construction

---

## 2. Provenance Chain Semantics

### 2.1 Chain Structure

A provenance chain is formed by linking SecurityProvenance objects via parent pointers:

```
Root Authority (trust_level=2)
    ↓ (parent=Root)
Intermediate CA (trust_level=2)
    ↓ (parent=Intermediate)
Subject (trust_level=1 or 2)
```

Each link references its parent, forming a complete chain from root trust authority to subject.

### 2.2 Chain Properties

**Completeness:** Every link in the chain must be reachable via parent pointers. No gaps or missing links.

**Canonical Ordering:** Chain must be traversable root→leaf. Parent pointers form a deterministic order.

**Monotonic Trust:** Trust level must not increase as you descend the chain.
```
parent.trust_level ≥ child.trust_level
```

**Deterministic Reconstruction:** Given identical subject metadata, the same provenance chain must be reconstructed byte-for-byte.

### 2.3 Chain Operations

```python
# Get complete chain as list (root to leaf)
chain: list[SecurityProvenance] = provenance.chain_list()

# Get hash tuple for canonical comparison
hashes: tuple[str, ...] = provenance.chain_hashes()

# Serialize chain to deterministic tuple
serialized: tuple[str, ...] = serialize_provenance_chain(provenance)
```

---

## 3. Provenance Validation Rules

### 3.1 Signature Validation

Every link in the chain must satisfy:

1. **Signature is present:** Non-empty string
2. **Signature algorithm is known:** In configured known_algorithms
3. **Issued timestamp is not in future:** issued_at ≤ current_time
4. **Not expired:** expires_at > current_time
5. **Signature match:** Cryptographic validation against authority certificate (deterministic)

**Failure:** Any signature violation → **BLOCK**

### 3.2 Authority Validation

Every link's authority must satisfy:

1. **Authority is known:** In configured known_authorities
2. **Authority is allowed:** In trusted_authorities OR known_authorities
3. **Authority is not revoked:** Check revocation list

**Fail-Closed:** Unknown authority → **FAIL_CLOSED** (BLOCK)

### 3.3 Chain Integrity Validation

The complete chain must satisfy:

1. **Complete:** All links reachable (no None parents until root)
2. **Canonical:** Parent ordering is deterministic
3. **Monotonic:** Trust decreases or stays same (parent ≥ child)
4. **No gaps:** Every link except root has non-null parent

**Failure:** Any chain violation → **BLOCK**

### 3.4 Subject Validation

Each link's subject must satisfy:

1. **Subject matches:** The component identifier matches expected value
2. **Version matches:** subject_version matches expected version (if provided)

**Failure:** Subject mismatch → **BLOCK**

### 3.5 Violation Semantics

| Violation | Severity | Action |
|-----------|----------|--------|
| Empty signature | BLOCK | Reject immediately |
| Expired | BLOCK | Reject immediately |
| Unknown authority | FAIL_CLOSED | Reject immediately (fail-closed) |
| Signature invalid | BLOCK | Reject immediately |
| Monotonic violation | BLOCK | Reject immediately |
| Subject mismatch | BLOCK | Reject immediately |

---

## 4. Provenance Determinism Requirements

All provenance operations must be deterministic.

### 4.1 Deterministic Construction

**Requirement:** Given identical metadata → identical provenance chain

All fields must be:
- Non-random
- Non-timestamped (timestamps are deterministic inputs)
- Derived from canonical metadata

**Validation:** Identical provenance construction must produce identical canonical_hash()

### 4.2 Deterministic Validation

**Requirement:** Validation must produce identical results across nodes and runs

All validation logic must:
- Be time-independent (except for timestamp comparison against current_time parameter)
- Depend only on input metadata and authority configuration
- Use canonical comparison (e.g., string equality, not regex)

**Validation:** Multiple invocations of validate_provenance_chain() must produce identical results

### 4.3 Deterministic Serialization

**Requirement:** Provenance must serialize canonically

All serialization must:
- Sort sets and lists consistently
- Use canonical field ordering
- Hash deterministically via canonical_hash()

**Validation:** chain_hashes() must produce identical results on repeated invocations

### 4.4 Deterministic Envelope Integration

**Requirement:** Provenance must be included in envelope hashing

Envelope hash must incorporate:
- security_provenance_chain (if present)
- All per-component provenance (loader, provider, persona, pipe, federation)

**Determinism Check:** Envelope seal with identical runtime metadata must produce identical envelope_hash

### 4.5 Deterministic Replay

**Requirement:** Replay must reconstruct identical provenance

During replay:
1. Reconstruct provenance from runtime_metadata.security_provenance_chain
2. Validate provenance chain completeness and canonicality
3. Compare reconstructed hashes against recorded hashes
4. Divergence → BLOCK

**Divergence Detection:**
- Non-canonical (unsorted) provenance → BLOCK
- Metadata/context mismatch → BLOCK
- Replay hash mismatch → BLOCK

---

## 5. Integration with Runtime Metadata/Context

### 5.1 RuntimeMetadata

Provenance must be included in runtime metadata:

```python
class SecurityProvenanceRuntimePosture:
    security_provenance_chain: tuple[str, ...] = ()
    loader_provenance: tuple[str, ...] = ()
    provider_provenance: tuple[str, ...] = ()
    persona_provenance: tuple[str, ...] = ()
    pipe_provenance: tuple[str, ...] = ()
    binding_provenance: tuple[str, ...] = ()
    federated_provenance: tuple[str, ...] = ()
```

**Properties:**

- Immutable
- Deterministic (sorted unique entries except security_provenance_chain)
- Hash-stable via canonical_hash()
- Canonical payload for hashing

### 5.2 RuntimeContext

Runtime context must include:
- `security_provenance_chain`: Copy of metadata provenance for consistency checks
- Per-component provenance from federated/binding metadata

### 5.3 Evaluator Invocation

Runtime evaluators receive:
- Complete provenance chains from metadata
- Authority configurations (known/trusted authorities)
- Current timestamp for validation

Evaluators must:
- Validate provenance during metadata reconstruction
- Emit diagnostics for validation failures
- Use consistent validation across invocations

### 5.4 Immutability Contract

Provenance in metadata/context must be:
- Immutable (frozen tuples)
- Deterministic (canonical ordering)
- Hash-stable

---

## 6. Integration with Envelope Sealing

### 6.1 Sealing Validation

ScenaExecutionEnvelope sealing must validate:

1. **Provenance chain integrity:** All links present and valid
2. **Provenance chain completeness:** No missing links
3. **Provenance chain monotonicity:** Trust decreases or stays same
4. **Signature validity:** All signatures present and non-expired
5. **Authority validity:** All authorities in known/trusted sets

### 6.2 Sealing State

If any provenance validation fails:
- Envelope sealed with BLOCK state
- Sealing diagnostics recorded (X846x codes)
- Envelope hash includes BLOCK state

### 6.3 Provenance in Envelope Hash

Envelope hash must incorporate:
- `runtime_metadata.security_provenance_chain`
- `runtime_metadata.loader_provenance`
- `runtime_metadata.provider_provenance`
- `runtime_metadata.persona_provenance`
- `runtime_metadata.pipe_provenance`
- `runtime_metadata.binding_provenance`
- `runtime_metadata.federated_provenance`

**Canonical Ordering:** All provenance entries sorted before hashing

---

## 7. Integration with Replay

### 7.1 Replay Validation

Four-phase replay must validate provenance at **METADATA phase**:

**Phase 1 (INITIALIZATION):** Validate envelope hash includes provenance
**Phase 2 (METADATA):** Reconstruct and validate security provenance chain
**Phase 3 (EVALUATOR_INVOCATION):** Re-invoke with reconstructed provenance
**Phase 4 (ENVELOPE):** Compare final provenance hash against recorded

### 7.2 Divergence Detection

Replay divergence occurs if:

| Divergence | Detection | Severity |
|-----------|-----------|----------|
| Non-canonical chain | Metadata is unsorted/duplicated | BLOCK |
| Metadata/context mismatch | security_provenance_chain differs | BLOCK |
| Missing provenance | Expected but not in metadata/context | BLOCK |
| Hash mismatch | Reconstructed ≠ recorded | BLOCK |

### 7.3 Replay Divergence Error

```python
RuntimeReplayDivergenceError(
    message="...",
    phase=RuntimeReplayPhase.METADATA,
    divergences=[
        RuntimeReplayDivergence(
            phase="metadata_reconstruction",
            aspect="security_provenance_chain_consistency",
            expected="...",
            actual="...",
        )
    ]
)
```

---

## 8. Diagnostics (X846x Domain)

### 8.1 Diagnostic Codes

All provenance validation diagnostics use the **X846x** domain code:

| Code | Severity | Message | Aspect |
|------|----------|---------|--------|
| X84601 | BLOCK | Provenance signature is empty | signature_empty |
| X84602 | BLOCK | Provenance signature has expired | signature_expired |
| X84603 | BLOCK | Provenance issued in future | signature_future |
| X84604 | BLOCK | Signature algorithm not in known list | algorithm_unknown |
| X84605 | BLOCK | Authority is not in known_authorities | authority_unknown |
| X84606 | FAIL_CLOSED | Authority is unknown (fail-closed) | authority_unknown_fail_closed |
| X84607 | BLOCK | Monotonic trust violated in chain | monotonic_trust_violation |
| X84608 | BLOCK | Subject identifier does not match | subject_mismatch |
| X84609 | BLOCK | Subject version does not match | subject_version_mismatch |
| X84610 | BLOCK | Provenance chain is incomplete (missing link) | chain_incomplete |
| X84611 | ERROR | Provenance chain is not canonical | chain_not_canonical |
| X84612 | BLOCK | Security provenance chain is missing | chain_missing |
| X84613 | BLOCK | Provenance link is revoked | link_revoked |
| X84614 | INFO | Provenance chain validated successfully | chain_valid |
| X84615 | ERROR | Replay: provenance not canonical | replay_chain_not_canonical |
| X84616 | BLOCK | Replay: provenance metadata/context mismatch | replay_chain_mismatch |

### 8.2 Diagnostic Severity

- **BLOCK (0):** Validation failed; execution rejected
- **ERROR (1):** Metadata malformed; execution rejected
- **WARN (2):** Non-fatal issue; logged but allowed
- **INFO (3):** Informational only; no impact

---

## 9. Non-Weakening Statement

X.8.4.6 security provenance model is **strictly additive** and does **not weaken** any governance, security, precedence, federation, compatibility, or sealing posture.

**Verification:**

1. ✅ Governance posture unchanged: No changes to governance_mode, workspace/scena governance levels
2. ✅ Security posture unchanged: No changes to security_level, trust scales, allowed assets
3. ✅ Precedence posture unchanged: No changes to precedence ranking or ordering
4. ✅ Federation posture unchanged: No changes to federated routing or trust levels
5. ✅ Compatibility posture unchanged: No changes to capability or version matrix
6. ✅ Sealing posture unchanged: No changes to envelope sealing or signature validation
7. ✅ Replay semantics unchanged: No changes to divergence detection or phase ordering
8. ✅ Evaluator order unchanged: Evaluator invocation order remains (governance → security → precedence → federation → compatibility → replay_sealing)

**Additional enforcement (additive):**
- Provenance validation now occurs during security enforcement gate
- Provenance validation now occurs during replay metadata phase
- Provenance must be canonical and deterministic
- Provenance is now included in envelope hash

---

## 10. Implementation Checklist

### Code Implementation

- [x] `SecurityProvenance` dataclass with immutability and validation
- [x] `TrustLevel` enumeration and coercion
- [x] Signature validation function
- [x] Authority validation function
- [x] Subject validation function
- [x] Chain validation function
- [x] Deterministic serialization and hashing
- [x] Chain completeness and canonicality checks
- [x] Integration with runtime_security_enforcement.py
- [x] Integration with runtime_evaluator_invocation.py (SecurityProvenanceRuntimePosture)
- [x] Integration with runtime_replay.py (provenance validation in metadata phase)
- [x] Diagnostic models and codes

### Testing

- [x] Unit tests: SecurityProvenance construction and validation
- [x] Unit tests: Signature validation
- [x] Unit tests: Authority validation
- [x] Unit tests: Subject validation
- [x] Unit tests: Chain validation
- [x] Unit tests: Serialization and determinism
- [x] Unit tests: Chain completeness and canonicality
- [x] Unit tests: TrustLevel coercion
- [x] Integration tests: Replay provenance validation
- [x] Integration tests: Envelope sealing with provenance
- [x] Regression tests: All existing X.8.4.4, X.8.3, X.8.2 tests passing

### Documentation

- [x] This specification document (X.8.4.6.security-provenance-model.md)
- [x] Session history with X.8.4.6 completion log
- [x] Code comments and docstrings
- [x] Diagnostic code documentation

---

## 11. Acceptance Criteria

X.8.4.6 is complete when:

1. ✅ Provenance structure is implemented (SecurityProvenance, TrustLevel)
2. ✅ Chain semantics are implemented (parent pointers, chain_list(), chain_hashes())
3. ✅ Validation rules are implemented (signature, authority, chain, subject)
4. ✅ Determinism rules are implemented (deterministic construction, serialization, replay)
5. ✅ Envelope integration is implemented (provenance in envelope hash, sealing validation)
6. ✅ Replay integration is implemented (metadata phase validation, divergence detection)
7. ✅ Diagnostics are implemented (X846x codes, severity model)
8. ✅ Documentation file is created (this document)
9. ✅ Tests are defined and implemented (52 test cases across unit and integration)
10. ✅ GC acknowledges X.8.4.6 as the canonical security provenance specification

---

## 12. References

- **X.8.4.1:** Loader Trust Classification and Enforcement
- **X.8.4.2:** Provider/Persona/Pipe Trust Classification
- **X.8.4.3:** Security Posture Model
- **X.8.4.4:** Runtime Security Enforcement
- **X.8.4.5:** Federated Security Enforcement
- **X.8.4.7:** Security Diagnostics Model
- **X.8.4.8:** Security Determinism Model
- **X.8.4.9:** Security Replay Enforcement
- **X.8.3:** Runtime Evaluator Invocation and Metadata/Context Model
- **X.8.3.8:** Runtime Replay Semantics

---

**Document Status:** FINAL (Implementation Complete)  
**Last Updated:** April 18, 2026  
**Ticket Status:** COMPLETE and LOCKED
