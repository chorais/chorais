# chorais validate

Validate a chord file for runtime compatibility.

## Synopsis

```bash
chorais validate <path> [--encoding <ENCODING>] [--verbose]
```

## Description

`chorais validate` validates a Chord source file for runtime compatibility. It checks the file against the runtime's expectations and reports whether it is compatible, with optional verbose diagnostics.

Key features:
- Validates `.chord` source files for runtime compatibility
- Configurable file encoding
- Verbose output for detailed diagnostics

## Arguments

- `<path>` — Path to the `.chord` source file (required)

## Options

- `--encoding <ENCODING>` — File encoding for reading source (default: `utf-8`)
- `--verbose` — Verbose output

## Examples

### Validate a chord file

```bash
chorais validate program.chord
```

### Validate with a custom encoding

```bash
chorais validate program.chord --encoding iso-8859-1
```

### Validate with verbose output

```bash
chorais validate program.chord --verbose
```

## Related Commands

- [`chorais validate-chord`](./validate-chord.md) — Transport chord validation payload
- [`chorais run`](./run.md) — Execute a Chord file through the runtime
- [`chorais exec-scena`](./exec-scena.md) — Execute scena from run_id or JSON spec

## See Also

- [User Guide: Runtime Execution](../../user/sutarti/03-execution-commands.md)
- [CLI Architecture](../../design/architecture/README.md)
