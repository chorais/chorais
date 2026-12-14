# D9 — Future Parser-Rebuild Baseline Record

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

This record fixes the regression baseline that any future Chord parser regeneration MUST preserve and be validated against (Commission §8; Gate FC-G7).

## 1. Pinned-language baseline digests (SHA-256)

| # | Surface | Digest |
|---|---|---|
| 1 | `chord/grammar/Chord.g4` (generated from the rebuild script's grammar-text source) | `caf62473f0275960d6069c7063b7485afa427d7fc378826dfeb08e19ccbdeb1d` |
| 2 | `spec/chord.ebnf` | `ef4d6566e27d5654043922c20cf7034af85a720f21a81e6a384c0ba11b6c92cf` |
| 3 | `chord/parser/ast.py` | `d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768` |
| 4 | `chord/ir/builder.py` | `0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25` |
| 5 | `chord/parser/generated/ChordParser.py` (PINNED) | `6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825` |
| 6 | `chord/parser/generated/ChordVisitor.py` (PINNED) | `87f3a29ef08d1cd7788b2d7bf28d930be02e97fd8102d7dfb60cf2f9042ecfe7` |
| 7 | `chord/parser/generated/ChordLexer.py` (PINNED) | `cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25` |
| 8 | `tests/fixtures/mvp/lockdown_manifest.json` | `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` |

All eight digests were verified against the on-disk files at the time of this record (D8 §3) and correspond to the RC-WS4-6 acceptance / five-surface re-freeze state (commit `c725cceb`).

## 2. Fixture-corpus baseline

- **95 `.chord` files** under `tests/` scanned by the sanity invocation (see D7): 95/95 pass, 0 failures.
- Composition: 85 pre-existing files + 10 corpus additions (4 positive in `tests/fixtures/`, 6 marked negatives in `tests/golden/errors/`) — inventory in D1/D4, manifest in `FIXTURE-MANIFEST-01.md`.
- **8 marked expected-failure files** (`// @expect_parse_error`): listed in D7 §3.

## 3. Mandatory rebuild discipline (for any future parser regeneration)

1. **Pre-rebuild:** run `.venv/bin/python scripts/chord_sanity tests` and record the result (baseline: 95/95 pass). Record the D9 §1 digests.
2. **Rebuild:** use only the canonical `scripts/rebuild_chord_parser.sh` entry point (G4-first discipline per RC-WS4-6; see that commission's D2 inspection report).
3. **Post-rebuild sanity gate:** re-run the sanity invocation. Required outcomes:
   - All 87 positive/structural fixtures still pass (valid stays valid).
   - **All 8 marked negatives remain failing.** Any `UnexpectedSuccess` (marked file now parses) means the grammar was loosened — **STOP** and return for Authority disposition (Commission §13 stop-condition discipline).
   - Any positive fixture newly failing means the grammar was tightened or carriage broken — STOP.
4. **Preservation gate:** re-verify the D9 §1 digests; generated-file deltas must be attributable solely to the authorised grammar amendment; `chord/parser/ast.py` manual behaviour must survive regeneration per the RC-WS4-6 AST preservation acceptance gate (Commission §12 of that disposition).
5. **Regression gate:** targeted fixture families, then the full unit suite must remain at the fully-attributed green baseline (zero failures, zero unexplained deltas).
6. **Record:** a rebuild report with pre/post digests, sanity results, per-file deltas and regression results, filed under the governing commission's work directory.

## 4. Notes

- `tests/golden/errors/` is consumed only by the sanity scan; no harness auto-discovers it, so marked additions there are safe (D2 §6).
- The sanity command's EffectiveIR comparison is a simplified structural snapshot; Level-S timeout field fidelity remains proven by the LST-11..16 pytest family, not by sanity (D2 §5). The rebuild discipline therefore requires both gates (sanity + pytest) — neither alone is sufficient.
- The baseline manifest digest is the post-freeze value from `RC-WS4-6-XM8-REFREEZE-EXECUTION-RECORD-01.md`; the lockdown suite must remain green against it.
