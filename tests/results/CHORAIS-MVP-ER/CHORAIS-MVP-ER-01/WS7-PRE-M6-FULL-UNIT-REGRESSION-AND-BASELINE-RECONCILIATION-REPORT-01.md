# WS-7 Pre-W7-M6 Full Unit Regression and Baseline Reconciliation Report 01
# AUTHORITY-CHORAIS-MVP-ER-01-WS7-PRE-M6-FULL-UNIT-REGRESSION-AND-BASELINE-RECONCILIATION-ADDENDUM-01

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-7
Classification: Evidence-only regression execution; NO behavioural remediation performed
Parent instruments: W7-M5/MVP-R2 Authority Checkpoint Review + Pre-M6 Full Regression Addendum (both recorded verbatim this session)
Repo HEAD at sweep: 39f0af6b11c536c841cdad8094c92e148695337b
STOPPED before W7-M6 implementation. No remote push.

---

## Executive Summary

**Return: GREEN. Request: CONTINUE** — W7-M6 entry baseline is reconciled; every failure attributed; zero unexplained functional regression; zero unexplained protected-surface drift; governance and replay integrity preserved; x7t ownership determined (fixture-side correction recommended, separately Authority-gated).

Full unit sweep: **11,575 passed, 4 failed, 12 skipped, 373 subtests passed, 0 errors, 0 subtest failures** (503.58 s). The four failures are exactly the known attributed population: three preservation failures + the pre-existing x7t fixture/contract-conflict failure. Nothing new.

---

## REG-D01: Opening Baseline and XM8 Verification

| Item | Verified value |
|---|---|
| Repository HEAD | `39f0af6b` (MVP-R2 session-log/active-tranche appends; parent `2e989dd5` MVP-R2 implementation) |
| Tracked working tree | CLEAN (0 tracked modifications; only untracked runner-regenerable scratch `MVP-R2-FIXTURES/work/` + `tmp_r2_probe_[a-i].chord`) |
| XM8 manifest | `tests/fixtures/mvp/lockdown_manifest.json` — SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, version X.M.8, 405 members, status `locked` |
| Drift ledger | 16 attributed DRIFT members (14 pre-attributed WS-7 + 2 W7-M5-attributed: `persona_executor.py`, `institutional_provenance.py`); 0 unexplained |
| M7 pin status | persona_executor M7 pin recorded `12490bbe…` vs current `f07bb2e6…` — attributed W7-M5 drift, NO re-pin performed |
| Python / pytest | 3.12.13 / 9.2.0 |

## REG-D02: Complete Unit-Suite Execution Artifact

| Field | Value |
|---|---|
| Exact command | `.venv/bin/python -m pytest tests/unit -q -p no:warnings` |
| Artifact | `WS7-PRE-M6-REGRESSION/full-unit-sweep-pytest.txt` (this directory) |
| Start (UTC) | 2026-12-21T12:24:33Z |
| Completion (UTC) | 2026-12-21T12:33:00Z |
| Duration | 503.58 s |
| Passed | 11,575 |
| Failed | 4 |
| Skipped | 12 |
| Subtests passed | 373 |
| Subtest failures | 0 |
| Errors | 0 |
| Warnings | suppressed by Authority-directed `-p no:warnings` policy (recorded) |
| Suite executed | ONCE, per addendum §3 execution policy (no reruns; targeted diagnosis used only file/artifact inspection and the previously preserved worktree evidence) |

Exact failing node IDs:

1. `tests/unit/test_tool_invocation_convergence_x7t.py::TestT2FailureProjection::test_projection_preserves_prior_metadata_contract`
2. `tests/unit/test_ws6c_m7_fix_native_format_correction.py::TestFixC08NoTransportOrGovernanceModification::test_exempt_surfaces_byte_identical_to_post_m7_baseline`
3. `tests/unit/test_ws6c_m7_fix_native_format_correction.py::TestFixC08NoTransportOrGovernanceModification::test_persona_executor_amendment_recorded`
4. `tests/unit/test_ws6d_d5_multiround_deliberation.py::TestWs6dD5MultiroundDeliberation::test_ds18_xm8_manifest_unchanged`

