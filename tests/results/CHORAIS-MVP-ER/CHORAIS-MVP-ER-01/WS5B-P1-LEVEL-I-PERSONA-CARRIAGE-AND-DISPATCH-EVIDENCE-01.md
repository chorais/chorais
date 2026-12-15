# WS5-B P1 — Level-I Persona Carriage and Dispatch Evidence

Record: WS5B-P1-LEVEL-I-PERSONA-CARRIAGE-AND-DISPATCH-EVIDENCE-01
Date: 2026-12-15. Executor: Zed. Programme: Chorais MVP Execution Realisation.
Tranche: CHORAIS-MVP-ER-01. Workstream: WS-5, Phase WS5-B (Parallel Persona Participation).

Authorising instruments:

- AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01
  (`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01.md`)
- AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CERTIFIED-SURFACE-AND-IMPLEMENTATION-DIRECTION-01
  (`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CERTIFIED-SURFACE-AND-IMPLEMENTATION-DIRECTION-01.md`)

Scope: WS5-B1 (Level-I persona carriage and dispatch) implementation evidence under the narrow
parallel-persona certified-surface exception (disposition §3.1–§3.2). This record covers P1 only.
Level-S flush-locus work (surface 3), PP-10..PP-20 negative integrity, E2E-B1..B6 and the tiered
regression batteries for later gates are NOT covered here.

## 1. Surfaces modified (certified-surface compliance)

| Surface | Pre-edit digest (pinned, verified) | Post-edit digest | Authorising provision | Change |
|---|---|---|---|---|
| `chord/ir/effective_builder.py` | `81ea7c10a27daf804c620b8eeec12969c263c861c2ed979d1c823286fd8c1700` | `67c8a4d7da09e4211d3c55a0e2684d2bbbc070ed165e492f13b525ccb80ec1f0` | Disposition §3.2 surface 1 | `_copy_scena_stages` parallel_actions comprehension applies `_ws5a_persona_carriage_arguments(inv)` for `inv.kind == "persona"` rows (PA-21 exclusion removed for the bounded WS5-B purpose, documented in-source). Non-persona rows byte-unchanged. |
| `chorais/runtime/stage_executor.py` | `d9390b09b800cff43a8c59a77a20edeb47659011e10eba454cc7228417da73eb` | `5404e9ed4a372a70f2dfbfae87fda02bfe09a584d86d2b04831b911bebecda1e` | Disposition §3.2 surface 2 | `_execute_parallel_block_stage`: persona-row partition (`tool`/`persona`/loud-else), quorum sized over tool+persona rows, unified participant loop, new `_parallel_persona_work` delegating to the EXISTING `_execute_persona_stage` (WS5-A reuse), status mapping (succeeded/refused/failed), outputs under `persona:<target>#<index>` keys with `pid_by_participant_key`. Docstring-only correction in `_execute_persona_stage` (stale PA-21 sentence → WS5-B reuse statement). |

No other file was modified. Verification-only surfaces (`chorais/scena/ast.py`,
`chord/ir/builder.py`) and protected surfaces (`chorais/runtime/parallel_coordinator.py`,
`chord/bootstrap/run_chord.py`, `chorais/runtime/persona_executor.py`,
`chorais/runtime/context_builder.py`, grammar/parser, frozen provider/tool contracts) remain at
their pinned digests — re-verified 2026-12-15 (ledger §Verification-only table).

## 2. Design decisions recorded for B-AD1 (certified-surface compliance report input)

1. **No provider-key inheritance from block config.** Tool-anchored blocks receive
   `stage_config["provider_id"] = "default"` injection in `chorais/scena/ast.py` (tool-provider
   pass, L618–624). Persona participants deliberately do NOT inherit block-level provider keys;
   they resolve through the accepted WS5-A default-binding contract only
   (`config.get("model_provider_id") or config.get("provider_id")` then
   `context.provider_bindings["default"]`, else loud `runtime.policy.provider_missing`).
   Rationale: avoids attributing a tool-block provider selection to persona participants and
   preserves the WS5-A resolution contract unchanged.
2. **Block-wide source-order indexing.** Participant keys and output keys are indexed by position
   across the full authored row order (`tool:<t>#<i>`, `persona:<t>#<i>`), not per-kind. Pure-tool
   blocks are byte-identical in key shape to the pre-WS5-B behaviour.
3. **Refusal classification.** Extends the existing Level-S status mapping
   (success→succeeded, `runtime.policy.*`→refused, else→failed) with a persona-site admission
   marker: `runtime.stage.persona_execution_failed` with
   `metadata["refused_before_provider_execution"]` maps to refused. Governance refusals remain
   attributable to the authored persona and cannot become successful selected results.
4. **Output-key uniqueness** is computed across tool+persona rows jointly (existing uniqueness
   machinery reused; no second resolver).
