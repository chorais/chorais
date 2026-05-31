# ADR-0010: Registry Provenance Contract

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.1 Registry Provenance Contract
Related: ADR-0002, ADR-0005

---

## Decision

Adopt a first-class canonical provenance contract for all registry entries, with immutable typed fields, deterministic canonical serialization, and replay-compatible hashing semantics.

## Rationale

- X.6.IA identified provenance schema fragmentation.
- Governance and replay depend on stable provenance semantics.
- X.6.2-X.6.9 require a shared provenance substrate.

## Consequences

Positive:
- deterministic source attribution
- auditable trust and tamper semantics
- explicit migration boundary for legacy entries

Trade-offs:
- larger metadata surface
- stricter validation burden on loader/discovery

## Validation

Implemented surfaces:
- chorais/execution/registry_provenance_contract.py
- docs/design/x6-registry-provenance-contract-specification.md
