# ADR-0053: Canonical Architecture Diagram Set

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Status: Accepted
Date: 2026-04-13

## Context

Architecture diagrams existed but lacked a deterministic governance anchor tied to CI drift detection.

## Decision

Define a canonical X.6 architecture diagram set under docs/architecture and include deterministic golden tests that compare regenerated diagrams with committed versions.

## Consequences

Positive:
- architecture drift becomes visible and test-failing
- X.7-X.8 inherit a stable architectural baseline

Tradeoffs:
- diagram updates must be synchronized with implementation semantics
