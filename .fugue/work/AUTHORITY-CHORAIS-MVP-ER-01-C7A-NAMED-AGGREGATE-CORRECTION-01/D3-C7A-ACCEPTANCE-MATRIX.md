# D3: C7A-01..14 Acceptance Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01
Executor: Zed. Date: 2026-12-14.

Acceptance family: `tests/unit/test_c7a_named_aggregate.py` — **15 tests, all
passing** (7.03 s). Harness reuses the RC-FCP-1A `_StrategyHarness`
(plan built by `ExecutablePlanBuilder` from real `chord_to_scena`
materialisation of authored Chord — no payload injection) and, for C7A-03/13,
the canonical `run_chord_source` child-process pathway with the real System
Probe wheel.

| ID | Scenario | Required outcome | Result | Evidence |
|---|---|---|---|---|
| C7A-01 | `> aggregate strategy named`, non-empty buffer (2 deferred markers) | Explicit refusal | **PASS** | `runtime.join.aggregate_named_strategy_unsupported` is the single canonical error; origin `runtime`; message names stage + authored strategy; metadata carries `parallel_strategy`, `available_deferred_participants=["stage_Fan","stage_Alt"]`; flush evidence carries deferred participants; `AGG_EMPTY` absent (no fallback) |
| C7A-01b | Same — no participant execution | Refusal precedes fork/exec | **PASS** | `executor.calls` contains neither `stage_Fan` nor `stage_Alt`; `result.status == "error"` |
| C7A-02 | `strategy named`, empty buffer | Explicit failure | **PASS** | Empty-buffer aggregates route to `_refuse_empty_scope_aggregate` before the flush locus: `runtime.join.aggregate_without_participants` with `authored_strategy="named"` in message + evidence; `coordination_scope="empty_deferral_buffer"`; body never executes |
| C7A-03 | Invalid NAMED aggregate with System Probe participants (canonical A/B/C delayed_echo markers, post-join tool stage) | No prohibited subprocess starts | **PASS** | `run_chord_source` child payload: `status="error"`, `last_error.code=NAMED_AGG`, `_sleep_starts(payload) == []` — the three delayed_echo subprocesses never start |
| C7A-04 | `timeout 200ms partial strategy named` | Same refusal, no timeout bypass | **PASS** | Refusal fires BEFORE `resolve_join_deadlines`; `NAMED_AGG` present, `runtime.join.timeout_partial` absent; neither participant executes |
| C7A-05 | Aggregate without strategy | ALL preserved | **PASS** | `join_strategy="all"`, decision success, both participants merged |
| C7A-06 | `strategy ALL` | Preserved | **PASS** | `join_strategy="all"`, success |
| C7A-07 | `strategy first` | Preserved | **PASS** | `join_strategy="first"`, winner `stage:stage_Alt` (Fan sleeps 0.8 s) |
| C7A-08 | `strategy any` | Preserved | **PASS** | `join_strategy="any"`, winner `stage:stage_Alt` |
| C7A-09 | `strategy quorum_2` | Preserved | **PASS** | `join_strategy="quorum"`, `quorum_n=2`, success, both merged |
| C7A-10 | `> wait stage_Fan, stage_Alt` | NAMED behaviour preserved | **PASS** | `join_strategy="named"`, decision success, both named participants merged — wait branch never reaches the refusal |
| C7A-11 | Invalid NAMED with aggregate body (`goto End`) | Body never executes | **PASS** | `executor.calls` contains neither `stage_J` (body) nor `stage_End` (successor) |
| C7A-12 | Repeated execution | Stable diagnostic and evidence | **PASS** | Two runs produce identical canonical-error dicts and identical flush-evidence dicts |
| C7A-13 | Chord-source canonical execution | Refusal through canonical pathway | **PASS** | `run_chord_source` child: exactly one flush with `deferred_participants=["stage_A","stage_B","stage_C"]`, `stage_id="stage_J"`, attributable `last_error` |
| C7A-14 | Regression | Existing WS-4 and aggregate-strategy suites remain green | **PASS** | `test_aggregate_strategy.py` + `test_ws4_probe_conformance.py` + `test_lst_level_s_timeout.py` + `test_c7a_named_aggregate.py`: 123 passed, 2 subtests (D9 for the full-suite record) |

Plus one structural pre-test (`TestC7aChainCarriage`): `strategy named` still
parses and carries parse → AST → StageIR → materialised config unchanged —
confirming the hole was runtime admission, not authoring, and that no
grammar/parser surface was touched.

## Mandatory negative-path evidence (§4) — checklist

| Requirement | Evidence |
|---|---|
| Refusal before execution | C7A-01b, C7A-03 (empty `_sleep_starts`), C7A-04 |
| No fallback to ALL | C7A-01 (single named-specific diagnostic; `AGG_EMPTY` and `all`-join success absent) |
| No fabricated required set | Coordinator never dispatched on this path (D2 §1 ordering); no synthetic keys in any evidence |
| No synthetic success | C7A-01: `result.status == "error"`; body blocked (C7A-11) |
| No aggregate-body invocation | C7A-03/11 |
| Attributable diagnostic | C7A-01 message + metadata; C7A-13 canonical attribution |
| Participant identity preserved | C7A-01 flush evidence lists deferred participants in authored order; C7A-13 lists A/B/C |
| Deterministic refusal evidence | C7A-12 |
