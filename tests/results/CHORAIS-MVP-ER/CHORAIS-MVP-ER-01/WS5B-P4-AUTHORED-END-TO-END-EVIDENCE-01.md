# WS5-B Phase P4 — Authored End-to-End Parallel-Persona Conformance Evidence

**Commission**: AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P4-AUTHORED-END-TO-END-CONFORMANCE-01
**Predecessor**: WS5-B P3, ACCEPTED (AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P3-ACCEPTANCE-AND-P4-DIRECTION-01)
**Executor**: Zed. **Authority**: figurativelycthulhu. **Date**: 2026-12-16.
**Opening record**: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5B-P4-OPENING-AND-FIXTURE-SCOPE-RECORD-01.md` (P4-0: PASS)

## P4-D1: Opening and Fixture Scope Record

See `WS5B-P4-OPENING-AND-FIXTURE-SCOPE-RECORD-01.md`. P4-0 checklist P4-0-1..P4-0-11 all PASS. Repository HEAD `9e6bdbb7`; no runtime surface modified during P4 (P3 corrections remain final); XM8 re-freeze not executed; no remote push.

## P4-D2: Authored Fixture Inventory

Six authored `.chord` families, all in the existing `tests/fixtures/persona/` hierarchy (`ws5b_` prefix), all exercising accepted Chord syntax only — deferred persona participant stages (`stage <Name> : persona > parallel { as persona { … } goto … }`), aggregate loci (`stage J > aggregate [timeout … partial] strategy <s> { … }`), natural dotted join references, declared scena outputs, deterministic `mock-llm` providers.

| Fixture | Scenario family | Route |
|---|---|---|
| `ws5b_parallel_all.chord` | E2E-B1 (ALL) | literal CLI |
| `ws5b_parallel_any.chord` | E2E-B2 (ANY + deterministic timing) | mirror injection |
| `ws5b_parallel_quorum.chord` | E2E-B3 (QUORUM, quorum_2 over three) | literal CLI |
| `ws5b_parallel_governance_refusal.chord` | E2E-B4 (governance refusal) | mirror injection (allowlist narrowing) |
| `ws5b_parallel_timeout.chord` | E2E-B5 (timeout 500ms partial + late result) | literal CLI (carriage) + mirror injection (overshoot) |
| `ws5b_parallel_field_consumption.chord` | E2E-B6 / PP16-F09 (field-level consumption) | literal CLI + mirror injection |

No new fixture hierarchy; no unsupported syntax represented as passing.

### Authoring-form record (guidance evidence)

The validated authored Level-S deferred persona-participant form is:

```
stage Ana : persona > parallel {
  as persona {
    Analyst(question: "…")
  }
  goto Bob
}
```

The `as persona { … }` block flattens into stage invocations while leaving `parallel_actions` empty, so the stage retains the Level-S marker posture (`execution_parallel: True`, no `parallel_invocations`) and is deferred to the flush locus, where it is dispatched through the accepted WS5-A persona pathway. Participant keys `stage:stage_<Sid>` map to authored pids; the flush-locus join record is keyed by the authored join stage name. No new grammar or parser surface is used.

Recorded Level-I contrast (P1 evidence, unchanged): explicit `persona Analyst(...)` prefix rows are required inside `> parallel` blocks; implicit CapitalCase rows raise `chord.ir_error … no explicit type anchor`.

## P4-D3: E2E-B1..B6 Execution Evidence

Conformance module: `tests/unit/test_ws5b_p4_e2e.py` (13 tests, all PASS). Literal CLI route = in-process `chord.cli.main(["run", path, "--output", "json", "--no-color"])` over the pinned bootstrap (rc 0 asserted). Mirror route = canonical `run_chord` pipeline with the sole permitted WS5-A difference (`persona_executor` injection).

| Scenario | Test | Result | Key evidence |
|---|---|---|---|
| E2E-B1 (ALL) | `test_e2e_b1_all_strategy_authored_participants` | PASS | status terminated, zero errors; strategy `all`, decision `complete`; eligible `[Ana, Bob]`; both selected payloads carry authored persona identity (`Analyst@1.0.0`, `Reviewer@1.0.0`) and provider metadata; merge_order both; declared outputs `ana_output`/`bob_output` = `mock-output` |
| E2E-B2 (ANY) | `test_e2e_b2_any_strategy_eligible_winner` | PASS | delay 0.3 s on `Reviewer`; `winner_pid: Ana`; eligible `[Ana]`; slow participant `terminal_status: abandoned`; `Bob` absent from `selected`; replay identical |
| E2E-B3 (QUORUM) | `test_e2e_b3_quorum_threshold_and_straggler_exclusion` | PASS | `quorum_n: 2`; exactly two selected (authored pids `Ana`, `Bob`); `Cy` straggler `terminal_status: abandoned`, `post_join: true`, in `cancelled_keys`, excluded from `merge_order` and `eligible_participants`; declared `first_selected`/`second_selected` resolve |
| E2E-B4 (refusal) | `test_e2e_b4_governance_refusal_integrity` | PASS | narrowed allowlist → both participants `terminal_status: refused`; `X9.E002`, `refused_before_provider_execution: true`, provider `mock-llm` attributable per persona (`Analyst@1.0.0`, `Reviewer@1.0.0`); eligible/selected/merge_order all empty; run status `error` (ALL flush fails loudly); no successful output published |
| E2E-B5 (timeout) | `test_e2e_b5_timeout_partial_exclusion_and_replay` | PASS | delay 0.6 s on `Reviewer` against 500 ms scope deadline; `timeout_partial: true` with accepted `runtime.join.timeout_partial` warning (severity warning, origin `parallel_coordinator`, `scope_deadline_s: 0.5`); late participant `abandoned`/`post_join`/`cancelled_keys`; `merge_order` and `selected` restricted to `Ana`; completed decision not retrospectively changed; replay identical (selected + merge_order) |
| E2E-B6 (F09) | `test_pp16_f09_field_consumption_literal_cli` + `test_e2e_b6_f09_06_downstream_receives_typed_value` | PASS | see P4-D4 |

Timeout-clause carriage is additionally evidenced at the literal CLI level (`test_e2e_b5_timeout_clause_carriage_literal`): authored `> aggregate timeout 500ms partial strategy ALL` reaches coordinator evidence as `scope_deadline_s: 0.5`, `timeout_mode: partial`.

## P4-D4: PP16-F09 End-to-End Acceptance Record

Fixture: `tests/fixtures/persona/ws5b_parallel_field_consumption.chord`. Accepted reference form exercised: `${joins.J.participants.Ana.output}`.

| ID | Requirement | Evidence | Result |
|---|---|---|---|
| F09-01 | Fixture parses and lowers | literal CLI rc 0; status terminated; zero canonical errors | PASS |
| F09-02 | Authored persona executes | join J records executed participant; mirror capture: dispatch order `Analyst, Reviewer, Synthesist` | PASS |
| F09-03 | Join J records eligible participant | `eligible_participants: ["Ana", "Bob"]` (both authored participants under ALL); `selected.Ana.stage:stage_Ana.persona = {name: Analyst, version: 1.0.0}` | PASS |
| F09-04 | Output field projected through existing WS3-B result structure | P3 participant-category projection (`stage_executor.py` `_ws3b_resolve_join_reference`, digest `64f047e6…`) resolves through the internal single-entry `stage:stage_Ana` wrapper | PASS |
| F09-05 | Existing WS-3 resolver resolves the field | declared output `participant_field` (= the dotted reference itself) resolves to `mock-output` through the canonical CLI | PASS |
| F09-06 | Downstream stage receives the actual typed value | mirror argument capture: `Synthesist` persona arguments = `{"question": "mock-output"}` — the resolved participant-field value, materialised before provider execution | PASS |
| F09-07 | Declared composition output publishes expected result | `outputs.downstream` (`${stages.Consume.output}`) = `mock-output` | PASS |
| F09-08 | CLI displays result independently of trace level | `--output text` presentation contains `downstream`, `participant_field`, `mock-output` without the JSON trace dump | PASS |
| F09-09 | No internal `stage:` key required in Chord source | fixture authored lines (comments excluded) contain no `stage:` token; resolved CLI `outputs` payload contains no `stage:` key | PASS |
| F09-10 | No new binding namespace or resolver introduced | correction is the P3 extension of the existing `_ws3b_resolve_join_reference` participant-category projection within authorised surface 2; no second resolver, no persona namespace (code-cite: `chorais/runtime/stage_executor.py` participant projection region; surface digest `64f047e6…` unchanged during P4) | PASS |

**PP16-F09: PASS** (recommended for Authority acceptance; component-level P3 evidence now discharged by authored end-to-end execution).

## P4-D5: Negative Reference and Governance Evidence

All negatives reuse the existing WS3-B/interpolation error codes only (no new taxonomy); each variant is an authored variant of the F09 fixture, and each failure occurs before prohibited downstream provider execution (executor dispatch capture excludes `Synthesist` in every case).

| Negative | Test | Error code | Result |
|---|---|---|---|
| Unknown participant (`${joins.J.participants.Zed.output}`) | `test_unknown_participant_fails_attributably` | `binding.reference.unknown_participant` | PASS |
| Missing field (`${joins.J.participants.Ana.nonexistent}`) | `test_missing_field_fails_attributably` | `binding.reference.unresolved_path` | PASS |
| Colon-bearing internal identity form (`${joins.J.participants.Ana.stage:stage_Ana.output}`) | `test_colon_bearing_identity_form_rejected_by_filter_contract` | `binding.interpolation.invalid_filter_expression` | PASS |

The colon form is rejected because the `:` is unconditionally parsed as a legacy filter/format suffix — matching the pinned P3 component behaviour (`tests/unit/test_ws4_runtime_loop_parallel.py::…test_pp16_field_level_colon_reference_fails_loud`) and the P3 acceptance disposition §4: the colon-bearing internal identity form is not an accepted authoring requirement and its rejection is not a defect. No colon-delimiter reinterpretation is authorised or proposed.

**Governance evidence (E2E-B4)**: admission is evaluated independently per participant at the dispatch boundary before provider invocation; refusal is attributable to each actual authored persona via `metadata.persona` (`Analyst@1.0.0`, `Reviewer@1.0.0`), `metadata.admission_code = X9.E002`, `metadata.refused_before_provider_execution = true`, `metadata.provider = mock-llm`; refused participants carry `terminal_status: refused` and are excluded from eligible, selected and merge-order populations; under ALL the flush fails loudly (status `error`) with no successful declared output.

### Recorded qualifications (no correction authorised)

1. **Literal-None qualification (preserved, P3 disposition §5)**: `_lookup_path` treats a field containing literal `None` as unresolved (`binding.reference.unresolved_path`). Absence-semantics modification remains unauthorised under P4; the qualification is preserved for the final WS5-B completion assessment.
2. **RC-WS5A-P-1 authorability limitation (E2E-B4 consequence)**: no authored per-participant persona provider binding exists in the accepted Chord surface (provider extraction is tool-rows only in `scena/ast.py`; the default binding resolves the first sorted scena provider name for all persona stages). Allowlist narrowing therefore refuses ALL persona participants together. Per-participant provider authorability remains carried by RC-WS5A-P-1 (provider/model authorability). Recorded as a limitation, not corrected (certified surface 1 scope does not extend to provider-binding authoring).
3. **Authoring guidance**: Level-S persona participants use the `as persona { … }` block form (P4-D2); Level-I parallel rows require the explicit `persona` prefix. Both use accepted grammar only.

## P4-D6: CLI Output and Type Integrity Report

| Requirement | Evidence | Result |
|---|---|---|
| Declared results observable through both accepted CLI entry points (§11) | `chord run` (`chord.cli.main`) and `chorais run` (`chorais.cli.main`; global flags precede the subcommand) both rc 0 on the F09 fixture | PASS |
| Underlying selected value equivalent across entry points | envelope `outputs` identical (`downstream`, `participant_field` = `mock-output`); `chorais` envelope `runtime_result.status` ≡ `chord` `status` (`terminated`) | PASS |
| Output-format/trace-independence contract | text presentation surfaces declared outputs without trace dump (F09-08) | PASS |
| No CLI redesign | both entry points used as-is; no modification | PASS |
| Typed values | selected participant payloads retain typed `output`, `persona {name, version}`, `provider_metadata {provider, model, invocation_count}` structures | PASS |

## P4-D7: Provenance and Replay Assessment

- **Provenance (P4-A16)**: every persona dispatch in the F09 fixture carries a `persona_provenance` trace entry with authored identity and version (`Analyst@1.0.0`, `Reviewer@1.0.0`, `Synthesist@1.0.0`), resolved provider (`mock-llm`), `source: authored_chord_persona`, `status: executed`. Refused participants (E2E-B4) remain attributable through admission metadata rather than successful provenance.
- **Replay (P4-A16)**: E2E-B2 and E2E-B5 mirror re-runs produce identical selected populations and (B5) identical merge orders under identical deterministic delays. Literal CLI runs are deterministic against fixed mocks.
- **Participant attribution**: join evidence preserves authored participant keys (`stage:stage_<Sid>` mapped to authored pids), authored order, completion order, terminal status and attribution codes per participant.

## P4-D8: Targeted Regression and Chord Sanity Report

Tiered policy (commission §13 / certified-surface disposition §11) observed; full unit suite NOT run (deferred to WS5-B11).

| Population | Command scope | Result |
|---|---|---|
| P4 conformance module | `tests/unit/test_ws5b_p4_e2e.py` | 13 passed, 1 expected warning (deprecated-colon-shorthand notice from the negative colon test) |
| WS-4 coordination + WS5-B component | `tests/unit/test_ws4_runtime_loop_parallel.py` | 36 passed |
| WS5-A persona compat | `tests/unit/test_ws5a_persona_e2e.py` | 11 passed |
| WS3-B join-result binding | `tests/unit/test_ws3b_join_result_binding.py` | 29 passed |
| Combined targeted battery | all four modules | 89 passed, zero failed |
| Chord sanity (integration gate) | `chord_sanity` over `tests/` | **155/155 files passed, 0 errors** (baseline 149/149; delta = exactly the six new `ws5b_` fixtures — fully attributed) |
| XM8 lockdown (integration gate) | `tests/mvp/test_xm8_lockdown.py` | see P4-D9 |

Governance/refusal populations are exercised within the WS-4 module (component refusal classification) and the P4 module (E2E-B4 mirror). WS5-A compatibility (PP-20 regression protection) is covered by `test_ws5a_persona_e2e.py` remaining green.

## P4-D9: XM8 Interim Drift Reconciliation

Manifest unchanged: `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab`, membership 398. **No re-freeze executed or requested within P4** (separate Authority required).

Lockdown result: 3 failed subtests / 401 subtests passed — exactly the three authorised interim ledger rows, zero unexplained discrepancies. Post-P4 file digests (recomputed):

| File | SHA-256 (current) | Attribution |
|---|---|---|
| `chord/ir/effective_builder.py` | `67c8a4d7da09e4211d3c55a0e2684d2bbbc070ed165e492f13b525ccb80ec1f0` | Ledger row 1 (P1 surface-1 correction) |
| `chorais/runtime/stage_executor.py` | `64f047e62865aea51a45a2893e8ede42516aca97e725776c486ec4f4bcd54655` | Ledger row 2 (P3 PP-16 correction; unchanged during P4) |
| `chorais/runtime/runtime_loop.py` | `f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc` | Ledger row 3 (P3 refusal classification; unchanged during P4) |
| `chord/bootstrap/run_chord.py` (pin) | `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555` | Accepted WS5-A re-freeze pin |
| `chorais/runtime/persona_executor.py` (pin) | `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` | Accepted WS5-A re-freeze pin |
| `chorais/runtime/parallel_coordinator.py` | `59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f` | Unpinned protected boundary — byte-identical since B0; unchanged during P4 |

All three ledger rows remain individually attributed per Ledger Addendum 3 (`.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5B-PARALLEL-PERSONA-01.md`). No P4 activity modified any pinned or protected surface. Consolidated re-freeze request remains a separate Authority act after implementation stabilises.

## P4-D10: R-17 / C-7b Evidence and Remaining Obligations

**R-17 (Level-S parallel persona participation): OPEN.**

P4 supplies the Level-S persona-participation evidence component: authored persona participants execute as Level-S deferred participants through the accepted WS5-A dispatch, with participant-qualified identity, authored persona identity preservation, provider resolution, governance admission, attributable results, join eligibility, timeout/cancellation/late-result semantics, and deterministic replay (P4-D3). Per the certified-surface disposition §7, R-17 closure additionally requires: original Level-S requirements inventory (including the historical tool-work obligations), tool-work reconciliation, complete join/participant evidence, disposition of remaining requirements, and explicit Authority acceptance. **No closure is recommended within P4**; the original-scope reconciliation (B-AD3) remains outstanding for the WS5-B completion assessment.

**C-7b (expected participant-set): OPEN, FCQR Stream G.**

P4 exercises the accepted participant-scope contract end to end: expected population determinable from authored source (E2E-B1/B3/B6), unexpected participants cannot silently enter (unknown-participant negative), missing participants detected/classified (quorum straggler abandoned; timeout participant abandoned), abandoned participants distinguishable (`terminal_status`, `post_join`, `cancelled_keys`), participant identity attributable, join eligibility preserved, selected results reflect the accepted population (E2E-B3 exactly two selected at quorum_2). The C7B-01..07 conformance obligations (B-AD2) remain for the WS5-B completion assessment. No new participant-set syntax authorised or needed.

## P4-D11: Residual Concerns and Authority Decision Inputs

Preserved identically (no concern closed or reassigned by P4):

| Concern | Status |
|---|---|
| R-17 | OPEN — Level-S persona-participation evidence supplied; original-scope reconciliation outstanding |
| C-7b | OPEN — participant-scope contract exercised end to end; C7B-01..07 conformance record outstanding |
| RC-WS5A-P-1 | OPEN — provider/model authorability; newly evidenced by the E2E-B4 per-participant-provider authorability limitation (P4-D5 §2) |
| RC-WS5A-P-2..P-4 | Existing dispositions preserved |
| RC-WS5A-TOOL-BINDING-01 | OPEN — R-27; no frozen tool-layer implementation touched |
| Literal-None qualification | Recorded — no correction authorised (P4-D5 §1) |
| WS5-C (materialisation) | Potential future phase, UNOPENED — no prompt-side io_schema carriage, fence-tolerant parsing, default structured projection, IOValidator or provider-authoring change implemented |
| WS-6 | UNOPENED |

New authority decision inputs: **none required.** No stop condition was hit; no grammar/parser change; no coordinator change; no certified surface outside the approved schedule; no second resolver; no refused-participant leakage; no unexplained drift.

## P4-D12: Phase P4 Completion Recommendation

**RECOMMENDATION: P4 COMPLETE — RETURN FOR AUTHORITY ACCEPTANCE (no self-certification).**

P4-D1..D11 are delivered above. P4-A01..A20 individually assessed:

| ID | Requirement | Result |
|---|---|---|
| P4-A01 | P4 opening gate passed | PASS (`WS5B-P4-OPENING-AND-FIXTURE-SCOPE-RECORD-01.md`, P4-0 PASS) |
| P4-A02 | All six authored scenario families present | PASS (P4-D2) |
| P4-A03 | Actual canonical runtime execution | PASS (literal CLI + canonical mirror; component-only evidence insufficient and not relied upon for gates) |
| P4-A04 | Persona identity preserved | PASS (P4-D3; selected payloads + provenance) |
| P4-A05 | Provider resolution attributable | PASS (per-participant `provider_metadata`; refusal metadata) |
| P4-A06 | Existing WS-4 coordinator reused | PASS (`parallel_coordinator.py` byte-identical since B0) |
| P4-A07 | ALL semantics correct | PASS (E2E-B1) |
| P4-A08 | ANY semantics correct | PASS (E2E-B2) |
| P4-A09 | QUORUM semantics correct | PASS (E2E-B3) |
| P4-A10 | Governance refusal correct | PASS (E2E-B4) |
| P4-A11 | Timeout and late-result exclusion correct | PASS (E2E-B5 + literal carriage) |
| P4-A12 | PP16-F09 fully demonstrated | PASS (P4-D4, F09-01..F09-10) |
| P4-A13 | Negative references fail explicitly | PASS (P4-D5) |
| P4-A14 | Join-selected results use WS-3 bindings | PASS (existing WS3-B contract only; F09-10) |
| P4-A15 | CLI outputs correct | PASS (P4-D6) |
| P4-A16 | Provenance and replay preserved | PASS (P4-D7) |
| P4-A17 | No grammar/parser changes | PASS (no language surface touched) |
| P4-A18 | No unauthorised certified-surface changes | PASS (no surface modified during P4; digests unchanged) |
| P4-A19 | XM8 drift fully attributed | PASS (P4-D9; exactly rows 1–3) |
| P4-A20 | Targeted regression green | PASS (P4-D8; full suite deferred to WS5-B11) |

Qualifications carried forward to the WS5-B completion assessment: literal-None absence semantics; RC-WS5A-P-1 per-participant-provider authorability limitation; Level-S `as persona` block authoring form (guidance); Level-I explicit-prefix requirement (guidance); QUORUM decision-time straggler terminal status `abandoned` (accepted behaviour, preserved).

Remaining for WS5-B closure (not P4): B-D1..B-D15 consolidation, B-AD1..B-AD6, PP16-F09 Authority acceptance, R-17 original-scope reconciliation and closure recommendation, C-7b separate Authority determination, WS5-B11 full unit regression, consolidated XM8 re-freeze request, WS5-B completion recommendation. **No WS5-B closure is claimed.**

---

**Executor**: Zed. **Status**: P4 EVIDENCE COMPLETE, AWAITING AUTHORITY REVIEW.
**Standing pauses**: retained. **XM8 re-freeze**: not executed, separate Authority required. **Remote push**: not authorised. **WS5-C and WS-6**: unopened.
