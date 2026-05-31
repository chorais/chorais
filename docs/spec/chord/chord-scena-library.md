# Chord Scena Library (X.10.3)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Scena Templates](./chord-scena-templates.md)
- [Scena Macros](./chord-scena-macros.md)

## Purpose
X.10.3 introduces a first-class scena library for reusable patterns and data-only expansions that flow through the frozen scena lowering, expansion, canonicalisation, and runtime execution pipeline unchanged.

## Library Schema
Each library bundle is declared via:
- `*/library.json`

Top-level schema fields:
- `schema_version`: `x10.scena.library.v1`
- `library_id`: stable library identifier
- `version`: library version
- `metadata`: deterministic metadata map
- `templates`: reusable scena template list
- `macros`: reusable data-only macro list

## Deterministic Registry Guarantees
Registry behavior is deterministic for:
1. Discovery: sorted POSIX metadata paths.
2. Loading: sorted keys for libraries/templates/macros.
3. Template selection: lexical tie-break over filtered candidates.
4. Macro selection: lexical tie-break over filtered candidates.

## Compatibility And Lowering Guarantees
Each template declares:
- `scena_compatibility`
- `deterministic_lowering_guarantees`
- `expansion_metadata`

Templates are rendered by sorted placeholder substitution and rejected if unresolved placeholders or non-deterministic tokens are present.

## Implementation References
- `chorais/x10/scena_library/schema.py`
- `chorais/x10/scena_library/registry.py`
- `chorais/x10/scena_library/bundles/core_patterns/library.json`
