# Getting Started with Chorais

A quick-start guide to the Chorais toolchain — from your first Chord program to running it through the runtime, testing it, and validating it.

## Quick Start

```bash
# 1. Run a Chord program through the language pipeline
chord run program.chord

# 2. Run the same program through the runtime
chorais run program.chord

# 3. Validate a directory of Chord files
chord-sanity tests/

# 4. Run the test suite
chord-test-all
```

## Concepts

Chorais is a distributed execution platform built around the **Chord** language. A Chord file (`.chord`) declaratively defines personas, assemblies, choruses, and scenas — the building blocks of an execution workflow.

The toolchain is split into three layers:

- **Language layer** (`chord`, `chord-sanity`, `chord-test-all`) — parses, validates, and executes Chord source. This is where you develop and test your programs.
- **Runtime layer** (`chorais`, `sutarti`) — executes programs with observability, determinism, lineage, and distributed execution. This is where you run and debug production workloads.
- **Ecosystem layer** (`ensemble`) — onboarding, examples, and documentation tooling.

A key concept is the **pipeline**: a Chord file is parsed into an AST, built into an IR (intermediate representation), expanded into an EffectiveIR, and then executed. The `chord run` command runs this whole pipeline and prints canonical JSON output.

## Prerequisites

- Python 3.10+ installed
- The `chorus-runtime` package installed (provides `chord`, `chorais`, `sutarti`, `chord-sanity`, `chord-test-all`, `ensemble`)
- A basic understanding of the Chord language (see [Chord Language Guide](../user/chord/01-getting-started.md))

## Step-by-Step Workflow

### 1. Install the toolchain

```bash
pip install -e .
# or
uv sync
```

Verify the tools are available:

```bash
chord --help
chorais --help
```

### 2. Write your first Chord program

Create `hello.chord`:

```chord
scena > Hello@1.0 {
  stages {
    Start
    End
  }
  transitions {
    Start -> End
  }
}
```

### 3. Run it through the language pipeline

```bash
chord run hello.chord
```

This parses, builds the IR, expands defaults, and executes the program, printing canonical JSON output.

### 4. Run it through the runtime

```bash
chorais run hello.chord
```

The runtime adds observability: execution envelopes, traces, and lineage. Use `--envelope-out` to save the execution envelope for later replay:

```bash
chorais run hello.chord --envelope-out hello.envelope.json
```

### 5. Validate your files

```bash
chord-sanity .
```

This round-trips every `.chord` file in the directory to catch syntax and structural errors.

### 6. Run the test suite

```bash
chord-test-all
```

This runs all Python tests in `tests/` with a 15-second timeout per test.

## Example: First Program

```bash
$ chord run hello.chord --output json
{
  "status": "terminated",
  "final_stage_id": "stage_End",
  "observability_report": {
    "total_stages_executed": 2,
    "termination_reason": "normal_no_transitions",
    "routing_decisions": 2
  }
}
```

## Best Practices

- **Validate early and often** — run `chord-sanity` on every directory of Chord files before committing.
- **Use golden files** — once a program's output is verified correct, capture it with `chord test --generate-golden` to catch regressions.
- **Save envelopes** — use `chorais run --envelope-out` for production runs so you can replay and debug later.
- **Keep programs deterministic** — avoid non-deterministic sources so `chorais determinism` checks pass.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| `chord: command not found` | Reinstall the package: `pip install -e .` |
| Parse errors in `chord-sanity` | Check the file for syntax errors; run `chord run <file>` for a detailed error |
| Golden file mismatch | Verify the new output is correct, then `chord test --update-golden` |
| Runtime hangs | Use `chorais debug` to step through execution |

## Performance Considerations

- `chord-test-all` runs tests in parallel with `--max-workers` (default 4). Increase for faster CI.
- Use `chord-sanity --summary` for a fast overview on large directories.
- Save envelopes only when you need replay; they add I/O overhead.

## Advanced Topics

- [Testing Guide](testing.md) — golden files, batch testing, CI/CD
- [Configuration Guide](configuration.md) — defaults and workspace config
- [Observability Guide](observability.md) — traces, profiling, lineage
- [CI/CD Guide](ci-cd.md) — pipeline integration

## See Also

- Related CLI commands: `chord run`, `chorais run`, `chord-sanity`, `chord-test-all`
- Related guides: [Testing](testing.md), [Configuration](configuration.md), [Observability](observability.md)
- Reference: [Chord CLI](../cli/chord/index.md), [Chorais CLI](../cli/chorais/index.md)
- Examples: [Chord Language Guide](../user/chord/01-getting-started.md)
