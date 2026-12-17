# WS5-B Consolidated XM8 Re-freeze Request — DRAFT FOR AUTHORITY ACT

**Commission**: AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CLOSURE-READINESS-AND-ACCEPTANCE-CHECKLIST-01, §9
**Addendum**: WS5-B-CL-01, §9
**Predecessor**: WS5-A re-freeze (accepted, `WS5A-XM8-REFREEZE-EXECUTION-RECORD-01.md`)
**Executor**: Zed. **Authority**: figurativelycthulhu. **Date**: 2026-12-16.
**Classification**: PREPARATION ONLY — no manifest modification performed; execution requires a separate Authority act.

**EXECUTED (additive addendum, 2026-12-16):** The Authority issued AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CONSOLIDATED-REFREEZE-01 and the re-freeze was executed exactly as proposed in §2/§4 — three digest re-pins, membership 398, no other manifest change. Resulting manifest digest `73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255`. All ten post-execution gates XM8-B01..B10 PASS (lockdown fully green: 3 passed / 404 subtests / 0 failed; chord sanity 155/155). Full evidence: `.fugue/state/CHORAIS-MVP-ER/WS5B-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01.md`; ledger discharge: Addendum 4 of `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5B-PARALLEL-PERSONA-01.md`. §1–§13 below are preserved as the request-of-record.

## 1. Request

The Executor requests Authority approval of a consolidated WS5-B XM8 re-freeze comprising exactly
three digest re-pins and zero membership changes, replacing the interim drift-ledger posture
(`.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5B-PARALLEL-PERSONA-01.md`, rows 1–3) with a
fully green zero-drift manifest at the WS5-B closure baseline.

## 2. Independently reverified digests (this session, 2026-12-16)

All three digests below were recomputed via `shasum -a 256` at the final WS5-B closure baseline
(HEAD `9e6bdbb7` + uncommitted P2/P3/P4 work) and cross-checked against the interim drift ledger
and the P3/P4 Authority-accepted digest transitions. All MATCH.

| # | File | Pinned (current manifest) | Proposed re-pin (current) |
|---|---|---|---|
| 1 | `chord/ir/effective_builder.py` | `81ea7c10a27daf804c620b8eeec12969c263c861c2ed979d1c823286fd8c1700` | `67c8a4d7da09e4211d3c55a0e2684d2bbbc070ed165e492f13b525ccb80ec1f0` |
| 2 | `chorais/runtime/stage_executor.py` | `d9390b09b800cff43a8c59a77a20edeb47659011e10eba454cc7228417da73eb` | `64f047e62865aea51a45a2893e8ede42516aca97e725776c486ec4f4bcd54655` |
| 3 | `chorais/runtime/runtime_loop.py` | `0b4dacd9c5dfb838912c0a93983b388ef34ebaf863510b0147970870ada10ea7` | `f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc` |

## 3. Preservation population — unchanged members (verified this session)

| File | Manifest pin | Current | Status |
|---|---|---|---|
| `chord/bootstrap/run_chord.py` | `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555` | MATCH | PROTECTED, unchanged |
| `chorais/runtime/persona_executor.py` | `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` | MATCH | PROTECTED, unchanged |
| `chorais/runtime/context_builder.py` | `ca1725124b239ae77cf7134affc2356e5b41badcef46b79b7b1c0f684549f068` | MATCH | PROTECTED, unchanged |
| `chorais/scena/ast.py` | `3363393ab7cf421f7e437513acaabb4132d0dfd94bf093348d99b3e4a46f104b` | MATCH | VERIFICATION-ONLY, unchanged |
| `chord/ir/builder.py` | `ec025cb090c2f321860916997fa0a7f310c9b85dd607de1c3c2ef8bb4cbf4927` | MATCH | VERIFICATION-ONLY, unchanged |
| `chorais/runtime/parallel_coordinator.py` | NOT PINNED | `59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f` | PROTECTED, unchanged since WS5-B0 |

## 4. Proposed manifest diff

- `tests/fixtures/mvp/lockdown_manifest.json` `files` map: exactly the three §2 rows re-pinned.
- Membership: **398 → 398** (no membership change proposed).
- Locked-surface versions: unchanged.
- Expected resulting manifest state: fully green XM8 lockdown (zero subtest failures), matching
  the accepted WS5-A re-freeze posture.

## 5. Authorising provisions for each drift row

| Row | Authorising provision | Purpose (verbatim from ledger) |
|---|---|---|
| 1 | Disposition §3.2 surface 1 (AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CERTIFIED-SURFACE-AND-IMPLEMENTATION-DIRECTION-01) | Level-I persona-row carriage (PA-21 exclusion removal; loudness retained for unsupported kinds and zero/multi matches) |
| 2 | Disposition §3.2 surface 2 | Level-I persona-row participant dispatch through the accepted WS5-A persona pathway; PP-16 Outcome B field-level projection in `_ws3b_resolve_join_reference` (P3 disposition §7) |
| 3 | Disposition §3.2 surface 3 | Level-S flush-locus join-result recording via the EXISTING `_ws3b_record_join_results` contract (delegation-aware recorder resolution); Level-S refusal classification via existing `metadata.admission_code` evidence (P3 disposition §4.2/§4.3) |

## 6. Integrity verification at the proposed baseline

| Check | Result |
|---|---|
| Manifest digest (current, unmodified) | `761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab` — MATCH accepted baseline |
| XM8 lockdown | 3 failed (subtest-level) / 3 passed / 401 subtests passed — the ONLY subtest failures are exactly ledger rows 1–3 with the §2 digests; zero unexplained drift |
| Full unit regression | 10,630 passed / 12 skipped / 0 failed / 351 subtests passed |
| Chord sanity | 155/155 |

## 7. Authority action requested

Execute the three-row re-pin under a separate Authority act (proposed identifier:
`AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CONSOLIDATED-REFREEZE-01`). Upon execution the Executor will
record the resulting manifest digest, close ledger rows 1–3 as RE-PINNED, and verify a fully
green lockdown.

**The manifest has NOT been modified by the Executor. No re-freeze is self-executed.**
