# WS4-D7 — Consolidated XM8 Re-freeze Preparation Report

**Parent commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Disposition basis:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01 §9 and §11 (D7)
**Corrective ordering:** Addendum WS4-D §1 (corrective work precedes re-freeze to avoid repeated preservation acts)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Status:** PREPARED — execution of the re-freeze is a separate Authority act; the Executor has made **no manifest modification**

---

## 1. Proposed re-freeze population

Three pinned surfaces, all WS-4-authorised, with per-file digest chains (full digests in `WS4-FREEZE-DIGEST-LEDGER-01.md` §2/§3/§7):

### F2 — `chorais/runtime/stage_executor.py`

- Original (manifest) digest: `7168be3c06261aea761bbf3309c98bf7c45e1d16f9bedb81350e9cd340605b87`
- Final on-disk digest: `ad3d9aeef5a9f83db484e280c57218d86ebd7c368ffad58351ffee6020b84174` (recomputed 2026-12-13 — unchanged since the L-FANOUT-I chain; **no corrective drift**)
- Authorising instrument: WS-4 commission Addendum "Runtime Boundaries" (Level-I dispatch); chains in ledger §3-F2

### F3 — `chorais/runtime/runtime_loop.py`

- Original (manifest) digest: `ce81f2a15e8cb68b01a39e4bc916c2ec4eecf26aa4e17587260ba6e59c9e3b01`
- Intermediate digest (L-FANOUT-S result): `cff69e82c6d85dcfb50a0e90f48dcdd5cbda5cc08ac52afd1ab5a9d1e8cd40e3`
- Final on-disk digest: `c8af6cd127bcf978b30fcf3447c55e771177753d5bc06144f903bb3c4e0e49b9` (recomputed 2026-12-13, post-corrective)
- Authorising instruments: L-FANOUT-S (commission Addendum "Runtime Boundaries"); **F3c corrective chain** (Addenda WS4-B/C — wait-target validation; flush-locus partial-outcome carriage; four `StrategyError` handler fixes). Chain recorded as separately identifiable entries per Addendum WS4-D §4 (ledger §7.2)

### F4/F4b — `chorais/scena/ast.py`

- Original (manifest) digest: `503ff1704ff71adc929fa5df2c5a1aeb49dbe8fce4fce8d983869c0e9d2ffbc5`
- Intermediate digest (L-ADMIT result, as recorded in ledger §3-F4): `13eea9e0…39f0807`
- Final on-disk digest: `e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331` (recomputed 2026-12-13 — unchanged since EBC-1B; **no corrective drift**)
- Authorising instruments: L-ADMIT (`WS4-LADMIT-IMPLEMENTATION-RECORD-01.md`) + EBC-1B provider-carriage correction (ledger §3-F4b)

### Non-pinned new file (for population completeness — no manifest row exists)

- `chorais/runtime/parallel_coordinator.py`: `59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f` (new WS-4 implementation, including the drain-evidence corrective fix). The Authority may consider whether this file should enter the manifest in the same act.

### Unchanged surfaces verified

- F1 `chorais/runtime/runtime_classes.py`: `9891005a…` unchanged — no re-pin required.
- `tests/fixtures/mvp/lockdown_manifest.json`: `6e132f69a06802e425c009abf1d2366de8413d448c89576305c82de7b8e7e63e` — **unchanged throughout; re-verified 2026-12-13**.

## 2. Regression evidence

- Post-corrective full unit suite: **10,136 passed, 12 skipped, 0 failed** (CD5).
- Combined WS-4 conformance run: **130/130** (CD3).
- XM8 lockdown reports the three attributed drift families above; **no unattributed drift exists**.

## 3. Proposed manifest change

Re-pin three rows to the final on-disk digests in §1 (F2, F3, F4), keeping the F3 corrective chain and F4's two authorised chains recorded as attribution metadata in the freeze ledger. No other digest change is proposed; no excluded surface enters the freeze.

## 4. Remaining drift

None beyond the attributed population above. Pre-existing M-1 batch/integration failures are test-ownership matters, not manifest drift.

## 5. Executor posture

Per disposition §9 and Addendum WS4-D §4, the Executor has **not** executed the re-freeze and **not** modified the manifest. Following the WS-1 precedent (`AUTHORITY-CHORAIS-MVP-ER-01-WS1-XM8-CONSOLIDATED-REFREEZE-01`), the Authority would issue a separate consolidated re-freeze act; preconditions (digest recomputation, no unattributed drift, acceptable regression) are met as of this report.
