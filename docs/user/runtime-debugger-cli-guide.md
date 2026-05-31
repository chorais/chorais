# Runtime Debugger CLI Guide

Category: User Guide
Related: docs/design/tranches/release-v1.0-path-b-b3.3-debugger-cli-integration-design.md | docs/design/tranches/release-v1.0-path-b-b3.4-debugger-cli-integration-implementation.md | docs/user/runtime-debugger-v1-guide.md | docs/adr/0080-debugger-cli-integration.md
Audience: Developers using the Chorais Runtime Debugger CLI
Date: 2026-05-31

## 0. CLI Boundary Split

Path B command roots are split by domain:

- `chord` -> language/compiler surfaces
- `chorais` -> local runtime and runtime debugger surfaces
- `sutarti` -> distributed runtime namespace (reserved placeholder in current tranche)

Runtime debugger commands in this guide are run under `chorais debug`.

## 1. What This CLI Provides

The Runtime Debugger CLI provides deterministic operator controls over Runtime Debugger v1.

- tooling-only interface
- no runtime semantics mutation
- deterministic command outputs
- replay and distributed drift visibility

## 2. Starting a Debugging Session

Start from assembly/chord input:

```bash
chorais debug <assembly-or-chorus>
```

Run one command and exit:

```bash
chorais debug <assembly-or-chorus> --cmd "step-to-error" --format json
```

Output formats:

- `--format table`
- `--format json`
- `--format ndjson`

Session lifecycle commands:

- `debug.attach <session>`
- `debug.detach`
- `debug.quit`

Session token semantics:

- `debug.attach` returns a stable canonical session token digest
- token generation is deterministic across processes for equivalent session metadata
- token generation does not use runtime-randomized hash salts

Utility commands:

- `commands` (alias: `introspect`) for deterministic command inventory
- `format <table|json|ndjson>` for deterministic interactive output mode switching

## 3. Stepping Commands

Available stepping commands:

- `step`
- `step-in`
- `step-out`
- `step-over`
- `step-to-evaluator`
- `step-to-runtime`
- `step-to-distributed`
- `step-to-error`

Mismatch override for replay drift boundaries:

```bash
step --allow-cross-mismatch
```

Stepping output fields (stable):

- `cursor_index`
- `event_id`
- `event_kind`
- `stage_id`
- `replay_cursor`
- `blocked_by_mismatch`

## 4. Breakpoint Commands

Add/list/remove/clear breakpoints:

- `break add <location>`
- `break add --metadata <key>=<value>`
- `break add --conditional <expr>`
- `break remove <id>`
- `break list`
- `break clear`

Common location forms:

- `scena:<stage_id>`
- `ir:<stage_id>`
- `effective:<stage_id>`
- `evaluator:<event_kind>`
- `runtime:<event_kind>`
- `distributed`
- `error:<family_or_code>`

## 5. Snapshot Commands

Create and inspect snapshots:

- `snapshot`
- `snapshot show <id>`
- `snapshot diff <id1> <id2>`

Snapshot output includes canonical digest fields and deterministic diff paths.

## 6. Replay and Determinism Commands

Replay commands:

- `replay align <trace.json>`
- `replay diff`
- `replay drift`

Determinism command:

- `determinism show`

Determinism summary fields:

- `semantic_digest`
- `ordering_digest`
- `metadata_digest`
- `transition_vector_digest`
- `all_present`

## 7. Distributed Commands

Distributed surfaces:

- `distributed lanes`
- `distributed next`
- `distributed diff`

Lane families:

- partition
- lease
- commit
- reconcile
- replay_collector
- distributed_error_reconcile

Canonical lane order is deterministic and fixed:

1. partition
2. lease
3. commit
4. reconcile
5. replay_collector
6. distributed_error_reconcile

Within each lane, event ordering is deterministic by logical time, event id, and event index.

## 8. Envelope Inspection Commands

Inspection commands:

- `inspect envelope`
- `inspect evaluator`
- `inspect runtime`
- `inspect distributed`
- `inspect error`

Inspection output includes:

- envelope type
- required field status
- missing fields list
- canonicalized sections

## 8.1 Quiet Mode Decision

There is no universal `--quiet` variant for all interactive debugger commands in v1.

Use deterministic machine-friendly output modes instead:

- `--format json`
- `--format ndjson`
- interactive `format json|ndjson`

## 9. Interpreting Drift and Mismatch Domains

Common mismatch domains:

- `ordering`
- `metadata`
- `replay_cursor`
- `distributed`
- `error_chain`

Typical interpretation:

- `ordering`: replay trace event ordering differs
- `metadata`: digest surfaces or required metadata are missing/incompatible
- `replay_cursor`: prior equivalence report indicates mismatch
- `distributed`: lineage lane divergence between runtime and replay
- `error_chain`: error propagation chain divergence

## 10. Interpreting Distributed Lineage

Use `distributed lanes` for lane-local event ordering and `distributed diff` for runtime/replay divergence by lane.

If a lane reports `equal=false`, inspect:

- event id sequence
- logical time sequence
- boundary kind markers (`partition`, `lease`, `commit`, `reconcile`)

## 11. Error and Recovery UX

Use `step-to-error` and `inspect error` together:

1. stop at error boundary
2. inspect canonical error envelope fields
3. continue with `step` or `step-in` to verify deterministic recovery progression

## 12. Examples

### 12.1 Golden Stepping Example

```bash
chorais debug examples/chord/basic.chord --cmd "step-to-runtime" --format json
```

Expected:

- deterministic cursor output
- stable `event_id` and `stage_id` fields for equivalent inputs

### 12.2 Golden Breakpoint Example

```bash
chorais debug examples/chord/basic.chord --cmd "break add --metadata stage_id=runtime" --format json
```

Expected:

- deterministic breakpoint id assignment
- deterministic selector rendering

### 12.3 Golden Snapshot Example

```bash
chorais debug examples/chord/basic.chord --cmd "snapshot" --format json
```

Expected:

- deterministic snapshot domains/checkpoint kinds
- canonical digest strings

### 12.4 Dark Replay Mismatch Example

```bash
chorais debug <assembly> --cmd "replay drift" --format json
```

Expected:

- deterministic mismatch domain classification
- stable drift booleans for equivalent drift inputs

### 12.5 Distributed Lineage Example

```bash
chorais debug examples/chord/basic.chord --cmd "distributed lanes" --format json
```

Expected:

- deterministic lane ordering
- stable lane event rendering

### 12.6 Error and Recovery Example

```bash
chorais debug examples/chord/basic.chord --cmd "step-to-error" --format json
chorais debug examples/chord/basic.chord --cmd "inspect error" --format json
```

Expected:

- deterministic error boundary stopping
- deterministic error inspection payload shape
