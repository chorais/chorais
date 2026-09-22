# chorais

Unified Chorais runtime tooling, observability, and introspection commands.

## Synopsis

```bash
chorais <command> [OPTIONS]
```

## Description

`chorais` is the main runtime interface for Chorais, providing commands for:
- **Execution**: Run Chord files and execute scena
- **Debugging**: Interactive debugging with deterministic replay
- **Observability**: Tracing, profiling, distributed execution visualization, determinism analysis
- **Introspection**: Registry inspection, lineage analysis, validation
- **Management**: Workspace operations, governance, storage management

The runtime provides deterministic execution with full audit trails, distributed support, and comprehensive observability.

## Global Options

- `--no-color` — Disable ANSI color output
- `--envelope-version {1,2}` — NatosEnvelope version (1=legacy, 2=namespace-aware)
- `--namespace <STR>` — Abyss namespace for versioned storage
- `--output-format {text|json|yaml}` — Output format

## Commands

### Core Execution (Runtime)

| Command | Purpose |
|---------|---------|
| [`run`](#run) | Execute a Chord file through the runtime |
| [`debug`](#debug) | Interactive debugging with deterministic replay |
| [`exec-scena`](#exec-scena) | Execute scena from run_id or JSON spec |
| [`validate-chord`](#validate-chord) | Runtime validation of Chord files |
| [`validate`](#validate) | Validate Chord file for runtime compatibility |

### Observability & Analysis

| Command | Purpose |
|---------|---------|
| [`trace`](#trace) | Trace Viewer v1 with timeline/stream/inspect views |
| [`profile`](#profile) | Profiler v1 for execution performance analysis |
| [`distributed`](#distributed) | Distributed Execution Visualiser v1 |
| [`replay`](#replay) | Replay Inspector v1 for recorded execution analysis |
| [`determinism`](#determinism) | Determinism Visualiser v1 for reproducibility analysis |
| [`lineage`](#lineage) | Lineage Debugger v1 for data flow analysis |

### Data & Storage

| Command | Purpose |
|---------|---------|
| [`abyss`](#abyss) | Abyss storage operations (store, get, list) |
| [`registry`](#registry) | Registry inspection and querying |

### Governance & Security

| Command | Purpose |
|---------|---------|
| [`governance`](#governance) | Governance analysis, compliance, and policy management |

### Workspace & Runtime

| Command | Purpose |
|---------|---------|
| [`workspace-list`](#workspace-list) | List discovered workspace assets |
| [`workspace-validate`](#workspace-validate) | Validate workspace asset manifests |
| [`workspace-overlays`](#workspace-overlays) | Show workspace overlays in runtime hub |

### Infrastructure

| Command | Purpose |
|---------|---------|
| [`sutarti`](#sutarti) | Sutarti embedded runtime operations |
| [`web`](#web) | Start embedded web server |
| [`presence`](#presence) | Start Presence Admin UI with observability dashboards |

---

## Core Commands

### run

Execute a Chord file and print canonical JSON output.

```bash
chorais run <file> [--encoding <ENCODING>] [--envelope-out <FILE>] [--trace-output <FILE>]
```

**Options:**
- `<file>` — Path to .chord source file
- `--encoding <ENCODING>` — File encoding (default: utf-8)
- `--envelope-out <FILE>` — Save execution envelope for debugging/replay
- `--trace-output <FILE>` — Save execution trace as deterministic JSON

**Example:**
```bash
chorais run program.chord --envelope-out /tmp/env.json
```

**See:** [`docs/cli/chorais/run.md`](./run.md)

---

### debug

Run deterministic Runtime Debugger v1 CLI session.

```bash
chorais debug <file> [--format {table|json|ndjson}] [--cmd <COMMAND>] [--replay-trace <FILE>] [--trace-output <FILE>]
```

**Options:**
- `<file>` — Path to .chord/.json artifacts or raw chord source
- `--format {table|json|ndjson}` — Debugger output format (default: table)
- `--cmd <COMMAND>` — Run one debugger command and exit (non-interactive)
- `--replay-trace <FILE>` — Path to replay trace JSON for alignment
- `--trace-output <FILE>` — Save execution trace

**Interactive commands:**
- `step`, `step-in`, `step-out`, `step-over` — Stepping
- `step-to-evaluator`, `step-to-runtime`, `step-to-distributed`, `step-to-error` — Jump to stage
- `break` — Breakpoint management
- `snapshot` — Capture/restore execution state
- `replay` — Replay analysis
- `determinism` — Determinism verification
- `distributed` — Distributed execution inspection
- `inspect` — Envelope inspection
- `help` — Show available commands

**Example:**
```bash
chorais debug program.chord --cmd "step-to-error"
```

**See:** [`docs/cli/chorais/debug.md`](./debug.md)

---

### exec-scena

Execute scena from run_id or JSON spec.

```bash
chorais exec-scena <scena> [--json] [--pretty]
```

**Options:**
- `<scena>` — Run ID or path to scena spec JSON file
- `--json` — Output as JSON
- `--pretty` — Pretty-print output

**Example:**
```bash
chorais exec-scena path/to/scena.json --json
```

---

### validate-chord

Transport chord validation payload for file/uri sources.

```bash
chorais validate-chord <source> [--json] [--pretty]
```

**Options:**
- `<source>` — Chord file path or file:// URI
- `--json` — Output as JSON
- `--pretty` — Pretty-print output

---

### validate

Validate a Chord file for runtime compatibility.

```bash
chorais validate <file> [--encoding <ENCODING>] [--verbose]
```

**Options:**
- `<file>` — Path to .chord source file
- `--encoding <ENCODING>` — File encoding (default: utf-8)
- `--verbose` — Verbose output

---

## Observability Commands

### trace

Run Trace Viewer v1 with deterministic views.

```bash
chorais trace <subcommand> [<envelope>] [--envelope-file <FILE>] [--reference-envelope <JSON>] [--reference-envelope-file <FILE>] [FILTERS]
```

**Subcommands:**
- `timeline` — Render deterministic trace timeline view
- `stream` — Render deterministic trace event stream view
- `inspect` — Render deterministic trace envelope inspection
- `filter` — Render deterministic filtered view

**Common Options:**
- `<envelope>` — Envelope payload as JSON string (default: '{}' for --envelope-file)
- `--envelope-file <FILE>` — Load envelope from file
- `--reference-envelope <JSON>` — Reference envelope for deterministic diffing
- `--reference-envelope-file <FILE>` — Load reference from file
- `--format {json|table|ndjson}` — Output format (default: json)

**Filter Options (repeatable):**
- `--domain <DOMAIN>` — Filter by domain
- `--kind <KIND>` — Filter by event kind
- `--stage-id <ID>` — Filter by stage ID
- `--source-identity <ID>` — Filter by source identity
- `--severity {debug|info|warning|error}` — Filter by severity
- `--lane <LANE>` — Filter by lane marker
- `--metadata-path <PATH>` — Filter by metadata path
- `--metadata-value <VALUE>` — Filter by metadata value
- `--error` — Limit to error/drift surfaces

**Example:**
```bash
chorais trace timeline --envelope-file /tmp/env.json --domain handler --format table
```

**See:** [`docs/cli/chorais/trace.md`](./trace.md)

---

### profile

Run Profiler v1 analyzer for execution profiling.

```bash
chorais profile <envelope> [--envelope-file <FILE>] [--reference-envelope <JSON>] [--format {json|table|ndjson}] [FILTERS]
```

Analyze execution performance: function timings, memory usage, CPU metrics.

**Options:**
- Same filter options as `trace`
- `--format {json|table|ndjson}` — Output format

**Example:**
```bash
chorais profile --envelope-file /tmp/env.json --format table
```

**See:** [`docs/cli/chorais/profile.md`](./profile.md)

---

### distributed

Run Distributed Execution Visualiser v1.

```bash
chorais distributed <envelope> [--envelope-file <FILE>] [--reference-envelope <JSON>] [--format {json|table|ndjson}] [FILTERS]
```

Visualize distributed execution across mesh nodes: coordination, messaging, state sync.

**See:** [`docs/cli/chorais/distributed.md`](./distributed.md)

---

### replay

Run Replay Inspector v1 for recorded execution analysis.

```bash
chorais replay <envelope> [--envelope-file <FILE>] [--reference-envelope <JSON>] [--format {json|table|ndjson}] [FILTERS]
```

Replay and analyze recorded executions. Compare against reference envelopes to detect divergence.

**See:** [`docs/cli/chorais/replay.md`](./replay.md)

---

### determinism

Run Determinism Visualiser v1 analyzer.

```bash
chorais determinism <envelope> [--envelope-file <FILE>] [--reference-envelope <JSON>] [--format {json|table|ndjson}] [FILTERS]
```

Analyze determinism by comparing trace hashes. Detect non-deterministic behavior.

**See:** [`docs/cli/chorais/determinism.md`](./determinism.md)

---

### lineage

Run Lineage Debugger v1 for data flow analysis.

```bash
chorais lineage <envelope> [--envelope-file <FILE>] [--reference-envelope <JSON>] [--format {json|table|ndjson}] [FILTERS]
```

Inspect data lineage and execution dependencies. Trace data flow through transformations.

**See:** [`docs/cli/chorais/lineage.md`](./lineage.md)

---

## Storage & Registry Commands

### abyss

Abyss storage and versioning operations.

```bash
chorais abyss <subcommand> [OPTIONS]
```

**Subcommands:**
- `store <file>` — Store object in Abyss storage
  - `--type <TYPE>` — Object type (default: object)
  - `--namespace <NS>` — Abyss namespace (required)
  - `--name <NAME>` — Custom object name
  - `--folder <FOLDER>` — Storage folder (default: default)
  
- `get <ref>` — Retrieve versioned object
  - `--version <VERSION>` — Specific version (default: latest)
  - `--output <FILE>` — Output file path
  - `--envelope` — Wrap in NatosEnvelope
  
- `list <namespace>` — List objects in namespace
  - `--folder <FOLDER>` — Filter to folder
  - `--type <TYPE>` — Filter by type
  - `--recursive` — List subfolders
  - `--format {json|yaml|text}` — Output format

**Example:**
```bash
chorais abyss store execution.json --namespace team/project --type execution
chorais abyss get abyss://team/project/default/object/execution@v1
chorais abyss list team/project --recursive --format json
```

**See:** [`docs/cli/chorais/abyss.md`](./abyss.md)

---

### registry

Registry operations and querying.

```bash
chorais registry <subcommand> [OPTIONS]
```

**Subcommands:**
- `inspect` — Inspect local registry state
- `distributed-inspect` — Inspect distributed registry topology
  - `--endpoint <URL>` — Remote endpoint (default: http://localhost:8080)
  - `--node <ID>` — Specific node ID
  - `--mesh <NAME>` — Mesh name
  
- `dependencies <file>` — Show registry dependencies for chord file
- `check-consistency` — Check registry consistency
- `query [<pattern>]` — Query registry entries
  - `--namespace <NS>` — Filter by namespace
  - `--type <TYPE>` — Filter by type
  - `--version <VERSION>` — Filter by version
  - `--governance <POSTURE>` — Filter by governance
  - `--provenance <HASH>` — Filter by provenance
  - `--regex` — Use regex matching

**Example:**
```bash
chorais registry inspect
chorais registry query "handler.*" --namespace workspace --regex
chorais registry check-consistency
```

**See:** [`docs/cli/chorais/registry.md`](./registry.md)

---

### governance

Governance analysis, compliance, and policy management.

```bash
chorais governance <subcommand> [OPTIONS]
```

**Subcommands:**
- `analyze <file>` — Analyze governance for chord file
  - `--verbose` — Verbose output
  
- `summary` — Show active governance posture and policies
- `defaults` — Show default governance profiles
- `inspect <profile>` — Inspect governance profile file
- `compliance` — Check compliance against policies
  - `--namespace <NS>` — Specific namespace
  - `--strict` — Fail on violation
  
- `drift` — Detect governance policy drift
  - `--baseline-envelope <FILE>` — Baseline for comparison
  - `--output-diff <FILE>` — Save drift analysis
  
- `slo` — Display SLO status
  - `--metric {policy_violations|audit_lag|remediation_time|all}`
  
- `dashboard` — Show comprehensive governance dashboard
  - `--format {json|yaml|text|html}` — Dashboard format
  - `--include-trends` — Include historical trends

**Example:**
```bash
chorais governance analyze program.chord --verbose
chorais governance compliance --strict
chorais governance dashboard --include-trends
```

**See:** [`docs/cli/chorais/governance.md`](./governance.md)

---

## Workspace Commands

### workspace-list

List discovered workspace assets.

```bash
chorais workspace-list [--workspace-root <PATH>]
```

**Options:**
- `--workspace-root <PATH>` — Workspace root directory (default: .)

**Example:**
```bash
chorais workspace-list --workspace-root .
```

---

### workspace-validate

Validate workspace asset manifests.

```bash
chorais workspace-validate [--workspace-root <PATH>]
```

**Options:**
- `--workspace-root <PATH>` — Workspace root directory (default: .)

---

### workspace-overlays

Show workspace overlays materialized into runtime hub.

```bash
chorais workspace-overlays [--workspace-root <PATH>]
```

**Options:**
- `--workspace-root <PATH>` — Workspace root directory (default: .)

---

## Infrastructure Commands

### sutarti

Sutarti embedded runtime operations.

```bash
chorais sutarti <subcommand> [OPTIONS]
```

**Subcommands:**
- `start` — Start Sutarti with embedded runtime
  - `--host <HOST>` — Host to bind to (default: localhost)
  - `--port <PORT>` — Port to bind to (default: 9999)
  - `--workers <N>` — Number of workers (default: 4)

**Example:**
```bash
chorais sutarti start --port 9999 --workers 8
```

**See:** [`docs/cli/sutarti/index.md`](../sutarti/index.md)

---

### web

Start embedded web server for Chorais.

```bash
chorais web [--config <FILE>] [--host <HOST>] [--port <PORT>] [--reload]
```

**Options:**
- `--config <FILE>` — Path to chorais.yaml config file
- `--host <HOST>` — Host to bind to (default: 0.0.0.0)
- `--port <PORT>` — Port to listen on (default: 8080)
- `--reload` — Enable auto-reload for development

**Example:**
```bash
chorais web --port 8080 --reload
```

---

### presence

Start Presence Admin UI with live observability dashboards.

```bash
chorais presence [--endpoint <URL>] [--host <HOST>] [--port <PORT>] [--mode {dev|preview}]
```

**Options:**
- `--endpoint <URL>` — Backend endpoint (default: http://localhost:8080)
- `--host <HOST>` — Host to bind to (default: 127.0.0.1)
- `--port <PORT>` — Port to listen on (default: 5173)
- `--mode {dev|preview}` — UI server mode (default: preview)

**Example:**
```bash
chorais presence --endpoint http://localhost:8080 --mode dev
```

---

## Output Formats

All commands support multiple output formats:

- **text** — Human-readable (default)
- **json** — Machine-readable with sorted keys
- **yaml** — YAML format
- **table** — Formatted table (observability commands)
- **ndjson** — Newline-delimited JSON

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format (text, json, yaml)
- `NO_COLOR` — Disable ANSI colors
- `CHORAIS_CONFIG` — Path to chorais configuration file
- `CHORAIS_STD_DIR` — Path to standard library directory

## Error Codes

- `0` — Success
- `1` — Command error
- `2` — File not found
- `3` — Permission denied
- `4` — Runtime error
- `5` — Timeout

## Related Commands

- [`chord`](../chord/index.md) — Language execution and testing
- [`chord-sanity`](../chord-sanity/index.md) — Syntax validation
- [`sutarti`](../sutarti/index.md) — Distributed runtime
- [`ensemble`](../ensemble/index.md) — Ecosystem tools

## See Also

- [User Guide: Runtime & Observability](../../user/sutarti/README.md)
- [User Guide: Debugging](../../user/debugging.md)
- [Architecture Overview](../../design/architecture/README.md)
- [CLI Architecture](../../design/architecture/README.md)
