# XM8-D8 — Preservation Readiness Recommendation

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01 (§6 XM8-D8, §8).

## Verdict

**READY FOR RE-FREEZE.**

## Acceptance gates

| Gate | Result | Evidence |
|---|---|---|
| XM8-P1 Complete change inventory | PASS | XM8-D1 (8 phases, 18 pinned + 1 membership + unpinned ledger-tracked surfaces) |
| XM8-P2 Exact digest reconciliation | PASS (with disclosure) | XM8-D2 — all 18 final digests recomputed live and matching the last ledger-recorded resulting digests; manifest digest unchanged; the two D5 resulting digests omitted by the G3 close-out were recorded via the additive 2026-12-15 ledger reconciliation note (recording gap, not an authority or drift gap) |
| XM8-P3 No unexplained drift | PASS | XM8-D3 §3 — lockdown 18/3/385, every failing path attributed |
| XM8-P4 Regression evidence acceptable | PASS | XM8-D3 — battery GREEN; the single golden failure and the `-k`-filter legacy failures are the ledgered RC-WS3C-3 accepted-as-drift population, outside WS-3 preservation scope |
| XM8-P5 Membership changes separately justified | PASS | XM8-D4 — exactly one change (397 → 398), authority WS3-TRANSITION §3 C3, commit `8ec9a05d` |
| XM8-P6 Diff limited to authorised entries | PASS | XM8-D5 — 18 re-pins + 1 addition, nothing else |
| XM8-P7 Re-freeze execution checklist prepared | PASS | XM8-D6 |

## Conditions carried into execution

1. Execution requires the separate Authority act (XM8-D7 draft) — no self-execution.
2. The XM8-D6 preconditions (digest re-verification immediately before execution) are mandatory.
3. The RC-WS3C-3 legacy test-estate population is NOT part of this re-freeze and remains owned by its concern.
4. The standing XM8 freeze-discipline pause remains in force — this preparation authorises nothing.

## Recommendation

The Authority is asked to issue the consolidated re-freeze act (XM8-D7) authorising execution of the XM8-D5
diff under the XM8-D6 checklist. No manifest modification has been performed by this commission.
