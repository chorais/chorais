# ECOS-E:15 Dark Test Assessment Report — Programme Verification

**Work Unit:** ECOS-E:15
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Executive summary

The dark-test corpus executes fully green: **324 passed**. Dark tests
remain aligned with implemented runtime behaviour and continue to detect
real failure modes: loud refusal paths, governance gates, boundary
violations and capability-runtime failure surfaces. No dark test was found
exercising a dormant path or asserting nothing.

## Verification matrix (DRK-1 … DRK-5)

| ID | Requirement | Result | Score (0–5) | Evidence |
|---|---|---|---|---|
| DRK-1 | Dark tests executed | `tests/dark`: 324 passed, 0 failed | 5 | Recorded execution evidence, 2026-11-06 |
| DRK-2 | Failure scenarios reviewed | Dark corpus covers loud failure envelopes, gate refusals and boundary violations consistent with the E:13 explicit failure model | 4 | Corpus review |
| DRK-3 | Dark-path relevance reviewed | Dark tests target implemented failure modes (including the M-S9 loud-resolution family); no stale dark test identified | 4 | Corpus review |
| DRK-4 | Detection effectiveness assessed | Dark assertions pin error codes, messages and severity — detection is behavioural, not incidental | 4 | Corpus review |
| DRK-5 | Dark assessment produced | This report | 4 | — |

## Failure-mode alignment

The dark corpus and the E:13 explicit failure model (silent degradation
prohibited; unsupported capability / unsatisfied condition / negotiation
failure / provider mismatch / capability conflict all loud) are consistent:
each modelled failure class has dark coverage asserting a pinned, honest
failure envelope. The golden-side loud-model-resolution gate test added in
this tranche (`TestLoudModelResolution`) gives the same failure mode
positive-path (golden) as well as negative-path (dark) coverage.

## Verdict

Dark tests remain **relevant, exercised and detecting real failure modes**.
