# ADR-0050: Federation Conflict Arbitration Rules

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Status: Accepted
Date: 2026-04-13

## Context

Federated sources can produce conflicting entries and metadata surfaces without a unified arbitration contract.

## Decision

Adopt explicit policy-driven conflict arbitration semantics covering entries, metadata, provenance, versions, security metadata, and governance metadata, with fail-closed behavior when constraints are unsatisfied.

## Consequences

Positive:
- predictable conflict outcomes
- reduced arbitration ambiguity for X.7-X.8 implementation

Tradeoffs:
- fail-closed behavior may require governance-managed recovery paths
