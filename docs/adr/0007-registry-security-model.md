# ADR-0007: Registry Security Model — Ed25519 Signatures & Trust Boundaries

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

> **Convergence pointer (AUTHORITY-ADR-CONVERGENCE-01, hygiene item H-3):** Registry architecture doctrine has been consolidated into [ADR-0147 — Registry Architecture and Canonical Meaning](ADR-0147-registry-architecture-and-canonical-meaning.md) (CONV-03). This record is preserved unchanged as a legacy source; where readings differ, ADR-0147 governs (ratified by AUTHORITY-ADR-CONVERGENCE-REVIEW-01, AD-CONV-6, 2026-12-02).

**Date**: 2026-04-13  
**Status**: Proposed  
**Context**: X.6.0 — Canonical Registry Contract  
**Related**: ADR-0002

---

## Decision

**Adopt Ed25519 signature-based security model with tamper detection and trust boundaries.**

Components:
- **Signature** (optional but recommended): Ed25519 signature over deterministic entry hash
- **Tamper Detection** (mandatory): Flag set to True if tampering detected (hard-stop if True)
- **Trust Boundaries** (mandatory): "internal" (trusted), "external" (requires verification), "cross-tenant" (highest scrutiny)
- **Manifest Verification** (mandatory): Was signature verified? (required if signature exists)
- **Security Gate** (X.6.3): Enforce verification at discovery load time

## Rationale

- **Cryptographic**: Ed25519 is IETF-standard, widely trusted
- **Deterministic**: Signature is computed over canonical hash (reproducible, not randomized)
- **Tamper-Proof**: Hash change → different hash → signature fails verification
- **Trust Levels**: Support local-only ("internal"), cross-boundary ("external"), and federated ("cross-tenant") scenarios
- **Hard-Stop**: Tamper detection can never be overridden (security boundary)

## Consequences

- **Enforcement**: Security gate added to discovery loader (X.6.3)
- **Performance**: Signature verification adds latency (mitigated by caching)
- **Operations**: Need key management for signing (non-crypto libraries can stub verification)
- **Replay**: Signature provides additional tamper detection (alongside provenance hashing)

## Invariants

- **INV-6**: If signature present, manifest_verified must be True
- **INV-7**: If tamper_detected, entry rejected (hard-stop)
- **INV-14**: Trust level must be recognized ("internal" | "external" | "cross-tenant")

## Validation

Security verification test suite confirms:
- Signature validity (valid signatures pass, invalid fail)
- Tamper detection (modified hash fails verification)
- Trust boundary enforcement (cross-tenant entries checked more rigorously)

---

*Implemented in X.6.3 (Loader/Discovery Security Gate)*
