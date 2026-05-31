# Chord Ensemble Overview (X.10.N)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

## Purpose
X.10.N consolidates all ecosystem surfaces into a top-level `ensemble/` namespace while preserving frozen core behavior.

## Consolidated Modules
- `ensemble/providers`
- `ensemble/personas`
- `ensemble/scena_library`
- `ensemble/cli`
- `ensemble/lsp`
- `ensemble/docs`
- `ensemble/examples`
- `ensemble/onboarding`
- legacy ecosystem modules under `ensemble/*_legacy`

## Governance and Compatibility
- frozen language/runtime contracts unchanged
- deterministic ordering and build contracts preserved
- additive compatibility shims retained for legacy import paths

## Related
- [Ensemble Structure](./chord-ensemble-structure.md)
- [Ensemble Governance](./chord-ensemble-governance.md)
- [Onboarding (X.10.8)](./chord-onboarding.md)
