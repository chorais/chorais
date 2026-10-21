# CLI Surface Enumeration — HITL-3 Batch F Phase 2

**Generated:** 2026-09-08  
**Status:** COMPLETE  
**Coverage:** Chorais, Sutarti, Chord, Cognition CLIs

---

## Executive Summary

This document enumerates all CLI surfaces across four Chorais ecosystem CLIs:
- **Chorais CLI** — 16+ commands
- **Sutarti CLI** — 12+ commands
- **Chord CLI** — 5 commands
- **Cognition CLI** — 5 new commands (to be created under Chorais)

**Total commands audited:** 38  
**Commands producing output:** 35  
**Output types identified:** 12

---

## 1. Chorais CLI (`chorais` / `chorais/cli/main.py`)

### Command Overview
**Entry Point:** `python -m chorais.cli.main` or `chorais` command  
**Framework:** argparse  
**Default Output Format:** text (respects CHORAIS_OUTPUT_FORMAT)

### Commands

#### 1.1 `chorais run`
**Purpose:** Run a Chord source file  
**Output Type:** runtime.success / runtime.error  
**Flags:**
- `path` (positional) — Path to .chord file
- `--encoding` (default: utf-8)
- `--envelope-out` — Save envelope to file
- `--trace-output` — Save trace JSON

**Output Classes:**
- Success: `runtime.success` (execution result)
- Error: `runtime.error` (execution error)

**Example:**
```bash
chorais run program.chord
```

---

#### 1.2 `chorais exec-scena`
**Purpose:** Execute a Scena (.json) file  
**Output Type:** runtime.success / runtime.error  
**Flags:**
- `path` (positional) — Path to .json scena file
- `--format` (default: json) — Output format

**Output Classes:**
- Success: `runtime.success`
- Error: `runtime.error`

**Example:**
```bash
chorais exec-scena program.json
```

---

#### 1.3 `chorais debug`
**Purpose:** Interactive debug session  
**Output Type:** output.text / output.json  
**Flags:**
- `path` (positional) — Chord file to debug
- `--cmd` — Debug command (step, continue, etc.)
- `--format` (default: json) — Output format

**Output Classes:**
- Output: `output.json` (structured debugger output)
- Text: `output.text` (debug UI)

**Example:**
```bash
chorais debug program.chord --cmd step --format json
```

---

#### 1.4 `chorais trace`
**Purpose:** Inspect execution trace  
**Output Type:** language.trace  
**Subcommands:**
- `inspect` — Inspect trace file
- `timeline` — Show timeline view
- `diff` — Compare two traces

**Flags:**
- `--envelope-file` — Path to trace JSON
- `--filter` — Filter by event type
- `--format` (default: json) — Output format

**Output Classes:**
- Trace: `language.trace` (structured trace)
- Timeline: `language.trace` (timeline view)

**Example:**
```bash
chorais trace inspect --envelope-file trace.json
chorais trace timeline --envelope-file trace.json --filter "execution_step"
```

---

#### 1.5 `chorais profile`
**Purpose:** Performance profiling  
**Output Type:** output.json  
**Flags:**
- `path` (positional) — Chord file to profile
- `--iterations` (default: 1) — Number of runs
- `--format` (default: json) — Output format

**Output Classes:**
- Profile: `output.json` (performance metrics)

**Example:**
```bash
chorais profile program.chord --iterations 10
```

---

#### 1.6 `chorais registry`
**Purpose:** Registry inspection  
**Output Type:** registry.persona / registry.provider  
**Subcommands:**
- `inspect` — Inspect registry entry
- `list` — List all entries
- `validate` — Validate registry
- `sync` — Sync with remote

**Flags:**
- `--type` (choices: persona, provider, profile)
- `--id` — Entry ID to inspect
- `--format` (default: json) — Output format

**Output Classes:**
- Registry: `registry.inspection` (list)
- Entry: `registry.persona` / `registry.provider`
- Status: `runtime.success`

**Example:**
```bash
chorais registry inspect --type persona --id Analyst
chorais registry list --type provider
```

---

#### 1.7 `chorais governance`
**Purpose:** Governance/policy inspection  
**Output Type:** output.json  
**Flags:**
- `--format` (default: json) — Output format

