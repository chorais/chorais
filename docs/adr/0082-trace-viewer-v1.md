# ADR-0082: Trace Viewer v1

Category: ADRs
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/design/tranches/release-v1.0-path-b-b3.m1-trace-viewer-v1-design.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md
Status: Accepted (Design + Implementation)
Date: 2026-05-31

## Context

Path B needs a deterministic trace visualisation surface for runtime observability. Runtime traces already exist as contract-consumptive envelopes and must be visualised without changing trace production semantics.

## Decision

Adopt Trace Viewer v1 as a deterministic Chorais observability tool rooted at `chorais trace`, consuming trace envelopes and exposing timeline, event stream, and envelope inspection views in table/json/ndjson formats.

## Rationale

- preserves runtime semantics
- provides canonical operator visibility into execution traces
- supports deterministic filtering and navigation
- aligns with runtime contracts and SIDAS-B

## Boundary Notes

- runtime trace production remains unchanged
- no external I/O beyond stdout/stderr
- no trace mutation or replay mutation

## Alternatives Considered

1. Embed trace viewer into debugger only.
- Rejected: limits reuse and prevents independent trace observability.

2. Build an ad-hoc log tailing utility.
- Rejected: insufficient envelope awareness and determinism guarantees.

## Consequences

- standardized trace visualisation surface for B3 observability
- shared envelope model with other observability tools
- strong deterministic output expectations

## Implementation Skeleton Summary

Trace Viewer v1 now has a pure skeleton module at `chorais/observability/trace_viewer_v1.py` with a `TraceViewerV1` class and deterministic placeholder payload methods.

## CLI Integration Summary

The `chorais trace` command now instantiates `TraceViewerV1` and renders placeholder output using the shared `--format json|table|ndjson` contract.

## Determinism Guarantees

- placeholder payload fields are fixed
- output ordering is canonical for JSON, NDJSON, and table rendering
- no runtime or trace-capture nondeterminism is introduced

## Placeholder Behaviour

Trace Viewer v1 returns `trace_viewer_v1` placeholder output with the message `Trace Viewer v1 is not yet implemented.` and version `1.0`.

## Implementation Summary (B3.M3)

- implemented deterministic envelope ingestion from JSON object payloads
- implemented timeline reconstruction with stable ordering
- implemented deterministic domain grouping and schema-aware envelope inspection
- implemented deterministic filtering by domain/kind/name and error-only gates

## Determinism Rules

- sort by timestamp, then domain rank, then index, then name
- canonical table/json/ndjson rendering only
- fixed domain ranks and no runtime-randomized identifiers

## Envelope Flow

- ingest envelope -> normalize events -> classify domains -> filter -> sort -> group -> inspect -> render

## CLI Integration

- `chorais trace <envelope-json>` executes full trace analysis
- supports `--reference-envelope`, filter flags, and `--format json|table|ndjson`
- invalid envelope input returns deterministic error envelope

## Non-Goals

- no trace generation logic
- no runtime execution mutation
- no network or file ingestion layer in trace analyzer
