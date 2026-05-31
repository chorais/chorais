# ADR-0037: Shim Removal Criteria

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.6 Removal Criteria Contract
Related: ADR-0036

---

## Decision

Adopt explicit all-or-nothing removal criteria gate before any shim enters removal stage.

## Criteria

- all registry entries migrated
- governance metadata unified
- precedence rules consolidated
- provenance metadata attached
- version compatibility metadata present
- security metadata present
- golden tests updated
- EffectiveIR lowering paths updated
- scena construction paths updated

## Rationale

- removal without full readiness causes regression and drift

## Consequences

Positive:
- objective removal readiness bar
- reduced partial-migration failure risk

Trade-offs:
- stricter timeline dependencies

## Validation

Criteria model defined in RegistryShimRemovalCriteria.
