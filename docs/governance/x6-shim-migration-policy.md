# X.6.9 Shim Migration Policy

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

Version: X.6.9
Date: 2026-04-13
Status: Canonical Policy

## Invariants
- shim lifecycle transitions must be explicit
- removal criteria must be fully satisfied before removal stage
- shim behavior must remain deterministic and governance-visible

## Governance Semantics
- shim paths are subordinate to canonical contract surfaces
- shim paths cannot bypass security, precedence, provenance, or governance envelopes

## Error Semantics
- shim_boundary_violation
- shim_lifecycle_violation
- shim_removal_criteria_violation
- shim_governance_violation

## Extension Points
- shim retirement automation hooks
- shim migration diagnostics for X.9 tooling

## Lifecycle Rules
- introduction and active compatibility are temporary
- deprecation stages require migration checkpoints
- removal requires all criteria and validation gates
