# B3.M1 Lineage Debugger v1 (Design)

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/adr/0087-lineage-debugger-v1.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md | sutarti/cli/main.py | ecosystem/runtime-contract-suite/replay-debug/contract.md | ecosystem/runtime-contract-suite/determinism/contract.md | ecosystem/runtime-contract-suite/error-handling/contract.md
Status: Design Complete (Prompt A)
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31
Scope: lineage envelope, graph model, lineage diff, CLI, output formats, diagrams, ADR, SIDAS

## 0. Pre-Flight Integration Baseline (Mandatory)

Lineage Debugger v1 consumes distributed and replay projections to visualise lineage across execution and replay.

Integrated surfaces:

- distributed lane lineage vectors
- replay projections into distributed graph views
- lineage graph and lineage diff structures
- Sutarti distributed runtime namespace alignment

## 1. Lineage Debugger Design Specification

### 1.1 Purpose

Visualise lineage across distributed execution and replay.

### 1.2 Lineage Envelope Model

Required fields:

- `envelope_type = lineage`
- `schema_version`
- `lineage_graph`
- `lineage_edges`
- `lineage_nodes`
- `lineage_diffs`
- `distributed_projections`
- `replay_projections`
- `determinism`

### 1.3 Lineage Graph Model

- graph nodes represent lane-local and replay-local observations
- edges represent provenance, replay, and alignment relations
- graph traversal order is canonical and stable

### 1.4 Lineage Diff Model

- diff compares node and edge sets canonically
- diff output includes path, left, right, and alignment state
- canonical ordering applies to nodes and edges

### 1.5 CLI Model

Canonical CLI:

- `chorais lineage <lineage-envelope>`
- `chorais lineage graph`
- `chorais lineage diff`
- `chorais lineage inspect`
- `chorais lineage filter ...`

### 1.6 Output Model

Supported formats:

- `table`
- `json`
- `ndjson`

Output surfaces:

- lineage graph summary
- node/edge tables
- lineage diff report
- replay/distributed projections

### 1.7 Diagrams

```mermaid
flowchart LR
  LE[Lineage Envelope] --> C[Canonicaliser]
  C --> G[Lineage Graph]
  C --> D[Lineage Diff]
  C --> P[Replay/Distributed Projections]
  G --> O[Output Renderer]
  D --> O
  P --> O
```

### 1.8 Audit and Governance

- lineage observation is deterministic
- no runtime mutation
- no external I/O beyond stdout/stderr
- must pass SIDAS-B lineage section

## 2. Summary

Lineage Debugger v1 is the canonical distributed/replay lineage observability tool.
