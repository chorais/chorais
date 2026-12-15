# WS4-CD3 — Combined Acceptance Test Matrix

**Parent commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Binding instrument:** Addendum WS4-D §2 (Mandatory Combined Tests)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Status:** ALL FAMILIES GREEN — 130/130 WS-4 combined; 10,136 passed full unit suite

---

## 1. Combined run (Addendum WS4-D §2)

Command: `cd /Users/calum.shaw-mackay/dev/chorais && .venv/bin/python -m pytest tests/unit/test_ws4_timeout_modes_t3.py tests/unit/test_ws4_wait_semantics_w2.py tests/unit/test_ws4_probe_conformance.py tests/unit/test_ws4_runtime_loop_parallel.py tests/unit/test_ws4_parallel_coordinator.py tests/unit/test_ws4_stage_executor_parallel.py -q`

**Result: 130 passed, 0 failed, 56 s.**

| Family | File | Count | Covers |
|---|---|---|---|
| P4 matrix + STG chains | `test_ws4_probe_conformance.py` | 24 | P4-01..P4-12; STG-01..04 carriage; canonical child-process execution |
| Runtime-loop parallel | `test_ws4_runtime_loop_parallel.py` | 14 | Level-S deferral, flush loci, termination guards |
| Coordinator | `test_ws4_parallel_coordinator.py` | strategy decisions, deadlines, drain, determinism |
| Stage executor parallel | `test_ws4_stage_executor_parallel.py` | Level-I fan-out, isolation, keying, host clamp |
| W2 wait semantics | `test_ws4_wait_semantics_w2.py` | 13 | W2-01..W2-12 (RC-WS4-2) |
| T3 timeout modes | `test_ws4_timeout_modes_t3.py` | 17 | T3-01..T3-16 (RC-WS4-3) |

## 2. Mandatory combined coverage checklist (Addendum WS4-D §2)

| Required family | Satisfied by |
|---|---|
| All existing P4-01..P4-12 | probe-conformance module (24 tests), unchanged and green |
| All applicable STG-01..STG-07 | STG-01..04 carriage in probe-conformance; STG-05..07 (consumption/replay/user evidence) via coordinator decision tests + T3-15 canonical chain (D12 addendum) |
| W2-01..W2-12 | `test_ws4_wait_semantics_w2.py` (13) |
| T3-01..T3-16 | `test_ws4_timeout_modes_t3.py` (17, T3-14 a/b/c) |
| Existing sequential System Probe tests | probe-conformance sequential rows + full unit suite (no WS-1 regression) |
| Governance refusal-before-execution tests | P4-11, T3-11, W2-12 |
| Context-isolation tests | stage-executor parallel module (keying/overwrite/isolation) |
| Replay and deterministic-aggregation tests | P4-10/P4-12, T3-12, coordinator determinism tests |
| T3-16 no-regression | documented in the T3 module docstring; satisfied by this combined run + the full unit suite |

## 3. Full unit suite (post-corrective)

`.venv/bin/python -m pytest tests/unit -q` → **10,136 passed, 12 skipped, 0 failed, 299 subtests passed (270 s)**.

Delta vs acceptance baseline (10,106) = +30 = W2 (13) + T3 (17). Nothing removed or weakened (CD5).

## 4. Defects found by the corrective families (evidence of family efficacy)

| Defect | Found by | Fixed in | Ledger |
|---|---|---|---|
| Four flush-locus `StrategyError` handlers used non-existent `exc.message` — any strategy/timeout error at the loop flush locus crashed with `AttributeError` instead of failing loudly | T3-10 | `runtime_loop.py` (4 sites) | §7.2 (F3c) |
| Drain pass silently dropped post-join evidence for stragglers completing between join decision and drain | T3-04 | `parallel_coordinator.py::_drain_stragglers` | §7.3 |
