# X.6.9 Registry Provenance Policy

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

Version: X.6.9
Date: 2026-04-13
Status: Canonical Policy

## Invariants
- provenance must be attached for canonical registry entries
- provenance merge outcomes must be deterministic
- provenance replay outcomes must be deterministic

## Governance Semantics
- provenance evidence is required for governance-aware admission
- provenance cannot be bypassed by overlays or overrides

## Error Semantics
- provenance_attachment_violation
- provenance_merge_violation
- provenance_replay_violation

## Extension Points
- remote provenance chains
- federated provenance attribution

## Lifecycle Rules
- attach at load
- inherit through resolution
- merge at overlay boundaries
- validate during replay checks
