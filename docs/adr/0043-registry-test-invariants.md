# ADR-0043: Registry Test Invariants

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Status: Accepted
Date: 2026-04-13

## Context

X.6 contracts rely on deterministic semantics, but current tests do not consistently encode deterministic invariants as explicit matrix requirements.

## Decision

Define canonical deterministic test invariants in X.6.7:
- deterministic_replay
- deterministic_serialization
- deterministic_precedence
- deterministic_provenance
- deterministic_compatibility
- deterministic_security_verification
- deterministic_metadata_merging

All test cases must reference applicable invariant identifiers.

## Consequences

Positive:
- deterministic behavior becomes verifiable contract requirement
- replay safety is testable across categories
- matrix validators can detect missing invariant bindings

Tradeoffs:
- invariant definitions must be maintained with semantic changes
