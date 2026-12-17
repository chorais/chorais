# WS5-B Phase P3 — Participant Conformance, Refusal Classification and PP-16 Corrective Evidence

Record: WS5B-P3-PARTICIPANT-CONFORMANCE-EVIDENCE-01
Date: 2026-12-15. Executor: Zed. Programme: Chorais MVP Execution Realisation.
Tranche: CHORAIS-MVP-ER-01. Workstream: WS-5, Phase WS5-B (Parallel Persona Participation).

Authorising instruments:

- AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01
  (`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01.md`)
- AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CERTIFIED-SURFACE-AND-IMPLEMENTATION-DIRECTION-01
  (`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CERTIFIED-SURFACE-AND-IMPLEMENTATION-DIRECTION-01.md`)
- AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P3-CONFORMANCE-AND-PP16-CORRECTIVE-DIRECTION-01
  (`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P3-CONFORMANCE-AND-PP16-CORRECTIVE-DIRECTION-01.md`)

Scope: Phase P3 per the P3 direction (§3): completion of the outstanding parallel-persona
acceptance population, Level-S governance-refusal classification investigation and correction,
PP-16 field-level authorability investigation and Outcome B correction, tiered regression and
XM8 drift attribution, and the P4 fixture plan (P3-D7). This record is the P3-D1..P3-D9
deliverable set required by P3 direction §14. P2 acceptance results were recorded in the
tranche session log (P2-investigation, P2-implementation, P2-tests entries); no separate P2
evidence file was required.

Preservation note: XM8 drift remains at exactly ledger rows 1–3, all attributed, all PENDING
CONSOLIDATED WS5-B RE-FREEZE. No re-freeze is authorised by this record.

---

## P3-D1: Participant Conformance Report

Population: `tests/unit/test_ws4_runtime_loop_parallel.py::TestWS5BLevelSParticipantConformance`
— 14/14 PASS (PP-01..PP-04, PP-10..PP-15, PP-19, PP16-F02, PP16-F05).

| Test ID | Test | Result | Key evidence |
|---|---|---|---|
| PP-01 | `test_pp01_both_personas_dispatch_through_persona_executor` | PASS | Two parallel persona participants dispatch through the EXISTING `PersonaExecutor` (WS5-A reuse, no second execution mechanism). |
| PP-02 | `test_pp02_authored_identity_and_version_preserved` | PASS | Authored identities and versions (2.1.3 / 0.9.0) survive dispatch and carriage; no synthetic identity. |
| PP-03 | `test_pp03_provider_resolution_per_participant` | PASS | Per-participant provider resolution: distinct outputs (`FROM-CONFIG` / `FROM-BINDING`). Note (recorded, not actioned): accepted `PersonaExecutor` contract emits `provider_metadata.provider = "mock"` (adapter identity); the actual registry id is attributable through dispatch error metadata (`metadata.provider`) as asserted in the governed-refusal test. `persona_executor.py` is protected and UNMODIFIED. |
| PP-04 + PP-11 | `test_pp04_pp11_governed_refusal_classified_and_excluded` | PASS | Allowlist `["mock-b"]`; Ana refused with `admission_code=X9.E002`, `refused_before_provider_execution=True`, `metadata.provider == "mock-a"`; terminal status `refused` (post P3 correction); `merge_order == ["stage:stage_Rev"]`; `eligible_participants == ["Rev"]`; Ana absent from `selected`; winner `Rev`. |
| PP-10 | `test_pp10_participant_failure_attributable` | PASS | `PersonaProviderError` → participant `failed` with attributable `attribution_codes`; excluded from selection. |
| PP-12a | `test_pp12_timeout_continue_fails_join_loudly` | PASS | Continue-on-timeout (ALL + timeout config): straggler `timeout`, join fails loudly `runtime.join.participant_timeout`. |
| PP-12b | `test_pp12_timeout_partial_completes_with_warning_and_excludes_straggler` | PASS | `timeout_partial=True`: warning recorded, straggler `abandoned`, join terminated with partial eligible population. |
| PP-13 | `test_pp13_first_cancelled_straggler_output_never_published` | PASS | FIRST with cancelled straggler: `cancelled_keys` recorded; the cancelled participant's output is never accumulated or published. |
| PP-14 | `test_pp14_late_result_excluded_from_selected` | PASS | Late-completing success recorded `abandoned` and excluded from `selected`. |
| PP-15 | `test_pp15_join_evidence_preserves_selection_attribution` | PASS | `merge_order`, decision and completion-order evidence preserved and attributable. |
| PP-19a | `test_pp19_persona_row_without_carriage_fails_loud` | PASS | Persona row without authored carriage fails loud `runtime.stage.authored_persona_missing` before any dispatch. |
| PP-19b | `test_pp19_aggregate_named_without_wait_for_refused_before_execution` | PASS | Aggregate `named` without `wait_for` refused `runtime.join.aggregate_named_strategy_unsupported` before any dispatch. |
| PP16-F02 | `test_pp16f02_field_level_output_reference_resolves` | PASS | `${joins.J.participants.Ana.output}` resolves ("FROM-CONFIG") and is carried typed into the downstream prompt. |
| PP16-F05 | `test_pp16f05_missing_field_fails_loud` | PASS | Missing field fails `binding.reference.unresolved_path` before any provider dispatch. |

