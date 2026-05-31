# ADR-0026: Precedence Governance Semantics

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.4 Governance-Aware Precedence
Related: ADR-0023, ADR-0017, ADR-0022

---

## Decision

Bind precedence outcomes to governance semantics so precedence cannot bypass admissibility, security, provenance, or compatibility requirements.

## Rationale

- precedence is governance-critical selection behavior
- governance and security outcomes must constrain precedence winners

## Consequences

Positive:
- governance-aligned precedence decisions
- deterministic and auditable conflict/rejection evidence

Trade-offs:
- downstream enforcement components must consume precedence evidence

## Validation

Governance semantics captured in:
- docs/design/x6-precedence-overlay-consolidation-specification.md
- interfaces in canonical-precedence-overlay-interfaces.md
