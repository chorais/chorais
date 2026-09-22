# chord-sanity

Syntax validation and round-trip testing for Chord programs.

## Synopsis

```bash
chord-sanity <directory> [--json] [--strict] [--summary] [--max-depth <N>] [--ignore <PATTERN>] [--fail-fast] [--output <FILE>]
```

## Description

`chord-sanity` validates Chord source files for syntax correctness and performs round-trip testing to ensure programs can be parsed, compiled, and serialized consistently. This is essential for continuous integration and development workflows.

Key features:
- Syntax validation for all `.chord` files in a directory
- Round-trip testing (parse → compile → serialize → re-parse)
- Strict mode (warnings as errors)
- Pattern-based directory ignoring
- JSON output for CI/CD integration
- Fail-fast mode for quick validation

## Arguments

- `<directory>` — Directory to scan for `*.chord` files (required). If not a directory, the command errors.

## Options

- `--json` — Output as JSON (default: text)
- `--strict` — Treat warnings as errors
- `--summary` — Only print summary (no details)
- `--max-depth <N>` — Limit recursion depth
- `--ignore <PATTERN>` — Ignore directory (repeatable)
- `--fail-fast` — Stop on first error
- `--output <FILE>` — Write results to file

## Examples

### Basic validation of a directory

```bash
chord-sanity ./src
```

### Strict validation (warnings are errors)

```bash
chord-sanity ./src --strict
```

### JSON output for CI/CD

```bash
chord-sanity ./src --json --output results.json
```

### Fast validation with fail-fast

```bash
chord-sanity ./src --fail-fast
```

### Summary only (quiet mode)

```bash
chord-sanity ./src --summary
```

### Ignore specific directories

```bash
chord-sanity ./src --ignore "test" --ignore "vendor"
```

### Limit recursion depth

```bash
chord-sanity ./src --max-depth 5
```

## Output Format

### Text Format (default)

Human-readable report of the validation run, including per-file results and a summary.

### JSON Format

Structured JSON with detailed per-file results, suitable for parsing by tools and CI systems.

### Summary Format

Minimal output showing only counts and overall status.

## Environment Variables

None.

## Error Codes

- `0` — All files valid
- `1` — Some files failed
- `2` — Directory not found

## Related Commands

- [`chord run`](../chord/run/index.md) — Execute a Chord program
- [`chord-test-all`](../chord-test-all/index.md) — Parallel test runner
- [`chorais`](../chorais/index.md) — Runtime tooling

## See Also

- [Testing Guide](../../guides/testing.md)
- [CI/CD Integration](../../guides/ci-cd.md)
- [Chord Getting Started](../../user/chord/01-getting-started.md)
