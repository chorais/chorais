# B3.3 Debugger CLI Integration (Design)

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b3.1-runtime-debugger-v1-design.md | docs/design/tranches/release-v1.0-path-b-b3.2-runtime-debugger-v1-implementation.md | docs/user/runtime-debugger-v1-guide.md | docs/adr/0079-runtime-debugger-v1.md | docs/adr/0080-debugger-cli-integration.md | docs/audit/release-v1.0-path-b-sidas.md | ecosystem/runtime-contract-suite/scena-evaluator/contract.md | ecosystem/runtime-contract-suite/evaluator-runtime/contract.md | ecosystem/runtime-contract-suite/replay-debug/contract.md | ecosystem/runtime-contract-suite/determinism/contract.md | ecosystem/runtime-contract-suite/error-handling/contract.md
Status: Design Complete (Prompt A)
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31
Scope: CLI integration model for Runtime Debugger v1 without changing runtime semantics

## 0. Pre-Flight Integration Baseline (Mandatory)

B3.3 integrates the B3.2 debugger as-is and does not introduce semantic behavior changes.

Integrated from B3.2 implementation:
- stepping engine command set and mismatch-gated progression semantics
- breakpoint engine families and deterministic hit ordering
- state capture domains and canonical snapshot digest behavior
- replay alignment mismatch domains and canonical envelope diffing
- distributed lane model and distributed replay alignment
- envelope inspection requirements for scena-evaluator, evaluator-runtime, and error envelopes
- pane models as the canonical read model for CLI views

Integrated from B3.2.1 user semantics:
- stepping, breakpoint, distributed lineage, replay alignment, drift interpretation, and error-chain workflows

Integrated contract suite surfaces:
- scena-evaluator contract
- evaluator-runtime contract
- replay-debug contract
- determinism contract
- error-handling contract
- distributed semantics obligations from B3.1/B3.2/B2.4 audit and ADR continuity

Governance constraints applied:
- CLI is deterministic and tooling-only
- no runtime loop mutation
- no scena/IR/EffectiveIR mutation
- no evaluator/provider mutation
- no external I/O beyond stdout/stderr

## 1. B3.3 Debugger CLI Integration Design Specification

### 1.1 Intent

Provide a deterministic operator interface for Runtime Debugger v1 through a unified CLI surface rooted at `chorais debug`.

### 1.2 Non-Goals

- no debugger engine behavior changes
- no runtime semantic extensions
- no network transport or persistent daemon requirement
- no schema mutation in envelopes or trace payloads

### 1.3 Design Principles

- engine-truth-first: CLI maps directly to `RuntimeDebuggerSessionV1.dispatch`
- deterministic rendering: output order and key order are stable
- dual-mode output: human table view and machine JSON view
- mismatch-safe stepping: replay mismatch boundaries are explicit and opt-in to cross
- contract-surface visibility: persona/capability/determinism/replay/distributed/error fields are first-class

## 2. CLI Architecture

### 2.1 Entrypoint and Process Model

Primary entrypoint:
- `chorais debug <assembly>`

Modes:
- interactive TTY mode (prompt loop)
- one-shot command mode (`chorais debug <assembly> --cmd "step-to-error"`)

Session model:
- one active debugger session per process
- attach/detach are deterministic session lifecycle controls bound to the active process session
- session token is a stable canonical digest derived from deterministic session metadata

### 2.2 Engine Binding

Bindings are direct and deterministic:
- CLI command parser -> command adapter -> `RuntimeDebuggerSessionV1.dispatch`
- read-only views -> `RuntimeDebuggerSessionV1.pane_bundle`

No command bypasses the session coordinator.

### 2.3 Dispatch Pipeline

1. parse and validate command
2. canonicalize arguments
3. resolve to debugger command mapping
4. execute dispatch or pane projection
5. normalize result into canonical render model
6. render to stdout in selected format

### 2.4 Deterministic Output Model

All output is rendered from canonical dictionaries:
- stable field order
- stable row sorting by deterministic keys
- no wall-clock timestamps unless explicitly provided by input artifacts

### 2.5 Error Handling Model

CLI errors are grouped:
- usage errors (invalid command/args)
- contract surface errors (missing required envelope fields)
- session state errors (inactive session, missing snapshots)
- replay mismatch gate errors (crossing mismatch without acknowledgement)

Error payload shape is stable and machine-parsable.

### 2.6 Integration Boundaries

- input-only access: assembly envelope/timeline/replay artifacts
- output-only emission: stdout/stderr
- no file writes from debugger commands
- no modification of assembly or runtime state artifacts

## 3. Command Model

### 3.1 Session Commands

- `chorais debug <assembly>`: start session and auto-run `debug.start`
- `debug.attach <session>`: bind to existing session token if present in process registry
- `debug.detach`: release prompt control without destroying session
- `debug.quit`: run `debug.stop` and terminate process

### 3.2 Stepping Commands

