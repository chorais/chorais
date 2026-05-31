# ADR-0014: Registry Version Compatibility Model

Date: 2026-04-13
Status: Proposed
Context: X.6.2 Registry Version Compatibility Policy
Related: ADR-0002, ADR-0006, ADR-0010

---

## Decision

Adopt canonical immutable version models with explicit compatibility-level and deprecation-stage semantics for all registry entries.

## Rationale

- X.6.IA identified missing evaluator and lifecycle policy.
- Version compatibility must be deterministic and governance-visible.
- Later X.6 tickets require a stable version contract substrate.

## Consequences

Positive:
- deterministic compatibility interpretation
- explicit lifecycle semantics
- clear contract for later enforcement integration

Trade-offs:
- expanded metadata requirements for entries
- explicit migration path needed for legacy version-less entries

## Validation

Implemented by:
- chorais/execution/registry_version_compatibility_contract.py
- docs/design/x6-registry-version-compatibility-policy-specification.md
