# WS6C-PRESERVATION-PACKAGE-D01-D07-01.md

**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Phase:** WS6-C
**Instruments:** AUTHORITY-CHORAIS-MVP-ER-01-WS6C-XM8-XM7-CONSOLIDATED-PRESERVATION-AUTHORITY-01 + AUTHORITY-CHORAIS-MVP-ER-01-WS6C-PRESERVATION-CORRECTIVE-DISPOSITION-01 (Option A)
**Executor:** Zed · **Date:** 2026-12-17 · **Repository HEAD:** `6217047b1753cb224bf1e887cace9e41903f4dbe` (unchanged; no commits; no remote push)

---

## PRES-D01: Pre-Preservation Verification Record

### Starting baseline (verified before any edit)

| Item | Value | Verification |
|---|---|---|
| XM8 manifest | `tests/fixtures/mvp/lockdown_manifest.json` | SHA-256 `7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081` |
| Membership | 399 | `files` dict count; status `locked`; version X.M.8 |
| Repository HEAD | `6217047b…` | `git rev-parse`; working tree 247 dirty entries, uncommitted |

### PRES-C01..C12 checklist — 12/12 PASS

| Gate | Requirement | Result |
|---|---|---|
| PRES-C01 | Instrument 1 recorded and R-28 closure completed | PASS — acceptance instrument and register/FCQR addenda recorded before this cycle |
| PRES-C02 | Repository HEAD and working-tree state recorded | PASS |
| PRES-C03 | Starting XM8 manifest digest verified | PASS |
| PRES-C04 | Starting membership verified as 399 | PASS |
| PRES-C05 | All ten re-pin targets independently identified | PASS |
| PRES-C06 | Complete original and resulting digests verified | PASS — 10/10: each recomputed working-tree digest equalled the proposal after-digest; each manifest value equalled the proposal before-digest |
| PRES-C07 | Interim M1..M7-FIX ledger fully reconciled | PASS — all rows map to ledger entries M1-6..M1-10, M2-1, M2-2/M3-2 (incl. M4-era digest correction), M3-1, M4-1, M5-2, M5-3, M5-4, M6-1, M7F-1 |
| PRES-C08 | Zero unexplained drift | PASS — hygiene recomputation of nine excluded/stable surfaces byte-identical (structured_consumption `2e010eb1…`, parallel_coordinator `59cb23b7…`, consensus engine `e0ce4ec9…` UNWIRED, assembly_lowering `26187b5d…`, scena/ast `3363393a…`, ChordLexer `cfc9c0c6…`, Chord.g4 `8d3d3ea3…`, chord.ebnf `233d4220…`, accepted_output_journal `d3f6394a…`) |
| PRES-C09 | XM7 exact fixture and fingerprint verified | PASS — fixture has 8 fingerprints; EXACTLY ONE mismatch: `effective_ir` pinned `172e202dc751aae42367b3443969375b9d02c55dd71b46042a47f3f7b9aea83b` vs independently recomputed actual `bf5ae09695b9e04babe85588e01bdd641da3e65941a176eded70d7f4fa5d6a68` (via the test's own `_project_artifacts` derivation) |
| PRES-C10 | XM7 causal attribution confirmed | PASS — authorised M2/M3 `chord/ir/effective_builder.py` PPRST/alias-carriage changes; all seven other fingerprints unchanged |
| PRES-C11 | No unrelated preservation changes required | PASS (the eleventh-pin necessity was discovered during validation and handled via the corrective disposition) |
| PRES-C12 | Recoverable pre-edit snapshots prepared | PASS — `.fugue/state/CHORAIS-MVP-ER/WS6C-XM8-REFREEZE-PRE-EDIT-MANIFEST-COPY-01.json` (`7d4c4093…` digest-verified), `WS6C-XM7-PRE-EDIT-GOLDEN-FIXTURE-COPY-01.json` (`9f26bc989…`), and pre-eleventh-pin `WS6C-XM8-REFREEZE-PRE-SECOND-EDIT-MANIFEST-COPY-01.json` (`1109d3df…`) |

### Corrective-disposition conditions (Option A §2) — 7/7 PASS before the eleventh edit

| Condition | Result |
|---|---|
| Resulting golden-fixture SHA-256 independently recomputed (complete) | PASS — `77b577ef94c10618543ae875ba038d4854fe2c5e7f13ef626f105d1df483bf7d` |
| Existing manifest entry matches expected original digest | PASS — `9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f` |
| Golden fixture differs ONLY by the authorised XM7 fingerprint line | PASS — 1-line diff vs pre-edit snapshot (`172e202d…` → `bf5ae096…`) |
| No additional golden fields changed | PASS |
| Manifest contains exactly ONE explained discrepancy | PASS — XM8 lockdown re-run: exactly one subfailure (golden-fixture pin), all other subtests passing |
| Current manifest snapshot preserved | PASS — `1109d3df…` |
| Additional authorisation recorded in the preservation ledger | PASS — §PRES section in `INTERIM-XM8-DRIFT-LEDGER-WS6C-IMPLEMENTATION-01.md` |

## PRES-D02: Eleven-Entry XM8 Re-pin Execution Report

Both edits were targeted per-line replacements keyed on `path + before-digest`; no JSON round-trip; historical `rebaseline` records (including their `"to"` digests) untouched throughout.

| # | Path | Before (complete) | After (complete) | Ledger basis |
|---|---|---|---|---|
| 1 | `chord/parser/generated/ChordParser.py` | `dbaaa60f3ec61bcce4f8f73f903dd7206a78b15d084cbf8300e8adfb82513419` | `720f11771d061b3709317ccd43bcc3e00ab9fb8a6eb1c1f04beb5a1e1bbaae21` | M1-6 |
| 2 | `chord/parser/ast.py` | `33b2fe43a95f4a262eedbd02e3eb70ee15310566539da2252b822e95993e224b` | `408d6a907b1b0a393eb934371cc4608a872c2516a83c78d2818604480efc60f5` | M1-7 |
| 3 | `chord/ir/builder.py` | `ec025cb090c2f321860916997fa0a7f310c9b85dd607de1c3c2ef8bb4cbf4927` | `d24664f5260527adbebae7ed5c818f4eb194f40e7c898cfcc5caad8a1c901e09` | M1-9 |
| 4 | `chord/ir/validator.py` | `d892b2cc740f8882910acefaa135a20144f460775d8d2d24243b422575365ecb` | `d5e538889707479ebd88fb713ff0e72142e729352df1b409f34dd7154ba37506` | M1-10 |
| 5 | `chord/ir/types.py` | `1bf012689caee1b6d512c99f016376f7469e3fbc376faed38e6d5569163c81a9` | `435d1825792e56b8f5b25ac45df921cc9c9b59fb4d0e016fd02709bb8fbb6d74` | M1-8 + M2-1 |
| 6 | `chord/ir/effective_builder.py` | `30c55efed51c56656092f14058e3c4f7d4e8b316e2eb5fe9334ae535a6f48209` | `65b7096ed064a3fe18070f74bacb1a1289cf4fbc48bbb14dd200e64b915f4c81` | M2-2 + M3-2 (M4-era digest correction) |
| 7 | `chorais/runtime/stage_executor.py` | `905321e178ba7891c64b5bf5b7057507df9987f9f6059f0921f2264efea4d844` | `765b3518ce15408097451f59fc0c5fb3b372b589993574b451221ec6c33587c6` | M3-1 + M4-1 + M5-4 + M6-1 |
| 8 | `chorais/runtime/replay_contract.py` | `cf42c3856e2bcea32637cbb7c75f2e4bc06d069523d95ff8edada69c71d2332d` | `6ae005a01321a6a42b212925323b72e3db009db979a398f3c9690bb1118c7c9e` | M5-2 |
| 9 | `chorais/runtime/replay_harness.py` | `21e5a3afdabd95c6790bd0dad678463ec7b85f0a5b87c00a2006ba534d399d05` | `a73b397d4ecd5404cd9e647a100840ba312390d7b17bace1e1d9cc5ec8838a46` | M5-3 |
| 10 | `chorais/runtime/persona_executor.py` | `ad752a54302e23c30cfe50288b17a76637cd84051501b6fedffdbf1e0f1b1277` | `12490bbe2b26517602e197556e3032fcd964138551715b94de3e9205f74be5c7` | M7F-1 |
| 11 | `tests/fixtures/mvp/golden_artifact_fingerprints.json` | `9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f` | `77b577ef94c10618543ae875ba038d4854fe2c5e7f13ef626f105d1df483bf7d` | Corrective disposition Option A (necessity: the file is XM8-pinned and the authorised XM7 edit changed its digest) |

Re-pins 1–10: diff vs pre-edit snapshot = exactly ten changed lines (all in `files`). Re-pin 11: diff vs pre-second-edit snapshot = exactly one changed line (manifest L328). Intermediate manifest digest after pins 1–10: `1109d3dfa0d32a12638ea85dbd369e0a35ab9fd6f39b45816daedfee59c99d6a`.

## PRES-D03: XM7 Single-Field Correction Report

- File: `tests/fixtures/mvp/golden_artifact_fingerprints.json`
- Field: `effective_ir.fingerprint`
- Edit: `172e202dc751aae42367b3443969375b9d02c55dd71b46042a47f3f7b9aea83b` → `bf5ae09695b9e04babe85588e01bdd641da3e65941a176eded70d7f4fa5d6a68`
- Diff vs pre-edit snapshot: exactly ONE changed line (L26); no other golden field, fixture content or test assertion changed
- Resulting fixture SHA-256: `77b577ef94c10618543ae875ba038d4854fe2c5e7f13ef626f105d1df483bf7d`
- Causal attribution: authorised M2/M3 `chord/ir/effective_builder.py` changes (PPRST construction and alias carriage became part of serialised Effective IR); independently verified as the only differing golden fingerprint via the test's `_project_artifacts` derivation
- Resulting manifest pin for this fixture updated to the resulting digest as re-pin #11 (corrective disposition)

## PRES-D04: Final XM8 Manifest and Digest

| Item | Value |
|---|---|
| Final manifest SHA-256 | **`88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`** |
| Membership | 399 (UNCHANGED) |
| Status / version | `locked` / X.M.8 (UNCHANGED) |
| Changed members | 11 existing-member digest values only |
| New members | ZERO |
| Historical `rebaseline` records | UNCHANGED |
| Pre-edit snapshots preserved | `7d4c4093…` (original), `1109d3df…` (post-ten-pins) |

## PRES-D05: XM8/XM7 Validation Evidence

| Gate | Required | Result |
|---|---|---|
| XM8 lockdown (`tests/mvp/test_xm8_lockdown.py`) | FULLY GREEN | **18 passed, 417 subtests — ZERO subfailures** |
| XM7 golden validation (`tests/mvp/test_xm7_full_system_validation.py`) | GREEN | **15 passed, 12 subtests** (previously failing fingerprint test now passes) |
| Manifest integrity companion (`tests/unit/test_release_manifest_x31.py`) | GREEN | **50 passed** |
| Chord sanity (`.venv/bin/python scripts/chord-sanity tests`) | GREEN | **175/175 PASS, 0 errors** |
| Manifest membership | 399 | PASS |
| Unexplained drift | ZERO | PASS — every changed pin ledger-attributed; hygiene surfaces byte-identical |
| Preservation diff | Exactly eleven re-pins | PASS — 10 + 1, verified line-by-line against snapshots |
| Golden correction | Exactly one field | PASS |
| Historical evidence | UNCHANGED | PASS — rebaseline records, milestone evidence and prior determinations untouched |
| Full unit suite | NOT REQUIRED | NOT RUN — instrument §6 and corrective disposition §4 forbid a rerun solely for preservation-only edits; accepted baseline remains 10,946/12/351 |

## PRES-D06: Interim Ledger Closure

`​.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS6C-IMPLEMENTATION-01.md` — §PRES section appended recording: instruments, pre-checklist results, the ten-pin execution, the S1 stop-and-return, the Option-A authorisation with its seven pre-conditions, the eleventh re-pin, and final validation. **Ledger status: CLOSED — all M1..M7-FIX interim drift entries reconciled into the eleven-entry re-pin population; zero unexplained drift remains; no open ledger items.**

## PRES-D07: Final WS6-C Preservation Recommendation

**PRESERVATION: COMPLETE AND GREEN — READY FOR FORMAL WS6-C CLOSURE.**

The three-step closure sequence stands at:

1. ✅ **Implementation acceptance** — AUTHORITY-CHORAIS-MVP-ER-01-WS6C-IMPLEMENTATION-ACCEPTANCE-AND-R28-CLOSURE-01 (R-28 formally closed).
2. ✅ **Consolidated preservation** — this package: eleven XM8 re-pins + one XM7 golden correction, all validation gates green, ledger closed, membership 399.
3. ⏳ **Formal WS6-C closure** — AUTHORITY-RESERVED. Recommended closure act: record formal WS6-C closure; expire pause #1's narrow WS6-C exception; preserve R-17/R-27/R-29/R-30 as OPEN and qualifications Q1–Q5 (durable restart; gemma4:12b vs "default" attribution with R-29/R-30; post-materialisation cardinality enforcement; bounded truthiness dissent; — preservation now EXECUTED so Q5 is discharged); confirm consensus engine unwired; prepare WS6-D successor readiness. WS6-D remains COMMITTED, UNOPENED until its institutional and advanced collective-intelligence scope is separately approved.

No remote push. No historical record rewritten. All recordings additive.
