# ADR-0055: Golden Test Integration Model

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Status: Accepted
Date: 2026-04-13

## Context

Architecture and governance docs can drift from implementation if not coupled to deterministic tests.

## Decision

Adopt deterministic regeneration golden tests for diagrams and policies, plus schema/invariant golden tests for X.6 contract modules.

## Consequences

Positive:
- CI fails on architecture/governance drift
- schema and invariant regressions are surfaced early

Tradeoffs:
- generator/test maintenance required as contract surfaces evolve
