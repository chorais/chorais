# Scena IR

`ScenaIR` is built by `chord.ir.builder.IRBuilder` and validated by `chord.ir.validator.IRValidator`.

## Validation highlights
Identifier restrictions enforced in validator:
- `scena.run.name` must match strict identifier regex (`^[A-Za-z_][A-Za-z0-9_]*$`).
- scena registry keys must be valid identifiers.
- several config/map key surfaces enforce strict identifier keys.

Path validation:
- scena registry entry values must be non-empty safe path strings.
- invalid absolute/traversal-like registry paths are rejected.

## IR intent
ScenaIR preserves authored orchestration intent while still allowing unresolved references that are finalized in EffectiveIR.

## Example (conceptual)
```text
ScenaIR
  entry_stage: ReadFile
  stages:
    ReadFile:
      invocations: [file_read(...)]
      transitions: [goto ValidateAndSplit]
```
