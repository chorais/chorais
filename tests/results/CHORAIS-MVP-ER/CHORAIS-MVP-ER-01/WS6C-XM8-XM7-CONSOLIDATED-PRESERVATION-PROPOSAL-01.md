# WS6C XM8/XM7 Consolidated Preservation Proposal

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 §16 (XM8 preservation — proposal only, no re-freeze authority) and §19 WS6C-I-D12. Checklist: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-M7-LIVE-ACCEPTANCE-REGRESSION-AND-PRESERVATION-CHECKLIST-01 §7 (XM8 plan), §8 (XM7 proposal), §9 (combined return), §10 (classifications). **This document PROPOSES; it executes nothing.** The XM8 manifest and the XM7 golden fixture are UNTOUCHED and remain so until separate Authority approval.

## 1. Starting XM8 digest (complete SHA-256)

`7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081`
Manifest: `tests/fixtures/mvp/lockdown_manifest.json`. Independently recomputed at M7 completion AND again post-M7-FIX: byte-identical, ZERO manifest drift.

## 2. XM8 membership — starting and proposed

- **Starting:** 399 (X.M.8 LOCKED).
- **Proposed:** **399 — UNCHANGED.** No new runtime surface enters the pinned set as a result of WS6-C implementation (all M1..M6 behavioural changes were made within existing pinned surfaces). Consistent with the WS-4 re-freeze precedent, membership extension is a separate Authority determination; candidate additions the Authority MAY separately direct (none self-executed):
  - `chord/conformance/dispositions.py` `e1b1de863a4c3d38018e67ae9a0132c3b95cc47a4116e402b5da48a5c5c3dd6e` (WS-1 conformance register; currently unpinned)
  - WS6-C milestone test files: `tests/unit/test_ws6c_member_resolution_table.py` `78638de4…`, `tests/unit/test_ws6c_alias_binding.py` `6459e89c…`, `tests/unit/test_ws6c_r28_multiple_outputs.py` `353bb5b5…`, `tests/unit/test_ws6c_governed_agreement.py` `0b9a6a01…`, `tests/unit/test_ws6c_emr_collective_replay.py` `97f32e98…`
  - `tests/fixtures/cluster/ws6c_cluster_live.chord` `87c14df565196566bb28e74da49b12af0f002314bdcfbe00e09fc6b4e2698c87` (M7 live fixture)
- If the Authority directs no additions, membership remains 399 and these files remain tracked through the interim ledger and the eventual WS6-C preservation record.

## 3. Pinned-file changes — complete before/after digests

All ten changed pinned surfaces, independently recomputed at M7 completion and post-M7-FIX correction. Every after-digest is the current working-tree state; every before-digest is the original X.M.8 baseline value from the lockdown manifest.

