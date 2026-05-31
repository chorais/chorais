# ADR-0039: Shim Governance Semantics

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.6 Governance Constraints for Shim Use and Removal
Related: ADR-0033, ADR-0037

---

## Decision

Bind shim behavior and removal eligibility to governance compatibility constraints across envelope, admissibility, provenance, version, security, and precedence surfaces.

## Rationale

- shim paths must remain subordinate to canonical governance model
- governance compatibility is required before removal transitions

## Consequences

Positive:
- governance-aligned shim lifecycle transitions
- explicit compatibility checks before removal actions

Trade-offs:
- stricter governance review workload

## Validation

Governance requirements represented in RegistryShimMigrationPlan.governance_requirements.
