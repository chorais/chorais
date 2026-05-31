# ADR-0036: Shim Removal Plan

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.6 Removal Plan Contract
Related: ADR-0035

---

## Decision

Adopt a structured shim removal plan requiring phased sequencing, dependencies, blockers, validation steps, rollback strategy, and governance checkpoints.

## Rationale

- removal must be planned, not ad-hoc
- rollback path is mandatory for safety

## Consequences

Positive:
- safer removal execution in X.7-X.8
- governance-auditable stage gates

Trade-offs:
- additional planning and review complexity

## Validation

Removal plan structures defined in RegistryShimRemovalPhase and RegistryShimMigrationPlan.
