# X.6.9 Registry Governance Metadata Policy

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

Version: X.6.9
Date: 2026-04-13
Status: Canonical Policy

## Invariants
- governance metadata merge outcomes must be deterministic
- canonical pillars cannot be shadowed by extensions
- lifecycle metadata ordering must be valid

## Governance Semantics
- identity/capability/behavioral/lifecycle/ethics/compatibility/forensics/envelope semantics are binding
- metadata must remain compatible with admissibility and registry contracts

## Error Semantics
- metadata_schema_violation
- metadata_merge_violation
- metadata_override_violation
- metadata_lifecycle_violation

## Extension Points
- federated governance metadata overlays
- remote governance attestation metadata

## Lifecycle Rules
- attach at entry admission
- propagate through lowering and scena construction
- validate merge/override operations at policy boundaries
