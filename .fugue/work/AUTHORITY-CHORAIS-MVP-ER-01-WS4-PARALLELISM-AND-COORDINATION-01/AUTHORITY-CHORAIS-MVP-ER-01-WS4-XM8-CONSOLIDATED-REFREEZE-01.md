AUTHORITY-CHORAIS-MVP-ER-01-WS4-XM8-CONSOLIDATED-REFREEZE-01
Authority Act: Narrow Consolidated XM8 Re-freeze — WS-4 Corrective Surfaces

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-4, Scheduling, Parallelism and Coordination
Classification: Preservation and integrity act
Status: DRAFT FOR AUTHORITY ISSUE
Date: 13 December 2026

1. Purpose

The Authority considers the executed WS-4 implementation and corrective phase and the resulting preservation evidence:

WS4-FREEZE-DIGEST-LEDGER-01.md (complete digest chains, §2/§3/§7).
WS4-D7-XM8-REFREEZE-PREPARATION-01.md (consolidated re-freeze preparation).
WS4-CD5-REGRESSION-FREEZE-RECONCILIATION-01.md.
WS4-AUTHORITY-CORRECTIVE-REVIEW-RECORD-01.md (Authority review, §2: XM8 F2/F3/F4 — authorise separate re-freeze).

Three XM8-pinned records now differ from their manifest entries solely because of authorised WS-4 implementation and corrective activity:

| File | Ledger | Baseline digest (manifest) | Resulting on-disk digest |
|---|---|---|---|
| chorais/runtime/stage_executor.py | F2 | 7168be3c06261aea761bbf3309c98bf7c45e1d16f9bedb81350e9cd340605b87 | ad3d9aeef5a9f83db484e280c57218d86ebd7c368ffad58351ffee6020b84174 |
| chorais/runtime/runtime_loop.py | F3/F3c | ce81f2a15e8cb68b01a39e4bc916c2ec4eecf26aa4e17587260ba6e59c9e3b01 | c8af6cd127bcf978b30fcf3447c55e771177753d5bc06144f903bb3c4e0e49b9 |
| chorais/scena/ast.py | F4/F4b | 503ff1704ff71adc929fa5df2c5a1aeb49dbe8fce4fce8d983869c0e9d2ffbc5 | e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331 |

Complete intermediate chains (recorded in the freeze ledger; recomputed and verified 2026-12-13):

- F2 stage_executor.py: 7168be3c… → ad3d9aee… (WS-4 stage-level parallel execution; unchanged through the corrective phase).
- F3 runtime_loop.py: ce81f2a1… → cff69e82… (WS-4 parallel consumption) → c8af6cd1… (F3c corrective: wait-target validation, wait_without_participants diagnostic, flush-locus partial-outcome carriage, four latent StrategyError crash-site fixes).
- F4/F4b scena/ast.py: 503ff170… → 13eea9e0…39f0807 (WS-4 L-admit qualifier carriage) → e18a93a4… (final; unchanged through the corrective phase).

F1 (9891005a…) is unchanged. The manifest itself (6e132f69a06802e425c009abf1d2366de8413d448c89576305c82de7b8e7e63e) is unchanged and remains under Executor no-touch control until this act is formally issued.

2. Determination

The Authority authorises a narrow consolidated XM8 re-freeze limited to the three pinned records in §1, re-pinning each to its resulting on-digest as recorded in the freeze ledger and re-freeze preparation report.

3. Scope

The re-freeze SHALL include only:

- Re-pin of F2 chorais/runtime/stage_executor.py → ad3d9aee…
- Re-pin of F3 chorais/runtime/runtime_loop.py → c8af6cd1…
- Re-pin of F4 chorais/scena/ast.py → e18a93a4…

No other digest change may enter the freeze. The manifest is updated, not replaced. Version fields ("X.M.8"), status ("locked") and locked_surfaces are asserted unchanged; no epoch advancement is authorised by this act.

Membership extension (separate determination required): the Authority MAY separately direct admission of the new unpinned WS-4 surface chorais/runtime/parallel_coordinator.py (current digest 59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f) into the manifest as part of this act. Absent such direction, membership remains 398 and the file remains tracked through the WS-4 freeze ledger only.

4. Preconditions

Before execution the Executor SHALL verify:

- Every re-pinned digest is recomputed from disk and matches §1.
- The manifest digest matches 6e132f69… immediately before execution.
- No unattributed drift exists in the pinned population.
- Regression remains fully green: 130/130 WS-4 conformance; the full unit suite passes with zero failures.
- The three on-disk digests were verified 2026-12-13 (recompute evidence recorded in the execution record).

If any condition fails, execution stops and returns to the Authority.

5. Execution record

The Executor SHALL produce WS4-XM8-REFREEZE-EXECUTION-RECORD-01 containing:

- Final digest set (before/after per file).
- Resulting manifest digest.
- Validation evidence (lockdown fully green, regression green).
- Resulting lockdown state (zero drift).
- Any deviations.

Execution follows the established precedent (loud manifest update, before-copy and post-freeze validation captures preserved under tests/results/, no test-file edit — the lockdown test embeds no hashes).

6. Outcome

Upon successful execution:

- The WS-4 preservation population is reconciled; lockdown is fully green.
- The freeze-ledger chains close with manifest agreement.
- WS-4 closure-readiness assessment may cite a fully green preservation state.

7. Sign-off

Authority: figurativelycthulhu

End of Act

---

Dated execution addendum (2026-12-13): this act was executed on 2026-12-13 under the direction of AUTHORITY-CHORAIS-MVP-ER-01-WS4-CLOSURE-DISPOSITION-01 (§7 XM8 Preservation — the mandatory closure condition; §11 Recording Direction). Execution record: WS4-XM8-REFREEZE-EXECUTION-RECORD-01.md. Outcome: all §4 preconditions held; the three authorised surfaces were re-pinned; manifest digest 6e132f69… → 924b3c3f5c65d108c623950183cf2034d9ad3ca141dd12e7ad68d3dfa347224c; membership 397 unchanged (parallel_coordinator.py excluded per closure disposition §7.2); lockdown fully green (3 passed, 403 subtests, zero drift); WS-4 conformance 130/130 post-freeze. No deviations. Verbatim act recorded at .fugue/history/CHORAIS-MVP-ER/programme-history/.
