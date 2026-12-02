# ADR-0006: Registry Version Compatibility Model — Semantic Versioning with Policy

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

> **Convergence pointer (AUTHORITY-ADR-CONVERGENCE-01, hygiene item H-3):** Registry architecture doctrine has been consolidated into [ADR-0147 — Registry Architecture and Canonical Meaning](ADR-0147-registry-architecture-and-canonical-meaning.md) (CONV-03). This record is preserved unchanged as a legacy source; where readings differ, ADR-0147 governs (ratified by AUTHORITY-ADR-CONVERGENCE-REVIEW-01, AD-CONV-6, 2026-12-02).

**Date**: 2026-04-13  
**Status**: Proposed  
**Context**: X.6.0 — Canonical Registry Contract  
**Related**: ADR-0002

---

## Decision

**Adopt Semantic Versioning (major.minor.patch) with explicit compatibility policy for version management.**

Version format: `1.2.3[-prerelease]`

Compatibility rule: **Major version must match**
- entry version 1.2.3 compatible with requirement 1.5.0? ✅ (both major=1)
- entry version 2.0.0 compatible with requirement 1.5.0? ❌ (major mismatch)
- entry version 2.0.3 compatible with requirement 2.0.0? ✅ (forward-compatible in minor/patch)

Deprecation/Retirement:
- **Deprecated**: Warn but usable (if within grace period)
- **Retired**: Hard-stop rejection (cannot use)

## Rationale

- **Standard**: Semantic versioning is industry-standard
- **Clarity**: Major version change signals breaking changes
- **Forward-Compatible**: Minor/patch increments are transparent (2.1.0 compatible with 2.0.0)
- **Deprecation Path**: Allow gradual migration from old to new versions

## Consequences

- **Compatibility Checks**: Admissibility must check version compatibility before use
- **Governance**: Version rules are explicit in CompatibilityPolicy
- **Migration**: Old versions can be deprecated with grace period before retirement
- **Flexibility**: Major version changes can break backward compat (intentional)

## Invariants

- **INV-10**: Version compatibility is reflexive (v compatible with v)
- **INV-11**: Compatibility policy bounds are valid (min ≤ current ≤ max)
- **INV-16**: Lifecycle timestamps ordered (created ≤ deprecated ≤ retired)

## Validation

Version compatibility test suite confirms:
- Reflexivity (all versions compatible with themselves)
- Symmetry within major (2.1.0 ≈ 2.0.0 if both are compatible)
- Deprecation/retirement timing

---

*Implemented in X.6.2 (Registry Version Compatibility Policy)*
