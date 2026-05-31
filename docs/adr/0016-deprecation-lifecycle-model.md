# ADR-0016: Deprecation Lifecycle Model

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.2 Governance-First Version Lifecycle
Related: ADR-0014

---

## Decision

Adopt a four-stage monotonic deprecation lifecycle:
- active
- soft_deprecation
- hard_deprecation
- removed

## Rationale

- Enables safe evolution without abrupt breakage.
- Supports governance review gates before terminal removal.
- Preserves execution stability with warning-first behavior.

## Consequences

Positive:
- explicit migration runway
- deterministic terminal rejection semantics

Trade-offs:
- policy management overhead for stage transitions and reviews

## Validation

Lifecycle contract documented and modeled in:
- chorais/execution/registry_version_compatibility_contract.py
- docs/design/x6-registry-version-compatibility-policy-specification.md
