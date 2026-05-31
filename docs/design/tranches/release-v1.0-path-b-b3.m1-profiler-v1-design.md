# B3.M1 Profiler v1 (Design)

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/adr/0083-profiler-v1.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md | ecosystem/runtime-contract-suite/scena-evaluator/contract.md | ecosystem/runtime-contract-suite/evaluator-runtime/contract.md | ecosystem/runtime-contract-suite/determinism/contract.md | ecosystem/runtime-contract-suite/error-handling/contract.md
Status: Design Complete (Prompt A)
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31
Scope: profiling envelope, deterministic profiling, sampling, hotspot analysis, call graph, CLI, output formats, diagrams, ADR, SIDAS

## 0. Pre-Flight Integration Baseline (Mandatory)

Profiler v1 consumes execution observations from scena/evaluator/runtime surfaces without changing them.

Integrated surfaces:

- scena/evaluator/runtime execution events
- deterministic spans and canonical resource metrics
- hotspot and call graph derivation
- Chorais runtime observability CLI boundary

## 1. Profiler Design Specification

### 1.1 Purpose

Provide deterministic profiling of scena/evaluator/runtime execution.

### 1.2 Profiling Envelope Model

Required fields:

- `envelope_type = profiling`
- `schema_version`
- `samples`
- `deterministic_spans`
- `hotspots`
- `call_graph`
- `resource_metrics`
- `sampling_profile`
- `determinism`

### 1.3 Sampling vs Deterministic Profiling Model

- deterministic profiling is the canonical mode for audit runs
- sampling mode may exist as a visualization aid, but audit surfaces use deterministic spans as source-of-truth
- both modes render to the same canonical envelope shape

### 1.4 Hotspot Analysis

- hotspot ranking is deterministic
- ties resolve by canonical span and call-path ordering
- output includes span provenance and metric provenance

### 1.5 Call Graph Model

- call graph nodes represent deterministic execution units
- edges represent caller/callee and provenance relations
- graph traversal is canonical and stable

### 1.6 CLI Model

Canonical CLI:

- `chorais profile <profiling-envelope>`
- `chorais profile hotspots`
- `chorais profile call-graph`
- `chorais profile inspect`
- `chorais profile filter ...`

### 1.7 Output Model

Supported formats:

- `table`
- `json`
- `ndjson`

Output surfaces:

- profiling summary
- hotspot table
- call graph nodes/edges
- filtered resource metrics

### 1.8 Diagrams

```mermaid
flowchart LR
  PE[Profiling Envelope] --> C[Canonicaliser]
  C --> S[Deterministic Spans]
  C --> H[Hotspot Analysis]
  C --> G[Call Graph Model]
  S --> O[Output Renderer]
  H --> O
  G --> O
```

### 1.9 Audit and Governance

- deterministic profiling is mandatory for audits
- no runtime mutation
- no external I/O beyond stdout/stderr
- must pass SIDAS-B profiler section

## 2. Summary

Profiler v1 is the canonical deterministic profiling surface for Path B observability.
