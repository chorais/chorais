# ADR-0082: Trace Viewer v1

Category: ADRs
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/design/tranches/release-v1.0-path-b-b3.m1-trace-viewer-v1-design.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md
Status: Accepted (Design + Fully Aligned Implementation, B3.M5.FIX2)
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

## Implementation Alignment Summary (B3.M5.FIX2)

Trace Viewer v1 now fully aligns with B3.M1 design requirements for direct CLI form, subcommand structure, required-field handling, and ordering semantics.

## CLI Integration

Canonical Trace Viewer command model:

- `chorais trace <trace-envelope-json>` (defaults to timeline view)
- `chorais trace timeline <envelope-json>`
- `chorais trace stream <envelope-json>`
- `chorais trace inspect <envelope-json>`
- `chorais trace filter <envelope-json>`

Each subcommand supports deterministic table/json/ndjson rendering and deterministic filtering arguments.

## Required-Field Enforcement

Trace envelopes enforce required fields:

- `envelope_type` (must be `trace`)
- `schema_version`
- `cursor`
- `determinism`
- `replay`
- `distributed`

Trace events enforce required fields:

- `timestamp`
- `domain`
- `index`
- `kind`
- `message`

Missing required envelope fields and event fields produce deterministic machine-readable error envelopes with stable details payloads.

## Canonical Ordering Rules

- timestamp ascending
- domain by canonical rank
- index ascending

No non-deterministic tie-break sources are introduced.

## Error-Envelope Semantics

- invalid JSON and non-object envelopes produce deterministic `chorais.observability.invalid_envelope`
- missing/invalid trace envelope required fields produce deterministic `chorais.observability.trace.missing_required_envelope_fields`
- missing trace event required fields produce deterministic `chorais.observability.trace.missing_required_fields`
- error envelope rows remain stable: `tool`, `status`, `message`, `details`

## Envelope Flow

- ingest envelope -> validate required envelope fields -> validate required event fields -> normalize events -> filter -> canonical order -> group -> inspect -> render

## Non-Goals

- no trace generation logic
- no runtime execution mutation
- no network or file ingestion layer in trace analyzer

## Test Strategy Summary (B3.M4)

- golden suite validates deterministic timeline ordering, grouping, envelope inspection, and json/table/ndjson rendering
- dark suite validates malformed input handling, envelope mismatches, invalid CLI flags, and invalid JSON error envelopes

## Golden/Dark Coverage

- golden: minimal envelope, multi-event/multi-domain envelope, deterministic render outputs, edge-case empty envelope
- dark: missing fields, envelope type mismatch, CLI invalid JSON, CLI invalid flags

## Envelope Schemas

- expected trace input arrays: `events` / `trace_events` / `records`
- required envelope fields: envelope_type/schema_version/cursor/determinism/replay/distributed
- required event fields: timestamp/domain/index/kind/message
- optional event metadata fields include stage_id/source_identity/severity/lane and metadata path payloads

## CLI Usage Patterns

- `chorais trace '<trace-envelope-json>' --format json|table|ndjson`
- `chorais trace timeline '<envelope-json>' --format json|table|ndjson`
- `chorais trace stream '<envelope-json>' --format json|table|ndjson`
- `chorais trace inspect '<envelope-json>' --format json|table|ndjson`
- `chorais trace filter '<envelope-json>' [filters] --format json|table|ndjson`
- trace filter flags: `--domain`, `--kind`, `--stage-id`, `--source-identity`, `--severity`, `--lane`, `--metadata-path`, `--metadata-value`, `--error`

## Determinism Guarantees (Tested)

- deterministic ordering and grouping under equivalent inputs
- deterministic render parity across repeated invocations
- deterministic error envelope fields and row ordering for invalid JSON, missing required envelope fields, and missing required event fields