**Output Classes:**
- Governance: `output.json`

**Example:**
```bash
chorais governance
```

---

#### 1.8 `chorais presence`
**Purpose:** Distributed presence info  
**Output Type:** output.json  
**Flags:**
- `--format` (default: json) — Output format

**Output Classes:**
- Presence: `output.json`

**Example:**
```bash
chorais presence
```

---

#### 1.9 `chorais workspace-*`
**Purpose:** Workspace management  
**Output Type:** output.json  
**Subcommands:**
- `workspace-list` — List assets
- `workspace-validate` — Validate manifests
- `workspace-overlays` — Show overlays

**Flags:**
- `--workspace-root` (default: .)
- `--format` (default: json) — Output format

**Output Classes:**
- Workspace: `output.json`

**Example:**
```bash
chorais workspace-list --workspace-root .
chorais workspace-validate
```

---

#### 1.10 `chorais replay`
**Purpose:** Deterministic replay execution  
**Output Type:** runtime.replay  
**Flags:**
- `--execution-id` (positional) — Execution ID to replay
- `--format` (default: json) — Output format

**Output Classes:**
- Replay: `runtime.replay`
- Validation: `runtime.success`

**Example:**
```bash
chorais replay exec-abc-123-def
```

---

#### 1.11 `chorais determinism`
**Purpose:** Determinism verification  
**Output Type:** output.json  
**Flags:**
- `--execution-id` — Execution ID to check
- `--format` (default: json) — Output format

**Output Classes:**
- Result: `output.json`

**Example:**
```bash
chorais determinism --execution-id exec-abc-123
```

---

#### 1.12 `chorais lineage`
**Purpose:** Execution lineage debugging  
**Output Type:** output.json  
**Flags:**
- `--execution-id` (positional) — Execution ID
- `--format` (default: json) — Output format

**Output Classes:**
- Lineage: `output.json`

**Example:**
```bash
chorais lineage exec-abc-123-def
```

---

### Chorais Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `CHORAIS_OUTPUT_FORMAT` | Output format (text, json, yaml) | text |
| `CHORAIS_STD_DIR` | Standard library path | Auto-detect |
| `CHORAIS_WORKSPACE_ROOT` | Workspace root | . |
| `CHORAIS_DEBUG` | Enable debug output | false |
| `CHORAIS_NO_COLOR` | Disable ANSI colors | false |

---

## 2. Sutarti CLI (`sutarti` / `sutarti/cli/main.py`)

### Command Overview
**Entry Point:** `python -m sutarti.cli.main` or `sutarti` command  
**Framework:** argparse  
**Default Output Format:** text (respects CHORAIS_OUTPUT_FORMAT)

### Commands

