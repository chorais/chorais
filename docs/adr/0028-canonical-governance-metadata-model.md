# ADR-0028: Canonical Governance Metadata Model

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.5 Governance Metadata Unification
Related: ADR-0003, ADR-0023

---

## Decision

Adopt a canonical governance metadata model unifying identity, capability, behavioral, lifecycle, ethics, compatibility, forensics, and envelope semantics.

## Rationale

- governance metadata is rich but fragmented across current surfaces
- unified model is required for deterministic and replay-safe governance behavior

## Consequences

Positive:
- single governance metadata contract across registry and runtime surfaces
- reduced semantic drift and improved auditability

Trade-offs:
- migration effort for legacy metadata representations

## Validation

Canonical model defined in:
- chorais/execution/registry_governance_metadata_contract.py
- docs/design/x6-governance-metadata-unification-specification.md
