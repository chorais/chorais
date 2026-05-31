# ADR-0025: Override Semantics

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.4 Override Consolidation
Related: ADR-0023, ADR-0024

---

## Decision

Adopt canonical explicit and implicit override semantics with mandatory validation gates.

## Rationale

- overrides are high-risk bypass vectors if not explicitly constrained
- governance, security, compatibility, and provenance validation must be mandatory

## Consequences

Positive:
- override decisions are auditable and deterministic
- reduced bypass risk in precedence paths

Trade-offs:
- additional policy and validation overhead

## Validation

Override model and validations defined in:
- RegistryOverride and validate_precedence_contract(...)