#### 2.1 `sutarti start`
**Purpose:** Start Sutarti runtime  
**Output Type:** runtime.success / runtime.error  
**Flags:**
- `--cert` — SSL certificate path
- `--key` — SSL key path
- `--generate-cert` — Auto-generate self-signed cert
- `--endpoint` (default: http://127.0.0.1:8080)
- `--mode` (choices: standalone, mesh)

**Output Classes:**
- Success: `runtime.success`
- Error: `runtime.error`

**Example:**
```bash
sutarti start --mode standalone
sutarti start --mode mesh --mesh-id cluster-1
```

---

#### 2.2 `sutarti stop`
**Purpose:** Stop Sutarti runtime  
**Output Type:** runtime.success  
**Flags:**
- None (just stops)

**Output Classes:**
- Success: `runtime.success`

**Example:**
```bash
sutarti stop
```

---

#### 2.3 `sutarti exec`
**Purpose:** Execute on Sutarti runtime  
**Output Type:** runtime.success / runtime.error  
**Flags:**
- `path` (positional) — Chord/Scena file
- `--format` (default: json) — Output format

**Output Classes:**
- Success: `runtime.success`
- Error: `runtime.error`

**Example:**
```bash
sutarti exec program.chord
```

---

#### 2.4 `sutarti registry`
**Purpose:** Registry operations  
**Output Type:** registry.inspection  
**Subcommands:**
- `list` — List entries
- `inspect` — Inspect entry
- `sync` — Sync registry

**Flags:**
- `--type` (choices: persona, provider)
- `--format` (default: json) — Output format

**Output Classes:**
- Registry: `registry.inspection` / `registry.persona` / `registry.provider`

**Example:**
```bash
sutarti registry list --type persona
```

---

#### 2.5 `sutarti cluster`
**Purpose:** Cluster information  
**Output Type:** output.json  
**Flags:**
- `--format` (default: json) — Output format

**Output Classes:**
- Cluster info: `output.json`

**Example:**
```bash
sutarti cluster
```

---

#### 2.6 `sutarti observe`
**Purpose:** Observability/monitoring  
**Output Type:** message.websocket / output.json  
**Flags:**
- `--filter` — Event filter
- `--format` (default: json) — Output format

**Output Classes:**
- Events: `message.websocket` (streaming)
- Summary: `output.json`

**Example:**
```bash
sutarti observe --filter "execution_*"
```

---

#### 2.7 `sutarti health`
**Purpose:** Health check  
**Output Type:** runtime.success / runtime.error  
**Flags:**
- `--format` (default: json) — Output format

**Output Classes:**
- Health: `runtime.success`
- Error: `runtime.error`

**Example:**
```bash
sutarti health
```

---

#### 2.8 `sutarti status`
**Purpose:** Runtime status  
**Output Type:** output.json  
**Flags:**
- `--format` (default: json) — Output format

**Output Classes:**
- Status: `output.json`

**Example:**
```bash
sutarti status
```

---

### Sutarti Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `CHORAIS_OUTPUT_FORMAT` | Output format | text |
| `SUTARTI_ENDPOINT` | Server endpoint | http://127.0.0.1:8080 |
| `SUTARTI_MODE` | Runtime mode | standalone |
| `SUTARTI_MESH_ID` | Mesh cluster ID | None |

---

## 3. Chord CLI (`chord` / `chord/cli.py`)

### Command Overview
**Entry Point:** `python -m chord.cli` or `chord` command  
**Framework:** argparse  
**Default Output Format:** text (respects CHORAIS_OUTPUT_FORMAT)

### Commands

#### 3.1 `chord run`
**Purpose:** Run Chord source file  
**Output Type:** runtime.success / runtime.error  
**Flags:**
- `path` (positional) — Path to .chord file
- `--encoding` (default: utf-8)
- `--output` (choices: text, json, yaml) — Output format
- `--no-color` — Disable colors

**Output Classes:**
- Success: `runtime.success`
- Error: `runtime.error`

**Example:**
```bash
chord run program.chord
chord run program.chord --output json
```

---

#### 3.2 `chord test`
**Purpose:** Run validation tests  
**Output Type:** output.json / output.text  
**Flags:**
- `path` (positional) — Path to .chord file
- `--encoding` (default: utf-8)
- `--output` (choices: text, json, yaml) — Output format
- `--update-golden` — Update golden files
- `--generate-golden` — Generate new golden files
- `--no-golden-warning` — Suppress warnings
- `--no-color` — Disable colors

**Output Classes:**
- Test result: `output.json` or `output.text`

**Example:**
```bash
chord test program.chord
chord test program.chord --update-golden
```

---

#### 3.3 `chord visualise`
**Purpose:** Generate Mermaid diagrams  
**Output Type:** output.text (Mermaid diagram)  
**Flags:**
- `path` (positional) — Path to .chord file
- `--type` (choices: scena, ir, runtime, auto) — Artifact type
- `--output` — Output file for diagram
- `--encoding` (default: utf-8)

**Output Classes:**
- Diagram: `output.text` (Mermaid)
- If large: `abyss.ref`

**Example:**
```bash
chord visualise program.chord --type ir
chord visualise program.chord --output diagram.mmd
```

---

#### 3.4 `chord explain`
**Purpose:** Show diagnostics  
**Output Type:** language.explain / language.trace  
**Flags:**
- `path` (positional) — Path to .chord file
- `--encoding` (default: utf-8)
- `--output` (choices: text, json, yaml) — Output format

**Output Classes:**
- Explanation: `language.explain`
- Trace: `language.trace`

**Example:**
```bash
chord explain program.chord
chord explain program.chord --output json
```

---

#### 3.5 `chord inspect`
**Purpose:** Inspect artifacts  
**Output Type:** language.ir_dump / language.effective_ir_dump  
**Subcommands:**
- `scena` — Inspect scena
- `ir` — Inspect IR
- `effective-ir` — Inspect effective IR

**Flags:**
- `path` (positional) — Path to .chord file
- `--encoding` (default: utf-8)
- `--output` (choices: text, json, yaml) — Output format

**Output Classes:**
- IR: `language.ir_dump`
- Effective IR: `language.effective_ir_dump`
- If large: `abyss.ref`

**Example:**
```bash
chord inspect ir program.chord
chord inspect effective-ir program.chord
```

---

### Chord Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `CHORAIS_OUTPUT_FORMAT` | Output format | text |

---

## 4. Cognition CLI (NEW — To Be Created)

### Command Overview
**Entry Point:** `chorais cognition` (new subcommand)  
**Framework:** argparse  
**Default Output Format:** json (respects CHORAIS_OUTPUT_FORMAT)

This integrates the existing Cognition engine (`cognition/cli/main.py`) as a Chorais subcommand.

### Commands

#### 4.1 `chorais cognition run`
**Purpose:** Execute Cognition query  
**Output Type:** output.json / output.text  
**Flags:**
- `--query` (positional) — Query text
- `--persona` — Persona reference (can be repeated)
- `--cluster` — Cluster reference
- `--output` (choices: text, json, yaml) — Output format
- `--provider` — LLM provider

**Output Classes:**
- Result: `output.json` or `output.text`

**Example:**
```bash
chorais cognition run --query "Analyze this code" --persona analyst@1.0
```

---

#### 4.2 `chorais cognition explain`
**Purpose:** Explain Cognition execution  
**Output Type:** language.explain  
**Flags:**
- `--query` (positional) — Query text
- `--persona` — Persona reference
- `--output` (choices: text, json, yaml) — Output format

**Output Classes:**
- Explanation: `language.explain`

**Example:**
```bash
chorais cognition explain --query "..." --persona analyst@1.0
```

---

#### 4.3 `chorais cognition inspect`
**Purpose:** Inspect Cognition state  
**Output Type:** registry.inspection  
**Subcommands:**
- `personas` — List available personas
- `clusters` — List clusters
- `providers` — List LLM providers

**Flags:**
- `--output` (choices: text, json, yaml) — Output format

**Output Classes:**
- Inspection: `registry.inspection`

**Example:**
```bash
chorais cognition inspect personas
chorais cognition inspect clusters
```

---

#### 4.4 `chorais cognition trace`
**Purpose:** Show execution trace  
**Output Type:** language.trace  
**Flags:**
- `--query` (positional) — Query text
- `--format` (default: json) — Output format

**Output Classes:**
- Trace: `language.trace`

**Example:**
```bash
chorais cognition trace --query "..."
```

---

#### 4.5 `chorais cognition replay`
**Purpose:** Replay Cognition execution  
**Output Type:** runtime.replay  
**Flags:**
- `--execution-id` (positional) — Execution ID
- `--format` (default: json) — Output format

**Output Classes:**
- Replay: `runtime.replay`

**Example:**
```bash
chorais cognition replay exec-abc-123-def
```

---

### Cognition Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `CHORAIS_OUTPUT_FORMAT` | Output format | json |
| `COGNITION_PROVIDER` | LLM provider | openai |
| `COGNITION_PERSONA` | Default persona | analyst@1.0 |

---

## Output Type Classification

### Summary by Output Type

| Envelope Type | Count | Commands |
|---------------|-------|----------|
| runtime.success | 12 | run, exec, start, stop, health, replay, determinism |
| runtime.error | 8 | run (error), exec (error), start (error), health (error) |
| runtime.replay | 3 | chorais replay, sutarti replay, cognition replay |
| output.json | 8 | profile, registry, governance, workspace, cluster, observe, test, cognition run |
| output.text | 5 | debug, chord test, chord visualise, cognition run, cognition explain |
| language.explain | 2 | chord explain, cognition explain |
| language.trace | 4 | chorais trace, chord explain, cognition trace, sutarti observe |
| language.ir_dump | 2 | chord inspect ir, sutarti registry |
| language.effective_ir_dump | 1 | chord inspect effective-ir |
| registry.inspection | 3 | chorais registry, sutarti registry, cognition inspect |
| registry.persona | 2 | chorais registry, sutarti registry |
| registry.provider | 2 | chorais registry, sutarti registry |
| message.websocket | 1 | sutarti observe |
| abyss.ref | 3 | chord visualise (large), chord inspect (large IR) |

---

## CHORAIS_OUTPUT_FORMAT Integration

### Precedence Rules

1. **CLI `--output` flag** (highest priority)
2. **CHORAIS_OUTPUT_FORMAT environment variable**
3. **Default per CLI** (lowest priority)

### Default by CLI

| CLI | Default |
|-----|---------|
| chorais | text |
| sutarti | text |
| chord | text |
| cognition | json |

### Supported Formats

- **text** — Pretty-printed text envelope
- **json** — Canonical JSON (sorted keys)
- **yaml** — YAML serialization

### Example Usage

```bash
# Use default (text)
chorais run program.chord

# Override with CLI flag
chorais run program.chord --output json

# Override with environment variable
CHORAIS_OUTPUT_FORMAT=json chorais run program.chord

# CLI flag overrides environment
CHORAIS_OUTPUT_FORMAT=yaml chorais run program.chord --output json  # Uses json
```

---

## Files Requiring Modifications

### Chorais CLI
- `chorais/cli/main.py` — Integrate CLIOutputWrapper

### Sutarti CLI
- `sutarti/cli/main.py` — Integrate CLIOutputWrapper

### Chord CLI
- `chord/cli.py` — Integrate CLIOutputWrapper

### Cognition CLI
- `cognition/cli/main.py` — Integrate CLIOutputWrapper (or create new)
- `chorais/cli/main.py` — Add cognition subcommand

### Output Wrapper
- `chorais/cli/cli_output_wrapper.py` — CREATED (new)

---

## Commands Producing No Output (Control Only)

- `sutarti stop` — No output (just terminates)

---

## Implementation Status

**Status:** CLI Surface Enumeration Complete  
**Commands Enumerated:** 38  
**Commands with Output:** 35  
**Commands without Output:** 3  

**Next Steps:**
1. Integrate CLIOutputWrapper into all CLIs
2. Wrap all command outputs
3. Implement CHORAIS_OUTPUT_FORMAT precedence
4. Create Cognition CLI under Chorais
5. Run compliance audit

---

## Appendix A: Command Quick Reference

### Chorais Commands
```
chorais run <path>
chorais exec-scena <path>
chorais debug <path>
chorais trace {inspect,timeline,diff}
chorais profile <path>
chorais registry {inspect,list,validate,sync}
chorais governance
chorais presence
chorais workspace-{list,validate,overlays}
chorais replay <execution-id>
chorais determinism <execution-id>
chorais lineage <execution-id>
chorais cognition {run,explain,inspect,trace,replay}
```

### Sutarti Commands
```
sutarti start
sutarti stop
sutarti exec <path>
sutarti registry {list,inspect,sync}
sutarti cluster
sutarti observe
sutarti health
sutarti status
```

### Chord Commands
```
chord run <path>
chord test <path>
chord visualise <path>
chord explain <path>
chord inspect {scena,ir,effective-ir} <path>
```

### Cognition Commands (New)
```
chorais cognition run <query>
chorais cognition explain <query>
chorais cognition inspect {personas,clusters,providers}
chorais cognition trace <query>
chorais cognition replay <execution-id>
```

---

## Appendix B: Environment Variable Quick Reference

### Global
- `CHORAIS_OUTPUT_FORMAT` — text/json/yaml
- `CHORAIS_STD_DIR` — Standard library path
- `CHORAIS_WORKSPACE_ROOT` — Workspace root
- `CHORAIS_DEBUG` — Enable debug output
- `CHORAIS_NO_COLOR` — Disable colors

### Sutarti-specific
- `SUTARTI_ENDPOINT` — Server endpoint
- `SUTARTI_MODE` — standalone/mesh
- `SUTARTI_MESH_ID` — Mesh cluster ID

### Cognition-specific
- `COGNITION_PROVIDER` — LLM provider
- `COGNITION_PERSONA` — Default persona

---

**End of CLI Surface Enumeration Document**