| # | Pinned surface | Before (X.M.8 baseline) | After (current) | Ledger | Classification |
|---|---|---|---|---|---|
| 1 | `chord/ir/types.py` | `1bf012689caee1b6d512c99f016376f7469e3fbc376faed38e6d5569163c81a9` | `435d1825792e56b8f5b25ac45df921cc9c9b59fb4d0e016fd02709bb8fbb6d74` | M2-1 | AUTHORISED BEHAVIOURAL DRIFT |
| 2 | `chord/ir/effective_builder.py` | `30c55efed51c56656092f14058e3c4f7d4e8b316e2eb5fe9334ae535a6f48209` | `65b7096ed064a3fe18070f74bacb1a1289cf4fbc48bbb14dd200e64b915f4c81` | M2-2 / M3-2 | AUTHORISED BEHAVIOURAL DRIFT |
| 3 | `chord/ir/builder.py` | `ec025cb090c2f321860916997fa0a7f310c9b85dd607de1c3c2ef8bb4cbf4927` | `d24664f5260527adbebae7ed5c818f4eb194f40e7c898cfcc5caad8a1c901e09` | M1-7..M1-10 | AUTHORISED BEHAVIOURAL DRIFT |
| 4 | `chord/ir/validator.py` | `d892b2cc740f8882910acefaa135a20144f460775d8d2d24243b422575365ecb` | `d5e538889707479ebd88fb713ff0e72142e729352df1b409f34dd7154ba37506` | M1-7..M1-10 | AUTHORISED BEHAVIOURAL DRIFT |
| 5 | `chord/parser/ast.py` | `33b2fe43a95f4a262eedbd02e3eb70ee15310566539da2252b822e95993e224b` | `408d6a907b1b0a393eb934371cc4608a872c2516a83c78d2818604480efc60f5` | M1-7..M1-10 | AUTHORISED BEHAVIOURAL DRIFT |
| 6 | `chord/parser/generated/ChordParser.py` | `dbaaa60f3ec61bcce4f8f73f903dd7206a78b15d084cbf8300e8adfb82513419` | `720f11771d061b3709317ccd43bcc3e00ab9fb8a6eb1c1f04beb5a1e1bbaae21` | M1-7..M1-10 | AUTHORISED TEST/GENERATION DRIFT (regenerated from the approved grammar per §4.1) |
| 7 | `chorais/runtime/stage_executor.py` | `905321e178ba7891c64b5bf5b7057507df9987f9f6059f0921f2264efea4d844` | `765b3518ce15408097451f59fc0c5fb3b372b589993574b451221ec6c33587c6` | M3-1 / M4-1 / M6-1 | AUTHORISED BEHAVIOURAL DRIFT |
| 8 | `chorais/runtime/replay_contract.py` | `cf42c3856e2bcea32637cbb7c75f2e4bc06d069523d95ff8edada69c71d2332d` | `6ae005a01321a6a42b212925323b72e3db009db979a398f3c9690bb1118c7c9e` | M5-2..M5-4 | AUTHORISED BEHAVIOURAL DRIFT |
| 9 | `chorais/runtime/replay_harness.py` | `21e5a3afdabd95c6790bd0dad678463ec7b85f0a5b87c00a2006ba534d399d05` | `a73b397d4ecd5404cd9e647a100840ba312390d7b17bace1e1d9cc5ec8838a46` | M5-2..M5-4 | AUTHORISED BEHAVIOURAL DRIFT |
| 10 | `chorais/runtime/persona_executor.py` | `ad752a54302e23c30cfe50288b17a76637cd84051501b6fedffdbf1e0f1b1277` | `12490bbe2b26517602e197556e3032fcd964138551715b94de3e9205f74be5c7` | M7F-1 | AUTHORISED BEHAVIOURAL DRIFT (narrow certified-surface exception, corrective disposition §3; WS5-C multiple-output array native representation; single-output behaviour byte-identical) |

Also ledgered as AUTHORISED TEST/GENERATION DRIFT (test-pin updates and new test files, M1-1..M1-6, M2-3, M4 ledger, M5 ledger, M6-2/M6-3, M7-1..M7-3, M7F-2/M7F-3): the WS-3 corpus test-pin updates from parser regeneration; new WS6-C test suites; `tests/fixtures/cluster/ws6c_cluster_live.chord`; the M7 evidence runner; the `chord/conformance/dispositions.py` WS-1 register entry; the M7-FIX gate suite and probe/runner evidence tooling. Full detail: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS6C-IMPLEMENTATION-01.md` §M1..§M7-FIX.

**Excluded/preserved surfaces verified byte-identical post-M7-FIX (no change proposed):** `chorais/runtime/structured_consumption.py` `2e010eb1…`, `chorais/runtime/parallel_coordinator.py` `59cb23b7ad34…`, `cognition/consensus/engine.py` `e0ce4ec9…` (UNWIRED), `chord/bootstrap/assembly_lowering.py` `26187b5d…`, `chorais/scena/ast.py` `3363393a…`, `chord/parser/generated/ChordLexer.py` `cfc9c0c6…`, `chorais/runtime/accepted_output_journal.py` `d3f6394adc89530bc991815216a1a3ccbedd5a546a38c7d0a40c451a84bdebe2` (not XM8-pinned; M5 ledgered), `chorais/runtime/stage_executor.py` `765b3518…` (unchanged by the correction). Grammar source `chord/grammar/Chord.g4` `8d3d3ea3` and `spec/chord.ebnf` `233d4220` unchanged since M1.

## 4. Interim ledger — M1..M7 reconciliation

Ledger: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS6C-IMPLEMENTATION-01.md`. Sections M1..M7 complete; every entry carries original digest, resulting digest, authorising instrument, milestone attribution and change description.

