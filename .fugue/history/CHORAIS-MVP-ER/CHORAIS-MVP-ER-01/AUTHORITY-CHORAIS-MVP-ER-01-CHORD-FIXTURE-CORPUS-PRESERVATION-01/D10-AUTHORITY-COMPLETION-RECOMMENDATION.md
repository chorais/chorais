# D10 — Authority Completion Recommendation

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

## Recommendation

**PASS WITH RECORDED LIMITATIONS.**

All mandatory structural checks (FC-01..FC-16) are satisfied on the evidence in D1–D9; the limitations below are recorded honestly, none was silently absorbed, and none was "fixed" by weakening validation or re-baselining. Per Commission §16, this is a recommendation only — completion determination is reserved to the Authority, and no self-certification is claimed.

## Acceptance-gate summary

| Gate | Assessment | Evidence |
|---|---|---|
| FC-G1 Corpus completeness | SATISFIED (with recorded limitations L-4, L-5) | D1, D4, D5 |
| FC-G2 Sanity discoverability | SATISFIED — 95 scanned = 95 on disk | D7 §2 |
| FC-G3 Structural fidelity | SATISFIED — 95/95 pass, positives parse→AST→IR→EffectiveIR | D7, D2 |
| FC-G4 Runtime traceability | SATISFIED | D6 |
| FC-G5 Preservation | SATISFIED — 8 digests unchanged, additive-only changes | D8 |
| FC-G6 Repeatability | SATISFIED — repeat run identical | D7 §1 |
| FC-G7 Future-rebuild readiness | SATISFIED — digests, corpus and discipline recorded | D9 |

## Recorded limitations

- **L-1 — No registered `chord-sanity-all` command.** The established invocation is `.venv/bin/python scripts/chord_sanity tests` (Batch K/M/P precedent). The command itself was not modified (Commission §5.3); a registered alias/entry point would require separate Authority clarification.
- **L-2 — Semantic negatives beyond sanity depth.** Classes such as lowercasing `strategy all` only *semantically* (already covered by parse refusals for the authorable forms) and runtime-only invalidity are protected by pytest conformance families (D6), not by the sanity scan.
- **L-3 — Unenforced lowering-error markers.** `tests/golden/errors/ir_error.chord` and `validation_error.chord` parse cleanly; their `// @expect_ir_error` markers are inert to the sanity command and no enforcing mechanism exists. They remain honestly unmarked for parse errors. Closing this gap would require a sanity-command change (outside scope).
- **L-4 — Level-S strategy authorability.** FIRST/ANY/QUORUM are not authorable on `> wait`/`> aggregate` (no strategy qualifier in those productions — verified by parse attempt). `parallel_join_strategies.chord` therefore represents them at Level-I. Level-S strategy authoring is not an accepted WS-4/RC-WS4-6 capability and is not silently implied by these fixtures.
- **L-5 — Legacy `fanout`/`race` vocabulary.** `concurrency/parallel_strategy.chord` uses runtime-closed `strategy fanout`/`strategy race` forms (parse-OK, runtime-refused). Preserved unmodified per "no unnecessary fixture churn"; limitation recorded in D5/D6.

## Post-completion posture

- WS-4 remains CLOSED; RC-WS4-6 remains OPEN · PRIORITISED · FCQR Stream G (closure Authority-reserved).
- WS-5 remains unopened; all thirteen standing pauses remain in force.
- The corpus is the durable regression baseline for future parser rebuilds (D9) and satisfies the Commission §15 standing rule pattern for future workstreams.
