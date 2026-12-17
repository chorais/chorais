# EMR CLOSURE READINESS EVIDENCE 01

## EMR Consolidated Closure-Readiness Package (EMR-CL-D1..D12)

Authority instrument: AUTHORITY-CHORAIS-MVP-ER-01-EMR-IIA-ACCEPTANCE-PRESERVATION-AND-FINAL-CLOSURE-READINESS-01
Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01
Execution model: FM-M7 Fugue-Fast (one consolidated preservation + closure-readiness cycle)
Repository HEAD at execution: `6217047b1753cb224bf1e887cace9e41903f4dbe` (no commits made)
Date: 2026-12-16
Environment: macOS, Python 3.12 venv (`.venv/bin/python`), pytest 9.x

Predecessor evidence (preserved unchanged):

- `EMRI-IMPLEMENTATION-EVIDENCE-01.md` (EMR-I, EMRI-D1..D12)
- `EMRI-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01.md` (EMR-I preservation)
- `EMRII-OPENING-EVIDENCE-01.md` (EMRII-D1..D12; EMRII-O01..O12 12/12 PASS)
- `EMRII-A-IMPLEMENTATION-EVIDENCE-01.md` (EMRII-A-D1..D12)

---

## D1 — EMR-I/II-A Consolidated Acceptance Matrix

| Population | Result | Source evidence |
|---|---|---|
| EMJ-W01..W12 (EMR-I journal write) | 12/12 PASS, W06 qualified (`model=None`, Q2) | EMRI-IMPLEMENTATION-EVIDENCE-01.md |
| EMJ-S01..S10 (EMR-I storage contract) | 10/10 PASS | EMRI-IMPLEMENTATION-EVIDENCE-01.md |
| E2E-I1..I6 (EMR-I end-to-end) | 6/6 PASS | EMRI-IMPLEMENTATION-EVIDENCE-01.md |
| EMJ-R01..R12 (EMR-II-A read-side) | 12/12 PASS | EMRII-A-IMPLEMENTATION-EVIDENCE-01.md §D6 (re-verified this cycle) |
| E2E-J1..J6 (EMR-II-A end-to-end) | 6/6 PASS | EMRII-A-IMPLEMENTATION-EVIDENCE-01.md §D7 (re-verified this cycle) |
| R-B identity-chain derivation | DISQUALIFIED (verified finding) | EMRII-A-IMPLEMENTATION-EVIDENCE-01.md §D1.2 |
| R-A explicit journal carriage | ACCEPTED | This instrument §3 |
| Governance revalidation (C-4) | PRESERVED | §D3 below |
| Missing/corrupted/incompatible-record failure | EXPLICIT | §D3 below |
| Provider reinvocation during reuse | PREVENTED | EMJ-R03/E2E-J1 |
| Existing outcome-only simulation | PRESERVED | EMJ-R11/R12, E2E-J6 |
| XM8 preservation | EXECUTED this cycle | §D6 below |

**Final consolidated validation (executed this cycle, post-refreeze):**

