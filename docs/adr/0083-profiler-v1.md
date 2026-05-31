# ADR-0083: Profiler v1

Category: ADRs
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/design/tranches/release-v1.0-path-b-b3.m1-profiler-v1-design.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md
Status: Accepted (Design + Implementation)
Date: 2026-05-31

## Context

Path B requires deterministic profiling of scena/evaluator/runtime execution with canonical hotspot and call-graph analysis.

## Decision

Adopt Profiler v1 as a deterministic Chorais observability tool rooted at `chorais profile`, using profiling envelopes and canonical deterministic profiling surfaces.

## Rationale

- supports audit-ready performance and execution analysis
- preserves deterministic ordering and provenance
- keeps profiling separate from runtime execution semantics

## Boundary Notes

- sampling is optional and subordinate to deterministic profiling
- no runtime mutation
- no external I/O beyond stdout/stderr

## Alternatives Considered

1. Reuse debugger views for profiling.
- Rejected: conflates stepping with analysis.

2. Expose only sampled flamegraphs.
- Rejected: insufficient determinism for Path B audit needs.

## Consequences

- canonical profiler root under Chorais
- shared envelope model with observability suite
- deterministic hotspot and call-graph outputs

## Implementation Skeleton Summary

Profiler v1 now has a pure skeleton module at `chorais/observability/profiler_v1.py` with a `ProfilerV1` class and deterministic placeholder payload methods.

## CLI Integration Summary

The `chorais profile` command now instantiates `ProfilerV1` and renders placeholder output using the shared `--format json|table|ndjson` contract.

## Determinism Guarantees

- placeholder payload fields are fixed
- output ordering is canonical for JSON, NDJSON, and table rendering
- no profiling or sampling nondeterminism is introduced

## Placeholder Behaviour

Profiler v1 returns `profiler_v1` placeholder output with the message `Profiler v1 is not yet implemented.` and version `1.0`.

## Implementation Summary (B3.M3)

- implemented deterministic profiling envelope ingestion and normalization
- implemented deterministic hotspot aggregation
- implemented deterministic call graph construction (nodes and edges)
- implemented evaluator/runtime step aggregation summaries

## Determinism Rules

- hotspot ordering: descending cost, then name, then domain rank, then kind
- call graph ordering: descending node cost, then name; edges sorted source/target
- canonical table/json/ndjson rendering only

## Envelope Flow

- ingest envelope -> normalize spans/samples -> filter -> aggregate hotspots -> build call graph -> render

## CLI Integration

- `chorais profile <envelope-json>` executes deterministic profiler analysis
- supports `--reference-envelope`, filter flags, and `--format json|table|ndjson`
- invalid envelope input returns deterministic error envelope

## Non-Goals

- no sampling engine implementation
- no runtime instrumentation mutation
- no external profiling backend integration

## Test Strategy Summary (B3.M4)

- golden suite validates deterministic hotspot ordering, call graph construction, step aggregation, and json/table/ndjson rendering
- dark suite validates malformed entries, invalid domains, invalid JSON handling, and invalid CLI flags

## Golden/Dark Coverage

- golden: minimal envelope, multi-entry hotspot aggregation, call graph edge determinism, deterministic rendering
- dark: missing fields defaults, malformed numeric/index paths, invalid CLI inputs

## Envelope Schemas

- expected profiling arrays: `samples` / `spans` / `steps` / `records` / `calls`
- profile fields include domain/name/cost/count/parent/kind

## CLI Usage Patterns

- `chorais profile '<envelope-json>' --format json|table|ndjson`
- optional filters: `--domain`, `--kind`, `--name`

## Determinism Guarantees (Tested)

- deterministic descending-cost hotspot ordering
- deterministic node/edge ordering for call graph output
- deterministic error envelope behavior for invalid JSON CLI inputs
