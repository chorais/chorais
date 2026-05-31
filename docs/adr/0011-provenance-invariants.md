# ADR-0011: Provenance Invariants

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.1 Provenance Contract Hardening
Related: ADR-0010

---

## Decision

Adopt 25 explicit provenance invariants spanning structure, determinism, security state, lineage boundaries, governance integration, and replay/audit compatibility.

## Rationale

- Invariants convert implicit assumptions into enforceable contract guarantees.
- Contract-level invariants reduce downstream ambiguity in X.6.2-X.6.9.

## Consequences

Positive:
- clear acceptance surface
- deterministic replay confidence
- consistent behavior across loaders and overlays

Trade-offs:
- additional validation cost at ingestion points

## Validation

Normative list documented in:
- docs/specs/registry/canonical-registry-provenance-invariants.md
