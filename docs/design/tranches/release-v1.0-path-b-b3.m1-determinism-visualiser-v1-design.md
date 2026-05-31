# B3.M1 Determinism Visualiser v1 (Design)

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/adr/0086-determinism-visualiser-v1.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md | ecosystem/runtime-contract-suite/determinism/contract.md | ecosystem/runtime-contract-suite/replay-debug/contract.md | ecosystem/runtime-contract-suite/error-handling/contract.md
Status: Design Complete (Prompt A)
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31
Scope: determinism envelope, determinism domains, drift/mismatch visualization, CLI, output formats, diagrams, ADR, SIDAS

## 0. Pre-Flight Integration Baseline (Mandatory)

Determinism Visualiser v1 consumes canonical digest and stability material across runtime tooling.

Integrated surfaces:

- semantic, ordering, metadata, and transition-vector digests
- drift and mismatch visualisation surfaces
- cross-domain determinism evaluation
- stable output obligations

## 1. Determinism Visualiser Design Specification

### 1.1 Purpose

Visualise determinism surfaces across scena/evaluator/runtime/distributed.

### 1.2 Determinism Envelope Model

Required fields:

- `envelope_type = determinism`
- `schema_version`
- `ordering_digests`
- `metadata_digests`
- `semantic_digests`
- `transition_vector_digests`
- `drift_marks`
- `stability_matrix`
- `replay`

### 1.3 Determinism Domain Model

- scena domain
- evaluator domain
- runtime domain
- distributed domain
- replay domain
- error domain

### 1.4 Drift/Mismatch Visualisation

- deterministic drift tables
- mismatch domain matrix
- stability heat map abstraction
- canonical pass/fail flags for equivalent input pairs

### 1.5 CLI Model

Canonical CLI:

- `chorais determinism <determinism-envelope>`
- `chorais determinism show`
- `chorais determinism compare`
- `chorais determinism inspect`
- `chorais determinism filter ...`

### 1.6 Output Model

Supported formats:

- `table`
- `json`
- `ndjson`

Output surfaces:

- digest summary
- drift matrix
- stability matrix
- comparison report

### 1.7 Diagrams

```mermaid
flowchart LR
  DE[Determinism Envelope] --> C[Canonicaliser]
  C --> D[Determinism Domains]
  C --> R[Replay Mapping]
  C --> M[Drift/Mismatch View]
  D --> O[Output Renderer]
  R --> O
  M --> O
```

### 1.8 Audit and Governance

- determinism visualisation is deterministic
- no runtime mutation
- no external I/O beyond stdout/stderr
- must pass SIDAS-B determinism section

## 2. Summary

Determinism Visualiser v1 is the canonical determinism-surface observability tool.
