# D1: Opening Baseline and Rollback Commit Record
Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed · Date: 2026-12-14

## Gate AG-0: Rollback baseline (§4)

- Branch `main`, HEAD `12ae3728e5e6b7baa5637ebb4b2d393fbe3f64c6`
  ("evidence(chord-fixtures): limitation resolution L-1/L-3/L-5 implemented, L-2 boundary accepted, L-4 routed to RC-FCP-1").
- Working tree **clean** at opening. Per §4.2, HEAD `12ae3728` is recorded as the
  immutable rollback baseline reference; no empty baseline commit created.
- Local commits ahead of origin/main: 7. **PUSH NOT PERFORMED** (not authorised).

## Baseline verification (§4.1)

- XM8 manifest: `tests/fixtures/mvp/lockdown_manifest.json` digest
  `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`.
- Lockdown suite at opening: **2 failed / 3 passed / 401 subtests passed** —
  red on exactly the two D-REQ-1 re-authored golden fixtures (pre-existing).
- Fixture corpus: 95 .chord files under tests/ (87 positive, 8 marked negatives),
  sanity 95/95 both invocations (accepted fixture-commission baseline).
- Regression baseline: 10,196 passed / 12 skipped / 0 failures (last recorded run).

### Pre-change digests of surfaces to be modified (§5.4)

| Surface | SHA-256 (opening) |
|---|---|
| scripts/generate_chord_g4_from_spec.py | fdd08541eebcadca8f590a811c6568a719f8c17d86f8870b0c25ea8b512134a1 |
| spec/chord.ebnf | ef4d6566e27d5654043922c20cf7034af85a720f21a81e6a384c0ba11b6c92cf |
| chord/parser/ast.py | d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768 |
| chord/ir/builder.py | 0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25 |
| chord/grammar/Chord.g4 | caf62473f0275960d6069c7063b7485afa427d7fc378826dfeb08e19ccbdeb1d |
| chord/parser/generated/ChordParser.py | 6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825 |
| chord/parser/generated/ChordVisitor.py | 87f3a29ef08d1cd7788b2d7bf28d930be02e97fd8102d7dfb60cf39042ecfe7* |
| chord/parser/generated/ChordLexer.py | cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25 |
| chord/parser/generated/ast_model_v2.py | 11a23069d3c7b4dc9d01bdd392e081942e3119e876c5d8fbf493528a239e20b2 |
| chorais/runtime/runtime_loop.py | c8af6cd127bcf978b30fcf3447c55e771177753d5bc06144f903bb3c4e0e49b9 |
| chorais/runtime/parallel_coordinator.py | 59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f |
| chorais/scena/ast.py | e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331 |

\* recorded value from tool output; authoritative copy retained in D2 evidence.

All pre-change digests of the language surfaces match the accepted RC-WS4-6 /
fixture-commission frozen baselines. Generated-parser digests match the accepted
RC-WS4-6 re-freeze population.

## §13.1 D-REQ-1 pre-existing dependency status

- `tests/golden/errors/ir_error.chord` → `89c15117bd5e87b419fafe9333321a6d279c4dde09d2fa60a2d6fb27780cacba`
- `tests/golden/errors/validation_error.chord` → `583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333`
- Lockdown red on exactly these two entries at opening. **Status: UNRESOLVED,
  pre-existing Authority dependency.** Recorded per §13.1; no implementation
  authority inferred from this drift; not included in this commission's ledger
  as new drift.
