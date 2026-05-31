# ADR-0031: Governance Metadata Override Semantics

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.5 Metadata Override Contract
Related: ADR-0030

---

## Decision

Define metadata override semantics with explicit override validation interfaces and canonical override violation errors.

## Rationale

- override behavior is high-risk and must be policy-auditable
- explicit contract prevents bypass and drift across categories/surfaces

## Consequences

Positive:
- deterministic override validation contract
- improved governance transparency and diagnostics

Trade-offs:
- override enforcement remains deferred to X.6.6-X.6.9

## Validation

Override contract interface defined in:
- GovernanceMetadataOverrideValidator in registry_governance_metadata_contract.py
