# ADR-0087: Lineage Debugger v1

Category: ADRs
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/design/tranches/release-v1.0-path-b-b3.m1-lineage-debugger-v1-design.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md | docs/adr/0081-cli-boundary-split.md
Status: Accepted (Design + Implementation)
Date: 2026-05-31

## Context

Path B needs a lineage debugging surface that correlates distributed execution and replay provenance in a deterministic graph view.

## Decision

Adopt Lineage Debugger v1 as a deterministic Chorais observability tool rooted at `chorais lineage`, consuming lineage envelopes and exposing lineage graph and lineage diff views.

## Rationale

- makes distributed/replay provenance explainable
- provides canonical graph and diff analysis
- aligns with distributed runtime namespace boundaries

## Boundary Notes

- no lineage mutation
- no distributed runtime mutation
- no external I/O beyond stdout/stderr

## Alternatives Considered

1. Embed lineage only in distributed execution visualiser.
- Rejected: lineage graph semantics warrant a dedicated tool.

2. Build a generic graph browser.
- Rejected: lacks replay/distributed provenance semantics.

## Consequences

- canonical lineage debugger surface
- deterministic graph and diff outputs
- shared envelope model with replay/distributed observability

## Implementation Skeleton Summary

Lineage Debugger v1 now has a pure skeleton module at `chorais/observability/lineage_debugger_v1.py` with a `LineageDebuggerV1` class and deterministic placeholder payload methods.

## CLI Integration Summary

The `chorais lineage` command now instantiates `LineageDebuggerV1` and renders placeholder output using the shared `--format json|table|ndjson` contract.

## Determinism Guarantees

- placeholder payload fields are fixed
- output ordering is canonical for JSON, NDJSON, and table rendering
- no lineage graph or diff computation nondeterminism is introduced

## Placeholder Behaviour

Lineage Debugger v1 returns `lineage_debugger_v1` placeholder output with the message `Lineage Debugger v1 is not yet implemented.` and version `1.0`.

## Implementation Summary (B3.M3)

- implemented deterministic lineage envelope ingestion for nodes and edges
- implemented deterministic lineage graph row construction
- implemented deterministic lineage diff model against optional reference envelope
- implemented deterministic filtering for graph surfaces

## Determinism Rules

- record ordering fixed as node then edge
- node ordering by id/name; edge ordering by source/target/id
- canonical table/json/ndjson rendering only

## Envelope Flow

- ingest lineage envelope -> normalize nodes/edges -> filter -> graph build -> diff build -> render

## CLI Integration

- `chorais lineage <envelope-json>` executes deterministic lineage debugging
- supports `--reference-envelope`, filter flags, and `--format json|table|ndjson`
- invalid envelope input returns deterministic error envelope

## Non-Goals

- no lineage inference engine
- no distributed runtime mutation
- no external graph database or storage integration

## Test Strategy Summary (B3.M4)

- golden suite validates deterministic graph ordering, diff model behavior, filtering behavior, and render outputs
- dark suite validates lineage inconsistency paths, missing field defaults, envelope mismatches, invalid JSON handling, and invalid CLI flags

## Golden/Dark Coverage

- golden: multi-node graph, edge ordering, deterministic diff rows, deterministic rendering
- dark: inconsistent lineage edges, default normalization for sparse records, CLI invalid input/error envelope paths

## Envelope Schemas

- expected lineage containers: `nodes` and `edges` (or `lineage_graph.nodes` / `lineage_graph.edges`)
- node fields: id/domain/name/kind
- edge fields: id/source/target/kind

## CLI Usage Patterns

- `chorais lineage '<envelope-json>' --format json|table|ndjson`
- optional filters: `--domain`, `--kind`, `--name`

## Determinism Guarantees (Tested)

- deterministic node-first record ordering
- deterministic edge ordering and diff row ordering
- deterministic invalid JSON error envelope payload
