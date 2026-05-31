# Basic Scena Example (X.14.2A)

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
