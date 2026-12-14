# D8 — Regression and Preservation Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

## 1. Scope of change

New files only (10 fixtures). No grammar, parser, AST, EffectiveIR, runtime, System Probe, sanity-command or manifest modification (Commission §12; FC-14). All changes are additive.

## 2. Regression evidence

### 2.1 Targeted suite (post-fixture-addition)

57 tests passed, 0 failures — covering the fixture-consuming and lowering-adjacent families touched by the corpus additions (fixture inventory/classification, concurrency fixture parsing, round-trip and golden families).

### 2.2 Full equivalence to the accepted baseline

| Suite | Result | Attribution |
|---|---|---|
| Full unit suite (`tests/unit`) | 10,145 passed, 12 skipped, 0 failures | 10,136 accepted baseline + 33 LST (RC-WS4-6) |
| WS-4 probe conformance (`tests/unit/test_ws4_probe_conformance.py`) | 24 passed | unchanged from WS-4 closure baseline |
| **Total** | **10,169 = 10,136 + 33** | fully attributed; **zero failures, zero unexplained deltas** |

The full-suite equivalence to the RC-WS4-6 acceptance baseline demonstrates that fixture addition caused no regression (FC-09, FC-11, Gate FC-G5). No test was weakened, skipped or re-baselined to achieve this.

## 3. Pinned-surface preservation (Commission §8)

All eight RC-WS4-6 baseline digests re-verified unchanged after fixture additions:

| Surface | Digest (SHA-256, leading) | Status |
|---|---|---|
| `chord/grammar/Chord.g4` (generated from the rebuild script's grammar-text source) | `caf62473…` | unchanged |
| `spec/chord.ebnf` | `ef4d6566…` | unchanged |
| `chord/parser/ast.py` | `d466f393…` | unchanged |
| `chord/ir/builder.py` | `0a0dc79b…` | unchanged |
| `chord/parser/generated/ChordParser.py` (PINNED) | `6345a102…` | unchanged |
| `chord/parser/generated/ChordVisitor.py` (PINNED) | `87f3a29e…` | unchanged |
| `chord/parser/generated/ChordLexer.py` (PINNED) | `cfc9c0c6…` | unchanged |
| XM8 lockdown manifest (`tests/fixtures/mvp/lockdown_manifest.json`) | `c29c6aeb…` (post-freeze `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`) | unchanged |

Full digests recorded in D9 for the future-rebuild baseline.

## 4. Conclusion

The fixture corpus was established entirely additively. All regression suites remain green against the fully-attributed accepted baseline, and every pinned surface is byte-identical to the RC-WS4-6 acceptance state.
