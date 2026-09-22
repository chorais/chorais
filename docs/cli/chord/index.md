# Chord CLI Documentation Index

**Last Updated:** 2026-09-18  
**Scope:** Chord command-line interface for language operations

---

## Quick Reference

```
chord run             Execute a Chord program
chord test            Run validation pipeline with golden files
chord visualise       Generate Mermaid diagrams
chord explain         Show stage-by-stage diagnostics
chord inspect         Inspect diagnostics artifacts (scena, IR, effective-IR, assembly)
chord inheritance     Show inheritance diagnostics (shorthand alias)
```

---

## Commands

### Core Execution

- **[`chord run`](./run/index.md)** — Execute a Chord program through the runtime pipeline
- **[`chord test`](./test/index.md)** — Validate with golden file comparison

### Diagnostics & Inspection

- **[`chord explain`](./explain/index.md)** — Show stage-by-stage diagnostics summary
- **[`chord inspect`](./inspect/index.md)** — Inspect various artifact types
  - **[`inspect scena`](./inspect/scena.md)** — Inspect scena with inheritance diagnostics
  - **[`inspect ir`](./inspect/ir.md)** — Inspect intermediate representation
  - **[`inspect effective-ir`](./inspect/effective-ir.md)** — Inspect effective IR
  - **[`inspect assembly`](./inspect/assembly.md)** — Inspect assembly with inheritance
- **[`chord inheritance`](./inheritance/index.md)** — Shorthand inheritance diagnostics
  - **[`inheritance scena`](./inheritance/scena.md)** — Full scena diagnostics
  - **[`inheritance assembly`](./inheritance/assembly.md)** — Full assembly diagnostics

### Visualization

- **[`chord visualise`](./visualise/index.md)** — Generate Mermaid diagrams

---

## Output Formats

All commands support multiple output formats:

- **text** (default) — Human-readable with ANSI colors
- **json** — Machine-readable with sorted keys
- **yaml** — Simple key-value format

Example:
```bash
chord inspect scena program.chord --origins --output json
```

---

## Common Options

All commands support:

- **`--encoding <encoding>`** — File encoding (default: utf-8)
- **`--output {text|json|yaml}`** — Output format
- **`--no-color`** — Disable ANSI colors

---

## Inheritance Diagnostics (NEW in H.3.4)

The `inspect` command now supports inheritance diagnostics for scena and assembly targets:

- **`--origins`** — Show where each element came from
- **`--inheritance`** — Show parent chain and merge report
- **`--conflicts`** — Detect inheritance conflicts
- **`--traces`** — Show inheritance trace events
- **`--round-trip`** — Verify round-trip stability

Shorthand:
```bash
chord inheritance scena program.chord
```

For more details, see:
- [Inheritance Diagnostics Help](../../user/chord/cli-inheritance-help.md)
- [Inheritance Diagnostics Guide](../../user/chord/inheritance-diagnostics.md)

---

## Help

```bash
# Show main help
chord --help

# Show command-specific help
chord inspect --help
chord inspect scena --help
chord inheritance --help

# Show help for subcommand
chord inspect scena --help
chord inheritance assembly --help
```

---

## Examples

### Inspect scena origins
```bash
chord inspect scena program.chord --origins
```

### Show full inheritance diagnostics
```bash
chord inheritance scena program.chord
```

### Get conflicts as JSON
```bash
chord inspect scena program.chord --conflicts --output json
```

### Run tests with golden file updates
```bash
chord test program.chord --update-golden
```

---

## See Also

- [Chord Language Reference](../../design/language/release-v1.0-c.language.contract-definition.md)
- [User Guide: Inheritance Diagnostics](../../user/chord/inheritance-diagnostics.md)
- [Developer Guide: CLI Architecture](../../design/architecture/README.md)
- [Batch H.3 Implementation](../../deliverables/HITL-3-BatchH/README.md)
