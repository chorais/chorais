# B3.M1 Distributed Execution Visualiser v1 (Design)

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/adr/0084-distributed-execution-visualiser-v1.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md | sutarti/cli/main.py | ecosystem/runtime-contract-suite/determinism/contract.md | ecosystem/runtime-contract-suite/replay-debug/contract.md | ecosystem/runtime-contract-suite/error-handling/contract.md
Status: Design Complete (Prompt A)
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31
Scope: distributed envelope, lane model, lane timelines, lane diff, CLI, output formats, diagrams, ADR, SIDAS

## 0. Pre-Flight Integration Baseline (Mandatory)

Distributed Execution Visualiser v1 consumes Sutarti lane material.

Integrated surfaces:

- distributed runtime lanes and lineage markers
- partition/lease/commit/reconcile/replay_collector/distributed_error_reconcile semantics
- lane timelines and lane diffs
- distributed runtime CLI boundary and reserved namespace rules

## 1. Distributed Execution Visualiser Design Specification

### 1.1 Purpose

Visualise distributed execution across Sutarti lanes.

### 1.2 Distributed Envelope Model

Required fields:

- `envelope_type = distributed`
- `schema_version`
- `lanes`
- `lane_timeline`
- `lane_diffs`
- `lane_ordering`
- `reconcile_state`
- `determinism`
- `replay`

### 1.3 Lane Model

Canonical lanes:

- partition
- lease
- commit
- reconcile
- replay_collector
- distributed_error_reconcile

### 1.4 Lane Timeline Model

- each lane has deterministic event ordering
- lane timelines preserve event provenance
- timeline entries include lane, logical time, event id, and event index

### 1.5 Lane Diff Model

- diffs compare lane-local event-id sequences and timeline shapes
- lane diffs are deterministic and canonical
- diff output includes alignment and mismatch markers

### 1.6 CLI Model

Canonical CLI:

- `chorais distributed <distributed-envelope>`
- `chorais distributed lanes`
- `chorais distributed diff`
- `chorais distributed inspect`
- `chorais distributed filter ...`

### 1.7 Output Model

Supported formats:

- `table`
- `json`
- `ndjson`

Output surfaces:

- lane tables
- lane timelines
- lane diffs
- reconcile state summary

### 1.8 Diagrams

```mermaid
flowchart LR
  DE[Distributed Envelope] --> C[Canonicaliser]
  C --> L[Lanes]
  C --> T[Lane Timeline]
  C --> D[Lane Diff]
  L --> O[Output Renderer]
  T --> O
  D --> O
```

### 1.9 Audit and Governance

- distributed semantics remain contract-consumptive
- no runtime mutation
- no external I/O beyond stdout/stderr
- must pass SIDAS-B distributed section

## 2. Summary

Distributed Execution Visualiser v1 is the canonical Sutarti-lane observability surface.
