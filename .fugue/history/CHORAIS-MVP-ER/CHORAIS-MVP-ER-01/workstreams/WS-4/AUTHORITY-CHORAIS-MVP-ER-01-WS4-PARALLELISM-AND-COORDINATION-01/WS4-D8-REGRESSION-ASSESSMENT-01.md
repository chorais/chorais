# WS4-D8-REGRESSION-ASSESSMENT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D8)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Status:** COMPLETE — full suite green; every delta attributed; no silent fixture rewriting.

---

## 1. Full unit suite

| Point in time | Result | Runtime |
|---|---|---|
| Pre-L-ADMIT WS-4 baseline | 10,083 passed, 12 skipped, 0 failures | — |
| Post L-ADMIT (ledger §4) | 10,082 passed, 12 skipped, 0 failures | 216 s |
| **Post conformance-evidence phase (current)** | **10,106 passed, 12 skipped, 0 failures** | **238 s** |

## 2. Delta attribution (mandatory per Commission §8.1)

Post-L-ADMIT → current delta = **+24**, fully attributed to one new file:

- `tests/unit/test_ws4_probe_conformance.py` — 24 tests (8 in-process STG-01..04 strategy-carriage tests + 16 child-process P4-matrix tests).

No other test file changed count. No existing test was weakened, skipped, or removed to obtain passing results.

## 3. XM8 lockdown status

- **3 subfailures, all accounted**: F2 (`stage_executor.py`), F3 (`runtime_loop.py`), F4 (`scena/ast.py`) drift versus the manifest — all authorised WS-4 implementation chains recorded in the freeze ledger (§3-F2, §3-F3, §3-F4/F4b). Manifest digest row remains green (`6e132f69…` unchanged).
- Pre-existing stale-manifest rows remain distinguishable from WS-4 changes (ledger discipline preserved; no drift retrospectively attributed to WS-4).
- Re-pinning remains a separate Authority act — no manifest edit performed.

## 4. Pre-existing populations

- The **61 pre-existing batch/integration failures** remain under M-1 attribution (WS-1 closure disposition). WS-4 made no changes to registry/version-resolution, persona resolution, batch, documentation, or tooling populations; their counts are unchanged.
- These failures are not attributable to WS-4 and are unaffected by it.

## 5. Fixture integrity

- No golden or certified fixture was rewritten during the conformance-evidence phase.
- The only fixture-adjacent WS-4 impact is the admission-disposition register updates (`chord/conformance/dispositions.py`, ledger §5) — recorded, attributable, and covered by the dated disposition-flip test classes.
- Note: the drift-affected pinned files (F2/F3/F4) mean the on-disk golden expectations were produced by the WS-4-authorised runtime; the freeze ledger is the authoritative reconciliation record pending re-freeze.

## 6. Verdict

Regression results are complete, attributable, and consistent with the accepted implementation baseline (Commission Gate P5-D discipline carried into WS-4): **zero unattributed failures**, zero fixture rewrites, XM8 drift fully reconciled in the ledger.

---

*Full suite executed 2026-12-13: `.venv/bin/python -m pytest tests/unit -q` (238 s). Ledger §4 updated with the same figures.*

---

## Dated addendum (2026-12-13): corrective-phase regression (Addenda WS4-B/C/D)

- Full unit suite post-corrective: **10,136 passed, 12 skipped, zero failures** (270 s).
- Delta vs the acceptance baseline (10,106) = **+30**, fully attributed to the new corrective families: `test_ws4_wait_semantics_w2.py` (13) + `test_ws4_timeout_modes_t3.py` (17). No existing test removed, weakened or rewritten; no fixture modified; manifest untouched (`6e132f69…` re-verified).
- Two real runtime defects were found and fixed by the corrective families, both within permitted surfaces, both recorded in the freeze ledger §7 (F3c chain and §7.3): (1) four `StrategyError` handlers in the runtime-loop flush locus used the non-existent `exc.message` attribute — any strategy/timeout error there would have crashed with `AttributeError` instead of failing loudly; (2) the coordinator drain pass silently dropped post-join attribution for stragglers completing between the join decision and the drain pass (T3-04).
- XM8 lockdown: 3 attributed drift entries (F2, F3, F4/F4b chains); F3 extended by the corrective chain (ledger §7.2); manifest digest row green. Re-freeze remains a separate Authority act.
- The 61 pre-existing batch/integration failures remain under M-1 attribution (WS-1 closure disposition); unchanged by WS-4 corrective work.

*Ledger §7.4 records the same figures.*