## REG-D03: Failure and Attribution Matrix

| # | Failure | Classification | Attribution evidence |
|---|---|---|---|
| 1 | M7 `test_exempt_surfaces_byte_identical_to_post_m7_baseline` | **KNOWN PRESERVATION FAILURE** | Pre-existing never-fix recorded since MVP-R1 acceptance (MVP-R1-IMPLEMENTATION-REPORT-01 §D11, R2-D12); exempt-surface digest assertion vs post-M7 baseline; unchanged |
| 2 | `test_persona_executor_amendment_recorded` | **KNOWN PRESERVATION FAILURE** | Recorded M7 baseline SHA `12490bbe…` vs current `f07bb2e6…` — attributed W7-M5 certified-surface edit; NO re-pin (Authority-reserved) |
| 3 | DS18 `test_ds18_xm8_manifest_unchanged` | **KNOWN PRESERVATION FAILURE** | Pre-existing stale-manifest constant, never-fix; unchanged since MVP-R1 |
| 4 | x7t `test_projection_preserves_prior_metadata_contract` | **KNOWN PRE-EXISTING FUNCTIONAL FAILURE / CONTRACT CONFLICT (fixture-side ownership determined — see REG-D04)** | Pre-existence proven at commits `83c86853` (pre-W7-M5 implementation) and `8cf74647` (pre-W7-M5 commission) via throwaway worktree during the MVP-R2 session; reproduced identically in this sweep |

**No NEW FUNCTIONAL REGRESSION, no ENVIRONMENTAL FAILURE, no UNDETERMINED classification.** No failure was classified pre-existing without baseline evidence.

## REG-D04: x7t Contract Assessment

Target: `test_tool_invocation_convergence_x7t.py::TestT2FailureProjection::test_projection_preserves_prior_metadata_contract`
Observed: `ValueError: error-termination record field 'stage_id' must be a non-empty string, got ''` from `chorais/runtime/accepted_output_journal.py:406` via `stage_executor._invoke_tool` → `_ws7_record_error_termination` (stage_executor.py:9727).

### Determinations (addendum §5 questions)

