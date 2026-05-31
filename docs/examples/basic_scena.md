# Basic Scena Example (X.14.2A)

Category: [Examples](README.md)
Related: [Start Here](../start-here.md) | [For Developers](../for-developers.md)

Source file:
- `examples/chord/basic.chord`

Validated by:
- `tests/examples/test_basic_scena_x142.py`

## What it demonstrates
- intrinsic tool lane (`intrinsic.local`)
- deterministic invocation envelopes
- replay metadata and replay sealing contract on success

## Stage flow
1. `ReadFile` invokes `file_read`.
2. `ValidateAndSplit` invokes `json_validate` and `text_split`.
3. `on_error` routes to `Complete`.

## IR snippet (conceptual)
```json
{
  "entry_stage": "ReadFile",
  "stages": {
    "ReadFile": {"invocations": ["file_read"], "transitions": ["goto ValidateAndSplit"]},
    "ValidateAndSplit": {"invocations": ["json_validate", "text_split"], "transitions": ["on_error Complete"]}
  }
}
```

## EffectiveIR snippet (conceptual)
```json
{
  "run": {"chorus": "BasicSuite@1.0.0"},
  "metadata": {"example": "x14.2A"}
}
```

## Deterministic envelope characteristics
- stable field ordering after canonicalization
- deterministic `invocation_id`
- deterministic `invocation_timestamp`
- replay payload duplicated into `replay_sealing_contract`

## Unified pipeline CLI usage

Both commands route through the same staged pipeline (`load -> scena_adapter -> ir_adapter -> effective_ir_adapter -> runtime_adapter`):

- `chord run examples/chord/basic.chord`
- `chord test examples/chord/basic.chord`

Plain-text output (no ANSI colors):

- `chord run examples/chord/basic.chord --no-color`
- `chord test examples/chord/basic.chord --no-color`

Diagnostics commands:

- `chord explain examples/chord/basic.chord`
- `chord inspect scena examples/chord/basic.chord`
- `chord inspect ir examples/chord/basic.chord`
- `chord inspect effective-ir examples/chord/basic.chord`