Regression protection of previously passing populations: PP-05..PP-09 and PP-16
whole-participant/negative tests (`TestWS5BLevelSPersonaJoinStrategies`, 8/8) and the existing
WS-4 harness `TestRuntimeLoopLevelSParallel` remain green (see P3-D6 batteries). PP-20 relies on
`TestRuntimeLoopLevelSParallel` running green against the modified surfaces — no new test was
added because the pre-existing WS-4 conformance class already exercises the unchanged
coordinator contracts against the modified dispatch/recording path.

## P3-D2: Governance Refusal Classification Assessment

Finding (pre-correction): Level-S governance-refused personas received terminal status
`failed` rather than `refused` at the flush locus, because the flush work-callable mapped
REFUSED only for error codes with the `runtime.policy.` prefix, while the WS5-A persona
dispatch surfaces admission refusal as `runtime.stage.persona_execution_failed` carrying
`metadata.admission_code` (X9.E002).

Investigation against the six mandatory points (P3 direction §4.2):

1. **Original refusal event.** Admission refusal raised inside `PersonaExecutor.execute`
   (allowlist policy) as `PersonaProviderError` with
   `refused_before_provider_execution=True`; X9.E002 diagnostic carried in error metadata.
2. **Persona admission decision.** Per-participant, independently evaluated admission
   (PP-04: allowlisted participant succeeds while the disallowed participant is refused in the
   same block).
3. **Runtime error classification.** The dispatch path returns
   `runtime.stage.persona_execution_failed` with `metadata.admission_code` (X9.E002) and
   `metadata.provider` (actual registry id) — `stage_executor.py` persona dispatch error
   construction. The code lacks the `runtime.policy.` prefix the old flush mapping keyed on.
4. **Participant terminal status.** Post-correction: `refused` (`STATUS_REFUSED`) at the flush
   locus, via the `metadata.admission_code` trigger extension in
   `runtime_loop.py::_flush_deferred_participants` (P3-D5, edit 2). Pre-correction: `failed`.
5. **Join-selection consequence.** Unchanged: `STATUS_REFUSED` ∈ coordinator
   `FAILURE_STATUSES`, so a refused participant is excluded from `merge_order` and `selected`
   under EVERY strategy. Coordinator selection is untouched (protected surface).
6. **Provenance and replay consequence.** Persona provenance records status `refused` via the
   fork `stage_locals` consumed admission-side (unchanged WS5-A behaviour). Flush-evidence
   `attribution_codes` carry the runtime error code
   (`runtime.stage.persona_execution_failed`); the X9.E002 admission code rides inside the
   error `metadata` (asserted in `test_pp04_pp11_governed_refusal_classified_and_excluded`).
   Deterministic replay is unaffected (determinism tests remain green).

Mandatory safety property: a governance-refused participant SHALL NOT enter the successful
selected-result population — evidenced before and after the correction
(`test_pp04_pp11_...`: Ana excluded from `selected`/`eligible_participants`/`merge_order`;
`test_pp07_...` evidences the exclusion mechanism independently).

Corrective authority compliance: the correction uses an EXISTING accepted classification
(`STATUS_REFUSED`), remains within certified surface 3, preserves the original refusal
evidence (X9.E002 metadata untouched), does not modify coordinator selection, and creates no
new error taxonomy.

## P3-D3: PP-16 Root-Cause and Authorability Assessment

