# ADR-0048: Federation Trust Model

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Status: Accepted
Date: 2026-04-13

## Context

Federation requires explicit trust anchors and downgrade semantics to avoid authority drift.

## Decision

Adopt anchor-first trust semantics with explicit boundaries, inheritance constraints, override requirements, downgrade fail-closed behavior, and trust provenance requirements.

## Consequences

Positive:
- trust transitions become auditable and governance-visible
- prevents implicit trust escalation across federation boundaries

Tradeoffs:
- stricter trust constraints may require explicit operational exceptions later
