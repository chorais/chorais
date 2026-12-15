# D7 — Sanity Execution Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

Command (established invocation, unmodified): `.venv/bin/python scripts/chord_sanity tests`
(Batch K/M/P precedent; there is no registered `chord-sanity-all` binary — recorded as a limitation in D10 and D2 §4.)

## 1. Execution results

| Run | Evidence | Files scanned | Passed | Failed | Status |
|---|---|---|---|---|---|
| Pre-change baseline | `sanity-pre-change.json` / `.log` | 85 | 85 | 0 | pass |
| Post-change | `sanity-post-change.json` / `.log` | 95 | 95 | 0 | pass |
| Repeat run (FC-16) | `sanity-post-change-repeat.json` | 95 | 95 | 0 | pass |

- Delta: +10 files (4 positive F-A/F-C fixtures, 6 marked negative F-B fixtures), all fully attributed in D4.
- Repeatability: the repeat run JSON is byte-identical in summary to the post-change run (same 95/95 counts, empty failure list, status `pass`).

## 2. Discovery completeness (FC-01, FC-13 — no silent skips)

- Total `.chord` files under `tests/`: **95** (verified via `find tests -name '*.chord' | wc -l`).
- Files scanned by sanity: **95**. Discovered = evaluated = scanned; **no fixture was silently skipped**.
- The scan is recursive over `tests/`, matching the corpus layout chosen in D3 (no new scan-root requirement).
- Expansion-only files are skipped by the command after parse+lower verification (documented behaviour, D2 §3); their parse/lower results still appear in the scan output — this is command classification, not silent omission.

## 3. Expected-failure classification (FC-12)

Eight corpus files carry the `// @expect_parse_error` marker and are enforced by the sanity command:

| # | File | Refusal class |
|---|---|---|
| 1 | `tests/golden/errors/parse_error.chord` | existing baseline negative |
| 2 | `tests/fixtures/expansions/invalid/invalid_category.chord` | existing baseline negative |
| 3 | `tests/golden/errors/wait_invalid_timeout_duration.chord` | **NEW** — LST-27 |
| 4 | `tests/golden/errors/wait_invalid_timeout_mode.chord` | **NEW** — LST-28 |
| 5 | `tests/golden/errors/aggregate_invalid_timeout_mode.chord` | **NEW** — LST-28 |
| 6 | `tests/golden/errors/wait_timeout_missing_duration.chord` | **NEW** — LST-29 |
| 7 | `tests/golden/errors/parallel_lowercase_strategy_all.chord` | **NEW** — AI-1 lowercase `all` |
| 8 | `tests/golden/errors/parallel_parenthesised_quorum.chord` | **NEW** — QUORUM(2) not adopted |

Behaviour: a marked file that still fails parsing counts as a **pass** (expected failure confirmed); a marked file that parses produces an `UnexpectedSuccess` failure and a non-zero exit — the corpus therefore fails loudly if a parser change loosens the grammar. This is the two-way guard the Authority required ("invalid must stay invalid, valid must stay valid").

Guard demonstration (isolated copies, corpus untouched):

- `guard-demo-case1.log` — marked negative still fails parse → sanity reports ✓ (pass).
- `guard-demo-case2.log` — same file given valid content → sanity reports `UnexpectedSuccess`, exit non-zero.

## 4. Per-file results

Per-file pass/fail lines are preserved verbatim in `sanity-post-change.log` (110 lines, 95 file entries + report header). All 95 report `✓`; no failure block appears in any run.

## 5. Verification of the specific acceptance criteria exercised here

- **FC-01** all 95 intended files discovered. **FC-02** all positive fixtures parse. **FC-12** negative fixtures separated by marker and enforced. **FC-13** 95 scanned = 95 on disk. **FC-16** repeat run identical. FC-03..FC-06 depth evidence is recorded in D2 (sanity executes parse → AST → IR → EffectiveIR → raise → re-parse → re-lower → structural compare); FC-07..FC-11, FC-14, FC-15 are evidenced in D4/D5/D6/D8.
