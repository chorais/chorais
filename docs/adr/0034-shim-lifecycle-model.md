# ADR-0034: Shim Lifecycle Model

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.6 Lifecycle Governance for Legacy Shims
Related: ADR-0033

---

## Decision

Adopt six-stage shim lifecycle:
- introduction
- active_compatibility
- constrained_compatibility
- soft_deprecation
- hard_deprecation
- removal

## Rationale

- staged lifecycle prevents abrupt breakage and unmanaged debt

## Consequences

Positive:
- governance-controlled shim evolution
- explicit posture at each lifecycle stage

Trade-offs:
- lifecycle management overhead

## Validation

Lifecycle model encoded by RegistryShimLifecycleStage and shim metadata contract.
