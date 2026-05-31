# Chord Scena Templates (X.10.3)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Scena Library](./chord-scena-library.md)
- [Scena Macros](./chord-scena-macros.md)

## Template Schema
Each template defines:
- `template_id`
- `description`
- `expansion_metadata`
- `scena_compatibility`
- `deterministic_lowering_guarantees`
- `parameter_schema`
- `scena_source`

## Reusable Templates In Core Patterns
1. `single_stage_bootstrap`
2. `two_stage_handoff`
3. `policy_guarded_stage`

Each template is parameterised and rendered by deterministic placeholder replacement.

## Template Parameter Schema
Parameters declare:
- `name`
- `type` (`string`, `int`, `float`, `bool`)
- `required`
- `default` (optional)

## Example: Template Rendering

```python
from ensemble.scena_library import ScenaLibraryRegistryX103

registry = ScenaLibraryRegistryX103()
registry.load()

source = registry.render_template(
    "two_stage_handoff",
    {"scena_name": "HandoffDemo", "source_mode": "expand"},
)
```

The rendered source can be fed directly into existing frozen parsing/lowering/canonicalisation/execution APIs.