**The colon path is a red herring.** `${joins.J.participants.Ana.stage:stage_Ana.output}` was
never an authoring contract: `_ws3c_parse_marker_content` interprets ANY `:` as a legacy
interpolation-filter delimiter, so the colon form fails
`binding.interpolation.invalid_filter_expression` before reference resolution. This behaviour
is pre-existing, accepted, and preserved (PP16-F03).

**Root cause of the original field-level failure.** The natural form
`${joins.J.participants.Ana.output}` parses correctly but failed resolution because the
flush-locus WS3-B recording wraps each participant's canonical payload under a single internal
key (`stage:<sid>`): `selected[pid] = {f"stage:<sid>": canonical_payload(...)}`. A direct
dotted lookup against the participant entry therefore missed — a **missing field projection**,
not an interpolation-contract gap and not leakage of an internal identity dialect into
authoring.

**Determination: Outcome B (bounded existing-contract correction)** — the field exists but
required a small projection within an already-authorised WS5-B certified surface. Outcome A did
not apply (no accepted dotted form resolved the field pre-correction); Outcome C is ruled out:
no grammar, parser, interpolation-delimiter or qualified-reference-contract change was made or
is required.

**Edge case (recorded, not fixed):** a payload field whose value is literally `None` remains
indistinguishable from a missing field (both fail loud `binding.reference.unresolved_path`).
This matches the existing `_lookup_path` None-means-miss semantics; no change is authorised or
required under WS5-B. Recorded as a documented limitation for the Authority's awareness.

## P3-D4: PP16-F01..F10 Acceptance Matrix

| ID | Requirement | Result | Evidence |
|---|---|---|---|
| PP16-F01 | Whole participant result | PASS | P2 `test_pp16_downstream_consumes_selected_persona_payload` (existing, green). |
| PP16-F02 | Field-level access | PASS | `test_pp16f02_field_level_output_reference_resolves` — `${joins.J.participants.Ana.output}` → `"FROM-CONFIG"` in the downstream prompt. |
| PP16-F03 | Filter syntax preserved | PASS | P2 `test_pp16_field_level_colon_reference_fails_loud` — `binding.interpolation.invalid_filter_expression` behaviour unchanged. |
| PP16-F04 | Unknown participant | PASS | P2 `test_pp16_unknown_participant_reference_fails_loud` — `binding.reference.unknown_participant` before any dispatch. |
| PP16-F05 | Missing field | PASS | `test_pp16f05_missing_field_fails_loud` — `binding.reference.unresolved_path` before any dispatch. |
| PP16-F06 | Internal identity dialect not required | PASS (design) | The authored natural form needs no `stage:<sid>` keys; the single-entry wrapper is transparent after the projection (code evidence, `_ws3b_resolve_join_reference`). |
| PP16-F07 | Existing WS-3 resolver reused | PASS (design) | The projection lives INSIDE `_ws3b_resolve_join_reference` — no second resolver, no second namespace. |
| PP16-F08 | Regression | PASS | WS3-B (29), WS5-A dispatch, and Tier 1 batteries green (P3-D6). |
| PP16-F09 | Authored Chord fixture | PENDING / P4 | E2E-B6 will demonstrate field-level consumption through actual authored Chord source (`${joins.J.participants.<pid>.output}`). Component-level tests alone do not satisfy the E2E requirement. |
| PP16-F10 | Language preservation | PASS | Working-tree diff shows modifications ONLY on the three authorised certified surfaces plus the test file and ledger; grammar and generated parser untouched (P3-D6). |

A whole-participant reference passing does NOT establish field-level authorability; F02
establishes it at component level, F09 will establish it end-to-end in P4.

## P3-D5: Existing-Contract Correction Record

Two corrections were applied, both under the P3 direction's corrective authority (disposition
§3.2 surfaces; P3 direction §4.3 and §7 Outcome B). Both edits were re-read and verified in
current source after application.

**Edit 1 — PP-16 Outcome B projection (certified surface 2, `chorais/runtime/stage_executor.py`).**
`_ws3b_resolve_join_reference`, participants category: when the direct
`_lookup_path(participant_value, path)` misses, the path is non-empty, and `participant_value`
is a single-entry `Mapping` whose sole value is itself a `Mapping`, the resolver retries
`_lookup_path(sole_value, path)` — projecting through the single-entry wrapper's sole payload.
Same existing WS3-B resolver; no second namespace, no new syntax, no grammar/parser change;
multi-entry wrappers and empty paths stay loud. In-source comment cites P3 direction §7
Outcome B. Digest: `5404e9ed4a372a70f2dfbfae87fda02bfe09a584d86d2b04831b911bebecda1e` →
`64f047e62865aea51a45a2893e8ede42516aca97e725776c486ec4f4bcd54655`.

