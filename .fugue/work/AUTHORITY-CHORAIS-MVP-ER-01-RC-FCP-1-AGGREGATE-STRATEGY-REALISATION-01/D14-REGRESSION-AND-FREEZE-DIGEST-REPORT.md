# D14: Regression and Freeze-Digest Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

## 1. Regression results

| Suite | Result |
|---|---|
| `tests/unit/test_aggregate_strategy.py` (commission conformance) | 53 tests + 2 subtests, **all passing** (0 failures) |
| Full unit regression suite | **10,247 passed / 12 skipped / 0 failures** (~5 min run) |
| Sanity: `scripts/chord-sanity-all` | **104/104**, 0 failed |
| Sanity: `scripts/chord-sanity tests` | **104/104**, 0 failed (equivalent to wrapper — L1-AC-03) |
| Sanity repeat runs | Stable, equivalent counts (FC-16) |
| `scripts/reconcile_grammar.py --check` | **PASS** (all guards; 1 pre-existing informational warning) |
| G4 header `spec_sha256` vs current `spec/chord.ebnf` | **MATCH** (`fd30150ab5439374516c724cd5764e80ee6ca96b6c4274e8ada20b1ca00c5147`) |
| XM8 lockdown (`tests/mvp/test_xm8_lockdown.py`) | **Red on exactly 6 entries** — 4 attributable to this commission + 2 pre-existing D-REQ-1 (see §3) |

The 12 unit skips are the pre-existing skip population (unchanged from the D1
baseline of 12 skips). No new skips were introduced.

## 2. Digest ledger (pre vs post, attribution per file)

### Modified surfaces (this commission)

| Surface | Opening SHA-256 (D1) | Resulting SHA-256 | Attribution |
|---|---|---|---|
| `chorais/runtime/runtime_loop.py` | `c8af6cd127bcf978b30fcf3447c55e771177753d5bc06144f903bb3c4e0e49b9` | `45465b54c5c86bf6639d868c066e6487b799c347692e0164cba9667da076820c` | RC-FCP-1: empty-scope refusal (`_refuse_empty_scope_aggregate`, ~L1224) + refusal path (~L419) |
| `chord/ir/builder.py` | `0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25` | `2bf83b4210f45335731dac98451161b9e82422cf28269f35b67d9077dc146c2e` | RC-FCP-1: `_extract_level_s_strategy` (~L1668), vocabulary-neutral carriage |
| `chord/parser/ast.py` | `d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768` | `5dab9f084915dd1e1945544a814a3e9ac4bda44ab759ee12369d522dd526a5e8` | RC-FCP-1: `AggregateQualifierAST.strategy` (13-line diff vs backup, all additive) |
| `chord/parser/generated/ChordParser.py` | `6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825` | `9d5ba6c27bd777b5cd37cfdfe6f242fe4ec99a980692b831952bdc77d35a2c29` | RC-FCP-1: regenerated via `scripts/rebuild_chord_parser.sh` (canonical, mandatory) |

### Modified surfaces NOT in the XM8 manifest (unpinned, no re-freeze needed)

| Surface | Resulting SHA-256 | Note |
|---|---|---|
| `chord/grammar/Chord.g4` | `fc0ec6b8eaf1242b06b2349072d7212c4a8fd720e4b1d4ced9a608102fa66956` | Generated from generator grammar_text (G4-first) |
| `spec/chord.ebnf` | `fd30150ab5439374516c724cd5764e80ee6ca96b6c4274e8ada20b1ca00c5147` | Aligned; referenced by G4 header digest |
| `scripts/generate_chord_g4_from_spec.py` | `24390274e872a6d83053a3ec27264c2afdef2e28032b640fffa124b569f0542d` | Generator grammar_text amendment |
| `chord/parser/generated/Chord.interp`, `ast_model_v2.json`, `ast_model_v2.py` | `463dcee895c4949027a47b0944da554a73172191074a5929c5262dcb43ac55fb` (v2.py) | Regeneration artefacts; `ast_model_v2.py` carries the strategy field carriage |

### Pinned surfaces verified UNCHANGED (post-change digests == opening digests)

| Surface | SHA-256 | Status |
|---|---|---|
| `chorais/runtime/parallel_coordinator.py` | `59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f` | UNCHANGED (C-7a coordinator hole remains pinned/untouched) |
| `chord/parser/generated/ChordLexer.py` | `cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25` | UNCHANGED (no new tokens) |
| `chord/parser/generated/ChordVisitor.py` | `87f3a29ef08d1cd7788b2d7bf28d930be02e97fd8102d7dfb60cf2f9042ecfe7` | UNCHANGED (git-verified; note: D1 table contains a one-character transcription error `cf3` — authoritative value is `cf2` as recorded in D2 evidence and confirmed live here) |
| `tests/fixtures/mvp/lockdown_manifest.json` | `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` | UNCHANGED (manifest untouched; §13.2 — re-freeze execution is a separate Authority act) |
| `chorais/scena/ast.py` | `e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331` | UNCHANGED |

## 3. Lockdown discrepancy accounting (6 red)

| # | Entry | Classification |
|---|---|---|
| 1 | `chorais/runtime/runtime_loop.py` | Attributable — RC-FCP-1 empty-scope refusal (§7.1 commissioned behaviour) |
| 2 | `chord/ir/builder.py` | Attributable — RC-FCP-1 strategy carriage |
| 3 | `chord/parser/ast.py` | Attributable — RC-FCP-1 aggregate qualifier strategy field |
| 4 | `chord/parser/generated/ChordParser.py` | Attributable — RC-FCP-1 regenerated parser |
| 5 | `tests/golden/errors/ir_error.chord` (`89c15117…`) | **Pre-existing D-REQ-1** — unresolved at opening; recorded in D1 §13.1; NOT attributable to this commission; NOT fixed (no authority) |
| 6 | `tests/golden/errors/validation_error.chord` (`583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333`) | **Pre-existing D-REQ-1** — same posture as #5 |

The re-freeze request (D15) covers **only #1–#4**. #5–#6 remain an open
Authority dependency (D-REQ-1) outside this commission's ledger.

## 4. Preservation verification (§11.1 opening-state checks)

- Fixture count at opening: 95 (87 positive + 8 marked parser-negatives) — matched.
- Marked-negative population: 8 at opening → 11 now (3 additive marked
  negatives authorised by this commission's fixture requirements); no existing
  negative reclassified.
- AST preservation: backup at `.generated-backup/2026-12-14/120542/`; diff vs
  live `ast.py` is exactly 13 lines, all RC-FCP-1 additive changes; previously
  accepted AST behaviour (incl. parallel qualifier visitor) intact (D5).
- Reconcile guards all green (G4/EBNF equivalence, D4).

## Result

**All relevant regression suites green; all drift attributed; pinned surfaces
untouched; re-freeze request population is exactly the 4 attributable
manifest-member files.** Gate AG-G8 (regression) and AG-G9 (preservation)
evidence complete.
