# Chord Documentation Site (X.10.6)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Chord Docs Versioning](./chord-docs-versioning.md)
- [Chord Docs Navigation](./chord-docs-navigation.md)
- [Documentation Publication Bundle (X.M.6)](./chord-documentation-publication-bundle-xm6.md)

## Purpose
X.10.6 introduces a deterministic static documentation site generator that publishes:
- frozen X.M.8/X.M.6 documentation corpus
- additive ecosystem docs from X.10.1 through X.10.5

## Generator
Implementation:
- `ensemble/docs/site_builder.py`

Templates:
- `ensemble/docs/templates/base.html`
- `ensemble/docs/templates/page.html`
- `ensemble/docs/templates/index.html`
- `ensemble/docs/templates/search.html`

Bundles:
- `ensemble/docs/bundles/xm8/bundle.json`
- `ensemble/docs/bundles/x10/bundle.json`

## Build Example

```python
from ensemble.docs.site_builder import build_site

result = build_site()
print(result)
```

Outputs include deterministic HTML pages and `search-index.json`.
