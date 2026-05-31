# ADR-0042: Registry Test Taxonomy

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Status: Accepted
Date: 2026-04-13

## Context

Registry tests are distributed across domains and often use inconsistent categorization, reducing traceability from contract to test obligations.

## Decision

Standardize on canonical test categories:
- contract
- invariant
- error semantic
- governance
- provenance
- version compatibility
- security gate
- precedence
- metadata
- shim lifecycle
- federation readiness

## Consequences

Positive:
- unified classification for all X.6-derived tests
- easier gap analysis and compliance reporting
- deterministic matrix evaluation per category

Tradeoffs:
- taxonomy extension must remain additive
- existing tests need category mapping updates
