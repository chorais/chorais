# ADR-0035: Shim Migration Strategy

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.6 Shim Migration Contract
Related: ADR-0034

---

## Decision

Adopt deterministic shim migration strategy using explicit replacement mappings, migration steps, and validation steps.

## Rationale

- migration must be testable, auditable, and deterministic
- replacement should map directly to canonical registry surfaces

## Consequences

Positive:
- clear migration paths per shim
- reduced ad-hoc migration risk

Trade-offs:
- migration dependency tracking overhead

## Validation

Migration structures defined in RegistryShimMigrationPlan and RegistryShimReplacementMapping.
