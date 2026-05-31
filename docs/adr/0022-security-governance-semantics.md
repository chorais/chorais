# ADR-0022: Security Governance Semantics

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.3 Governance Integration for Security Gate
Related: ADR-0018, ADR-0019, ADR-0014

---

## Decision

Bind security gate outcomes to governance semantics by making rejection reasons, warning paths, and verification chain evidence explicit and admissibility-visible.

## Rationale

- Security outcomes are governance evidence, not implementation detail.
- Override and migration paths require transparent, policy-auditable signaling.

## Consequences

Positive:
- deterministic governance/audit integration surface
- explicit preconditions for loader/discovery admission

Trade-offs:
- downstream governance envelopes must consume security gate outputs

## Validation

Governance semantics defined in:
- docs/design/x6-loader-discovery-security-gate-specification.md
- chorais/execution/registry_security_gate_contract.py
