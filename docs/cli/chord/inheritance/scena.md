# `chord inheritance scena`

Show comprehensive scena inheritance diagnostics (shorthand).

## Synopsis

```bash
chord inheritance scena <path> [OPTIONS]
```

## Description

This command is a convenient shorthand that combines all inheritance diagnostics in one call.

**Equivalent to:**
```bash
chord inspect scena <path> --origins --inheritance --conflicts --traces
```

## Arguments

- **`path`** — Path to the .chord source file (required)

## Options

### Display Options

#### `--quiet`

Show only conflicts. Suppress origins, inheritance chain, and traces.

**Example:**
```bash
chord inheritance scena program.chord --quiet
```

**Output:**
```
Scena: MyScena

Conflicts Detected: 0
✓ No inheritance conflicts
```

### Output Options

#### `--output {text|json|yaml}`

Output format (default: text).

**Example:**
```bash
chord inheritance scena program.chord --output json
```

#### `--no-color`

Disable ANSI colors.

**Example:**
```bash
chord inheritance scena program.chord --no-color > diagnostics.txt
```

#### `--encoding <encoding>`

File encoding (default: utf-8).

**Example:**
```bash
chord inheritance scena program.chord --encoding iso-8859-1
```

## Examples

### Show all diagnostics
```bash
chord inheritance scena program.chord
```

**Output:**
```
Scena: MyScena

Origins:
  metadata.owner → BaseScena@1.0
  stages.Start   → MyScena@1.0

Parent Chain:
  BaseScena@1.0 → MyScena@1.0

Merge Report:
  Total merged:        2 elements
  Overrides applied:   1
  New elements:        1
  Inherited unchanged: 0

Conflicts Detected: 0
✓ No inheritance conflicts

Inheritance Traces: 2
  [1] BaseScena@1.0.metadata.owner → MyScena@1.0.metadata.owner (override)
  [2] BaseScena@1.0.stages.Start → MyScena@1.0 (inherit)
```

### Show conflicts only
```bash
chord inheritance scena program.chord --quiet
```

### Get JSON output
```bash
chord inheritance scena program.chord --output json
```

### Save to file without colors
```bash
chord inheritance scena program.chord --no-color > scena-diagnostics.txt
```

### Process with jq
```bash
chord inheritance scena program.chord --output json | \
  jq '{scena: .scena, extends: .extends, conflicts: .conflict_count}'
```

## Related Commands

- [`chord inspect scena`](../inspect/scena.md) — Individual flag control
- [`chord inheritance assembly`](./assembly.md) — Assembly diagnostics
- [`chord inheritance`](./index.md) — Main inheritance command
- [`chord inspect`](../inspect/index.md) — Main inspect command

## See Also

- [User Guide: Inheritance Diagnostics](../../../user/chord/inheritance-diagnostics.md)
- [CLI Help: Inheritance Commands](../../../user/chord/cli-inheritance-help.md)
