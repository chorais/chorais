# ADR-0086: Determinism Visualiser v1

Category: ADRs
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/design/tranches/release-v1.0-path-b-b3.m1-determinism-visualiser-v1-design.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md
Status: Accepted (Design + Implementation)
Date: 2026-05-31

## Context

Path B needs a dedicated determinism surface to visualise stability and drift across scena/evaluator/runtime/distributed/replay domains.

## Decision

Adopt Determinism Visualiser v1 as a deterministic Chorais observability tool rooted at `chorais determinism`, consuming determinism envelopes and exposing digests, drift matrices, and stability reports.

## Rationale

- makes determinism contract evidence discoverable
- provides a canonical view across all observability domains
- preserves stable ordering and metadata evidence

## Boundary Notes

- no mutation of the underlying domains
- no external I/O beyond stdout/stderr
- no hidden randomness in digest views

## Alternatives Considered

1. Show determinism only as debugger metadata.
- Rejected: too narrow for audit and observability.

2. Build per-domain determinism views only.
- Rejected: fragments the audit contract.

## Consequences

- canonical determinism visualiser for Path B
- stable digest/stability reports
- shared envelope model across the observability suite

## Implementation Skeleton Summary

Determinism Visualiser v1 now has a pure skeleton module at `chorais/observability/determinism_visualiser_v1.py` with a `DeterminismVisualiserV1` class and deterministic placeholder payload methods.

## CLI Integration Summary

The `chorais determinism` command now instantiates `DeterminismVisualiserV1` and renders placeholder output using the shared `--format json|table|ndjson` contract.

## Determinism Guarantees

- placeholder payload fields are fixed
- output ordering is canonical for JSON, NDJSON, and table rendering
- no digest or stability computation nondeterminism is introduced

## Placeholder Behaviour

Determinism Visualiser v1 returns `determinism_visualiser_v1` placeholder output with the message `Determinism Visualiser v1 is not yet implemented.` and version `1.0`.

## Implementation Summary (B3.M3)

- implemented deterministic determinism-envelope ingestion and normalization
- implemented deterministic domain mapping and stability rows
- implemented drift/mismatch visualization via observed/reference comparison
- implemented optional reference envelope alignment for comparison

## Determinism Rules

- domain ordering fixed across scena/evaluator/runtime/distributed/replay/error/metadata
- stable/drift status derived from deterministic observed/reference comparison
- canonical table/json/ndjson rendering only

## Envelope Flow

- ingest envelope -> normalize checks/domains -> filter -> map domains -> compute stability matrix -> render

## CLI Integration

- `chorais determinism <envelope-json>` executes deterministic determinism analysis
- supports `--reference-envelope`, filter flags, and `--format json|table|ndjson`
- invalid envelope input returns deterministic error envelope

## Non-Goals

- no digest generation engine
- no runtime determinism mutation
- no external determinism storage integration

## Test Strategy Summary (B3.M4)

- golden suite validates deterministic domain ordering, stable/drift matrix reporting, reference envelope fill behavior, and render outputs
- dark suite validates drift behavior, invalid domain handling, malformed record failures, invalid JSON handling, and invalid CLI flags

## Golden/Dark Coverage

- golden: no-mismatch domain set, canonical domain order, reference comparison stability, deterministic rendering
- dark: invalid domain labels, explicit drift records, malformed index records, CLI error-envelope behavior

## Envelope Schemas

- expected determinism arrays: `domains` / `checks` / `comparisons` / `digests`
- fields include domain/observed/reference/digest/status

## CLI Usage Patterns

- `chorais determinism '<envelope-json>' --format json|table|ndjson`
- optional filters: `--domain`, `--name`, `--error`

## Determinism Guarantees (Tested)

- deterministic domain ordering and status derivation
- deterministic stability matrix rendering
- deterministic invalid JSON error envelope payload
