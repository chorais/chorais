# ADR-0017: Compatibility Governance Semantics

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.2 Governance and Compatibility Integration
Related: ADR-0014, ADR-0016

---

## Decision

Bind compatibility decisions to governance semantics by making rejection reasons and override usage explicit, deterministic, and audit-visible.

## Rationale

- compatibility is admissibility evidence, not just metadata
- governance requires explicit override accountability

## Consequences

Positive:
- policy-transparent compatibility outcomes
- replay-auditable compatibility decisions

Trade-offs:
- downstream envelopes must consume compatibility evidence

## Validation

Governance semantics defined in:
- docs/design/x6-registry-version-compatibility-policy-specification.md
- docs/specs/registry/canonical-registry-version-compatibility-evaluation-contract.md
