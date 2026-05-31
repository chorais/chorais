# Chord Ensemble Governance (X.10.N)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

## Scope Boundaries
The `ensemble/` consolidation is ecosystem-only and does not alter frozen core contracts.

Not changed:
- frozen runtime/language/scena/IR/grammar/EBNF surfaces
- frozen governance metadata model
- frozen X.M.6 documentation contracts

## Freeze Artifacts
- `ensemble/index.json`
- `ensemble/freeze_manifest_x10.json`

These files provide deterministic inventory and integrity baselines for post-consolidation validation.

## Operational Notes
- ensemble modules remain deterministic by design
- compatibility shims are additive and non-semantic
- docs/example/onboarding surfaces reference `ensemble/*` paths

## Related
- [Ensemble Overview](./chord-ensemble-overview.md)
- [Ensemble Structure](./chord-ensemble-structure.md)
