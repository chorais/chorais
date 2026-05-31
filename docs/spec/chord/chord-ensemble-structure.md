# Chord Ensemble Structure (X.10.N)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

## Top-Level Namespace
`ensemble/` is the canonical home for ecosystem surfaces.

## Deterministic Metadata
- `ensemble/index.json`: module index with deterministic ordering and provenance metadata
- `ensemble/freeze_manifest_x10.json`: deterministic file list + hash manifest for ecosystem freeze

## Migration Highlights
- X.10 providers/personas/scena library migrated from `chorais/x10/*`
- CLI extension and onboarding surfaces migrated under `ensemble/cli`
- LSP/docs/examples/onboarding migrated from `ecosystem/*`
- early ecosystem modules migrated as `*_legacy` packages under `ensemble/`

## Related
- [Ensemble Overview](./chord-ensemble-overview.md)
- [Documentation Site (X.10.6)](./chord-docs-site.md)
- [Example Gallery (X.10.7)](./chord-example-gallery.md)
