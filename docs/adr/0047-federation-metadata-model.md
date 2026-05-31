# ADR-0047: Federation Metadata Model

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Status: Accepted
Date: 2026-04-13

## Context

No canonical metadata schema existed for federated sources and federation policy metadata.

## Decision

Define immutable source metadata and federation metadata contracts with deterministic serialization/hash behavior.

## Consequences

Positive:
- normalizes federation source and policy representation
- enables deterministic replay-safe validation

Tradeoffs:
- schema evolution must remain backward-compatible and semver-governed
