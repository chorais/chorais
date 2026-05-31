# B3.M1 Trace Viewer v1 (Design)

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/adr/0082-trace-viewer-v1.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md | chorais/cli/main.py | chorais/cli/debug_cli.py | ecosystem/runtime-contract-suite/replay-debug/contract.md | ecosystem/runtime-contract-suite/determinism/contract.md | ecosystem/runtime-contract-suite/error-handling/contract.md
Status: Design Complete (Prompt A)
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31
Scope: trace timeline, event stream, envelope inspection, filtering, CLI, output formats, diagrams, ADR, SIDAS

## 0. Pre-Flight Integration Baseline (Mandatory)

Trace Viewer v1 is a contract-consumptive observability tool. It visualises runtime traces emitted by Chorais runtime and does not modify trace production semantics.

Integrated surfaces:

- runtime trace events and trace envelopes
- deterministic timeline/event-stream rendering
- envelope inspection and filter operations
- table/json/ndjson output modes
- Chorais runtime command root and observability boundary rules

## 1. Trace Viewer Design Specification

### 1.1 Purpose

Visualise execution traces emitted by Chorais runtime, with timeline, event stream, and envelope inspection views.

### 1.2 Input Model

Trace viewer consumes the unified trace envelope from B3.M1.

Required fields:

- `envelope_type = trace`
- `schema_version`
- `events`
- `cursor`
- `metadata`
- `determinism`
- `replay`
- `distributed`

### 1.3 Timeline Model

- timeline is ordered by canonical event index and trace timestamp source order
- cursor is stable for equivalent traces
- grouped views are derived from the same canonical event stream

### 1.4 Event Grouping Model

Supported groupings:

- by event kind
- by stage id
- by lane marker
- by severity
- by envelope inspection status

### 1.5 Filtering Model

Supported filters:

- event kind
- stage id
- source identity
- metadata path/value
- severity
- lane marker

Filters are composable and deterministic.

### 1.6 CLI Model

Canonical CLI:

- `chorais trace <trace-envelope>`
- `chorais trace timeline`
- `chorais trace stream`
- `chorais trace inspect`
- `chorais trace filter ...`

### 1.7 Output Model

Supported formats:

- `table`
- `json`
- `ndjson`

Output surfaces:

- timeline rows
- event stream rows
- envelope inspection rows
- filtered subsets

### 1.8 Diagrams

```mermaid
flowchart LR
  TE[Trace Envelope] --> C[Canonicaliser]
  C --> T[Timeline Model]
  C --> E[Event Stream Model]
  C --> I[Envelope Inspection]
  T --> O[Output Renderer]
  E --> O
  I --> O
```

### 1.9 Audit and Governance

- deterministic ordering required
- no runtime mutation
- no external I/O beyond stdout/stderr
- must pass SIDAS-B trace observability section

## 2. Summary

Trace Viewer v1 is the canonical runtime trace observability surface for Chorais runtime.
