# Chorais Command-Line Interface Documentation

Comprehensive reference documentation for all CLI tools in the Chorais project.

## Available Tools

### Language-Level Tools

- **[`chord`](chord/index.md)** — Chord language execution, testing, visualization, and diagnostics
- **[`chord-sanity`](chord-sanity/index.md)** — Syntax validation and round-trip testing
- **[`chord-test-all`](chord-test-all/index.md)** — Test runner for parallel test execution

### Runtime & Execution

- **[`chorais`](chorais/index.md)** — Unified runtime tooling, observability, and introspection
- **[`chorais-web`](chorais-web/index.md)** — Web server for runtime dashboards
- **[`sutarti`](sutarti/index.md)** — Distributed execution runtime and mesh management

### Ecosystem & Development

- **[`ensemble`](ensemble/index.md)** — Ecosystem-level onboarding, examples, and documentation
- **[`cognition`](cognition/index.md)** — Debugging and simulation tools *(note: requires separate installation)*
- **[`cognition-ui`](cognition-ui/index.md)** — UI for cognition debugger *(note: requires separate installation)*

---

## Quick Reference

### Common Patterns

#### Language Layer (chord)
```bash
# Execute a program
chord run program.chord

# Run tests
chord test program.chord

# Visualize IR
chord visualise program.chord --output ir.mmd

# Inspect scena
chord inspect scena program.chord --origins

# Check inheritance
chord inheritance scena program.chord
```

#### Validation (chord-sanity)
```bash
# Check all files in a directory
chord-sanity tests/

# Strict mode with JSON output
chord-sanity tests/ --strict --json
```

#### Runtime (chorais)
```bash
# Execute a Chord file
chorais run program.chord

# Debug with deterministic timeline
chorais debug program.chord

# Inspect lineage
chorais lineage program.chord

# Check workspace
chorais workspace-list
```

---

## Output Formats

All tools support structured output formats:

### `--output-format`

- **`text`** — Human-readable output (default for utilities)
- **`json`** — Machine-readable JSON (default for structured commands)
- **`yaml`** — YAML format

### `--no-color`

Disable ANSI color output. Also controllable via `NO_COLOR=1` environment variable.

---

## Global Options

Most tools accept these global flags:

- `--envelope-version {1,2}` — NatosEnvelope version (1=legacy, 2=namespace-aware)
- `--namespace <str>` — Abyss namespace for versioned storage
- `--output-format {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI colors

---

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format for CLI tools
- `NO_COLOR` — Set to any value to disable ANSI colors
- `CHORAIS_CONFIG` — Path to chorais configuration file

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│ Language Layer (Chord Grammar & Semantics)              │
│                                                          │
│  chord run              — Execute programs               │
│  chord test             — Run golden file tests          │
│  chord visualise        — Generate diagrams              │
│  chord explain          — Show diagnostics               │
│  chord inspect          — Analyze artifacts              │
│  chord inheritance      — Check inheritance semantics    │
│  chord config           — Manage defaults                │
│                                                          │
│  chord-sanity           — Validate & round-trip test     │
│  chord-test-all         — Parallel test runner           │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│ Runtime Layer (Execution & Observability)               │
│                                                          │
│  chorais run            — Execute via runtime            │
│  chorais debug          — Deterministic debugger         │
│  chorais trace          — Timeline visualization         │
│  chorais profile        — Execution profiling            │
│  chorais determinism    — Determinism analysis           │
│  chorais lineage        — Data flow analysis             │
│  chorais registry       — Registry operations            │
│  chorais governance     — Security & compliance          │
│  chorais validate-chord — Runtime validation             │
│                                                          │
│  chorais-web            — Dashboard server               │
│  sutarti                — Distributed execution          │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│ Ecosystem Layer (Onboarding & Discovery)                │
│                                                          │
│  ensemble onboard       — First-run setup                │
│  ensemble examples      — Example gallery                │
│  ensemble docs          — Generate documentation         │
│  ensemble workspace     — Inspect workspace assets       │
└─────────────────────────────────────────────────────────┘
```

---

## Command Statistics

| Tool | Commands | Status |
|------|----------|--------|
| `chord` | 7 main + 10 subcommands | ✅ Documented |
| `chord-sanity` | 1 | ✅ Documented |
| `chord-test-all` | 1 | ✅ Documented |
| `chorais` | 21 main commands + 9 subcommand docs | ✅ Documented |
| `chorais-web` | 1 | ⚠️ Deprecated |
| `sutarti` | 8 main commands + 8 subcommand docs | ✅ Documented |
| `ensemble` | 6 main commands + 6 subcommand docs | ✅ Documented |
| `cognition` | 1 | ✅ Documented |
| `cognition-ui` | 1 | ✅ Documented |

---

## Navigation

- **For Language Operations:** See [`chord`](chord/index.md)
- **For Runtime Observability:** See [`chorais`](chorais/index.md)
- **For Distributed Execution:** See [`sutarti`](sutarti/index.md)
- **For Validation & Testing:** See [`chord-sanity`](chord-sanity/index.md)
- **For Ecosystem:** See [`ensemble`](ensemble/index.md)

---

## See Also

- [User Guide: Chord Language](../user/chord/)
- [User Guide: Runtime & Observability](../user/sutarti/README.md)
- [Developer Guide: CLI Architecture](../design/architecture/README.md)
- [Examples: CLI Usage](../../examples/)
