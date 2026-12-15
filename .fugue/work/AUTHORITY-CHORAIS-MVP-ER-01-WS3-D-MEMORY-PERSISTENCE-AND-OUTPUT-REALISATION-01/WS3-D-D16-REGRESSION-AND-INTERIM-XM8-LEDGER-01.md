# WS3-D D16 — Regression and Interim XM8 Ledger (Gate WS3-D11)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D11: SATISFIED.** Full regression green; interim XM8 ledger reconciled by
exact path and digest; zero unexplained drift; manifest unchanged; consolidated re-freeze
remains deferred.

## 2. Regression

| Suite | Result | Source |
|---|---|---|
| Full unit regression (D5 close) | **10,499 passed / 12 skipped / 0 failed** | `/tmp/ws3d-d5-regression-final.log` (recorded 2026-12-15, D5 session) |
| WS3-D focus suites (re-verified live 2026-12-15) | `test_ws3d_memory_absence_realisation.py` 25/2 subtests; `test_sqlite_scope_backend_d3.py` 23; `test_ws3d_scena_output_realisation.py` 46; `test_ws3d_fixture_corpus_fd.py` 7/21 subtests — **combined 101 passed / 23 subtests** | this session |
| Chord sanity | **138/138** (124 → 138 under WS3-D) | re-verified live 2026-12-15 |

Baseline movement: 10,398 (accepted WS3-C end-state) → 10,499, fully accounted for by
additive WS3-D suites; zero failures; the 12 skips are the pre-existing accepted set.
The RC-WS3C-3 legacy non-unit population remains **accepted drift** per the acceptance
disposition — triage destination, not addressed here.

## 3. Interim XM8 ledger

Ledger: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`.

| Gate record | Location | Content |
|---|---|---|
| WS3-D-G1 (D2+D4 executor realisation) | ~L500 (2026-12-14) | pre-edit digests for D2/D4 pinned surfaces; 14 discrepancies identical to the accepted WS3-C set |
| WS3-D-G2 (D3 persistence + run-level retrieval) | ~L530 (2026-12-14) | D3 baseline and reconciliation |
| WS3-D-G3 pre-implementation (D5) | ~L589 (2026-12-14) | pre-edit digests before D5 modifications |
| WS3-D-G3 close-out (D5) | EOF (2026-12-15) | resulting digests for the 4 modified pinned surfaces: `chord_to_scena` `fc3ec616…`, `chord/cli` `7398fc7c…`, `stage_executor` `86f6dd2a…`, `scena/ast` `3363393a…`; `ir/types.py` + `ChordVisitor.py` confirmed unchanged (`1bf01268…`, `d75fff33…`); parser close-out (`ChordParser.py` → `dbaaa60f…`, `ChordLexer` unchanged `cfc9c0c6…`, companions `chord.ebnf` `dfbcfd73…`, `Chord.g4` `bdd3f557…`, `ast_model_v2.json` `efcd4ed4…`, `ast_model_v2.py` `5494e67a…`) |

## 4. Lockdown reconciliation

Final lockdown run: **18 failed / 3 passed / 385 subtests** — all 18 discrepancies
individually attributed by exact path and digest:

- 14 carried WS3-C attributions (unchanged from the accepted set).
- 4 new D5 attributions: `ir/types.py`, `ChordVisitor.py`, `chord_to_scena.py`, `chord/cli`.
- Zero unexplained drift. Lockdown manifest digest **unchanged** (`c29c6aeb…`); no
  manifest modification; no re-freeze (deferred until WS-3 completion).

Unpinned but changed surfaces were recorded in the ledger's "changed but unpinned" table
(`scena_output_lowering` `bbb434d0…`; `test_runner/cli` `e7578527…`; `chorais/cli/main`
`d85f8f43…` pre `c060900c…`; `scena_merge` `ace1943b…` pre `fbc00153…`). All digests were
verified live via `shasum -a 256` before recording.
