# Chord Docs Navigation (X.10.6)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Chord Documentation Site](./chord-docs-site.md)
- [Chord Docs Versioning](./chord-docs-versioning.md)

## Navigation Model
The generated site navigation includes:
1. Version groups (`X.M.8 Frozen`, `X.10 Ecosystem`)
2. Deterministic page lists for each version
3. Utility section containing search entrypoint

## Cross-Linking
Markdown links to known `.md` documents are normalized to stable site URLs:
- source link: `./chord-cli-extensions.md`
- generated link: `/x10/chord-cli-extensions/`

Invalid markdown links to unknown `.md` targets fail the build.

## Example Gallery Placeholder
An example gallery index placeholder is included by navigation and index structure in preparation for X.10.7 onboarding/gallery expansion.
