# ADR-0085: Replay Inspector v1

Category: ADRs
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/design/tranches/release-v1.0-path-b-b3.m1-replay-inspector-v1-design.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md
Status: Accepted (Design + Implementation)
Date: 2026-05-31

## Context

Path B needs a replay inspection surface that can explain alignment, drift, and mismatch domains deterministically.

## Decision

Adopt Replay Inspector v1 as a deterministic Chorais observability tool rooted at `chorais replay`, consuming replay envelopes and exposing alignment/drift/mismatch domain views.

## Rationale

- centralizes replay alignment analysis
- provides audit-ready drift classification
- preserves the debugger replay contract as source-of-truth

## Boundary Notes

- no replay mutation
- no runtime mutation
- no external I/O beyond stdout/stderr

## Alternatives Considered

1. Expose replay drift only through debugger.
- Rejected: reduces reuse and makes replay analysis less discoverable.

2. Build a generic diff tool.
- Rejected: lacks replay-envelope semantics and mismatch-domain knowledge.

## Consequences

- canonical replay inspector surface
- deterministic mismatch-domain reporting
- stable alignment and drift outputs

## Implementation Skeleton Summary

Replay Inspector v1 now has a pure skeleton module at `chorais/observability/replay_inspector_v1.py` with a `ReplayInspectorV1` class and deterministic placeholder payload methods.

## CLI Integration Summary

The `chorais replay` command now instantiates `ReplayInspectorV1` and renders placeholder output using the shared `--format json|table|ndjson` contract.

## Determinism Guarantees

- placeholder payload fields are fixed
- output ordering is canonical for JSON, NDJSON, and table rendering
- no replay alignment or drift nondeterminism is introduced

## Placeholder Behaviour

Replay Inspector v1 returns `replay_inspector_v1` placeholder output with the message `Replay Inspector v1 is not yet implemented.` and version `1.0`.

## Implementation Summary (B3.M3)

- implemented deterministic replay envelope ingestion and normalization
- implemented deterministic drift detection using expected/actual and reference envelope comparison
- implemented mismatch domain classification and ordering
- implemented alignment and mismatch report surfaces

## Determinism Rules

- mismatch ordering uses canonical mismatch-domain rank then position then domain
- alignment rows sorted by position and mismatch-domain rank
- canonical table/json/ndjson rendering only

## Envelope Flow

- ingest replay envelope -> normalize replay chain -> filter -> classify mismatch domains -> align/diff -> render

## CLI Integration

- `chorais replay <envelope-json>` executes deterministic replay inspection
- supports `--reference-envelope`, filter flags, and `--format json|table|ndjson`
- invalid envelope input returns deterministic error envelope

## Non-Goals

- no replay engine mutation
- no debugger session mutation
- no external replay storage integration

## Test Strategy Summary (B3.M4)

- golden suite validates deterministic no-drift alignment, mismatch ordering behavior, reference drift paths, and render outputs
- dark suite validates drift/mismatch behavior, malformed records, invalid JSON handling, and invalid CLI flags

## Golden/Dark Coverage

- golden: replay chain with no drift, deterministic row ordering, reference envelope mismatch comparison, deterministic rendering
- dark: replay drift, mismatch domain behaviors, malformed index failures, CLI error envelopes

## Envelope Schemas

- expected replay arrays: `replay_chain` / `events` / `records`
- replay fields include position/domain/expected/actual/mismatch_domain/status

## CLI Usage Patterns

- `chorais replay '<envelope-json>' --format json|table|ndjson`
- optional filters: `--domain`, `--mismatch-domain`, `--name`, `--error`

## Determinism Guarantees (Tested)

- deterministic alignment/mismatch row ordering under stable input
- deterministic mismatch-domain reporting paths
- deterministic invalid JSON error envelope payload
