# ADR-0044: Registry Test Error Semantics

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Status: Accepted
Date: 2026-04-13

## Context

Error assertions in current tests vary across domains and can blur provenance, compatibility, security, precedence, metadata, shim, and governance failures.

## Decision

Adopt canonical test error domains in X.6.7:
- provenance_error
- compatibility_error
- security_error
- precedence_error
- metadata_error
- shim_error
- governance_error

Each error domain maps to typed matrix-level exceptions and test expectations.

## Consequences

Positive:
- deterministic and category-specific failure assertions
- improved enforcement traceability for X.7/X.8
- easier cross-suite error normalization

Tradeoffs:
- legacy tests may require error expectation updates
