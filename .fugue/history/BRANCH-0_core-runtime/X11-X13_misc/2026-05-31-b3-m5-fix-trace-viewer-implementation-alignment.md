# B3.M5.FIX — Trace Viewer Implementation Alignment

Date: 2026-05-31
Lane: B3 — Runtime Tooling & Observability
Type: Prompt B (Implementation Fix-Forward)
Status: Complete

## Intake

B3.M5 validation failed on design compliance for Trace Viewer. Fix-forward scope required exact B3.M1 alignment with:

- trace CLI subcommands (`timeline`, `stream`, `inspect`, `filter`)
- required trace event field enforcement
- canonical ordering semantics
- deterministic error-envelope behavior
- synchronized tests, user docs, ADR-0082, SIDAS-B, and Path-B overview entries

## Implementation Status

Implemented in code:

- `chorais/cli/main.py`
  - Added `chorais trace` subcommand model with deterministic parser surfaces.
  - Added trace-specific filter flags: domain, kind, stage-id, source-identity, severity, lane, metadata-path/value.
  - Updated trace dispatch to analyzer views and deterministic non-zero returns for error payloads.
  - Removed placeholder/skeleton wording from observability help text.
- `chorais/observability/_core.py`
  - Added `TRACE_REQUIRED_EVENT_FIELDS` and deterministic required-field helper.
- `chorais/observability/trace_viewer_v1.py`
  - Implemented view-aware analyzer paths for timeline/stream/inspect/filter.
  - Enforced required fields (`timestamp`, `domain`, `index`, `kind`, `message`).
  - Added deterministic missing-field error-envelope emission.
  - Enforced canonical ordering: timestamp asc, domain rank, index asc.

## Tests and Evidence

Updated trace suites:

- `tests/unit/observability/test_trace_viewer_v1_golden.py`
- `tests/unit/observability/test_trace_viewer_v1_dark.py`

Coverage updates include:

- subcommand execution behavior (`timeline`, `stream`, `inspect`, `filter`)
- canonical ordering assertions (timestamp -> domain rank -> index)
- required-field error envelope assertions
- deterministic invalid JSON and invalid flag behavior under subcommand model

Run:

- `PYTHONPATH=. pytest tests/unit/observability/test_trace_viewer_v1_golden.py tests/unit/observability/test_trace_viewer_v1_dark.py -q`
- Result: `13 passed in 0.61s`

## Documentation and Governance Delta

Updated:

- `docs/user/observability-tools-guide.md`
  - Trace subcommand usage model
  - required-field semantics
  - canonical ordering statement
  - updated command examples and filter vocabulary
- `docs/adr/0082-trace-viewer-v1.md`
  - marked full B3.M1 alignment
  - documented subcommand model, required-field enforcement, ordering, error semantics
- `docs/audit/release-v1.0-path-b-sidas.md`
  - added `18.5 B3.M5.FIX Trace Viewer Implementation Alignment`
- `docs/design/tranches/release-v1.0-path-b-overview.md`
  - added `B3.M5.FIX — Trace Viewer Implementation Alignment`

## Test Delta

- Trace golden/dark subset: 13 passed, 0 failed.
- No syntax/lint errors detected in modified Python files.

## Outcome

B3.M5.FIX mandatory deliverables completed with implementation, tests, docs, ADR, SIDAS addendum, overview record, and session log synchronized to the fix-forward scope.
