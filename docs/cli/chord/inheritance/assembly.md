# `chord inheritance assembly`

Show comprehensive assembly inheritance diagnostics (shorthand).

## Synopsis

```bash
chord inheritance assembly <path> [OPTIONS]
```

## Description

This command is a convenient shorthand that combines all assembly inheritance diagnostics in one call.

**Equivalent to:**
```bash
chord inspect assembly <path> --origins --inheritance --conflicts --traces
```

## Arguments

- **`path`** — Path to the .chord source file (required)

## Options

### Display Options

#### `--quiet`

Show only conflicts. Suppress origins, inheritance chain, and traces.

**Example:**
```bash
chord inheritance assembly program.chord --quiet
```

### Output Options

#### `--output {text|json|yaml}`

Output format (default: text).

**Example:**
```bash
chord inheritance assembly program.chord --output json
```

#### `--no-color`

Disable ANSI colors.

**Example:**
```bash
chord inheritance assembly program.chord --no-color > diagnostics.txt
```

#### `--encoding <encoding>`

File encoding (default: utf-8).

**Example:**
```bash
chord inheritance assembly program.chord --encoding iso-8859-1
```

## Examples

### Show all diagnostics
```bash
chord inheritance assembly program.chord
```

### Show conflicts only
```bash
chord inheritance assembly program.chord --quiet
```

### Get JSON output
```bash
chord inheritance assembly program.chord --output json
```

### Save to file without colors
```bash
chord inheritance assembly program.chord --no-color > assembly-diagnostics.txt
```

## Related Commands

- [`chord inspect assembly`](../inspect/assembly.md) — Individual flag control
- [`chord inheritance scena`](./scena.md) — Scena diagnostics
- [`chord inheritance`](./index.md) — Main inheritance command
- [`chord inspect`](../inspect/index.md) — Main inspect command

## See Also

- [User Guide: Inheritance Diagnostics](../../../user/chord/inheritance-diagnostics.md)
- [CLI Help: Inheritance Commands](../../../user/chord/cli-inheritance-help.md)
