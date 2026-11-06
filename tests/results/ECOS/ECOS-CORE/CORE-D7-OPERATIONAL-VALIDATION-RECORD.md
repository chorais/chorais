# CORE-D7 — Operational Validation Record

Programme: ECOS-CORE
Deliverable: CORE-D7 (Operational Validation)
Date: 2026-11-05
Baseline: ADR-0101…ADR-0106 VALIDATED (per `CORE-ADR-COMPLIANCE-REGISTER.md`, CORE-D6 evidence). ADR validation is **not revisited** in D7.

## Scope

This record executes the full platform harness under the ratified command and compares the outcome against the VR-4 post-Stratum-5 baseline. It proves the platform is operational at repository scale, not merely suite-green.

## Execution

Command (identical form to VR-4, with a D7-specific output artefact):

```
FASTLANE_SLA_SEC=8 chord-test-all --max-workers 4 --verbose --json \
    --output tests/results/ECOS/ECOS-CORE/full-testrun-d7.json --only-failures
```

## Result Summary

| Metric | VR-4 baseline | D7 run | Delta |
|---|---|---|---|
| Test files | 1252 | 1255 | +3 (D6 golden-path, D6 stage-failures, D7 G-1 seam) |
| Tests executed | 18 627 | 18 670 | +43 (37 D6 + 6 D7 — exactly the new ECOS-CORE integration tests) |
| Passed | 18 621 | 18 664 | +43 |
| Failed | 4 | 4 | **0 new** |
| Timeout | 2 | 2 | **0 new** |
| Errors | 0 | 0 | 0 |
| Skipped | 17 | 17 | 0 |
| Duration | 324.92 s | 305.02 s | — |

Machine-readable evidence: `tests/results/ECOS/ECOS-CORE/full-testrun-d7.json`.

## Failure-Baseline Comparison

Programmatic comparison of the failed/timeout sets between `full-testrun.json` (VR-4) and `full-testrun-d7.json` (D7) returns **identical sets**:

| File | Status | Cause (pre-existing, outside ECOS-CORE scope) |
|---|---|---|
| `tests/golden/test_hitl_3_batch_m_s5_retirement_golden.py` | failed (1) | HITL-3 Batch M mock-provider loud-model resolution (pre-existing) |
| `tests/golden/test_hitl_3_batch_m_s7_cli_mode_b_golden.py` | failed (5) | HITL-3 Batch M mock-provider loud-model resolution (pre-existing) |
| `tests/golden/test_hitl_3_batch_m_s8_provider_authority_golden.py` | failed (1) | HITL-3 Batch M mock-provider loud-model resolution (pre-existing) |
| `tests/mvp/test_xm8_lockdown.py` | failed (79) | XM8 repository-wide lockdown manifest hashes (77 pre-ECOS-CORE + sanctioned `hub.py` Stratum-3 delta) |
| `tests/test_hitl_3_batch_m_m5s4a_prompt_materialisation.py` | timeout | M5S4A file timeout (pre-existing) |
| `tests/test_hitl_3_batch_m_m5s4a_q6_q10_materialisation.py` | timeout | M5S4A file timeout (pre-existing) |

**Zero failures in ECOS-CORE scope.** Every failure is either demonstrated pre-existing (HITL-3, XM8 — corroborated by `ECOS-D-6-xm8-after.log`'s pre-ECOS-CORE 77 failures) or sanctioned (hub.py Stratum-3 hash delta, recorded in VR-4). All remain repository-wide concerns requiring separate authority acts (recorded in the post-Stratum-5 session entry); none is a platform defect.

## Execution Observations

- The harness exercises the platform at repository scale (1 255 files, 18 670 tests) under worker parallelism with the FASTLANE_SLA budget — the same conditions VR-4 used, so the comparison is like-for-like.
- The +43 delta is fully accounted for by the new ECOS-CORE integration suites; no existing test count changed, confirming no ECOS-CORE work disturbed estate behaviour.
- Platform suites executed within the harness: 247 unit, 79 dark, 43 integration (including the 8-test golden path and the 6-test G-1 seam suite) — all PASS.

## GATE

**PASS**

Zero new failures against the VR-4 baseline at repository scale; the full harness executed to completion; ECOS-CORE scope is failure-free under the mandated operational command.