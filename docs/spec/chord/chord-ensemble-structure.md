# Chord Ensemble Structure (X.10.N)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: v1.0 active ecosystem structure

## Top-Level Namespace
`ensemble/` is the canonical home for active ecosystem surfaces.

## Active Modules
- `ensemble/providers`
- `ensemble/personas`
- `ensemble/scena_library`
- `ensemble/cli`
- `ensemble/lsp`
- `ensemble/docs`
- `ensemble/examples`
- `ensemble/onboarding`
- `ensemble/workspace`

## Deterministic Metadata
- `ensemble/index.json`: deterministic module index and provenance metadata
- `ensemble/freeze_manifest_x10.json`: deterministic file list and hash manifest for active ecosystem surfaces

## Archived Legacy Surfaces
Legacy ecosystem modules have been moved to precleanup archive storage:
- `code-archive/v1.0-precleanup/ensemble/cluster_legacy`
- `code-archive/v1.0-precleanup/ensemble/governor_legacy`
- `code-archive/v1.0-precleanup/ensemble/ingress_legacy`
- `code-archive/v1.0-precleanup/ensemble/persona_legacy`
- `code-archive/v1.0-precleanup/ensemble/pipes_legacy`
- `code-archive/v1.0-precleanup/ensemble/providers_legacy`

## Related
- [Ensemble Overview](./chord-ensemble-overview.md)
- [Documentation Site (X.10.6)](./chord-docs-site.md)
- [Example Gallery (X.10.7)](./chord-example-gallery.md)