| Population | Command | Result |
|---|---|---|
| XM8 lockdown | `.venv/bin/python -m pytest tests/mvp/test_xm8_lockdown.py -q` | **3 passed, 404 subtests passed, ZERO failures** |
| EMR core (EMR-I 24 + EMR-II-A 17) | `pytest tests/unit/test_emr_replay_reuse.py tests/unit/test_emr_accepted_output_journal.py -q -p no:warnings` | 41 passed (within the 510-count battery below) |
| Replay goldens/harness/contract/identity/restart/concurrency/security/admission battery | `pytest tests/replay_golden/test_replay_goldens_x599.py tests/runtime_validation/test_replay_harness_x593.py tests/runtime_validation/test_replay_contract_x590.py tests/runtime_validation/test_identity_replay_x596.py tests/runtime_validation/test_restart_lowering_replay_x597.py tests/runtime_validation/test_restart_conditional_resume_x5910.py tests/runtime_validation/test_concurrency_governance_integration_x5912.py tests/runtime_validation/test_runtime_governance_concurrency_x588.py tests/runtime_validation/test_runtime_governance_concurrency_x5882.py tests/unit/test_security_replay_enforcement_x849.py tests/unit/test_admission_security_gate_golden_x74.py tests/unit/test_admission_security_gate_integration_x74.py -q -p no:warnings` | 174 passed + 25 subtests, 0 failed |
| Provenance/inspector/WS5-compat/WS-3-binding/runtime-replay-engine battery | `pytest tests/runtime_validation/test_provenance_chain_x592.py tests/runtime_validation/test_provenance_lifecycle_x5912.py tests/unit/observability/test_replay_inspector_v1_golden.py tests/unit/observability/test_replay_inspector_v1_dark.py tests/unit/test_ws5a_persona_dispatch.py tests/unit/test_ws5a_persona_e2e.py tests/unit/test_ws5b_p4_e2e.py tests/unit/test_ws5c_schema_carriage.py tests/unit/test_ws5c_pmr_persona_materialisation.py tests/unit/test_ws5a_sf3b_cli_conformance.py tests/unit/test_ws3a_binding_realisation.py tests/unit/test_ws3b_join_result_binding.py tests/unit/test_ws3d_fixture_corpus_fd.py tests/unit/test_ws3d_h4_probe_output_evidence.py tests/unit/test_ws3d_integrated_journey_h2.py tests/unit/test_ws3d_memory_absence_realisation.py tests/unit/test_ws3d_scena_output_realisation.py tests/unit/test_runtime_replay_engine_x8133.py tests/unit/test_runtime_replay_semantics_x838.py tests/unit/test_chorus_deterministic_replay_semantics_x55c13.py tests/unit/test_chorus_replay_governance_semantics_x55c201.py tests/unit/test_orchestrator_deterministic_replay_x48f.py -q -p no:warnings` | 336 passed + 32 subtests, 0 failed |
| **Targeted battery total** | (both commands above) | **510 passed + 57 subtests, 0 failed** |
| Chord sanity | `python scripts/chord-sanity tests` | **163/163 files, 0 errors** (see §D5 note on the D8 "164" figure) |
| **Full unit regression** | `.venv/bin/python -m pytest tests/unit -q -p no:warnings` | **10733 passed, 12 skipped, 0 failed, 351 subtests** (433.16s) |

**Capability reconciliation (instrument §4 lifecycle)**: Chord-authored persona → governed execution → validated output → EMR-I journal write (W-suite) → explicit EMR-II-A journal carriage → governance re-entry (`evaluate_admissibility`) → deterministic selection → typed output reuse (R-suite + E2E-J1) — every stage evidenced by the populations above. Accepted outputs recorded only after successful materialisation (EMJ-W09/W10/W11: failure/refusal exclusion); journal integrity verified (EMJ-S-suite + EMJ-R05); replay selects the original accepted value (EMJ-R01/R02); provider not reinvoked (EMJ-R03); current governance re-evaluated (EMJ-R08); reuse distinguishable from generation (EMJ-R10/R11); WS-3 binding unchanged (WS-3 battery green); existing replay simulation available and unchanged (EMJ-R11/R12, E2E-J6).

Capability classification: **EMR-I R4 runtime-realised · EMR-II-A R4 runtime-realised · EMR-II-B (durable replay) NOT IMPLEMENTED.**

## D2 — R-A Replay Selection and Identity Report

- R-B: identity-chain derivation DISQUALIFIED on verified evidence — `admissibility.py` `_build_runtime_identity` :2312 carries constant `effective_execution_identity="runtime.service.default"`; `provenance_chain.py` `_build_identity_chain` :337–347 propagates it; zero `transfer_ownership`/`set_effective_execution_identity` call sites outside `admissibility.py`. The chain cannot attribute journal records to the producing execution nor distinguish repeated same-Scena executions. Confirmed by instrument D-3.
- R-A: explicit journal carriage ACCEPTED (D-2). Carriage (`AcceptedOutputSelection`/`AcceptedOutputCarriage`) is constructed by `stage_executor.py` at execution time, handed to `replay_harness.replay_scena(...)`, and consumed strictly after restart/lowering/admissibility in `_run_journal_backed_replay`. Public journal access remains `records()` only; execution isolation and the scope guard are unchanged (EMJ-S-suite green).
- Deterministic selection dimensions: `(scena_id, stage_id, invocation_index, persona_name, persona_version, input_hash, schema_identity)` — reconciled with the EMR-I identity tuple (minus `execution_id`, which remains provenance evidence). All dimensions verified present in the record payload (EMJ-R09).
- Frozen synthesised replay identity `replay:{scena_id}:{effective_ir_hash[:8]}` unchanged and never used as a journal lookup key. No new frozen identity model. No frozen contract changed.
- The process-local executor-instance anchor (Q1) remains execution-private and is NOT the replay identity.

