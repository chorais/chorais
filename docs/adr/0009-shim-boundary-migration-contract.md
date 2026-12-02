# ADR-0009: Shim Boundary & Migration Contract — Legacy Code Path Deprecation

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

> **Convergence pointer (AUTHORITY-ADR-CONVERGENCE-01, hygiene item H-3):** Registry architecture doctrine has been consolidated into [ADR-0147 — Registry Architecture and Canonical Meaning](ADR-0147-registry-architecture-and-canonical-meaning.md) (CONV-03). This record is preserved unchanged as a legacy source; where readings differ, ADR-0147 governs (ratified by AUTHORITY-ADR-CONVERGENCE-REVIEW-01, AD-CONV-6, 2026-12-02).

**Date**: 2026-04-13  
**Status**: Proposed  
**Context**: X.6.0 — Canonical Registry Contract  
**Related**: ADR-0002

---

## Decision

**Formally define shim boundaries and migration path for legacy registry code.**

**Identified Shims**:

1. **execution.compat**
   - Purpose: Bridge legacy provider registry and new RuntimeRegistryHub
   - Location: chorais/execution/compat.py
   - Status: Active (used by bootstrap path)
   - Maintenance Level: Maintenance
   - Migration Path: X.10.0 removes circular imports; X.6.6 defines non-shim alternative

2. **bootstrap.run_chord**
   - Purpose: No-op bootstrap executor (deterministic but non-functional)
   - Location: chord/bootstrap/run_chord.py
   - Status: Active (CLI uses it)
   - Maintenance Level: Short-term
   - Migration Path: X.10.1 replaces with real runtime loop

## Shim Lifecycle

```
Active Phase (X.5–X.6):
  - Shim is actively used and maintained
  - New code avoids shim where possible
  - Parallel migration in progress

Deprecation Phase (X.7–X.8):
  - Shim is marked deprecated but still works
  - All new code avoids shim
  - Migration deadline announced

Removal Phase (X.9–X.10):
  - Shim is removed entirely
  - All code uses non-shim path
  - Migration window closed
```

## Rationale

- **Clarity**: Explicit inventory of technical debt (shims)
- **Planning**: Clear timeline for deprecation and removal
- **Guidance**: Users know when to migrate (before removal deadline)
- **Replacement**: Each shim has documented alternative
- **Accountability**: No shims remain without deprecation plan

## Consequences (X.6–X.10)

- **Maintenance**: Shims must be maintained until removal (not abandoned)
- **Deprecation Warnings**: Code should log warnings when using shims
- **Testing**: Parallel test suites for shim (legacy) and non-shim (new) paths
- **Migration Guide**: Documentation for users migrating away from shim

## X.6.6 Deliverables

X.6.6 will produce:
1. **Shim Inventory**: Formal list of all shims, locations, purposes
2. **Lifecycle Definition**: Timeline for deprecation (X.7–X.8) and removal (X.9–X.10)
3. **Migration Guide**: How to migrate code from shim to non-shim path
4. **Alternative Paths**: What replaces each shim
5. **Testing Strategy**: How to verify migration correctness
6. **Deprecation Warnings**: Code instrumentation for warnings

## Validation

- All shims have documented alternatives
- No shims remain without deprecation timeline
- Migration guides are testable and verifiable

---

*Specification in X.6.6 (Shim Boundary & Migration Contract) | Execution in X.10.0–X.10.5 (Sky_Blue Blockers)*

This contract ensures legacy code doesn't become permanent debt; it provides a clear path to removal.
