# ADR-0084: Distributed Execution Visualiser v1

Category: ADRs
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/design/tranches/release-v1.0-path-b-b3.m1-distributed-execution-visualiser-v1-design.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md | docs/adr/0081-cli-boundary-split.md
Status: Accepted (Design + Implementation)
Date: 2026-05-31

## Context

Path B needs a dedicated distributed execution visualisation surface for Sutarti lanes, separate from local runtime and debugger semantics.

## Decision

Adopt Distributed Execution Visualiser v1 as a deterministic Chorais/Sutarti observability tool rooted at `chorais distributed`, consuming distributed envelopes and visualising lane timelines and lane diffs.

## Rationale

- makes distributed lineage visible without changing distributed semantics
- keeps lane ordering and diff semantics deterministic
- aligns with Sutarti namespace reservation

## Boundary Notes

- no distributed execution mutation
- no runtime semantic change
- no external I/O beyond stdout/stderr

## Alternatives Considered

1. Reuse debugger distributed views only.
- Rejected: insufficiently general for dedicated distributed observability.

2. Collapse into `sutarti` first-class operational commands.
- Rejected for this tranche: observability remains under Chorais tool roots while distributed namespace is reserved.

## Consequences

- explicit distributed observability surface
- canonical lane model for Path B
- deterministic lane diff and timeline outputs

## Implementation Skeleton Summary

Distributed Execution Visualiser v1 now has a pure skeleton module at `chorais/observability/distributed_visualiser_v1.py` with a `DistributedVisualiserV1` class and deterministic placeholder payload methods.

## CLI Integration Summary

The `chorais distributed` command now instantiates `DistributedVisualiserV1` and renders placeholder output using the shared `--format json|table|ndjson` contract.

## Determinism Guarantees

- placeholder payload fields are fixed
- output ordering is canonical for JSON, NDJSON, and table rendering
- no distributed execution semantics are introduced

## Placeholder Behaviour

Distributed Execution Visualiser v1 returns `distributed_visualiser_v1` placeholder output with the message `Distributed Execution Visualiser v1 is not yet implemented.` and version `1.0`.

## Implementation Summary (B3.M3)

- implemented deterministic distributed envelope ingestion and lane classification
- implemented deterministic lane timeline construction
- implemented deterministic lane diff model against optional reference envelope
- implemented canonical lane summary outputs

## Determinism Rules

- lane order fixed: partition, lease, commit, reconcile, replay_collector, distributed_error_reconcile
- within-lane ordering: timestamp key, index, event id
- canonical table/json/ndjson rendering only

## Envelope Flow

- ingest envelope -> normalize lane events -> classify lanes -> filter -> timeline build -> lane diff -> render

## CLI Integration

- `chorais distributed <envelope-json>` executes deterministic distributed visualization
- supports `--reference-envelope`, filter flags, and `--format json|table|ndjson`
- invalid envelope input returns deterministic error envelope

## Non-Goals

- no distributed execution engine behavior
- no Sutarti runtime mutation
- no network or file ingestion in analyzer logic

## Test Strategy Summary (B3.M4)

- golden suite validates deterministic lane classification, canonical lane ordering, timeline construction, lane diffing, and render outputs
- dark suite validates invalid lane handling, mismatch paths, invalid JSON handling, and invalid CLI flags

## Golden/Dark Coverage

- golden: minimal lane envelope, multi-lane canonical ordering, reference-diff behavior, deterministic rendering
- dark: invalid lane labels, envelope mismatches, deterministic diff drift, CLI failures

## Envelope Schemas

- expected distributed arrays: `lanes` / `events` / `records`
- lane event fields include lane/event_id/timestamp/index/kind/message

## CLI Usage Patterns

- `chorais distributed '<envelope-json>' --format json|table|ndjson`
- optional filters: `--lane`, `--kind`, `--name`

## Determinism Guarantees (Tested)

- fixed canonical lane rank ordering
- deterministic timeline sequencing and lane diff row ordering
- deterministic invalid JSON error envelope payload