1. **Does the fixture construct an invalid stage identity?** — Partially yes. The fixture builds `ToolInvocationRequest(tool_id="t1", provider_id="provider.alpha", call_kind="tool", persona_id="persona-1")` with NO `stage_id` (the dataclass default is `""`, `runtime_classes.py:655`), while separately supplying the canonical stage identity `"s1"` as the positional `stage_id` argument to `_invoke_tool` and via `RuntimeState(current_stage_id="s1")`. The request object therefore carries an empty stage identity even though a canonical one is available at the same call.
2. **Does the caller omit an available canonical stage identity?** — Yes, in production source. The W7-M3 recording call site at `stage_executor.py:9727` sources `stage_id=str(request.stage_id)` — which is `""` — while the SAME function's trace events six lines earlier (`tool_invocation`, `tool_result`) use the canonical positional `stage_id` parameter (`"s1"`). This is an identity-sourcing inconsistency at one seam: trace evidence carries the canonical identity, error-termination evidence carries the request's possibly-empty field. The same `request.stage_id` sourcing is used at the `runtime.policy` governance-evidence call (~line 9695). NOTE: `ToolInvocationRequest` legitimately permits an empty `stage_id` (`__post_init__` validates tool_id/provider_id/persona_id but NOT stage_id), so the request contract and the error-termination record contract diverge at this seam.
3. **Is the error-termination guard correct?** — Yes. `_require_error_termination_string` fails typed and never fabricates (accepted_output_journal.py:406); the M3 non-fabrication contract is preserved — the failure IS the guard working. Recording is gated on `canonical_error_code.startswith("runtime.")` (stage_executor.py:10945): the sibling test `E-PROVIDER-404` skips recording entirely and passes; only `runtime.tool.error` reaches the boundary. This fully explains the single-test failure shape.
4. **Did the failure exist before W7-M5?** — Yes. Verified failing at `19b53855~1` (= `83c86853`) and at `8cf74647` in a temporary worktree during the MVP-R2 session (recorded in MVP-R2-IMPLEMENTATION-REPORT-01 §R2-D12); reproduced unchanged here. It post-dates W7-M3's introduction of error-termination recording at this seam and was outside the W7-M3/M4/M5 targeted sets.
5. **Fixture or production source?** — Both corrections are contract-preserving; ownership is Authority's:
   - **Fixture-side (recommended smallest change)**: supply `stage_id="s1"` on the fixture's `ToolInvocationRequest`. Zero XM8 impact; restores the test's evident intent (the fixture predates the W7-M3 recording seam and does not model the request's now load-bearing stage-identity field).
   - **Production-side**: source the record's `stage_id` from the canonical positional identity at the 9727 seam (aligning error-termination evidence with the trace events). This is a behavioural evidence-sourcing change in `stage_executor.py` (an already drift-attributed XM8 member) — requires separate certified-surface authority and drift-ledger reconciliation; would change error-termination evidence content for callers that pass requests with empty stage_id.
   - **Not authorised**: fabricating any stage identity. The guard MUST stay.
6. **XM8 / frozen-contract impact?** — Fixture fix: zero. Production fix: adds to the attributed drift ledger for `stage_executor.py`; touches no frozen IR contract but alters evidence content — Authority-gated.

**Recommendation:** fixture-side correction under separate Authority approval; record the seam identity-sourcing inconsistency (trace vs error-termination evidence) as a contract observation for the W7-M6/M7 evidence-integrity workstream. NO change made under this addendum.

## REG-D05: ScenaExecutor and Production-Path Compatibility Assessment

Population explicitly assessed by absence of failure in the sweep (all files present in tests/unit and passed):

- Production Scena execution / envelope: `test_scena_execution_envelope_x81n.py`, `test_scena_full_integration.py`, `test_scena_end_to_end_*` (parser_ir, effective_ir, dependency_graph, emitter, validator)
- DAG ordering: `test_runtime_dag_x1019.py`, `test_scena_end_to_end_dependency_graph.py`
- Stage/node identity: `test_parser_scena_stages_x538.py`, `test_effective_ir_to_scena_ast_x5410a1.py`, `test_chord_to_scena_x5410a.py`
- Error propagation: `test_ws7_m3_error_propagation.py` + scena canonicalisation/errors suites
- Governance admission: `test_ws7_m1_governance_evidence.py`, governance semantics suites (x55c6, x55c14, x881, x882, x883, x55b5, …)
- Provider/tool invocation: `test_tool_invoker_x1355.py`, `test_provider_backed_tools_x1355.py`, `test_tool_governance_x544c.py`, `test_tool_invocation_convergence_x7t.py` (one known failure, attributed), ws4/ws5a dispatch suites
- Termination: `test_ws7_m3_error_propagation.py`, error-termination journal population within `test_emr_accepted_output_journal.py`
- Accepted output materialisation: `test_emr_accepted_output_journal.py`, ws3/ws6c materialisation suites
- Replay and provenance: `test_emr_replay_reuse.py`, `test_runtime_replay_engine_x8133.py`, `test_runtime_replay_semantics_x838.py`, `test_orchestrator_deterministic_replay_x48f.py`, `test_replay_sealing_evaluator_x82h.py`, `test_ws6d_d6_institutional_provenance_and_replay.py` (in-unit equivalents)
- CLI execution: `test_run_chord_x5410c.py` and bootstrap/CLI suites

Result: **no ScenaExecutor or execution-boundary regression detected.** Per addendum §6, this sweep is broad regression evidence only — it does not establish FM-M9 production-surface conformance, which remains separately binding at tranche completion.

## REG-D06: W7-M1..M5 and MVP-R1/R2 Regression Reconciliation

| Instrument | Unit population in sweep | Result |
|---|---|---|
| W7-M1 governance evidence | `test_ws7_m1_governance_evidence.py` + governance semantics suites | PASS (no failures) |
| W7-M2 taxonomy | `test_ws7_m2_error_taxonomy.py` | PASS |
| W7-M3 error propagation | `test_ws7_m3_error_propagation.py` | PASS (the x7t seam interaction is recorded separately as a fixture/seam contract conflict, not an M3 suite failure) |
| W7-M4 routing / AD-5 | `test_ws7_m4_stage_router.py`, `test_ws7_m4_ad5_compatibility.py` | PASS |
| W7-M5 model attribution | persona/materialisation/provenance suites incl. ws5a/ws5c/ws6d_d6 | PASS (M7-pin preservation failure attributed separately) |
| MVP-R1 replay | replay/EMR suites + ws6c emr replay | PASS |
| MVP-R2 examples/conformance | (golden/onboarding/x107 live in tests/mvp — covered by the MVP-R2 targeted run, 13P/0F; unit-side tool/provider suites all PASS) | PASS |

**REG-F01..F12 reconciliation:**

| Gate | Determination | Result |
|---|---|---|
| F01 | M7 exempt-surface digest failure attributed | PASS — known preservation |
| F02 | Persona-executor M7 pin failure attributed | PASS — W7-M5 drift, no re-pin |
| F03 | DS18 stale-manifest attributed | PASS — known preservation |
| F04 | x7t reproduced and independently classified | PASS — contract conflict, fixture-side ownership determined (REG-D04) |
| F05 | ErrorTerminationRecord non-fabrication guard preserved | PASS — guard fired correctly; `test_emr_accepted_output_journal.py` passes |
| F06 | W7-M1 governance evidence compatible | PASS |
| F07 | W7-M2 taxonomy compatible | PASS |
| F08 | W7-M3 error propagation compatible | PASS |
| F09 | W7-M4 routing compatible | PASS |
| F10 | W7-M5 model attribution compatible | PASS |
| F11 | MVP-R1/R2 production interfaces compatible | PASS (unit-side; FM-M9 surface evidence separately binding) |
| F12 | All newly discovered failures classified | PASS — none discovered (0 new) |

## REG-D07: Preservation and Standing-Pause Compliance

- No product-source modification. No test/fixture correction. No ScenaExecutor refactoring. No ErrorTerminationRecord contract change. No grammar/parser change. No XM8 re-freeze, no M7 re-pin. Post-sweep tracked working tree: CLEAN.
- XM8 manifest re-verified post-sweep: SHA-256 `43060214…` unchanged, 405 members, LOCKED.
- Drift ledger reconciled: 16 attributed members, unchanged; zero new drift from this sweep (sweep executes, does not modify).
- Thirteen standing pauses: all binding; Pause #6 not triggered (no provider-path activity).
- FCQR unchanged: R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED.
- Historical evidence: additive only; no rewriting.

## REG-D08: Final W7-M6 Entry-Readiness Recommendation

**Recommendation: CONTINUE — W7-M6 entry baseline is reconciled.** Per addendum §9 CONTINUE criteria:

| Criterion | Status |
|---|---|
| Complete unit suite executed | PASS — once, artifact preserved |
| Every failure attributed | PASS — 4/4 with baseline evidence |
| No unexplained functional regression | PASS — zero new |
| No unexplained protected-surface drift | PASS — 16 attributed, ledger reconciled |
| Governance and replay integrity preserved | PASS |
| x7t ownership determined | PASS — fixture-side correction recommended (REG-D04); production-side seam inconsistency recorded as contract observation; remediation separately Authority-gated |
| Outstanding production gaps explicitly assigned | PASS — RC-WS5A-TOOL-BINDING-01 (open production-conformance gap, Authority-directed investigation pending), model-level authorisation (separate governance question), tool-stage journal/replay (EMR successor), prompt-stage attribution limitation (evidence limitation), x7t fixture correction (Authority-gated) |

**HOLD criteria: none triggered** — no unexplained functional regression, governance integrity certain, replay integrity not weakened, no unexplained protected-surface discrepancy, and the x7t finding is an attributed fixture/seam contract conflict that does not affect M6 identity-contract work.

Qualifications carried forward: the five assigned gaps above; the x7t seam identity-sourcing inconsistency (trace evidence vs error-termination evidence sourcing) is recommended for explicit W7-M6/M7 evidence-integrity treatment.

---

*End of WS7-PRE-M6-FULL-UNIT-REGRESSION-AND-BASELINE-RECONCILIATION-REPORT-01.md*
