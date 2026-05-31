# ADR-0029: Governance Metadata Invariants

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.5 Deterministic Metadata Guarantees
Related: ADR-0028

---

## Decision

Adopt explicit invariants for governance metadata structure, awareness, boundary propagation, replay determinism, and migration safety.

## Rationale

- invariants are needed to prevent semantic drift and replay instability
- governance metadata must remain enforceable and auditable

## Consequences

Positive:
- stable validation boundary for X.6.6-X.6.9
- deterministic metadata behavior contract

Trade-offs:
- stricter contract validation for legacy surfaces

## Validation

Invariant set documented in:
- docs/specs/registry/canonical-governance-metadata-invariants.md
