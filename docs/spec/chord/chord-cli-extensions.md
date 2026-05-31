# Chord CLI Extensions (X.10.4)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related documentation:
- [Chord CLI (X.M.6 baseline)](./chord-cli.md)
- [Documentation Publication Bundle (X.M.6)](./chord-documentation-publication-bundle-xm6.md)

## Purpose
X.10.4 introduces additive CLI developer commands that operate on the frozen Chord -> Scena -> runtime pipeline without changing frozen grammar, semantics, IR/scena contracts, or runtime surfaces.

## New Commands

### chord fmt
Deterministically pretty-prints Chord source.

Example:

```bash
chord fmt path/to/file.chord
```

Properties:
- deterministic formatting
- idempotent for already formatted source
- no syntax or semantic changes

### chord lint
Runs frozen diagnostics and prints structured lint JSON.

Example:

```bash
chord lint path/to/file.chord
```

Properties:
- uses parse + IR + scena validation diagnostics
- deterministic diagnostic ordering
- structured JSON output

### chord explain
Shows read-only lowering pipeline payloads:
- AST
- IR
- effective IR
- scena AST
- canonical scena

Example:

```bash
chord explain path/to/file.chord
```

Properties:
- read-only
- deterministic output ordering

### chord inspect
Inspects metadata payloads:
- governance envelope
- profiles and postures
- scena metadata

Example:

```bash
chord inspect path/to/file.chord
```

Properties:
- read-only metadata projection
- deterministic ordering

### chord graph
Prints a text-only scena transition dependency graph.

Example:

```bash
chord graph path/to/file.chord
```

Properties:
- text-only output
- deterministic stage and transition ordering

## Helper Modules (X.10.4)
- `chord/cli_helpers/formatter.py`
- `chord/cli_helpers/linting.py`
- `chord/cli_helpers/pipeline.py`
- `chord/cli_helpers/inspector.py`
- `chord/cli_helpers/graph.py`
