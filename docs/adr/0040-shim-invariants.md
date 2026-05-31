# ADR-0040: Shim Invariants

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.6 Deterministic Shim Guarantees
Related: ADR-0033, ADR-0034

---

## Decision

Adopt explicit shim invariants for boundaries, lifecycle transitions, migration/removal planning, governance compatibility, and replay determinism.

## Rationale

- invariants are required to prevent shim drift and unsafe removal

## Consequences

Positive:
- enforceable contract for X.7-X.8 execution
- clear validation boundary for shim state transitions

Trade-offs:
- stricter validation and documentation requirements

## Validation

Invariant set documented in:
- docs/specs/registry/canonical-shim-boundary-migration-invariants.md
