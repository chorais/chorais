# ADR-0021: Registry Tamper Detection Model

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.3 Tamper Detection Stage
Related: ADR-0018

---

## Decision

Model tamper detection as an explicit gate stage with terminal rejection for detected tampering.

## Rationale

- Tamper states must be surfaced before provenance/trust/governance stages to preserve fail-closed semantics.

## Consequences

Positive:
- deterministic hard-stop behavior on tamper detection
- canonical tamper evidence in metadata and chain

Trade-offs:
- hash and manifest provenance dependencies required for robust deployments

## Validation

Tamper stage contract implemented in:
- TamperDetector protocol
- run_loader_discovery_security_gate(...) stage 2