**Edit 2 — Level-S refusal classification (certified surface 3, `chorais/runtime/runtime_loop.py`).**
`_flush_deferred_participants` work-callable status mapping: the REFUSED trigger is extended
with `or (isinstance(error.get("metadata"), Mapping) and bool(error["metadata"].get("admission_code")))`
so a persona admission refusal surfacing as `runtime.stage.persona_execution_failed` carrying
`metadata.admission_code` (X9.E002) maps to `STATUS_REFUSED` instead of `STATUS_FAILED`. Uses
the existing accepted classification; coordinator selection, error taxonomy and refusal
evidence unchanged. In-source comment cites P3 direction §4.2/§4.3. Digest:
`c124c343aaddabd9cbe5d0d62f5383d5e48e770f631ee380c68adce7128365bf` →
`f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc`.

No other file was modified. Surface 1 (`chord/ir/effective_builder.py`) is unchanged at
`67c8a4d7da09e4211d3c55a0e2684d2bbbc070ed165e492f13b525ccb80ec1f0`. Protected surfaces
re-verified at pins: `chord/bootstrap/run_chord.py`
`1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555`;
`chorais/runtime/persona_executor.py`
`f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66`.

Both superseding digests are recorded in the interim drift ledger Addendum 3
(`.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5B-PARALLEL-PERSONA-01.md`), rows 2–3 marked
AUTHORISED, PENDING CONSOLIDATED WS5-B RE-FREEZE.

## P3-D6: Targeted Regression and XM8 Report

| Check | Population / command | Result |
|---|---|---|
| P3 acceptance population | `TestWS5BLevelSParticipantConformance` | 14/14 PASS |
| P2 regression | `TestWS5BLevelSPersonaJoinStrategies` | 8/8 PASS |
| File + compatibility batteries | `test_ws4_runtime_loop_parallel.py` + `test_ws3b_join_result_binding.py` + `test_ws5a_persona_dispatch.py` | 99 passed, 4 subtests, 0 failed |
| Governance/refusal battery | `pytest tests/unit -q -k "governance or admission or refusal"` | 1006 passed, 15 subtests, 0 failed |
| Tier 1 broad battery | `pytest tests/unit -q -k "parallel or ws3b or ws3_join or join_result or coordinator or persona"` | 1022 passed, 8 subtests, 0 failed |
| XM8 lockdown | `pytest tests/mvp/test_xm8_lockdown.py -q` | 3 failed (subtest-level) / 3 passed / 401 subtests — the ONLY subtest failures are ledger rows 1–3 at the digests recorded in P3-D5 (`67c8a4d7…`, `64f047e6…`, `f6aabb15…`). Zero unexplained drift. |
| Chord sanity | `python3 chord/tools/chord_sanity.py tests --summary` | 149/149 |
| Grammar/parser | working-tree diff | Untouched — no unauthorised language change. |

Tiered-regression policy compliance: targeted batteries run per change; the full unit suite is
DEFERRED to the WS5-B11 final closure-review gate per commission §13. No §13.5 exception
condition triggered (no broad shared runtime contract changed beyond the three authorised
certified surfaces; no frozen/certified API modified; no unexplained regression observed).

XM8 posture: manifest UNTOUCHED at `761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab`
(398 members). Drift ledger rows 1–3 fully attributed with superseding digests. A consolidated
WS5-B re-freeze request will be prepared after implementation stabilises; re-freeze execution
requires separate Authority.

## P3-D7: P4 Fixture and Evidence Plan

Authored Chord end-to-end fixture population (P3 direction §10; commission §9), each through
the canonical runtime — component-level coordinator tests are insufficient for R4:

| Fixture | Scenario | Notes |
|---|---|---|
| E2E-B1 | Parallel ALL | Two authored personas execute concurrently; both eligible results consumed. |
| E2E-B2 | ANY | Two personas with different deterministic completion times; accepted winner returned through `joins.`. |
| E2E-B3 | QUORUM | Three personas in a quorum decision; only eligible selected results published. |
| E2E-B4 | Governance refusal | One participant refused (X9.E002); refusal attributable; refused participant never becomes a successful join result. |
| E2E-B5 | Timeout and late result | Accepted timeout and late-result exclusions demonstrated. |
| E2E-B6 | Downstream consumption | A subsequent stage consumes the selected persona result via `${joins.J.participants.<pid>.output}` (the accepted field-level form) and publishes through the canonical OUTPUTS contract — this satisfies PP16-F09 end-to-end. |

