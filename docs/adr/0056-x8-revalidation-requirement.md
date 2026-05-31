# ADR-0056: X.8 Re-Validation Requirement

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Status: Accepted
Date: 2026-04-13

## Context

X.7 population and X.8 scena execution can introduce implementation-driven drift relative to X.6 contract artifacts.

## Decision

Make end-of-X.8 re-validation mandatory for all X.6 artifacts, including diagrams, policies, schemas, invariants, ADR references, extension points, and golden tests.

Required outputs:
- conformance report
- drift analysis
- remediation tickets for unresolved drift

## Consequences

Positive:
- governance loop is closed before X.9 tooling closure
- architectural drift is explicitly governed

Tradeoffs:
- end-of-X.8 requires dedicated validation execution
