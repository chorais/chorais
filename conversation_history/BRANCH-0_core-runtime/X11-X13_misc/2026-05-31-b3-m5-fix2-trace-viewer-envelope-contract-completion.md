# B3.M5.FIX2 — Trace Viewer Envelope Contract Completion

Date: 2026-05-31
Lane: B3 — Runtime Tooling & Observability
Type: Prompt B (Implementation Fix-Forward)
Status: Complete

## Intake

B3.M5.FIX2 scope required completion of remaining authoritative B3.M1 Trace Viewer contract items:

- direct-form CLI support: `chorais trace <trace-envelope>`
- envelope-level required-field enforcement
- deterministic error-envelope behavior for envelope contract violations
- synchronization of tests, docs, ADR, SIDAS, and tranche overview

## Implementation Summary

Updated implementation:

- `chorais/cli/main.py`
  - Added direct-form trace parser path (`chorais trace <trace-envelope>`).
  - Preserved subcommands (`timeline`, `stream`, `inspect`, `filter`).
  - Direct-form defaults to `timeline` view.
  - Added explicit parser error when neither envelope nor subcommand is provided.
- `chorais/observability/_core.py`
  - Added `TRACE_REQUIRED_ENVELOPE_FIELDS`.
  - Added deterministic envelope validation helper `validate_trace_envelope_required_fields`.
- `chorais/observability/trace_viewer_v1.py`
  - Enforced required envelope fields (`envelope_type`, `schema_version`, `cursor`, `determinism`, `replay`, `distributed`).
  - Enforced `envelope_type == trace`.
  - Added deterministic error envelope code `chorais.observability.trace.missing_required_envelope_fields`.
  - Preserved canonical ordering: timestamp asc, domain rank, index asc.

## Test Updates

Updated tests:

- `tests/unit/observability/test_trace_viewer_v1_golden.py`
  - Added direct-form CLI execution assertion.
  - Updated golden envelopes to include required envelope-level fields.
  - Kept exact canonical ordering assertions.
- `tests/unit/observability/test_trace_viewer_v1_dark.py`
  - Added missing envelope-level required-field deterministic error checks.
  - Added invalid `envelope_type` deterministic error checks.
  - Added direct-form missing-envelope-fields CLI error checks.
  - Updated no-arg `trace` parser error expectation.

## Documentation/Governance Synchronization

Updated:

- `docs/user/observability-tools-guide.md`
  - documents direct-form + subcommand forms
  - documents required envelope-level fields
  - documents canonical ordering wording
- `docs/adr/0082-trace-viewer-v1.md`
  - documents B3.M5.FIX2 full alignment
  - includes direct-form invocation and envelope-level required-field enforcement
- `docs/audit/release-v1.0-path-b-sidas.md`
  - added Section 18.6 for B3.M5.FIX2 audit surfaces and reporting outputs
- `docs/design/tranches/release-v1.0-path-b-overview.md`
  - added B3.M5.FIX2 tranche entry

## Outcome

B3.M5.FIX2 required deliverables were implemented and synchronized across implementation, tests, docs, ADR, SIDAS-B, overview, and session history.
