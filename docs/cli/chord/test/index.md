# chord test

Run validation pipeline with golden file comparison.

## Synopsis

```bash
chord test <file> [OPTIONS]
```

## Description

`chord test` executes Chord source files through the staged validation pipeline and compares output against golden files. This is used for regression testing and CI/CD pipelines.

Features:
- Golden file generation and comparison
- Deterministic output validation (replay digest)
- Automatic update mode for legitimate changes

## Arguments

- `<file>` — Path to `.chord` source file (required)

## Options

### Golden Files

- `--generate-golden` — Auto-create golden files when missing (use only when output is verified as correct)
- `--update-golden` — Update golden output file instead of validating it (dangerous - use carefully)
- `--no-golden-warning` — Suppress warnings when golden files are missing

### Input/Output

- `--encoding <ENCODING>` — File encoding for reading source (default: `utf-8`)
- `--no-color` — Disable ANSI colors
- `--output {text|json|yaml}` — Reserved. Not consumed by `chord test` — the test-runner report format is fixed

Global options (see [`chord`](../index.md)) also apply: `--envelope-version`, `--namespace`, `--output-format`.

## Examples

### Run tests

```bash
chord test program.chord
```

### Generate golden files (first run)

```bash
chord test program.chord --generate-golden
```

### Update golden files (after verified changes)

```bash
chord test program.chord --update-golden
```

## Output Format

The test-runner report is a staged pipeline report. Each stage is announced, and stage completions (including the replay digest) are reported as they complete:

```text
[stage] load
[info] loaded source: program.chord
[stage] scena_adapter
[ok] canonical scena built
...
[stage] replay
[ok] replay hash: <digest>
[stage] golden
[ok] golden file matched: program.chord.golden
[ok] pipeline completed
```

A stage failure aborts the pipeline with a non-zero exit code and reports the failing stage.

## Error Codes

- `0` — Pipeline completed
- `1` — Stage failure (parse, validation, runtime, replay, or golden mismatch)

## Related Commands

- [`chord run`](../run/index.md) — Execute programs
- [`chord-test-all`](../../chord-test-all/index.md) — Parallel runner
