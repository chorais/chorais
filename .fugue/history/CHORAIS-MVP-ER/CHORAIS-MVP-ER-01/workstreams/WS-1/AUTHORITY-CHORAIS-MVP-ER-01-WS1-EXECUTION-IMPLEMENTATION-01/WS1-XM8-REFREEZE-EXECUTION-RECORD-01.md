# WS1-XM8-REFREEZE-EXECUTION-RECORD-01

Authority act: AUTHORITY-CHORAIS-MVP-ER-01-WS1-XM8-CONSOLIDATED-REFREEZE-01 (ISSUED AND RECORDED at `.fugue/history/CHORAIS-MVP-ER/programme-history/`)
Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Basis: `WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md`; `WS1-XM8-REFREEZE-VALIDATION-REPORT-01.md` (READY FOR REFREEZE with conditions); Authority re-freeze draft `WS1-XM8-REFREEZE-AUTHORITY-DRAFT-01.md` (now superseded by the issued act)
Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01 · Workstream WS-1
Classification: Preservation and integrity act — EXECUTION RECORD
Date: 12 December 2026
Evidence tree: commit `5ddbb88cb30ca26385314b6429d2b501a561ce1f` (branch `main`)

## 1. Preconditions (act §4) — all satisfied

1. **All listed digests recomputed:** all 15 on-disk digests recomputed immediately before execution (2026-12-13) — A1–A11 and B1–B4 all match the request's resulting values exactly (zero drift since the Phase-5 reconciliation and the validation report's re-verification).
2. **All recomputed values match the request:** confirmed — no value differs from `WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md` §A/§B.
3. **No unattributed drift:** the lockdown failure population immediately before execution was exactly 15 subtests, mapping 1:1 onto the request's 15 proposed re-pins (5 production A1–A5 + 6 golden A6–A11 + 4 stale B1–B4); no unaccounted manifest drift existed.
4. **Regression results acceptable:** full unit suite 10,007 passed / 12 skipped / 0 failed at the Phase-5 reconciliation tree; `tests/test_golden_runtime.py` green (4 passed / 32 subtests, re-run 2026-12-13); the 15 subtest failures were pure manifest-vs-authorised-state mismatches, not behavioural failures.

## 2. Execution (act §3 scope) — mechanical, exhaustive, closed

The manifest at `tests/fixtures/mvp/lockdown_manifest.json` (SC-07 path) was updated by replacing **exactly 15 pin values** inside the top-level `"files"` section — and nothing else:

**A-group (WS-1 authorised modifications):** A1 `chorais/execution/admission.py` (line 399), A2 `chord/bootstrap/run_chord.py` (line 258), A3 `chorais/scena/ast.py` (line 192), A4 `chorais/runtime/stage_executor.py` (line 176), A5 `chorais/runtime/context_builder.py` (line 135), A6–A11 `tests/golden/{simple,multi_stage,transitions,invocations,governance,expansions}/runtime_result.json` (lines 390/385/395/380/347/342).

**B-group (pre-existing stale repairs):** B1 `chorais/execution/node_executor.py` (line 45), B2 `chord/emitter/common.py` (line 262), B3 `chord/ir/builder.py` (line 267), B4 `chord/ir/effective_builder.py` (line 268).

Every replacement was performed line-scoped to the pin line carrying the file-path key inside the `"files"` section; the resulting diff against HEAD is exactly **15 changed lines (15 insertions / 15 deletions)**; the file remains valid JSON with all formatting and key order preserved. The final pin values are the digests stated in request §A/§B (reproduced in `WS1-XM8-REFREEZE-VALIDATION-REPORT-01.md` §2).

## 3. Final digest set

All 15 manifest pins now equal the on-disk digests:

