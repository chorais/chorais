# Chord Docs Versioning (X.10.6)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Chord Documentation Site](./chord-docs-site.md)
- [Chord Docs Navigation](./chord-docs-navigation.md)

## Versioned Bundles
The docs site builds from bundle manifests:
- `xm8`: frozen corpus and X.M.6 publication references
- `x10`: ecosystem expansion documentation

Each bundle declares:
- `version`
- `label`
- ordered docs list (`slug`, `title`, `source_path`)

## Stable URLs
Generated URLs are stable and version-prefixed:
- `/{version}/{slug}/`

Examples:
- `/xm8/chord-language-spec/`
- `/x10/chord-provider-registry/`

## Determinism
Version and page ordering are deterministic:
- bundles sorted by `version`
- pages sorted by `slug`
- search index terms sorted lexicographically