## D3 — Governance and Failure-Semantics Verification

Governance re-entry: journal consumption occurs strictly after `RuntimeAdmissibilityEngine.evaluate_admissibility` per replay (verified in EMJ-R08 and E2E-J5: drift chain → `RESTART_AUTHORIZATION_LEVEL_CHANGED` → `replay.journal.governance_refused`, no publication). Changed policy refuses reuse; the journal confers no execution authority; reuse provenance records the current governance decision.

Failure semantics (all explicit, via `ReplayFailureType.JOURNAL_REUSE_FAILURE` + narrow codes; verified EMJ-R04..R07 + E2E-J3/J4): missing `replay.journal.missing_record`; corrupted/integrity `replay.journal.integrity_mismatch`; output-digest mismatch covered by integrity verification; schema `replay.journal.schema_mismatch`; execution-plan `replay.journal.execution_plan_mismatch`; persona-version `replay.journal.persona_version_mismatch`; conflicting records `replay.journal.conflicting_records`; cross-execution isolation `replay.journal.execution_isolation_mismatch`; governance refusal `replay.journal.governance_refused`. Previously failed/refused outputs are structurally absent (EMJ-W10/W11). No silent fallback to simulation or provider regeneration anywhere in journal mode.

## D4 — End-to-End Accepted-Output Reuse Evidence

E2E-J1..J6 6/6 PASS (re-verified this cycle within the 510-count battery). E2E-J1/J2 exercise actual Chord-authored persona execution through the canonical runtime (`run_mirror`/`_spy_for` from `tests.unit.test_ws5a_persona_e2e`), writing a real EMR-I record before journal-backed replay; structured dict/list/str types preserved through the journal round-trip. Journals obtained via `journals_for_execution_id`; teardown releases executions. Component-only coverage is not relied upon.

## D5 — Existing Replay Compatibility Report

- Existing replay without journal carriage remains byte-identical in behaviour: EMJ-R11 (simulation-plan context, carriage None → historical simulation path), EMJ-R12 (carriage None → equivalent replay, SUCCESS outcome) — re-verified this cycle.
- `ReplayContext`/`ReplayResult` gained NO fields; canonical-JSON hash and golden scenarios untouched (replay goldens 5+25 subtests green; full-suite subtest count unchanged at 351).
- Existing failure conventions reused; the single new enum member `JOURNAL_REUSE_FAILURE` is additive and backward-compatible.
- **Chord sanity count attribution**: evidence D8 recorded "164/164 (163 baseline + the new EMR-II test file)". `chord-sanity` scans `*.chord` files only (`chord/tools/chord_sanity.py` :414–421); the EMR-II test file is Python and no EMR `.chord` fixture exists in the working tree (all untracked `.chord` files are the attributed WS5-B/C estate). Current verified count: **163/163, 0 errors** — the substantive gate (sanity green) PASSES; the D8 "164" parenthetical is recorded as a miscounted figure (likely a transient test artefact present at evidence-writing time), not behavioural drift.

## D6 — XM8 Consolidated Re-freeze Execution Record (XM8-EMRII01..12)

