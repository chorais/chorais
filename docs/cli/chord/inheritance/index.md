# `chord inheritance` Command

Shorthand for showing comprehensive inheritance diagnostics.

## Synopsis

```bash
chord inheritance {scena|assembly} <path> [OPTIONS]
```

## Description

The `inheritance` command is a convenient shorthand that shows all inheritance diagnostics at once.

It is equivalent to:
```bash
chord inspect scena --origins --inheritance --conflicts --traces
```

### Use Cases

- **Quick diagnosis:** Get all inheritance information in one command
- **CI/CD checks:** Verify no conflicts with `--quiet` flag
- **Debugging inheritance issues:** See full context without specifying multiple flags
- **Generate reports:** Export full diagnostics to JSON or YAML

## Subcommands

### [`chord inheritance scena`](./scena.md)

Show full scena inheritance diagnostics.

**Equivalent to:**
```bash
chord inspect scena --origins --inheritance --conflicts --traces
```

**Example:**
```bash
chord inheritance scena program.chord
```

### [`chord inheritance assembly`](./assembly.md)

Show full assembly inheritance diagnostics.

**Equivalent to:**
```bash
chord inspect assembly --origins --inheritance --conflicts --traces
```

**Example:**
```bash
chord inheritance assembly program.chord
```

## Global Options

All subcommands support:

- **`--encoding <encoding>`** — File encoding (default: utf-8)
- **`--output {text|json|yaml}`** — Output format (default: text)
- **`--no-color`** — Disable ANSI colors
- **`--quiet`** — Show only conflicts (suppress origins, inheritance, traces)

## Examples

### Show all diagnostics
```bash
chord inheritance scena program.chord
chord inheritance assembly program.chord
```

### Quiet mode (conflicts only)
```bash
chord inheritance scena program.chord --quiet
```

### JSON output
```bash
chord inheritance scena program.chord --output json
```

### YAML output
```bash
chord inheritance assembly program.chord --output yaml
```

### Without colors (for logs)
```bash
chord inheritance scena program.chord --no-color > diagnostics.txt
```

## Related Commands

- [`chord inspect scena`](../inspect/scena.md) — Individual flag control
- [`chord inspect assembly`](../inspect/assembly.md) — Individual flag control
- [`chord inspect`](../inspect/index.md) — Main inspect command

## See Also

- [User Guide: Inheritance Diagnostics](../../../user/chord/inheritance-diagnostics.md)
- [CLI Help: Inheritance Commands](../../../user/chord/cli-inheritance-help.md)