| Milestone | Entries | Summary |
|---|---|---|
| M1 | M1-1..M1-10 | alias grammar (Chord.g4, ebnf), parser regeneration, AST/IR alias carriage, builder/validator propagation, 4 WS-3 corpus test-pin updates |
| M2 | M2-1..M2-3 | PPRST in `chord/ir/types.py` + `effective_builder.py`; new PPRST test suite |
| M3 | M3-1, M3-2 | alias-keyed runtime view + indexed binding in `stage_executor.py`; effective_builder alias-rebuild correction; new alias-binding test suite |
| M4 | M4-1..M4-4 | R-28 runtime-local Option R in `stage_executor.py`; new R-28 test suite + WS6-B compatibility suite |
| M5 | M5-1..M5-6 | EMR per-document identity: `replay_contract.py`, `replay_harness.py`, `accepted_output_journal.py` (unpinned), `stage_executor.py` integration; new collective-replay test suite; EMJ-W12 test-pin update |
| M6 | M6-1..M6-3 | governed agreement in `stage_executor.py`; new agreement test suite; test-side order-dependency fix |
| M7 | M7-1..M7-3 | live fixture; evidence runner; WS-1 disposition register entry (`stage_ir.member_resolution_table`, final-regression remediation) |
| M7-FIX | M7F-1..M7F-3 | WS5-C native-format correction (Option A, corrective disposition §3): `persona_executor.py` array-representation exception; FIX-C01..C10 gate suite (23 tests); probe + corrected live runner evidence tooling (batch 1 19/20 preserved — A18 runner defect; batch 2 20/20 PASS) |

Post-M7-FIX XM8 lockdown re-run: exactly 10 pinned-surface discrepancies — the 9 post-M6/M7 ledger-attributed surfaces plus `chorais/runtime/persona_executor.py` (M7F-1) — all matched to the ledger entries above; zero unexplained drift.

## 5. Unpinned changes — explicit inventory

| Change | Digest/state | Classification |
|---|---|---|
| `chorais/runtime/accepted_output_journal.py` | `d3f6394a…` (M5 ledgered; not XM8-pinned) | AUTHORISED BEHAVIOURAL DRIFT |
| `tests/unit/test_ws6c_m7_fix_native_format_correction.py` | `9b8f031e…` (new, M7F-2) | AUTHORISED TEST/GENERATION DRIFT |
| `WS6C-M7-FIX-PROBE-01.py` + probe output; `WS6C-M7-FIX-LIVE-RUNNER-01.py` + batch-1 (preserved) and batch-2 output logs; corrective-disposition verbatim copy | evidence artefacts, M7F-3 | AUTHORISED TEST/GENERATION DRIFT (evidence tooling) |
| `chord/conformance/dispositions.py` | `e1b1de86…` (M7-3 register entry) | AUTHORISED BEHAVIOURAL DRIFT (conformance register, mirrors WS-4 precedent) |
| `tests/fixtures/cluster/ws6c_cluster_live.chord` | `87c14df5…` (new, M7-1) | AUTHORISED TEST/GENERATION DRIFT |
| `WS6C-M7-LIVE-RUNNER-01.py` + batch-1..5 output logs | evidence artefacts, M7-2 | AUTHORISED TEST/GENERATION DRIFT (evidence tooling) |
| WS6-C test suites (5 files) + WS-3 corpus test-pin updates | M1..M6 ledgered | AUTHORISED TEST/GENERATION DRIFT |

## 6. XM7 affected fixture (exact identity)

`tests/fixtures/mvp/golden_artifact_fingerprints.json` → the `simple` golden fixture entry → field `effective_ir.fingerprint`.
Failing test: `tests/mvp/test_xm7_full_system_validation.py::TestXM7GoldenFixtures::test_mvp_golden_fingerprints_match`.

## 7. XM7 fingerprints (complete pinned and actual)

- **Pinned:** `172e202dc751aae42367b3443969375b9d02c55dd71b46042a47f3f7b9aea83b`
- **Actual (recomputed at M7 completion):** `bf5ae09695b9e04babe85588e01bdd641da3e65941a176eded70d7f4fa5d6a68`
- The fingerprint is `digest(pipeline["effective_ir"])` over the full canonical Effective IR of the simple fixture.

## 8. XM7 causal attribution (authorised source changes)

The delta arises SOLELY from the M2/M3 authorised `chord/ir/effective_builder.py` changes (ledger M2-2 / M3-2): PPRST construction (`ws6c-member-registry:1.0`) and authored-alias carriage are now part of the serialised Effective IR, which the XM7 fingerprint digests. M7 and the M7-FIX correction modified no Effective-IR-producing surface (verified: `effective_builder.py`, `types.py`, `builder.py`, `validator.py`, parser surfaces all byte-identical post-M6/M7/M7-FIX). The discrepancy went unobserved because tests/mvp has not been in milestone batteries since M1's full-suite run. Semantic validity of the resulting Effective IR is evidenced by the green complete unit suite (10,923 passed), the PPRST conformance suites (M2, 17 tests; M3, 21 tests), and chord-sanity 175/175. All other XM7 artifact fingerprints (canonical_scena, runtime_context, executable_plan, runtime_result, x8/admission reports) are UNCHANGED — verified by a programmatic comparison of the entire golden fixture (exactly one differing field).