Constraints: only verified authoring syntax may appear in fixtures; no unsupported syntax may
be represented as passing. Sanity scan will absorb the new fixtures (count will rise above
149; delta attributed). Relevant XM8 lockdown re-run at the P4 integration gate per the tiered
schedule.

## P3-D8: Residual Concerns and Authority Decision Briefing

Concerns — all preserved, none closed, merged or reassigned:

| Concern | Status |
|---|---|
| R-17 | OPEN — Level-S persona participation now implemented (P1..P3); closure recommended only after WS5-B acceptance, with the ORIGINAL tool-work scope inventoried and reconciled (B-AD3). |
| C-7b | OPEN under FCQR Stream G — reconsideration accepted with conditions; C7B-01..07 implementation-evidence matrix due with B-AD2. |
| RC-WS5A-TOOL-BINDING-01 | OPEN (R-27) — no frozen tool-layer implementation. |
| RC-WS5A-P-1..P-4 | OPEN — existing destinations preserved. |
| WS5-C | Potential future materialisation phase — NOT opened, NOT commissioned. |
| WS-6 | NOT opened. |

Authority decision inputs returned with this record:

1. **PP-16 Outcome B applied** within certified surface 2 — confirmation requested in the P4
   direction; PP16-F09 (authored fixture) remains the end-to-end acceptance vehicle.
2. **Refusal-classification correction applied** within certified surface 3 using the existing
   accepted classification — confirmation requested; PP-11 now evidences `refused` terminal
   status with unchanged coordinator safety properties.
3. **None-valued payload fields** are indistinguishable from missing fields (loud
   `binding.reference.unresolved_path`) — documented limitation, no action requested.
4. **XM8 re-freeze** remains Authority-reserved; three attributed drift rows pending the
   consolidated WS5-B re-freeze request.

## P3-D9: Phase P3 Completion Recommendation

Gate reconciliation (P3 direction §9):

| Gate | Status |
|---|---|
| P3-01 PP population assessed | SATISFIED (P3-D1: 14/14 new + P2 populations regression-protected) |
| P3-02 Refusal classification investigated | SATISFIED (P3-D2, six points) |
| P3-03 Refused participants excluded from selection | SATISFIED (PP-04/PP-11; coordinator properties unchanged) |
| P3-04 Timeout and cancellation integrity | SATISFIED (PP-12 ×2, PP-13) |
| P3-05 Late-result exclusion | SATISFIED (PP-14) |
| P3-06 Join evidence attributable | SATISFIED (PP-15) |
| P3-07 PP-16 cause established | SATISFIED (P3-D3) |
| P3-08 PP16-F01..F10 assessed | SATISFIED (P3-D4; F09 PENDING/P4 by design) |
| P3-09 Grammar and parser unchanged | SATISFIED (diff evidence) |
| P3-10 XM8 drift fully attributed | SATISFIED (rows 1–3, Addendum 3; zero unexplained) |
| P3-11 Targeted regression green | SATISFIED (P3-D6) |
| P3-12 Authority decision inputs returned | SATISFIED (this record is the P3 package return) |
| P3-13 P4 fixture requirements established | SATISFIED (P3-D7) |

**Recommendation: Phase P3 COMPLETE — PASS.** Both authorised corrections were applied and
evidenced; no self-certification of WS5-B closure is made. WS5-B acceptance gates WS5-B4/B5
(refusal, timeout, cancellation, late integrity) now hold component-level evidence; WS5-B7/B8
(end-to-end, provenance/replay) await the P4 authored fixture population. Next phase: P4
(E2E-B1..B6 fixtures, integration batteries, XM8 lockdown at integration gate).

Posture: manifest UNTOUCHED at `761abb80…` (398 members); drift rows 1–3 attributed, PENDING
CONSOLIDATED WS5-B RE-FREEZE; `persona_executor.py` `f0588c91…` and `run_chord.py`
`1280925b…` unchanged at pins; R-17 and C-7b OPEN; all thirteen standing pauses in force (with
the disposition §3 narrow exception); WS5-C and WS-6 NOT OPENED; no remote Git push.

End of Record.