5. **Persona participant outputs** are the full `StageResult.outputs` payload (canonical dict)
   under the participant output key — the same payload shape single-persona WS5-A execution
   produces, so WS3-B join recording and downstream `joins.` binding need no persona-specific
   namespace (SF4-T6 principle carried into WS5-B).

## 3. Loudness preservation

- Zero or multiple authored-persona matches for a carriage target raise `PersonaCarriageError`
  at lowering (surface 1) — unchanged loudness contract.
- Reserved-key collisions in carriage arguments raise at lowering — unchanged.
- Unsupported participant kinds (`memory`, cluster, custom) retain the existing loud failure
  `runtime.stage.invocations_unexecuted` — verified by test
  `TestWS5BLevelIPersonaParticipants::test_unsupported_kind_fails_loud` (kinds `["memory"]`).
- Missing carriage on a persona row fails loud via `runtime.stage.authored_persona_missing`
  (aggregated into join errors) — verified by
  `test_persona_row_without_carriage_fails_loud`.

## 4. Test evidence (Tier 1, post-edit baseline)

| Check | Command | Result |
|---|---|---|
| New WS5-B Level-I class | `python3 -m pytest tests/unit/test_ws5a_persona_dispatch.py -q` | 34 passed, 4 subtests passed, 0 failed |
| Tier 1 broad battery | `python3 -m pytest tests/unit -q -k "parallel or ws3b or ws3_join or join_result or coordinator or persona"` | 1000 passed, 9607 deselected, 8 subtests passed, 0 failed |
| XM8 lockdown | `python3 -m pytest tests/mvp/test_xm8_lockdown.py -q` | 2 failed (subtest-level: exactly `chord/ir/effective_builder.py` and `chorais/runtime/stage_executor.py` — ledger rows 1+2), 3 passed, 402 subtests passed. Zero unexplained drift. |
| Chord sanity | `python3 chord/tools/chord_sanity.py tests --summary` | 149 scanned, 149 passed, 0 failed |

Test rewrite note: the superseded PA-21 negative test
(`test_parallel_persona_rows_fail_loud`) was REMOVED from
`tests/unit/test_ws5a_persona_dispatch.py` and replaced by the new class
`TestWS5BLevelIPersonaParticipants` (7 tests):

1. `test_parallel_persona_rows_dispatch_and_succeed` — two persona participants under `all`;
   asserts default binding resolves to `mock-a` (`FROM-CONFIG`) and both carriages materialise.
2. `test_two_persona_participants_distinct_carriages` — distinct name/version per participant;
   authored identity preserved (PP-02 precursor at Level-I).
3. `test_default_binding_provider_resolution` — `mock-b` bound as default; asserts `FROM-BINDING`
   (provider resolution through the accepted WS5-A contract, PP-03 precursor).
4. `test_governed_refusal_excluded_from_join` — X9.E002 refusal under `parallel_strategy: "any"`;
   refusal attribution asserted in `JoinResult.errors`; `eligible_participants`/`selected` empty;
   refused participant cannot become a successful value (PP-11 precursor).
5. `test_persona_row_without_carriage_fails_loud` — `runtime.stage.authored_persona_missing`
   aggregated (PP-10 precursor, failure attribution).
6. `test_unsupported_kind_fails_loud` — `runtime.stage.invocations_unexecuted`, kinds
   `["memory"]` (EBC-1A loudness regression preserved).
7. `test_join_record_shape_selected_pid_output_key` — WS3-B join record double-keying
   `selected[pid][output_key] = payload` asserted against the existing contract shape
   (PP-15/PP-16 precursors; record shape unchanged, C8B contract respected).

Test-count delta reconciliation is deferred to the WS5-B11 full-suite gate per commission §13;
no count reconciliation is claimed here.

## 5. XM8 preservation status

- Manifest unchanged: `tests/fixtures/mvp/lockdown_manifest.json`, digest
  `761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab`, membership 398.
- Interim drift ledger: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5B-PARALLEL-PERSONA-01.md`
  — rows 1 and 2 EDITED/AUTHORISED-PENDING-CONSOLIDATED-WS5-B-RE-FREEZE; row 3
  (`chorais/runtime/runtime_loop.py`) OPEN, not yet edited.
- Addendum 1 to the ledger records the row-2 resulting-digest correction
  (`5404e9ed…`, superseding the prematurely recorded `aaa04bd8…`) and the full post-edit
  verification table above.
- No manifest modification performed. Re-freeze requires separate Authority (disposition §12, D-10).

## 6. Gate status claimed

| Gate | Status | Basis |
|---|---|---|
| WS5-B1 (Level-I persona carriage and dispatch) | IMPLEMENTED, targeted evidence green | §2, §3, §4 of this record; no second persona execution mechanism introduced (delegation to existing `_execute_persona_stage`) |
| WS5-B2..B11 | NOT CLAIMED | Level-S work, negative-integrity populations, E2E-B fixtures, documentation designators and final regression are subsequent phases |

No WS5-B closure or self-certification is asserted. XM8 re-freeze and WS5-B acceptance remain
Authority-reserved.
