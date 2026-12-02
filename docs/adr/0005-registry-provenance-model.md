# ADR-0005: Registry Provenance Model — 6-Chain Immutable Audit Trail

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

> **Convergence pointer (AUTHORITY-ADR-CONVERGENCE-01, hygiene item H-3):** Registry architecture doctrine has been consolidated into [ADR-0147 — Registry Architecture and Canonical Meaning](ADR-0147-registry-architecture-and-canonical-meaning.md) (CONV-03). This record is preserved unchanged as a legacy source; where readings differ, ADR-0147 governs (ratified by AUTHORITY-ADR-CONVERGENCE-REVIEW-01, AD-CONV-6, 2026-12-02).

**Date**: 2026-04-13  
**Status**: Proposed  
**Context**: X.6.0 — Canonical Registry Contract  
**Related**: ADR-0002

---

## Decision

**Adopt 6-chain immutable provenance model with deterministic hashing for all registry entries.**

Every entry carries 6 audit chains:
1. **Identity Chain**: Principal/credential changes
2. **Governance Chain**: Governance decision audit trail
3. **Operational Chain**: Load, validate, serve, cache actions
4. **Provider Chain**: Provider-specific actions
5. **Restart Chain**: Restart/recovery events
6. **Lowering Chain**: Adaptation/compilation for execution

Plus **source attribution**: Where came from (stdlib, workspace, scena, federated, etc.)

## Rationale

- **Completeness**: 6 chains collectively cover all dimensions of entry lifecycle
- **Auditability**: Every action is recorded; no hidden state changes
- **Determinism**: Canonical hash enables replay validation and tamper detection
- **Forensics**: Can answer "what happened?" for debugging/compliance

## Consequences

- **Immutability**: Provenance is append-only (never deleted/modified)
- **Determinism**: Deterministic canonical_hash() required (X.6.1)
- **Replay**: Same provenance hash = same results (deterministic behavior)
- **Storage**: Extra storage for 6 chains per entry (mitigation: compress/archive old entries)

## Invariants

- **INV-19**: Provenance hashing is deterministic
- **INV-20**: Chain links are ordered by timestamp
- **INV-21**: Source ID is immutable after creation
- **INV-22**: Replay equivalence is symmetric

## Validation

Provenance validation tests confirm:
- Hash stability (same entry → same hash)
- Chain ordering (links ordered by timestamp)
- Source attribution (source_id never changes)

---

*Implemented in X.6.1 (Registry Provenance Contract)*
