# Chord Scena Macros (X.10.3)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Scena Library](./chord-scena-library.md)
- [Scena Templates](./chord-scena-templates.md)

## Data-Only Macro Model
Macros are data-only expansion mappings. They do not add semantics or new scena constructs.

Macro schema:
- `macro_id`
- `description`
- `template_id`
- `parameter_schema`
- `expansion_mapping`

## Core Macros
1. `quickstart_bootstrap` -> `single_stage_bootstrap`
2. `strict_guard_check` -> `policy_guarded_stage`

## Deterministic Expansion
Macro rendering applies deterministic steps:
1. Validate required macro parameters.
2. Merge `expansion_mapping` with provided parameters.
3. Enforce non-deterministic token rejection.
4. Render the target template with sorted placeholder substitution.

## Example: Macro Rendering

```python
from ensemble.scena_library import ScenaLibraryRegistryX103

registry = ScenaLibraryRegistryX103()
registry.load()

source = registry.render_macro(
    "quickstart_bootstrap",
    {"scena_name": "MacroDemo"},
)
```
