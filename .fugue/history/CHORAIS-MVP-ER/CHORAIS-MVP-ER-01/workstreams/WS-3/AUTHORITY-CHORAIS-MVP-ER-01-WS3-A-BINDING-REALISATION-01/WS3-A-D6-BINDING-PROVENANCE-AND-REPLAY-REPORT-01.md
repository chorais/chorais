# WS3-A D6: Binding Provenance and Replay Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
Executor: Zed · Date: 2026-12-14 · XM8 Row 11 (`runtime_classes.py`) + Row 10 (emitters)

## 1. Trace vocabulary

Two event kinds were added to `RuntimeTraceEventKind` and `RUNTIME_TRACE_EVENT_KINDS`
(authorised as Row 11 under commission §4.5 binding-provenance requirement):

- `binding_resolved` — successful resolution
- `binding_refused` — loud refusal

Both insert before `policy_violation`, matching the enum and tuple ordering contract.

**Trace-schema companion**: `runtime_trace_schema.json` (package copy) and the
validator-preferred mirror `docs/spec/runtime/runtime_trace_schema.json` each gained the
two `event_kind` enum entries (identical additive edits; both copies digest-identical at
`c5ffab48…`). This is the additive companion of Row 11 — the determinism validator
compares `RUNTIME_TRACE_EVENT_KINDS` against the schema enum and
`_validate_schema_drift` prefers the docs mirror, so both were required. Without it,
`runtime.determinism.schema_drift` (42 vs 40) failed three full-suite tests
(`test_trace_schema_enum_matches_runtime_contract`,
`test_compacted_trace_passes_governance_and_determinism`,
`test_valid_contract_passes`). Recorded in the interim ledger's unpinned table.

## 2. Event payload

`binding_resolved` metadata:

| Field | Content |
|---|---|
| `reference` | Authored qualified reference string |
| `root` | Root identity (`inputs` / `stages` / `joins` / `memory` / `error`) |
| `invocation_index` | Consuming invocation index |
| `origin` | `"authored_marker"` |
| `resolved_type` | Observed type of the resolved value |
| `governance_outcome` | Existing governance locus outcome |

`binding_refused` metadata additionally records the refusal `code` and, for
`runtime.policy.*` refusals, `governance_outcome: not_consulted` (reserved keys) or the
prohibition outcome.

`runtime.policy.*` refusals additionally emit the existing `policy_violation` and
`error_raised` events, so governance evidence flows through pre-existing channels
(Commission §4.5: provenance uses existing execution-evidence conventions; the frozen
trace vocabulary change is the two kinds themselves, authorised by Row 11).

## 3. Replay determinism

- Event emission is deterministic: identical composition + inputs produce identical
  event sequences (verified by the determinism validator across the full suite).
- `test_c8a_06_binding_provenance_attributable_and_replayable` asserts both
  attribution and replayable equivalence of the binding decision.
- Compaction (`trace_compactor`) preserves the new kinds (compactor tests green).
