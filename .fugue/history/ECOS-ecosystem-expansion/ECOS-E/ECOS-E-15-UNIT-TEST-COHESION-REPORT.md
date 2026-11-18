# ECOS-E:15 Unit Test Cohesion Report — Programme Verification

**Work Unit:** ECOS-E:15
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Executive summary

The ECOS-E unit-test corpus executes cleanly and preserves its baseline:
**699 passed** (`tests/unit -k memory`, plus 34 subtests) and **158 passed**
(`tests/memory`). Cohesion review found the corpus structurally sound but
recorded a small set of fragility and hygiene findings, all recorded as
implementation inventory — none block programme closure.

## Verification matrix (UT-1 … UT-5)

| ID | Requirement | Result | Score (0–5) | Evidence |
|---|---|---|---|---|
| UT-1 | Memory unit suite executes | 699 passed (`tests/unit -k memory`); 158 passed (`tests/memory`) | 5 | Recorded execution evidence, 2026-11-06 |
| UT-2 | Existing baseline preserved | No regression: all previously passing suites remain green after the golden repair (test-only change) | 5 | Full re-run after CLI-mode-B repair |
| UT-3 | Test fragility assessed | Findings recorded (see below) — import-time probes, timing assertions, fixture leak | 3 | Corpus cohesion review |
| UT-4 | Redundant tests identified | Findings recorded — dead test, intra-file redundancy, tautological assertion | 3 | Corpus cohesion review |
| UT-5 | Unit verification report produced | This report | 4 | — |

## Cohesion findings (inventory)

1. **Dead test** — `tests/unit/cognition/memory/test_memory_compliance_tags.py:123`
   contains `assert True  # Placeholder`: a test asserting nothing.
   Category: dead test. Route: implementation inventory.
2. **Tautological assertion** — trust-audit alignment test asserts
   `assert result in (True, False)`: passes for every possible outcome and
   therefore detects nothing. Category: weak assertion. Route: implementation
   inventory.
3. **Import-time localhost probes** — `test_ecose8a` / `test_ecose8b` probe
   localhost at module import; a listening service changes import behaviour.
   Category: non-determinism risk. Route: implementation inventory.
4. **Fixture leak** — `tests/.../test_capability_runtime.py` `tmp_root()`
   uses `mkdtemp` without cleanup. Category: hygiene. Route: implementation
   inventory.
5. **Intra-file redundancy** — repeated trust-audit scaffolding within
   `test_trust_audit_alignment.py`. Category: duplication. Route:
   implementation inventory.
6. **Test-name typos** — three tests carry the "fiass" misspelling of
   "faiss". Category: hygiene (no behavioural effect). Route: implementation
   inventory.

## Scope discipline

No production code was modified in this assessment. The remediation items
above are recorded for a future hardening pass; this tranche's mandate is
verification, not test rewriting beyond the authority-directed CLI-mode-B
golden repair.
