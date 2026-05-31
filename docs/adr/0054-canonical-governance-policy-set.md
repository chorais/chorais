# ADR-0054: Canonical Governance Policy Set

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Status: Accepted
Date: 2026-04-13

## Context

Governance policies were spread across multiple documents without a single golden-test-backed policy set.

## Decision

Define canonical X.6 governance policy documents for provenance, compatibility, security, precedence, governance metadata, shim migration, and federation readiness.

## Consequences

Positive:
- policy drift is test-detectable
- downstream enforcement work has policy-level contract anchors

Tradeoffs:
- policy revisions require synchronized golden updates
