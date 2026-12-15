# H2-D7 — Regression and Preservation Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
Addendum: WS3-D-H2 §8 (gates H2-G7, H2-G8)
Executor: Zed
Date: 2026-12-15
Status: RECORDED

## 1. Regression runs

| Run | Command | Result |
|---|---|---|
| WS3-D family suite (composed, H2-A) | 6 modules incl. the new journey module | **127 passed, 28 subtests passed**, 0 failures (26.36 s) |
| Full unit regression | `.venv/bin/python -m pytest tests/unit -q` | **10,525 passed, 12 skipped, 347 subtests passed, 0 failures** (364.07 s) — log: `/tmp/ws3d-hardening-regression.log` |
| Chord fixture sanity | `python scripts/chord-sanity-all` | **141/141 passed**, 0 errors (fd15–fd17 discovered; no silent skips) |

The full-regression population grew only additively this session: +18 journey
tests and the fd15–fd17 corpus assertions; the previously accepted population
(WS3-C baseline 10,398 + WS3-D families) remains green.

## 2. Interim XM8 lockdown

Run: `.venv/bin/python -m pytest tests/mvp/test_xm8_lockdown.py -q`

Result: **18 failed (subfailures), 3 passed, 385 subtests passed** — identical
counts to the accepted interim baseline recorded at the WS3-D opening.

The 18 drifted paths are the same attributed population carried in the
interim ledger (WS3-D core-runtime/parser/golden surfaces modified under
accepted WS3-A/B/C/D authority, e.g. `chorais/runtime/stage_executor.py`,
`chord/bootstrap/run_chord.py`, `chord/cli.py`, `chord/parser/ast.py`,
golden error fixtures). No unexplained drift: none of the files created or
modified by this hardening session (journey test, fd15–fd17 fixtures, corpus
test, work-dir records) is pinned or appears in the drift set.

## 3. Preservation

- No pinned surface was edited in this session; the H3 help-text work remains
  PLAN-ONLY (`chord/cli.py` XM8-digest `7398fc7c…` lineage untouched).
- No XM8 manifest modification, re-freeze, or ledger rewrite; the consolidated
  re-freeze remains deferred to WS-3 completion per the standing disposition.
- No System Probe, governance-engine, runtime-scheduler or frozen-contract
  change; the journey consumed existing CLIs, existing memory backend
  selection (`CHORAIS_MEMORY_BACKEND=sqlite` + `CHORAIS_MEMORY_DB_PATH`) and
  the existing output-binding presentation pathway.
- RC-WS3D-1, R-24 and all prior residual routing remain unchanged; no
  duplicate concerns were created.

## 4. Gate status

- H2-G7 (WS3-A/B/C/D regressions green): SATISFIED.
- H2-G8 (no unexplained XM8 drift): SATISFIED.
