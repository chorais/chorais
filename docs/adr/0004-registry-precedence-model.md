# ADR-0004: Registry Precedence Model — 4-Layer Deterministic Ordering

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

> **Convergence pointer (AUTHORITY-ADR-CONVERGENCE-01, hygiene item H-3):** Registry architecture doctrine has been consolidated into [ADR-0147 — Registry Architecture and Canonical Meaning](ADR-0147-registry-architecture-and-canonical-meaning.md) (CONV-03). This record is preserved unchanged as a legacy source; where readings differ, ADR-0147 governs (ratified by AUTHORITY-ADR-CONVERGENCE-REVIEW-01, AD-CONV-6, 2026-12-02).

**Date**: 2026-04-13  
**Status**: Proposed  
**Context**: X.6.0 — Canonical Registry Contract  
**Related**: ADR-0002

---

## Decision

**Adopt deterministic 4-layer precedence model for all registry lookups.**

```
scena       (highest precedence — runtime customization)
 ↓
workspace   (user workspace customization)
 ↓
plugins     (third-party plugins)
 ↓
stdlib      (standard library — lowest precedence)
```

Lookup rule: Search layers in order; return first match (or error if not found).

## Rationale

- **Intuitive**: Matches common config override patterns (environment > CLI > file > default)
- **Deterministic**: No ambiguity (strict total order over all entries in a category)
- **User-Friendly**: Users can override stdlib without modifying it
- **Consolidation**: Unifies scattered precedence logic (loader, discovery, admissibility all use same rule)

## Consequences

- **Clarity**: Precedence is explicit and deterministic
- **Consistency**: All registry operations follow same precedence rule (no special cases)
- **Override Safety**: Users can safely override without affecting original
- **No Merging**: Entries are not merged; first match wins (simpler than merge semantics)

## Invariants

- **INV-8**: Precedence is transitive (A > B, B > C implies A > C)
- **Overlays**: Lower-layer entries can be shadowed by higher-layer overlays

## Validation

Precedence-driven test suite confirms all lookups respect layer order consistently.

---

*Implemented in X.6.4 (Precedence & Overlay Consolidation)*
