# X.6.9 Registry Precedence Policy

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

Version: X.6.9
Date: 2026-04-13
Status: Canonical Policy

## Invariants
- precedence outcomes must be deterministic
- overlay and override semantics must be explicit
- precedence must remain governance-aware

## Governance Semantics
- local governance envelope constraints are authoritative
- precedence cannot bypass security or provenance requirements

## Error Semantics
- precedence_hierarchy_violation
- precedence_overlay_violation
- precedence_override_violation

## Extension Points
- federated precedence resolution
- multi-tenant precedence overlays

## Lifecycle Rules
- evaluate hierarchy before applying overlays
- validate overrides against governance constraints
- emit deterministic precedence decision records