CLI to debugger mapping:
- `step` -> `debug.stepIn`
- `step-in` -> `debug.stepIn`
- `step-out` -> `debug.stepOut`
- `step-over` -> `debug.stepOver`
- `step-to-evaluator` -> `debug.stepToEvaluatorCall`
- `step-to-runtime` -> `debug.stepToRuntimeTransition`
- `step-to-distributed` -> `debug.stepToDistributedEvent`
- `step-to-error` -> `debug.stepToError`

Mismatch override:
- `--allow-cross-mismatch` maps to `allow_cross_mismatch: true`

### 3.3 Breakpoint Commands

- `break add <location>`
- `break add --metadata <key>=<value>`
- `break add --conditional <expr>`
- `break remove <id>`
- `break list`
- `break clear`

Location grammar:
- `scena:<stage_id>`
- `ir:<stage_id>`
- `effective:<stage_id>`
- `evaluator[:event_kind]`
- `runtime[:event_kind]`
- `distributed[:kind]`
- `error:<family_or_code>`

Deterministic ID strategy:
- if not supplied, ID = `bp-<kind>-<ordinal>` with ordinal from stable sorted existing IDs

### 3.4 Snapshot Commands

- `snapshot` -> `debug.captureSnapshot`
- `snapshot diff <id1> <id2>` -> canonical diff over snapshot payloads
- `snapshot show <id>` -> canonical single snapshot render

### 3.5 Replay/Determinism Commands

- `replay align <trace>` -> load replay chain, run `debug.compareReplay`
- `replay diff` -> `debug.diffEnvelope`
- `replay drift` -> summarize mismatch domains and blocked boundary
- `determinism show` -> print digest surfaces and status

### 3.6 Distributed Commands

- `distributed lanes` -> pane lane listing from `pane_bundle.distributed`
- `distributed next` -> `debug.stepToDistributedEvent`
- `distributed diff` -> compare runtime and replay distributed lane sequences

### 3.7 Envelope Inspection Commands

- `inspect envelope` -> compact combined scena-evaluator + evaluator-runtime report
- `inspect evaluator` -> scena-evaluator inspection
- `inspect runtime` -> evaluator-runtime inspection
- `inspect distributed` -> distributed metadata and lane markers summary
- `inspect error` -> canonical error envelope inspection for current event context

### 3.8 Utility Commands

- `commands` and `introspect` -> deterministic command inventory projection
- `format <table|json|ndjson>` -> deterministic output mode switching for interactive sessions

These utility commands are canonicalized for operator ergonomics and machine-assisted session discovery.

## 4. Output Model

### 4.1 Render Formats

Supported formats:
- `--format table` (default TTY)
- `--format json` (canonical JSON)
- `--format ndjson` (event stream compatible)

Canonical JSON rules:
- UTF-8, spaces after separators
- sorted keys
- deterministic array ordering
- no ANSI sequences

### 4.2 Stepping Output

Stable fields:
- `cursor_index`
- `event_id`
- `event_kind`
- `stage_id`
- `layer`
- `replay_cursor`
- `blocked_by_mismatch`

### 4.3 Breakpoint Output

`break list` sorted by:
1. kind priority
2. breakpoint ID lexical order

Fields:
- `breakpoint_id`
- `kind`
- `enabled`
- `selector`
- `last_hit_event_id`

### 4.4 Snapshot Output

Fields:
- `snapshot_id`
- `domain`
- `event_index`
- `checkpoint_kind`
- `digest`

`snapshot diff` fields:
- `path`
- `left`
- `right`

### 4.5 Replay and Drift Output

`replay align` fields:
- `aligned_cursor`
- `mismatch_domains`
- `digest_equal`
- `digest_surfaces`

`replay drift` fields:
- `ordering_drift`
- `metadata_drift`
- `replay_cursor_drift`
- `distributed_drift`
- `error_chain_drift`

### 4.6 Distributed Output

Lane table ordering:
- lane order: partition, lease, commit, reconcile, replay_collector, distributed_error_reconcile
- event ordering: logical_time, event_id, event_index

### 4.7 Envelope Inspection Output

Common fields:
- `envelope_type`
- `required_fields_present`
- `missing_fields`
- `sections`

### 4.8 Error Chain Output

Fields:
- `error_code`
- `error_family`
- `origin_phase`
- `transition_id`
- `route_id`
- `determinism_profile_id`
- `recovery_marker`

## 5. UX Model

### 5.1 Help Surfaces

- `chorais debug --help` shows top-level commands and mode flags
- `help <command>` shows grammar + examples + deterministic notes
- `--format` is supported at entrypoint level and via interactive `format` command
- `--quiet` is not a universal v1 command variant; deterministic machine-readable output is provided via json/ndjson modes instead

### 5.2 Error and Warning UX

Deterministic diagnostic envelope:
- `code`
- `message`
- `hint`
- `context`

Warning classes:
- replay mismatch boundary reached
- missing optional metadata
- distributed lane incompleteness

### 5.3 Drift Indicators

Drift badges in table mode:
- ORDERING
- METADATA
- REPLAY_CURSOR
- DISTRIBUTED
- ERROR_CHAIN

JSON mode exposes same values in `mismatch_domains` array.

