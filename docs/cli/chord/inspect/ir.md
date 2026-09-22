# `chord inspect ir`

Inspect intermediate representation (IR) diagnostics.

## Synopsis

```bash
chord inspect ir <path> [OPTIONS]
```

## Description

The `inspect ir` command provides detailed inspection of the intermediate representation (IR), which is the first stage of lowering from parsed Chord source code.

The IR captures structural information about scenas, stages, transitions, and other language constructs before optimization and specialization.

## Arguments

- **`path`** — Path to the .chord source file (required)

## Options

### Output Options

#### `--output {text|json|yaml}`

Output format (default: text).

**Example:**
```bash
chord inspect ir program.chord --output json
```

#### `--no-color`

Disable ANSI colors.

**Example:**
```bash
chord inspect ir program.chord --no-color > ir.txt
```

#### `--encoding <encoding>`

File encoding (default: utf-8).

**Example:**
```bash
chord inspect ir program.chord --encoding iso-8859-1
```

## Examples

### Show IR in text format
```bash
chord inspect ir program.chord
```

### Show IR in JSON format
```bash
chord inspect ir program.chord --output json
```

### Show IR in YAML format
```bash
chord inspect ir program.chord --output yaml
```

### Pipe to file without colors
```bash
chord inspect ir program.chord --no-color > ir.txt
```

## Related Commands

- [`chord inspect scena`](./scena.md) — Inspect scena (higher level)
- [`chord inspect effective-ir`](./effective-ir.md) — Inspect effective IR (optimized)
- [`chord inspect`](./index.md) — Main inspect command

## See Also

- [Developer Guide: IR Architecture](../../../design/architecture/ir-dependency-graph.md)
- [Batch H.3 Implementation](../../../deliverables/HITL-3-BatchH/README.md)
