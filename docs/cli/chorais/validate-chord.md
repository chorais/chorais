# chorais validate-chord

Transport chord validation payload for file/uri sources.

## Synopsis

```bash
chorais validate-chord <source> [--json] [--pretty]
```

## Description

`chorais validate-chord` transports a chord validation payload for a given source, which may be a chord file path or a `file://` URI. It produces the validation payload for the specified source.

Key features:
- Validates chord sources by file path or `file://` URI
- Produces a transportable validation payload
- JSON output with optional pretty-printing

## Arguments

- `<source>` — Chord file path or `file://` URI (required)

## Options

- `--json` — Output the result as JSON
- `--pretty` — Pretty-print the output

## Examples

### Validate a chord file

```bash
chorais validate-chord path/to/program.chord --json
```

### Validate a chord file via file URI

```bash
chorais validate-chord file:///path/to/program.chord --json
```

### Validate with pretty-printed output

```bash
chorais validate-chord path/to/program.chord --json --pretty
```

## Related Commands

- [`chorais validate`](./validate.md) — Validate a chord file for runtime compatibility
- [`chorais exec-scena`](./exec-scena.md) — Execute scena from run_id or JSON spec
- [`chorais run`](./run.md) — Execute a Chord file through the runtime

## See Also

- [User Guide: Runtime Execution](../../user/sutarti/03-execution-commands.md)
- [CLI Architecture](../../design/architecture/README.md)