| # | File | Final pin (= on-disk SHA-256) |
|---|---|---|
| A1 | `chorais/execution/admission.py` | `1a8a8449ddd68896229ef8718153c91edded6b3c86c3f52ef09a8108fac3c272` |
| A2 | `chord/bootstrap/run_chord.py` | `a0c856178f281ccc5848a18196b6bb5cd0856e1293d22cd8ffe2cda200728178` |
| A3 | `chorais/scena/ast.py` | `503ff1704ff71adc929fa5df2c5a1aeb49dbe8fce4fce8d983869c0e9d2ffbc5` |
| A4 | `chorais/runtime/stage_executor.py` | `7168be3c06261aea761bbf3309c98bf7c45e1d16f9bedb81350e9cd340605b87` |
| A5 | `chorais/runtime/context_builder.py` | `90fc99742f0dae84780223784bfda66389a97ee3e953095be7503bb4b4b845c9` |
| A6 | `tests/golden/simple/runtime_result.json` | `983e689762bf8ac4bc81f016640ac3f39ea031a4a04f5dd38bcba598a169139d` |
| A7 | `tests/golden/multi_stage/runtime_result.json` | `1e7f84f0dbb80279f6b892d811acb1f835bd51c2c48cab9d338b13cfd4bd1adb` |
| A8 | `tests/golden/transitions/runtime_result.json` | `d05903bf8ebb2bc46832fc9a5d4000b650c1790d46a6bc4169ab7999f74a0ffd` |
| A9 | `tests/golden/invocations/runtime_result.json` | `f640da0773d45220b619cb93d91b70eeda46f1ff813584a3800ef744b2127b2f` |
| A10 | `tests/golden/governance/runtime_result.json` | `117e618cbd2e7e9b2aa8bc9fa1fba70ca928f5de82d9a2f929050bfeac96ab76` |
| A11 | `tests/golden/expansions/runtime_result.json` | `db40bb56f6f92937a9f529c20206e1d289c086a092393aa94d792c5b379ed1e1` |
| B1 | `chorais/execution/node_executor.py` | `d35ac6640c752d4a2740d1aa07f454d719b73edbb25169a8ffc583f2f1ab9b6f` |
| B2 | `chord/emitter/common.py` | `97e89a4262553e5900e4b136e709815983d62e924884163d967bb6af4b73a374` |
| B3 | `chord/ir/builder.py` | `a1c2cbcbabacc7bae3d1d54a2ba3f055a7e1d79a617f4a7cca764a54d4020879` |
| B4 | `chord/ir/effective_builder.py` | `54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855` |

## 4. Manifest digest

- Pre-execution manifest SHA-256: `4b16b117777f002dadb3f16124e5cc865f49d597c3e729e8c2f4e50800c65ef8` (byte-identical to pre-WS-1 state, verified via empty git diff).
- **Post-execution manifest SHA-256: `704bf26deeba356d22476b42587c80271d7a0727b7e26687faf620a0595941b8`.**
- Recorded in `WS1-FREEZE-DIGEST-LEDGER.md` (§3.5 Phase-5 reconciliation appendix).

## 5. Validation evidence (post-execution)

- `tests/mvp/test_xm8_lockdown.py`: **3 passed, 403 subtests passed, 0 failed** — the lockdown suite is fully green for the first time since the WS-1 modifications began. No residual subtest failure of any kind.
- `tests/test_golden_runtime.py`: **4 passed, 32 subtests passed** — the re-pinned A6–A11 fixtures continue to agree with runtime behaviour.
- Validation-report condition 3 (post-execution lockdown fully green) is satisfied.

## 6. Resulting lockdown state

The XM8 lockdown manifest is fully consistent with the authorised working-tree state. Per act §6, **the WS-1 preservation population is considered reconciled**, and the corresponding freeze concerns (the 15 prepared re-pins of `WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md`) **may be closed**.

## 7. Deviations and execution notes

1. **Historical sections preserved verbatim.** Two old pin values (B1 `f0a6ced9…`, B2 `c548a48c…`) and the A2/B1/B2/B3/B4 path keys also occur inside the manifest's historical `rebaseline` section (including the M.4.4 recovery re-pin map, preserved verbatim by its own recovery note). Replacements were constrained to the `"files"` section; no historical record was altered. All other old digests (A1–A11, B3, B4) occurred exactly once in the whole file.
2. **Sequencing note (X710 interaction).** This act was executed **before** the X710 re-baseline act (AUTHORITY-CHORAIS-MVP-ER-01-WS1-X710-REBASELINE-01) so that the re-freeze could complete with a fully green lockdown. The X710 act authorises modification of two XM8-pinned test files (`tests/golden/governance/test_x710_contract_wiring_golden.py`, `tests/golden/x69_asset_generators.py` — currently pinned and matching). Its authorised changes lie **outside this act's §3 scope** ("No other digest changes shall enter the freeze"), so the two resulting pin updates are NOT executed here; they are recorded in the X710 execution record and routed as a narrow follow-up re-pin item for Authority determination. They are Act-1-attributed, not unattributed drift.
3. **Condition 2 of the validation report is honoured:** the X710 re-baseline did not ride on this act.
4. No other manifest content changed: no entry added, removed, reordered, or re-pinned beyond the 15 authorised values.

## 8. Attribution chain (consolidated)

A1: I-3 → I-11 (chain preserved in ledger) · A2: I-4 → Phase-4 sub-modification (Phase-4 acceptance §8) · A3: I-6 · A4: I-7 · A5: I-10 · A6–A11: I-13 recorded batch step (a) · B1–B4: stale at WS-1 opening (opening verification §2), repair only. Intermediate digests remain recorded in `WS1-FREEZE-DIGEST-LEDGER.md`; this act collapsed only the final pin values, never the provenance.

Authority: figurativelycthulhu
End of WS1-XM8-REFREEZE-EXECUTION-RECORD-01
