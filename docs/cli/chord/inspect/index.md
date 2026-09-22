# `chord inspect` Command

Inspect various diagnostics artifacts from Chord programs.

## Synopsis

```bash
chord inspect {scena|ir|effective-ir|assembly} <path> [OPTIONS]
```

## Description

The `inspect` command provides deterministic inspection of Chord diagnostics artifacts at different stages of the pipeline.

### Targets

- **`scena`** — Scena diagnostics (includes inheritance information since H.3.4)
- **`ir`** — Intermediate representation (IR) diagnostics
- **`effective-ir`** — Final effective IR with optimizations
- **`assembly`** — Assembly diagnostics (includes inheritance information since H.3.4)

## Subcommands

### [`chord inspect scena`](./scena.md)

Inspect scena diagnostics with inheritance diagnostics capabilities.

**Features:**
- Show origin map (where elements came from)
- Show parent chain and merge statistics
- Detect inheritance conflicts
- Show inheritance traces
- Verify round-trip stability

**Example:**
```bash
chord inspect scena program.chord --origins
```

### [`chord inspect ir`](./ir.md)

Inspect intermediate representation artifacts.

**Example:**
```bash
chord inspect ir program.chord
```

### [`chord inspect effective-ir`](./effective-ir.md)

Inspect effective IR (final IR with all optimizations applied).

**Example:**
```bash
chord inspect effective-ir program.chord
```

### [`chord inspect assembly`](./assembly.md)

Inspect assembly diagnostics with inheritance diagnostics capabilities.

**Features:**
- Same as scena inspection but for assemblies
- Show assembly origins, inheritance chain, conflicts, traces

**Example:**
```bash
chord inspect assembly program.chord --origins
```

## Global Options

All targets support:

- **`--encoding <encoding>`** — File encoding (default: utf-8)
- **`--output {text|json|yaml}`** — Output format (default: text)
- **`--no-color`** — Disable ANSI colors

### Inheritance-Specific Options

Available for `scena` and `assembly` targets (H.3.4+):

- **`--origins`** — Show origin map
- **`--inheritance`** — Show parent chain and merge report
- **`--conflicts`** — Detect inheritance conflicts
- **`--traces`** — Show inheritance traces
- **`--round-trip`** — Verify round-trip stability

## Examples

### Inspect scena
```bash
chord inspect scena program.chord --origins
chord inspect scena program.chord --inheritance --output json
chord inspect scena program.chord --conflicts
```

### Inspect IR
```bash
chord inspect ir program.chord
chord inspect ir program.chord --output json
```

### Inspect effective-IR
```bash
chord inspect effective-ir program.chord
```

### Inspect assembly
```bash
chord inspect assembly program.chord --origins
chord inspect assembly program.chord --inheritance
```

## Related Commands

- [`chord inheritance`](../inheritance/index.md) — Shorthand for full inheritance diagnostics
- [`chord explain`](../explain/index.md) — Stage-by-stage diagnostics summary
- [`chord visualise`](../visualise/index.md) — Generate Mermaid diagrams

## See Also

- [Detailed scena inspection documentation](./scena.md)
- [Detailed assembly inspection documentation](./assembly.md)
- [User Guide: Inheritance Diagnostics](../../../user/chord/inheritance-diagnostics.md)
