# Chord CLI

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)
Version: X.M.5
Status: Frozen UX Contract

## Purpose
Describe the user-facing CLI entrypoint for running Chord source files.

## Usage
Run a Chord file and print canonical JSON:

```bash
chord run path/to/file.chord
```

Specify a source encoding when needed:

```bash
chord run path/to/file.chord --encoding utf-8
```

## Output Contract
- Successful runs print canonical JSON to stdout.
- Ingestion and runtime failures print a single structured error line to stderr.
- I/O failures print a single structured I/O error line to stderr.

## Exit Codes
- `0`: success
- `1`: ingestion, runtime, or I/O failure
- `2`: CLI usage error

## Help Contract
The help text includes a short description and usage examples for the `run` command.

## Publication Cross-Links
- Publication bundle: `fugue_docs/specs/chord/chord-documentation-publication-bundle-xm6.md`
- Publication drift report: `fugue_docs/specs/chord/chord-documentation-drift-report-xm6.md`

## Validation Linkage (X.M.7)
- CLI example and deterministic output checks: `tests/mvp/test_xm7_documentation_examples.py`
- Full-system CLI/dark-path checks: `tests/mvp/test_xm7_full_system_validation.py`
