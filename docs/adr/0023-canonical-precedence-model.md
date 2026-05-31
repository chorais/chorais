# ADR-0023: Canonical Precedence Model

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Date: 2026-04-13
Status: Proposed
Context: X.6.4 Precedence and Overlay Consolidation
Related: ADR-0004, ADR-0018

---

## Decision

Adopt one canonical precedence hierarchy across loader, discovery, runtime hub, and overlay paths.

## Rationale

- precedence fragmentation causes drift and replay nondeterminism
- a single hierarchy is required for governance-aligned determinism

## Consequences

Positive:
- unified precedence semantics across all surfaces
- deterministic ordering contract for downstream enforcement

Trade-offs:
- migration effort for legacy precedence paths

## Validation

Contract model defined in:
- chorais/execution/registry_precedence_overlay_contract.py
- docs/design/x6-precedence-overlay-consolidation-specification.md
