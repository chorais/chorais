# ADR-0019: Registry Trust Model

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.3 Trust Evaluation Semantics
Related: ADR-0018

---

## Decision

Adopt canonical trust levels and explicit trust-evaluation stage semantics:
- trusted
- authorized
- guest
- untrusted

## Rationale

- Trust state must be explicit, auditable, and deterministic.
- Trust decisions must integrate with governance and admissibility.

## Consequences

Positive:
- explicit trust boundary enforcement
- deterministic trust reasoning for replay diagnostics

Trade-offs:
- policy authoring overhead for trust override and downgrade paths

## Validation

Trust model implemented in:
- chorais/execution/registry_security_gate_contract.py
