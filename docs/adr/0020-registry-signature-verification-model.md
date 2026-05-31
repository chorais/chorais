# ADR-0020: Registry Signature Verification Model

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.3 Signature Verification Stage
Related: ADR-0018

---

## Decision

Model signature verification as an explicit gate stage with canonical status outcomes and deterministic rejection semantics.

## Rationale

- Signature checks must be explicit and stage-localized.
- Signature outcomes must produce deterministic rejection reasons and evidence.

## Consequences

Positive:
- clear separation of authenticity concerns
- auditable signature decision trace in verification_chain

Trade-offs:
- signature policies and authority material are managed out-of-band

## Validation

Signature stage contract implemented in:
- SignatureVerifier protocol
- run_loader_discovery_security_gate(...) stage 1
