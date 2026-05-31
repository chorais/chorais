# ADR-0024: Canonical Overlay Model

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.4 Overlay Consolidation
Related: ADR-0023

---

## Decision

Adopt typed overlay model covering workspace, scena, governance metadata, compatibility, provenance, and security overlays.

## Rationale

- overlay behavior must be explicit and contextualized
- provenance/security/version/governance context preservation is mandatory

## Consequences

Positive:
- consistent overlay contract across all layers
- deterministic overlay hashing and replay behavior

Trade-offs:
- strict validation requirements for overlay admission

## Validation

Overlay model defined in:
- RegistryOverlay in chorais/execution/registry_precedence_overlay_contract.py
