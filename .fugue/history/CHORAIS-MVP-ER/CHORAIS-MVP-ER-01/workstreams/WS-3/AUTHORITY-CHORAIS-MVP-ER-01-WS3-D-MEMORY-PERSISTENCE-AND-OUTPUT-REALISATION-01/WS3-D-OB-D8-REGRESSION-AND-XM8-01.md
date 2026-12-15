# WS3-D OB-D8 — Regression and Interim XM8 Report (Addendum §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Regression (OB-G8: existing CLI, runtime, Chord and System Probe tests remain green)

| Suite | Result |
|---|---|
| Full unit regression (D5 close) | **10,499 passed / 12 skipped / 0 failed** (`/tmp/ws3d-d5-regression-final.log`) |
| WS3-D focus suites (re-verified live 2026-12-15) | 101 passed / 23 subtests combined (25/2 + 23 + 46 + 7/21) |
| Chord sanity | **138/138** (re-verified live 2026-12-15) |

The regression includes all pre-existing CLI, runtime, Chord and System Probe
populations; the only movement from the accepted WS3-C baseline (10,398) is additive
WS3-D suites. OB-15 byte-identity (`test_ob_15_no_declared_outputs_byte_identical`)
verifies that compositions without declared outputs render exactly as before.

## 2. Interim XM8 (addendum §12 permitted: interim XM8 evidence only)

- Ledger gate records WS3-D-G1 (~L500), G2 (~L530), G3 pre-implementation (~L589) and
  G3 close-out (EOF) in
  `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`.
- Lockdown: **18 failed / 3 passed / 385 subtests** — 14 WS3-C attributions + 4 D5
  attributions (`ir/types.py`, `ChordVisitor.py`, `chord_to_scena.py`, `chord/cli`),
  **zero unexplained**.
- Manifest digest unchanged (`c29c6aeb…`); no manifest modification; consolidated
  re-freeze deferred (addendum §12: "XM8 manifest re-freeze: Not authorised").
- Unpinned changed surfaces recorded in the ledger (OB presentation surfaces:
  `chorais/cli/main.py`, `chord/test_runner/cli.py`, `chord/test_runner/reporter.py`,
  `chord/cli.py` pinned row via the G3 close-out).

## 3. Conclusion

OB-G8 **SATISFIED**; no drift beyond the attributed set; re-freeze remains deferred to
its separate authority.