### 5.4 Distributed Lane Visualization

TTY rendering uses fixed-width lane columns and deterministic row ordering.

### 5.5 Replay Alignment Visualization

Compact view:
- runtime cursor vs replay cursor
- digest surface matrix
- first mismatch index and domain tags

### 5.6 Determinism Digest Summary

`determinism show` prints:
- semantic digest
- ordering digest
- metadata digest
- transition-vector digest
- aggregate digest health (`all_present` boolean)

### 5.7 Envelope Formatting UX

Inspection output prioritizes missing required fields first, then section payload excerpts.

## 6. Diagrams (Mermaid)

### 6.1 CLI Architecture

```mermaid
flowchart LR
    A[chorais debug] --> B[CLI Parser]
    B --> C[Command Adapter]
    C --> D[RuntimeDebuggerSessionV1]
    D --> E[Stepping/Breakpoint/Replay Engines]
    D --> F[Pane Bundle Projection]
    F --> G[Render Model]
    G --> H[Table Renderer]
    G --> I[JSON Renderer]
    H --> J[stdout]
    I --> J
```

### 6.2 Command Dispatch Model

```mermaid
sequenceDiagram
    participant U as User
    participant P as Parser
    participant A as Adapter
    participant S as Session
    participant R as Renderer
    U->>P: step-to-error --allow-cross-mismatch
    P->>A: normalized command
    A->>S: dispatch(debug.stepToError, payload)
    S-->>A: cursor index
    A->>R: canonical result model
    R-->>U: deterministic output
```

### 6.3 Session Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Active: chorais debug <assembly>
    Active --> Attached: debug.attach <session>
    Attached --> Active: debug.detach
    Active --> Active: step/break/snapshot/replay/inspect
    Active --> Terminated: debug.quit
    Terminated --> [*]
```

### 6.4 Output Formatting Pipeline

```mermaid
flowchart TD
    A[Engine Result] --> B[Canonicalization]
    B --> C[Stable Sort]
    C --> D[Schema Projection]
    D --> E{Format}
    E -->|table| F[Human Renderer]
    E -->|json| G[Canonical JSON Renderer]
    E -->|ndjson| H[Streaming Renderer]
```

### 6.5 Distributed Lineage CLI View

```mermaid
flowchart LR
    A[Timeline Events] --> B[Lane Classifier]
    B --> C[partition]
    B --> D[lease]
    B --> E[commit]
    B --> F[reconcile]
    B --> G[replay_collector]
    C --> H[Deterministic Sort]
    D --> H
    E --> H
    F --> H
    G --> H
    H --> I[distributed lanes output]
```

### 6.6 Replay/Determinism CLI View

```mermaid
flowchart TD
    A[Replay Chain] --> B[Replay Alignment Engine]
    C[Runtime Timeline] --> B
    D[Evaluator Runtime Envelope] --> B
    B --> E[aligned_cursor]
    B --> F[mismatch_domains]
    B --> G[digest_surfaces]
    E --> H[replay align output]
    F --> H
    G --> I[determinism show output]
```

## 7. SIDAS-B and Governance Mapping

B3.3 design compliance map:
- command determinism -> command parser, adapter, and dispatch normalization
- output determinism -> canonical render model + stable ordering rules
- replay/determinism alignment -> replay commands and digest summary model
- distributed lineage correctness -> lane classifier and deterministic lane presentation
- error/recovery correctness -> error breakpoint + error inspection + recovery stepping UX
- envelope inspection correctness -> required field reporting and canonical sections

## 8. Test Plan (Design Only)

### 8.1 CLI Stepping Tests

- deterministic cursor sequence for equivalent traces across all step commands
- mismatch-gated stepping behavior with and without explicit override

### 8.2 CLI Breakpoint Tests

- add/list/remove/clear determinism
- metadata and conditional selector correctness
- deterministic hit ordering across conflicting breakpoints

### 8.3 CLI Snapshot Tests

- snapshot creation per domain
- snapshot show schema stability
- snapshot diff canonical path ordering

### 8.4 CLI Replay/Determinism Tests

- replay alignment report consistency
- replay drift domain stability
- determinism digest summary stability

### 8.5 CLI Distributed Tests

- lane extraction correctness
- lane ordering determinism
- distributed diff deterministic divergence classification

### 8.6 CLI Envelope Inspection Tests

- missing required field detection in scena-evaluator and evaluator-runtime inspections
- deterministic section rendering order

### 8.7 CLI Error/Recovery Tests

- error breakpoint triggering
- canonical error envelope field rendering
- deterministic progression from error to recovery boundaries

## 9. Deliverables

Design artifacts produced by B3.3:
- this tranche design specification
- ADR-0080 debugger CLI integration decision record
- SIDAS-B Section 17 expansion
- tranche overview registration update

## 10. Final Summary

B3.3 defines a deterministic, contract-aligned CLI interface over Runtime Debugger v1 with no semantic mutations. The design locks command grammar, dispatch mapping, output schemas, UX diagnostics, replay/distributed visibility, and design-only test planning for implementation follow-on.
