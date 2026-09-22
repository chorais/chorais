# `chord inspect effective-ir`

Inspect effective IR (final IR with all optimizations applied).

## Synopsis

```bash
chord inspect effective-ir <path> [OPTIONS]
```

## Description

The `inspect effective-ir` command provides detailed inspection of the effective IR, which is the final, optimized intermediate representation after all lowering passes have been applied.

The effective IR represents the executable state machine that will be used for runtime execution.

## Arguments

- **`path`** — Path to the .chord source file (required)

## Options

### Output Options

#### `--output {text|json|yaml}`

Output format (default: text).

**Example:**
```bash
chord inspect effective-ir program.chord --output json
```

#### `--no-color`

Disable ANSI colors.

**Example:**
```bash
chord inspect effective-ir program.chord --no-color > effective-ir.txt
```

#### `--encoding <encoding>`

File encoding (default: utf-8).

**Example:**
```bash
chord inspect effective-ir program.chord --encoding iso-8859-1
```

## Examples

### Show effective IR in text format
```bash
chord inspect effective-ir program.chord
```

### Show effective IR in JSON format
```bash
chord inspect effective-ir program.chord --output json
```

### Show effective IR in YAML format
```bash
chord inspect effective-ir program.chord --output yaml
```

### Pipe to file without colors
```bash
chord inspect effective-ir program.chord --no-color > effective-ir.txt
```

## Related Commands

- [`chord inspect ir`](./ir.md) — Inspect unoptimized IR
- [`chord inspect scena`](./scena.md) — Inspect scena (higher level)
- [`chord inspect`](./index.md) — Main inspect command

## See Also

- [Developer Guide: IR Architecture](../../../design/architecture/ir-dependency-graph.md)
- [Batch H.3 Implementation](../../../deliverables/HITL-3-BatchH/README.md)
