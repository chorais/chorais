# ADR-0041: Registry Contract Test Matrix

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Status: Accepted
Date: 2026-04-13

## Context

X.6.0 through X.6.6 defined canonical registry contracts but test coverage remained fragmented across loaders, governance checks, and category-specific suites.

X.7 and X.8 require a deterministic, contract-aligned matrix that can be used as enforcement substrate.

## Decision

Adopt a canonical Registry Contract Test Matrix model in X.6.7 that maps:
- X.6 contract identifiers
- required test categories
- required test cases
- required invariants
- required fixture references
- required error semantics

## Consequences

Positive:
- deterministic contract validation baseline for X.7/X.8
- explicit test obligations by contract
- reduced drift across registry subsystems

Tradeoffs:
- requires matrix maintenance as contracts evolve
- legacy tests must be migrated to matrix categories over time