## 9. Proposed diffs (XM8 and XM7 separately)

- **XM8 proposed re-pin schedule (10 entries):** for each row of §3 (including row 10, `chorais/runtime/persona_executor.py`), replace the pinned digest in `tests/fixtures/mvp/lockdown_manifest.json` with the current after-digest. No entry removals; membership 399 unchanged unless the Authority separately directs §2 additions. Manifest SHA-256 will change as a result of the re-pin (expected; the new manifest digest will be recorded in the re-freeze execution record, precedent WS4-XM8-REFREEZE-EXECUTION-RECORD-01.md).
- **XM7 proposed diff (1 entry):** in `tests/fixtures/mvp/golden_artifact_fingerprints.json`, update the `simple` fixture's `effective_ir.fingerprint` from `172e202dc751aae42367b3443969375b9d02c55dd71b46042a47f3f7b9aea83b` to `bf5ae09695b9e04babe85588e01bdd641da3e65941a176eded70d7f4fa5d6a68`. Single-line change; no other fixture value touched.
- **No diff is executed by this proposal.** Both re-pins await separate Authority approval.

## 10. Regression status (final)

- Targeted pop 1 (WS6C M1–M6 + WS6A/B + WS5A/B/C + WS3A–D + WS4 + EMR): 556 passed / 14 subtests, 0 failed.
- Targeted pop 2 (tests/chord + tests/scena + effective-IR + chord-sanity-negative + cluster/chorus governance): 1263 passed / 10 subtests, 0 failed.
- Targeted pop 3 (tests/mvp/cli + tests/mvp/scena + XM8 lockdown + e2e): 129 passed / 396 subtests; 9 failed — ALL preservation-related (the 9 ledger-attributed pinned-surface subfailures this proposal resolves).
- Chord sanity: 175/175 PASS.
- Complete unit suite (tests/unit): **10,923 passed / 12 skipped / 351 subtests — GREEN** (after the M7-3 WS-1 disposition remediation; checklist §6.2 failure policy applied); **rerun post-M7-FIX against the corrected behavioural baseline: 10,946 passed / 12 skipped / 351 subtests — GREEN** (corrective disposition §6; 10,923 + 23 FIX tests). Post-M7-FIX targeted: FIX gate suite 23/23; runtime/binding/WS3/WS4/WS5/WS6/EMR battery 768 passed / 50 subtests, 0 failed; chord sanity 175/175 PASS.
- The 10 XM8 lockdown subfailures and the 1 XM7 fingerprint failure are EXPECTED under the current (un-refreshed) baseline and will clear upon the Authority-approved re-pins.

## 11. Unexplained drift

**ZERO.** Every discrepancy observed at M7 completion and post-M7-FIX (10 XM8 pinned-surface + 1 XM7 golden-fingerprint) is attributed to authorised milestone/correction changes recorded in the interim ledger. No unexplained drift exists.

## 12. Authority request (separate re-freeze/re-pin permission)

Zed requests that the Authority separately determine and, if approved, direct:

1. **XM8 re-freeze:** approval of the 10-entry re-pin schedule (§3/§9, including row 10 `chorais/runtime/persona_executor.py` per the corrective disposition) with membership 399 unchanged, and optionally the §2 candidate additions (separate determination).
2. **XM7 re-pin:** approval of the single-field golden-fingerprint correction (§6–§9).

Upon direction, execution will follow the established re-freeze execution-record precedent (recompute → reconcile → re-pin → lockdown verification → verbatim execution record), with post-freeze lockdown expected fully green (3 passed, 403 subtests) and XM7 golden matching (all fingerprints).

**Classifications summary:** every proposed change is AUTHORISED BEHAVIOURAL DRIFT (6 pinned behavioural surfaces + accepted_output_journal + dispositions register), AUTHORISED TEST/GENERATION DRIFT (parser regeneration, test pins, fixtures, evidence tooling) or PROPOSED BASELINE UPDATE (the XM8 re-pin schedule and the XM7 golden-fingerprint correction). UNEXPLAINED DRIFT: none.
