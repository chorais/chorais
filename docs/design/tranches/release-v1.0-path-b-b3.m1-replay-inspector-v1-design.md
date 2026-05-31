# B3.M1 Replay Inspector v1 (Design)

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/adr/0085-replay-inspector-v1.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md | ecosystem/runtime-contract-suite/replay-debug/contract.md | ecosystem/runtime-contract-suite/determinism/contract.md | ecosystem/runtime-contract-suite/error-handling/contract.md
Status: Design Complete (Prompt A)
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31
Scope: replay envelope, drift model, mismatch domains, CLI, output formats, diagrams, ADR, SIDAS

## 0. Pre-Flight Integration Baseline (Mandatory)

Replay Inspector v1 consumes replay alignment material emitted by debugger/runtime systems.

Integrated surfaces:

- replay chains and equivalence reports
- mismatch domains and blocked boundaries
- deterministic drift visualisation
- replay alignment output contracts

## 1. Replay Inspector Design Specification

### 1.1 Purpose

Inspect replay alignment, drift, and mismatch domains.

### 1.2 Replay Envelope Model

Required fields:

- `envelope_type = replay`
- `schema_version`
- `replay_chain`
- `alignment`
- `drift`
- `mismatch_domains`
- `blocked_boundaries`
- `equivalence_reports`
- `determinism`

### 1.3 Drift Model

- drift is classified deterministically
- drift includes ordering, metadata, replay cursor, distributed, and error-chain categories
- drift report retains canonical mismatch ordering

### 1.4 Mismatch Domain Model

- mismatch domains are canonicalized and stable
- domain tags are deterministic and sorted by canonical severity/order

### 1.5 CLI Model

Canonical CLI:

- `chorais replay <replay-envelope>`
- `chorais replay align`
- `chorais replay drift`
- `chorais replay diff`
- `chorais replay inspect`

### 1.6 Output Model

Supported formats:

- `table`
- `json`
- `ndjson`

Output surfaces:

- alignment cursor
- drift matrix
- mismatch domain summary
- blocked boundary summary

### 1.7 Diagrams

```mermaid
flowchart LR
  RE[Replay Envelope] --> C[Canonicaliser]
  C --> A[Alignment]
  C --> D[Drift]
  C --> M[Mismatch Domains]
  A --> O[Output Renderer]
  D --> O
  M --> O
```

### 1.8 Audit and Governance

- replay inspection is deterministic
- no runtime mutation
- no external I/O beyond stdout/stderr
- must pass SIDAS-B replay section

## 2. Summary

Replay Inspector v1 is the canonical replay-alignment observability surface.
