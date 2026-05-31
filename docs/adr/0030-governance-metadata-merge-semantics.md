# ADR-0030: Governance Metadata Merge Semantics

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.5 Metadata Merge and Inheritance Semantics
Related: ADR-0028

---

## Decision

Define merge semantics at contract level through explicit merge interface and canonical error vocabulary, while deferring enforcement implementation.

## Rationale

- merge behavior is currently fragmented and must be normalized before enforcement tickets
- explicit contract enables deterministic downstream implementation

## Consequences

Positive:
- clear merge contract for X.6.6+ implementation
- conflict handling vocabulary standardized

Trade-offs:
- merge execution remains deferred to future ticket scope

## Validation

Merge contract interface defined in:
- GovernanceMetadataMerger in registry_governance_metadata_contract.py
