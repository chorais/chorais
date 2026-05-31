# ADR-0032: Governance Metadata Governance Semantics

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.5 Governance Integration of Metadata Contract
Related: ADR-0028, ADR-0026

---

## Decision

Bind governance metadata contract to admissibility, governance envelopes, identity/capability governance, provenance, version, security, and precedence semantics.

## Rationale

- metadata is both evidence and policy substrate
- governance outcomes require deterministic metadata semantics

## Consequences

Positive:
- unified governance semantics across runtime and registry surfaces
- explicit contract for downstream enforcement tickets

Trade-offs:
- downstream systems must consume metadata contract outputs consistently

## Validation

Governance semantics documented in:
- docs/design/x6-governance-metadata-unification-specification.md
