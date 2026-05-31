# ADR-0027: Precedence Invariants

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.4 Deterministic Precedence Guarantees
Related: ADR-0023

---

## Decision

Adopt explicit precedence/overlay invariants for determinism, conflict handling, governance safety, and replay compatibility.

## Rationale

- invariants are required to prevent precedence drift across subsystems
- replay determinism depends on stable precedence semantics

## Consequences

Positive:
- enforceable contract for X.6.5-X.6.9 implementations
- clear validation boundary for precedence migrations

Trade-offs:
- stricter contract compliance requirements for legacy code

## Validation

Invariant set defined in:
- docs/specs/registry/canonical-precedence-overlay-invariants.md
