# B3.M3 Observability Tools Unified Implementation

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/design/tranches/release-v1.0-path-b-b3.m2-observability-tools-unified-implementation.md | docs/adr/0082-trace-viewer-v1.md | docs/adr/0083-profiler-v1.md | docs/adr/0084-distributed-execution-visualiser-v1.md | docs/adr/0085-replay-inspector-v1.md | docs/adr/0086-determinism-visualiser-v1.md | docs/adr/0087-lineage-debugger-v1.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md
Status: Implementation Complete (Prompt B)
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31
Scope: deterministic envelope-driven implementation for trace, profile, distributed, replay, determinism, and lineage tools

## Purpose

B3.M3 converts B3.M1 design semantics and B3.M2 scaffolding into deterministic, runtime-integrated observability implementations. The tools remain contract-consumptive, pure, and non-mutating.

## Scope

Implemented surfaces:

- envelope ingestion and normalization for all six tools
- envelope classification and schema-aware inspection
- deterministic ordering/grouping/filtering/diffing rules
- deterministic timeline and graph construction
- deterministic output rendering in table/json/ndjson
- CLI integration for envelope input, optional reference envelope input, and deterministic filtering

## Architecture

Implementation is split into:

- shared deterministic observability core: `chorais/observability/_core.py`
- tool-specific analyzers:
  - `chorais/observability/trace_viewer_v1.py`
  - `chorais/observability/profiler_v1.py`
  - `chorais/observability/distributed_visualiser_v1.py`
  - `chorais/observability/replay_inspector_v1.py`
  - `chorais/observability/determinism_visualiser_v1.py`
  - `chorais/observability/lineage_debugger_v1.py`
- CLI dispatch layer: `chorais/cli/main.py`

### Envelope Flow Diagram

```mermaid
flowchart LR
  I[Envelope JSON input] --> N[Normalization + Classification]
  N --> F[Deterministic Filtering]
  F --> A[Tool Analyzer]
  A --> O[Canonical Ordering + Grouping/Diff/Graph]
  O --> R[Renderer table/json/ndjson]
```

### CLI Flow Diagram

```mermaid
flowchart TD
  C[chorais <tool>] --> P[Parse envelope JSON]
  P --> Q{JSON object?}
  Q -- yes --> X[Run tool analyze/render]
  Q -- no --> E[Deterministic error envelope]
  X --> S[stdout canonical output]
  E --> S
```

## Deterministic Ordering Rules

Global:

- JSON keys sorted canonically
- NDJSON single canonical object line
- table column order fixed per tool

Trace Viewer:

- ordering: timestamp, then domain rank, then index, then name
- domain ranking: scena, evaluator, runtime, distributed, error, unknown

Profiler:

- hotspot ordering: descending cost, then name, then domain rank, then kind
- call graph nodes ordered by descending cumulative cost, then name

Distributed Execution Visualiser:

- lane ordering: partition, lease, commit, reconcile, replay_collector, distributed_error_reconcile, unknown
- event ordering within lane: timestamp key, index, event id

Replay Inspector:

- mismatch ordering: mismatch-domain rank, then position, then domain
- alignment ordering: position, mismatch-domain rank, domain

Determinism Visualiser:

- domain ordering: scena, evaluator, runtime, distributed, replay, error, metadata, unknown
- tie-break: status then digest text

Lineage Debugger:

- record ordering: node before edge
- node ordering: id then name
- edge ordering: source, target, id

## CLI Integration Summary

Added/updated deterministic commands in `chorais/cli/main.py`:

- `chorais trace`
- `chorais profile`
- `chorais distributed`
- `chorais replay`
- `chorais determinism`
- `chorais lineage`

Each command supports:

- positional `envelope` JSON object string
- optional `--reference-envelope` JSON object string for diff/comparison paths
- repeatable filter flags (`--domain`, `--kind`, `--name`, `--lane`, `--mismatch-domain`) and `--error`
- `--format json|table|ndjson`
- deterministic error envelope on invalid envelope JSON inputs

## Acceptance Criteria

- all six tools ingest envelopes and produce non-placeholder deterministic outputs
- filtering/grouping/diffing/timeline/graph logic is deterministic and pure
- no scene/IR/evaluator/runtime-loop/debugger semantic mutation
- no random/time-based behavior
- no external I/O introduced by observability analyzers
- governance artifacts updated for B3.M3
