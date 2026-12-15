# WS3-B D9 — Regression and Interim XM8 Ledger Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01
Date: 2026-12-14
Gate WS3-B8.

## Regression results

| Population | Command | Result |
|---|---|---|
| WS3-B component conformance (C8B + NB + governance + replay + stage identity) | `pytest tests/unit/test_ws3b_join_result_binding.py` | PASS |
| SP-B end-to-end (independent subprocess) | `pytest tests/unit/test_ws3b_system_probe_sp_b.py` | 5/5 PASS |
| FB fixture corpus conformance | `pytest tests/unit/test_ws3b_fixture_corpus_fb.py` | 10 passed, 4 subtests |
| WS3-B full gate batch (WS3-B + WS3-A + FA + FB + SP-B) | combined `-q` run | **85 passed, 12 subtests** |
| WS-4 parallelism / probe conformance / families / SP-A | `tests/unit` WS-4 + WS3-A populations | 24 + 138 PASS (reported earlier this session) |
| Full canonical unit baseline | `pytest tests/unit -q` | **10,351 passed, 12 skipped, 0 failed** (accepted WS3-B population 10,341 + 10 FB-AC; accepted WS3-A baseline 10,307 + 29 WS3-B component + 5 SP-B + 14 FA = 10,341 — exact accounting, zero regressions) |
| Chord sanity corpus | `scripts/chord-sanity-all` (cross-checked `scripts/chord-sanity tests`) | **118/118** (114 + 4 fixtures) |

### Out-of-baseline instruments (not gates, disclosed)

`chord-test-all` (with `FASTLANE_SLA_SEC=4`) was run at Authority direction:
37 failed / 9 timeout / 1 error, all triaged as pre-existing on pristine HEAD
(verified by `git stash push`/`pop` — identical failures) or 30 s per-file
timeout artifacts of legitimately slow conformance files. `freezegun` was
installed and `tests/cognition/test_execution_wrapper.py` → 13 passed. The
canonical gate instrument remains `pytest tests/unit -q`.

## Interim XM8 preservation

| Item | Value |
|---|---|
| Lockdown | `pytest tests/mvp/test_xm8_lockdown.py -q` → 13 failed / 3 passed / 390 subtests |
| Reconciliation | All 13 subfailures reconcile **by exact path** to ledger Rows 1–13: Rows 1–9 (WS-3 transition populations), Row 10 (`stage_executor.py`, WS3-A + WS3-B extension), Row 11 (`runtime_classes.py`), Row 12 (`run_chord.py`), Row 13 (`context_builder.py`, WS3-B) |
| Unexplained drift | **Zero** |
| Manifest | Digest verified unchanged: `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` |
| Row 13 | Appended before modification per commission §12; pre-edit `90fc9974…` → functional `9136411d…` → comment-only correction `ca172512…` (recorded additively; lockdown + unit baseline re-run after correction, identical results) |
| Row 10 | Extended for WS3-B: post-edit `ba0e8b97d7ea7fa755cf6d668337b5057531295b53fd00fc3c7370956bc5b1ce` |
| Re-freeze | Deferred to consolidated post-WS-3 Authority act — not executed, manifest untouched |

Ledger file: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`
(§6.3 gate record extended with the fixture-gate entry, 2026-12-14).
