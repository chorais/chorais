# Canonical Shim Boundary and Migration Interfaces (X.6.6)

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)

Version: X.6.6
Date: 2026-04-13
Status: Contract

---

## Purpose

Define interface contracts for shim validation, lifecycle evaluation, boundary enforcement, migration/removal planning, and governance-aware validation.

---

## Interface Set

RegistryShimValidator
- validate_shim(shim) -> (valid, violations)

RegistryShimLifecycleEvaluator
- evaluate_lifecycle(shim) -> (accepted, reason)

RegistryShimBoundaryEnforcer
- enforce_boundary(shim) -> (accepted, reason)

RegistryShimMigrationPlanner
- plan_migration(shim) -> RegistryShimMigrationPlan

RegistryShimRemovalPlanner
- plan_removal(shim) -> RegistryShimMigrationPlan

RegistryShimGovernanceValidator
- validate_governance(shim) -> (accepted, reason)

RegistryShimProvenanceValidator
- validate_provenance(shim) -> (accepted, reason)

RegistryShimVersionCompatibilityValidator
- validate_version_compatibility(shim) -> (accepted, reason)

RegistryShimSecurityValidator
- validate_security(shim) -> (accepted, reason)

RegistryShimPrecedenceValidator
- validate_precedence(shim) -> (accepted, reason)

---

## Contract Notes

- X.6.6 defines contract surfaces only.
- Actual removal/replacement enforcement is deferred to X.7-X.8.
- Interface outcomes must remain deterministic and replay-compatible.

---

## Error Vocabulary

- shim_boundary_violation
- shim_override_violation
- shim_governance_violation
- shim_provenance_violation
- shim_version_compatibility_violation
- shim_security_violation
- shim_precedence_violation
