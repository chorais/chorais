# ECOS-E:15 Evidence Quality Assessment Report — Programme Verification

**Work Unit:** ECOS-E:15
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Executive summary

Evidence generated across ECOS-E:10 through E:14 is consistent,
traceable, testable and repeatable. Every programme claim examined
corresponds to a recorded artefact and a re-executable test surface. The
principal quality improvement of this tranche was the remediation of the
CLI Mode B golden drift, which removed the last mismatch between recorded
programme claims (loud resolution, provider-path execution) and the
re-executable evidence demonstrating them.

## Traceability

| Programme claim | Evidence artefact | Re-executable surface | Status |
|---|---|---|---|
| Loud model resolution (M-S9) | E:13 failure-model report; s7 golden | `TestLoudModelResolution` (new) | Verified |
| Loud provider-availability gate | ECOS-D:5 reports; s5/s7/s8 goldens | Provider-path goldens (repaired) | Verified |
| Provider-path delegation contract | ECOS-D:5 real-wired suite | `tests/unit/test_ecosd5_provider_transport_real_wired.py` (10 passed) | Verified |
| Replay survivability (E:11) | E:11 reports; E:14 reassessment | `tests/replay_golden` (5 + 25 subtests) | Verified |
| Memory core (E:11) | E:11 deliverables | `tests/memory` (158), `tests/unit -k memory` (699) | Verified |
| Governance surfaces (E:12) | E:12 deliverables | Projection/condition/metadata suites | Verified |
| Capability runtime (E:13) | E:13 deliverables | Negotiation/selection/resolution/consumption suites | Verified |
| Trust-audit refresh (E:14) | E:14 deliverables | Trust-audit alignment suites | Verified (with inventory notes) |

## Consistency, testability, repeatability

- **Consistency**: no contradiction found between recorded tranchewise
  claims and current behaviour. The only recorded-vs-behaviour gap found
  (golden drift) was remediated this tranche.
- **Testability**: all claims map to deterministic automated surfaces.
  The deterministic backend used by the repaired goldens preserves
  wall-clock-free reproducibility (only `created_at` remains volatile, as
  the golden determinism guard pins).
- **Repeatability**: every suite re-executed cleanly on 2026-11-06
  (181 + 25 subtests; 699; 324; 337 + 14 subtests; 10). No flakes
  observed in the recorded runs; the import-time localhost probes
  (E:8A/8B tests) remain the one identified flakiness vector (recorded).

## Residual evidence-quality items

- Dead test (`assert True # Placeholder`) and tautological assertion —
  zero-information evidence (recorded; inventory).
- Timing assertions in the fastlane x13 suite — environment-sensitive
  evidence (recorded; inventory).
- `tmp_root()` mkdtemp leak — evidence hygiene (recorded; inventory).

## Verdict

The evidence baseline is **refreshed, consistent and repeatable**, suitable
for programme-closure and future GOV consumption.
