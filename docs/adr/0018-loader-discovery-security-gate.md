# ADR-0018: Loader/Discovery Security Gate

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.3 Loader/Discovery Security Gate
Related: ADR-0007, ADR-0010, ADR-0014

---

## Decision

Adopt a canonical eight-stage fail-closed security verification gate at the loader/discovery boundary for all registry entry admissions.

## Rationale

- X.6.IA identified missing cryptographic verification pipeline and trust model.
- Admission-time controls are required to close supply-chain exposure before runtime usage.

## Consequences

Positive:
- explicit pre-runtime security admission policy
- deterministic verification evidence for governance and replay

Trade-offs:
- additional loader/discovery verification complexity
- migration policy required for unsigned legacy entries

## Validation

Contract implementation:
- chorais/execution/registry_security_gate_contract.py
- docs/design/x6-loader-discovery-security-gate-specification.md
