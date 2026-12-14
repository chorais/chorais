# WS4-CD5 — Regression and Freeze Reconciliation

**Parent commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Binding instrument:** Addendum WS4-D §1/§4
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Status:** RECONCILED — manifest untouched; all drift attributed; re-freeze remains a separate Authority act

---

## 1. Regression evidence (Addendum WS4-D §1 step 8)

- Full unit suite post-corrective: **10,136 passed, 12 skipped, 0 failed, 299 subtests passed (270 s)**.
- Delta vs acceptance baseline (10,106) = **+30**, fully attributed: `tests/unit/test_ws4_wait_semantics_w2.py` (13) + `tests/unit/test_ws4_timeout_modes_t3.py` (17). No existing test removed, weakened or rewritten; no fixture modified.
- Combined WS-4 run: **130/130** across the six WS-4 modules (CD3).
- The 61 pre-existing batch/integration failures remain under M-1 attribution (WS-1 closure disposition); unchanged and untouched by WS-4 work.
- Pre-existing pytest-asyncio deprecation warning: unchanged environmental noise.

## 2. Freeze ledger reconciliation (Addendum WS4-D §4)

Authority: `WS4-FREEZE-DIGEST-LEDGER-01.md` §7 (dated addendum) — recomputed 2026-12-13.

| Surface | Manifest baseline | Current on-disk | Chain entries |
|---|---|---|---|
| F1 `runtime_classes.py` | `9891005a…` | unchanged | none |
| F2 `stage_executor.py` | `7168be3c…` | `ad3d9aee…` | L-FANOUT-I only; **no corrective drift** |
| F3 `runtime_loop.py` | `ce81f2a1…` | `c8af6cd1…` | L-FANOUT-S → **F3c corrective** (Addenda WS4-B/C) |
| F4/F4b `scena/ast.py` | `503ff170…` | `e18a93a4…` | L-ADMIT → EBC-1B; **no corrective drift** |
| `parallel_coordinator.py` | — (not pinned; new WS-4 file) | `59cb23b7…` | WS-4 implementation + drain-evidence corrective fix |
| `lockdown_manifest.json` | `6e132f69…` | **unchanged — re-verified** | Executor made no modification |

- Original and resulting digests recorded for every modified pinned surface: ✓ (ledger §2, §3, §7).
- F2, F3 and F4/F4b attribution intact; corrective modifications recorded as separately identifiable digest-chain entries: ✓ (F3c).
- Lockdown manifest preserved unmodified until the separately authorised re-freeze: ✓.
- All thirteen standing pauses preserved: ✓ (no pause surface touched by any corrective change).
- R-17-6 concern ledger preserved: ✓. ECOS-J concern routing (RC-I11-1, RC-P4-1) preserved untouched: ✓.

## 3. XM8 lockdown posture

XM8 continues to report the same three attributed drift families (F2, F3, F4/F4b) — now with F3's chain extended by the corrective entry. No unattributed drift exists. Re-pinning requires the consolidated XM8 re-freeze Authority act; preparation in `WS4-D7-XM8-REFREEZE-PREPARATION-01.md` (CD7/D7 companion).
