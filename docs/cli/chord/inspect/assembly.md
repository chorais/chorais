# `chord inspect assembly`

Inspect assembly diagnostics artifacts, including inheritance information.

## Synopsis

```bash
chord inspect assembly <path> [OPTIONS]
```

## Description

The `inspect assembly` command provides detailed inspection of assembly diagnostics artifacts. It supports the same inheritance diagnostics capabilities as [`chord inspect scena`](./scena.md).

### Use Cases

- **Find where assembly elements came from:** Use `--origins` to trace bindings back to their source
- **Understand assembly inheritance chain:** Use `--inheritance` to see the parent chain
- **Detect assembly inheritance errors:** Use `--conflicts` to find issues
- **Debug assembly composition:** Use `--traces` to see ordered list of operations

## Arguments

- **`path`** — Path to the .chord source file (required)

## Options

### Inheritance Diagnostics

#### `--origins`

Show the origin map for assembly elements.

**Example:**
```bash
chord inspect assembly program.chord --origins
```

#### `--inheritance`

Show the parent chain and merge report for assemblies.

**Example:**
```bash
chord inspect assembly program.chord --inheritance
```

#### `--conflicts`

Detect assembly inheritance conflicts.

**Example:**
```bash
chord inspect assembly program.chord --conflicts
```

#### `--traces`

Show assembly inheritance trace events.

**Example:**
```bash
chord inspect assembly program.chord --traces
```

#### `--round-trip`

Verify deterministic round-trip for assemblies.

**Example:**
```bash
chord inspect assembly program.chord --round-trip
```

### Output Options

#### `--output {text|json|yaml}`

Output format (default: text).

**Example:**
```bash
chord inspect assembly program.chord --origins --output json
```

#### `--no-color`

Disable ANSI colors.

**Example:**
```bash
chord inspect assembly program.chord --origins --no-color > assembly-origins.txt
```

#### `--encoding <encoding>`

File encoding (default: utf-8).

**Example:**
```bash
chord inspect assembly program.chord --origins --encoding iso-8859-1
```

## Examples

### Show assembly origins
```bash
chord inspect assembly program.chord --origins
```

### Show assembly inheritance chain in JSON
```bash
chord inspect assembly program.chord --inheritance --output json
```

### Detect assembly conflicts
```bash
chord inspect assembly program.chord --conflicts
```

### Show all assembly diagnostics
```bash
chord inspect assembly program.chord --origins --inheritance --conflicts --traces
```

### Show assembly traces in YAML
```bash
chord inspect assembly program.chord --traces --output yaml
```

## Related Commands

- [`chord inspect scena`](./scena.md) — Inspect scena inheritance
- [`chord inspect ir`](./ir.md) — Inspect intermediate representation
- [`chord inheritance assembly`](../inheritance/assembly.md) — Shorthand assembly diagnostics
- [`chord inspect`](./index.md) — Main inspect command

## See Also

- [User Guide: Inheritance Diagnostics](../../../user/chord/inheritance-diagnostics.md)
- [CLI Help: Inheritance Commands](../../../user/chord/cli-inheritance-help.md)