**Pre-execution verification (§5.2 — all preconditions PASS):** instrument formally recorded (programme-history file + filing note); HEAD `6217047b…` recorded; starting manifest SHA-256 recomputed `7c3451c5…` = instrument value; membership verified 398 (`len(manifest["files"])`, matching the lockdown test's iteration semantics); both original pins verified at manifest lines 168–169; both resulting file digests independently recomputed (`cf42c385…`, `21e5a3af…`) and matched to the authoritative EMR-II-A evidence (lines 64/207–208); both changes confirmed within the certified-surface schedule (evidence §D2); no intervening behavioural change (working-tree digests equal the evidence-recorded post-change values); pre-edit lockdown baseline 3 passed / 402 subtests with exactly 2 subfailures = ledger rows EMRII-A-1/A-2 (zero unexplained drift); recoverable pre-edit copy preserved at `.fugue/state/CHORAIS-MVP-ER/EMRII-A-XM8-REFREEZE-PRE-EDIT-MANIFEST-COPY-01.json` (SHA-256 `7c3451c5…`, verified); thirteen standing pauses verified respected.

**Execution (§5.3):** exactly two digest strings replaced (programmatic single-occurrence assertion before replace; targeted string replacement preserving all other bytes). Diff against pre-edit copy: **exactly two lines (168–169)**. JSON validated post-edit; membership **398**.

| Artefact | Before | After |
|---|---|---|
| `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 | `7c3451c53d6fbb05bf636b3771d91e98583a2e229f374693022241393ec65035` | **`e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b`** |
| Manifest membership | 398 | **398** |
| `chorais/runtime/replay_contract.py` (manifest pin + live file) | `0903ab4602a4112ad00f9fc25229e94133427a813616fd05abfbd3136bee0010` | **`cf42c3856e2bcea32637cbb7c75f2e4bc06d069523d95ff8edada69c71d2332d`** |
| `chorais/runtime/replay_harness.py` (manifest pin + live file) | `c9d33b09e785439ebfc5757d715577a611fc2ebbb3f2405bac8a116fdfed1e09` | **`21e5a3afdabd95c6790bd0dad678463ec7b85f0a5b87c00a2006ba534d399d05`** |
| Pre-edit recoverable copy | — | `.fugue/state/CHORAIS-MVP-ER/EMRII-A-XM8-REFREEZE-PRE-EDIT-MANIFEST-COPY-01.json` (`7c3451c5…` verified) |

Supersession chain (preserved): WS-3 `0cb17142…` → WS5-A `761abb80…` → WS5-B `73988a1d…` → WS5-C `d04887dd…` → EMR-I `7c3451c5…` → **EMR-II-A `e900b649…`**.

| Gate | Requirement | Result |
|---|---|---|
| XM8-EMRII01 | Exactly two authorised entries changed | PASS — programmatic diff: lines 168–169 only |
| XM8-EMRII02 | Membership remains 398 | PASS — 398 pre and post |
| XM8-EMRII03 | No unrelated manifest changes | PASS — diff against pre-edit copy shows exactly two lines; no key/entry changes |
| XM8-EMRII04 | Resulting file digests match | PASS — live digests = authorised values = new manifest pins (lockdown subtests green) |
| XM8-EMRII05 | Lockdown fully green | PASS — **3 passed, 404 subtests passed, ZERO failures** (both EMRII-A SUBFAILs resolved) |
| XM8-EMRII06 | No unexplained drift | PASS — zero mismatches remain between manifest and repository |
| XM8-EMRII07 | Chord sanity remains green | PASS — 163/163, 0 errors (D8 "164" figure attributed, §D5) |
| XM8-EMRII08 | Targeted replay regression green | PASS — 510 passed + 57 subtests, 0 failed |
| XM8-EMRII09 | Final manifest SHA-256 recorded | PASS — `e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b` (this record + ledger + session log) |
| XM8-EMRII10 | Both drift-ledger rows reconciled | PASS — ledger appended with executed-reconciliation section; EMRII-A-1/A-2 discharged into the frozen baseline |
| XM8-EMRII11 | EMR-I preservation intact | PASS — all other 396 entries unchanged; stage_executor pin `3d98ec99…` and journal module untouched |
| XM8-EMRII12 | Historical evidence unchanged | PASS — all records additive (ledger append; this package; session-log/Working-State appends) |

**XM8-EMRII01..12: 12/12 PASS.**

## D7 — Full Unit Regression Report

- Command: `.venv/bin/python -m pytest tests/unit -q -p no:warnings`
- Environment: macOS, Python 3.12 venv; repository HEAD `6217047b…`; working tree = accepted estate (~146 untracked/modified files, unchanged by this cycle except the manifest and records).
- Result: **10733 passed, 12 skipped, 0 failed, 351 subtests passed** in 433.16s.
- Baseline comparison: accepted WS5-C final baseline 10692 passed / 12 skipped / 0 failed / 351 subtests (session-log record) → delta **+41 passed**, skips and subtests unchanged, failures zero.
- Delta attribution: +24 EMR-I journal suite (`tests/unit/test_emr_accepted_output_journal.py`, incl. the EMJ-W12 clause-(c) amendment) + +17 EMR-II-A suite (`tests/unit/test_emr_replay_reuse.py`) = +41 exactly. **Zero unexplained failures.**

## D8 — ADR-0113/ADR-0162 Boundary Assessment

- ADR-0113: C-1 (deterministic identity-based selection) upheld via the accepted dimension tuple; C-2 (execution-private facility) upheld — journal isolation tests green; C-3 (no checkpoint/recovery use) upheld — zero recovery-surface references; C-4 (governance revalidation on replay re-entry) upheld and enforced (§D3). P3 (replay = deterministic reconstruction by selection) — journal-backed reuse is selection, not private-state resume; P9 (continuity derivation) — no Replay-Survivable claim made; P10 (replay identity) — selection identity per accepted dimensions.
- ADR-0162: recovery, checkpointing, rehydration and recovery budgets untouched; EMR adds no recovery capability (Q4). R-24/RC-WS3D-1 unchanged.
- No ADR text was amended; both ADRs remain authoritative and unmodified.

## D9 — S-1/S-2 Durability and Qualification Register

| Item | Status |
|---|---|
| S-1 execution-scoped in-memory journal | ACCEPTED; same-process reuse only (EMR-II-A) |
| S-2 durable journal storage | RESERVED — separately commissionable; no Replay-Survivable or cross-restart claim authorised |
| S-3 provider conversation memory | REJECTED as journal substrate |
| Q1 execution-instance anchor | PRESERVED — two-part `(execution_id, executor-instance)` registry anchor accepted for execution isolation; NOT the durable replay identity |
| Q2 model attribution | PRESERVED — `model=None` where no model identity exists; no fabrication; distinct from R-29/R-30 |
| Q3 S-1 continuity | PRESERVED — same-process reuse accepted; cross-process/post-restart replay unimplemented |
| Q4 recovery | PRESERVED — ADR-0162 checkpointing/rehydration/recovery excluded from EMR |

## D10 — Existing Concern and Programme-State Reconciliation

- R-17 original Level-S tool-work obligation: OPEN (unchanged).
- R-27: unchanged. R-28 (cluster multiplicity): unchanged — carried into the WS-6 readiness recommendation. R-29 (stage-level model provenance): unchanged. R-30 (provider-identity representation): unchanged.
- EMJ-W12 clause (c) amendment: remains FLAGGED for Authority ratification (test-contract clarification only; EMR-I suite 24/24 green post-amendment).
- Known-stale `accepted_output_journal.py` module docstring ("EMR-II not wired"): recorded in EMRII-A-D11; module is an excluded surface; correction remains a separate Authority matter.
- WS-5: ACCEPTED AND CLOSED (unchanged). WS-6/WS-7: NOT OPENED (unchanged). CHORAIS-MVP-ER-01: OPEN AND ACTIVE. ECOS-F:17: OPEN AND ACTIVE under the MVP-priority sequencing determination. Thirteen standing pauses: IN FORCE throughout.
- XM8 re-freeze: EXECUTED under this instrument's §5 authority; the prepared `AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-A-XM8-REFREEZE-01` request is discharged by this execution.

## D11 — EMR-CL01..CL16 Gate Matrix

| Gate | Requirement | Result |
|---|---|---|
| EMR-CL01 | EMR-I implementation accepted | PASS — EMRI-D1..D12 accepted with qualifications Q1/Q2 (instrument EMR-I acceptance) |
| EMR-CL02 | EMR-I preservation accepted | PASS — EMRI-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01.md; XM8-EMRI01..12 12/12; preservation accepted per EMRII-O02 |
| EMR-CL03 | EMR-II opening accepted | PASS — EMRII-O01..O12 12/12 (EMRII-OPENING-EVIDENCE-01.md) |
| EMR-CL04 | EMR-II-A implementation accepted | PASS — this instrument D-1; EMRII-A-D1..D12 verified |
| EMR-CL05 | R-A selection verified | PASS — §D2; R-B disqualified per D-3 |
| EMR-CL06 | EMJ-W/S/R populations reconciled | PASS — W 12/12 (W06 qualified), S 10/10, R 12/12 (§D1) |
| EMR-CL07 | End-to-end journal reuse evidenced | PASS — E2E-J1..J6 6/6 incl. Chord-authored coverage (§D4) |
| EMR-CL08 | Governance and failure semantics preserved | PASS — §D3; C-1..C-4 upheld |
| EMR-CL09 | Existing replay simulation preserved | PASS — EMJ-R11/R12, E2E-J6; replay goldens green (§D5) |
| EMR-CL10 | XM8 re-freeze executed | PASS — §D6; XM8-EMRII01..12 12/12 |
| EMR-CL11 | Final regression accepted | PASS — §D7: 10733/12/0/351, +41 fully attributed |
| EMR-CL12 | S-1/S-2 boundary preserved | PASS — §D9 |
| EMR-CL13 | ADR-0113/ADR-0162 compatibility confirmed | PASS — §D8 |
| EMR-CL14 | Residual concerns and qualifications preserved | PASS — §D10; Q1..Q4 register §D9 |
| EMR-CL15 | WS-5 and parent-tranche states preserved | PASS — §D10 |
| EMR-CL16 | Decision-ready closure recommendation returned | PASS — §D12 below |

**EMR-CL01..CL16: 16/16 PASS.**

## D12 — Authority Closure Recommendation and WS-6 Readiness Recommendation

**EMR closure recommendation: EMR IS COMPLETE AND RECOMMENDED FOR AUTHORITY CLOSURE.**

- All mandated populations green; XM8 re-freeze executed with 12/12 gates; final full-unit regression with fully attributed +41 delta; zero unexplained drift anywhere; all sixteen EMR-CL gates PASS; all carried qualifications (Q1..Q4) and residual concerns preserved.
- EMR final closure remains AUTHORITY-RESERVED (D-12); this package is the completion recommendation only.
- S-2 durable replay (EMR-II-B) remains RESERVED for separate commissioning; no durability claim is made.

**WS-6 opening recommendation (recommendation only — WS-6 NOT OPENED):**

- Foundation: accepted WS-5 persona-execution estate (WS-3 binding, WS5-A/B/C, 398-member XM8 baseline now `e900b649…`) and accepted EMR capability (execution-scoped accepted-output journal + same-process journal-backed replay, R-A carriage, governance-revalidated reuse).
- Candidate scope: cluster and collective cognition over already-realised persona execution — multiplicity of executors, aggregation of persona outputs, consensus admission of results.
- Governing restrictions to reconcile first: R-28 (cluster multiplicity concern); standing pauses #1 and #2 (as recorded in the tranche pause register — both directly constrain multi-executor activation and collective behaviour); certified-surface determinations required for any runtime_loop/runtime_classes consumption surfaces (both currently excluded surfaces); WS-3 binding must be preserved; ADR-0113/ADR-0162 boundaries carry forward.
- Proposed acceptance criteria shape: a dedicated EMJ-style gate population (e.g. cluster formation, aggregation semantics, consensus refusal paths, provenance of aggregated outputs, replay of collective outcomes), E2E cluster scenarios with Chord-authored personas, targeted + final regression discipline as per EMR precedent, XM8 drift-ledger + separate re-freeze for any newly pinned surface.
- Future-concern dependencies: R-28 ownership must be resolved before implementation; R-29/R-30 remain distinct; no WS-7 governance surface is implicated by a WS-6 opening.
- Executor recommendation: EMR closure first (Authority act), then a separate WS-6 opening and scope commission — no WS-6 behavioural implementation is authorised or recommended to begin before both.

End of EMR Closure Readiness Evidence.
