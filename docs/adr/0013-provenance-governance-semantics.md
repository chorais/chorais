# ADR-0013: Provenance Governance Semantics

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.1 Governance-First Provenance Integration
Related: ADR-0010, ADR-0003

---

## Decision

Bind provenance trust, signature, tamper, and lineage semantics to governance evaluation surfaces: admissibility, capability governance, precedence handling, and replay diagnostics.

## Rationale

- provenance is governance evidence, not passive metadata
- high-risk categories require trust-aware admissibility and fail-closed tamper semantics

## Consequences

Positive:
- explicit governance consumption contract
- auditable replay mismatch signaling

Trade-offs:
- governance policies must be provenance-aware in X.6.2+ implementations

## Validation

Normative behavior documented in:
- docs/design/x6-registry-provenance-contract-specification.md
