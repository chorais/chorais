# WS3-C D10 — Regression and Interim XM8 Ledger Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01
Date: 2026-12-14

## 1. Full unit regression

Command: repository standard full unit regression run.

| Metric | Value |
|---|---|
| Passed | 10,398 |
| Skipped | 12 |
| Failed | 0 |

Reconciliation against the accepted WS3-B baseline (10,351 passed / 12 skipped / 0 failed):

| Population | Delta |
|---|---|
| WS3-C conformance suite (`tests/unit/test_ws3c_interpolator_realisation.py`, INT-01..16 + SP-C1..C5) | +36 |
| WS3-C fixture-conformance suite (`tests/unit/test_ws3c_fixture_corpus_fc.py`) | +11 |
| WS3-A supersession (`test_filter_suffix_deferred_to_ws3_c` → `test_filter_suffix_consumed_by_ws3_c`, 1-for-1 rename) | −1 +1 (net 0) |

10,351 + 36 + 11 = 10,398. The supersession is accounted within the WS3-C suite.
No existing WS3-A or WS3-B test was removed or weakened; the skipped population
(12) is unchanged.

## 2. WS3-A and WS3-B compatibility

The existing WS3-A binding-realisation suite (which also carries the WS3-B-era
superseded guard) passes: **56 passed**. The one superseded test was renamed
and strengthened 1-for-1 (`test_filter_suffix_consumed_by_ws3_c`); no other
WS3-A/B assertion was touched.

## 3. Chord sanity corpus

| Invocation | Result |
|---|---|
| `chord-sanity-all` | 124/124 PASS |
| Equivalence: `.venv/bin/python scripts/chord-sanity tests` | 124/124 PASS |

Baseline growth: 118 → 124 (+6 WS3-C fixtures under `tests/fixtures/runtime/ws3c/`).
Note: the commission text cites `scripts/chord_sanity tests`; the accepted
canonical invocation in this repository is the hyphenated
`scripts/chord-sanity tests`. Both invocations were executed and agree.
Details: D8.

## 4. Interim XM8 lockdown and reconciliation

Command: `pytest tests/mvp/test_xm8_lockdown.py -q` at the WS3-C implementation
gate (after implementation, before D10).

- **Result:** 14 failed / 3 passed / 389 subtests passed.
- **Reconciliation:** all 14 discrepancies reconcile individually, by exact path
  and digest, to the interim ledger
  (`INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`): Rows 1–9 and 11–13 are the
  pre-existing authorised WS3-transition populations (WS-1/WS-4/aggregate-era
  authorised changes, unchanged this commission); the WS3-C-attributable
  discrepancies are Row 10 extension (`chorais/runtime/stage_executor.py`) and
  Row 14 (`chorais/scena/ast.py`).
- **Unexplained drift:** ZERO. No stop condition triggered.
- **Manifest digest:** unchanged at `c29c6aeb…`; the lockdown manifest was NOT
  modified.
- **Re-freeze:** NOT executed. The consolidated post-WS-3 re-freeze remains
  deferred per the standing disposition.

### WS3-C resulting digests (recorded in ledger §6.3)

| File | Pre-edit digest | Resulting digest | Ledger attribution |
|---|---|---|---|
| `chorais/runtime/stage_executor.py` | `ba0e8b97d7ea7fa755cf6d668337b5057531295b53fd00fc3c7370956bc5b1ce` (WS3-C baseline) | `06956485387c9391f1c60391266858476fcfb5d82d09f620d5ed61bfbb379313` | Row 10 extension |
| `chorais/scena/ast.py` | `e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331` (frozen baseline, manifest-clean) | `b449366fd5d68d62d8673a15d20723997631309f9bc140216943a0044cf71b97` | Row 14 |
| `chorais/runtime/hydration.py` (unpinned surface) | `b0a5397f1e7df3e0ea439bd155e455325f48201bc5ddeb51fd97097310b6f661` | `fed8cc534e9445aa8232ba0408fd02071e418281c6d7e58eb939c3de1c6c434e` | Unpinned WS3-C surface |

Ledger rows were appended BEFORE modification per commission §14; the §6.3 gate
record preserves the exact resulting digests for the consolidated re-freeze.

## 5. Non-unit legacy test population (context, out of scope)

A separate full test sweep including non-unit populations
(`chord-test-all-failures.json`, evidence at repository root) showed 39
failures + 1 error outside the unit suite. Per Executor decision recorded this
session (accepted as drift, to be fixed under a later explicit commission),
these are NOT treated as WS3-C regressions and are recorded as a residual
concern in D11 (RC-WS3C-3). The unit-regression gate above (0 failures) is the
binding acceptance population for this commission.

## 6. Determination

Regression gate WS3-C8: **SATISFIED.**

- Zero unit-test failures; accepted WS3-A/B populations intact.
- Sanity corpus green under both accepted invocations (124/124).
- Interim XM8: 14/14 discrepancies individually attributed, zero unexplained,
  manifest untouched, ledger authoritative, re-freeze deferred.
