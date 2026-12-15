# D4: G4/EBNF Equivalence Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed · Date: 2026-12-14

## Mechanism

`scripts/rebuild_chord_parser.sh` enforces G4/EBNF equivalence as a HARD GATE
(step 1): `scripts/reconcile_grammar.py --check` compares the generator's
inline `grammar_text` (source of truth) with `spec/chord.ebnf` across guards
G1–G7 and aborts the rebuild on any keyword drift. The canonical rebuild for
this commission executed with this gate passing.

## Evidence

`python3 scripts/reconcile_grammar.py --check` (re-run 2026-12-14, post-implementation):

- G1 keyword-surface: PASS — G4 word literals 104, EBNF word keywords 104
  (one informational warning, pre-existing: `\\\\` punctuation note).
- G2 persona-freeze: PASS — 47 / 47.
- G3 reserved-words: PASS — 104-word reservation set.
- G4 mapkey-reference: PASS — 92 / 92.
- G5 colon-policy: PASS — 79 colon-bearing G4/EBNF pairs compared.
- G6 orphan-rules: PASS — G4 190 parser / 122 lexer rules; EBNF 217 productions.
- G7 heredoc-parity: PASS.

**RESULT: PASS — all guards green.**

## Generated-artefact binding

`chord/grammar/Chord.g4` header records the source EBNF hash:

```
 * Generated from spec/chord.ebnf
 * spec_sha256: fd30150ab5439374516c724cd5764e80ee6ca96b6c4274e8ada20b1ca00c5147
```

`shasum -a 256 spec/chord.ebnf` →
`fd30150ab5439374516c724cd5764e80ee6ca96b6c4274e8ada20b1ca00c5147` — exact
match: the generated G4 provably derives from the aligned EBNF, and the
aggregate-qualifier production is textually identical in both sources (D3).

## Conclusion

G4 and EBNF are reconciled and semantically equivalent for the amended
grammar. ST-03 (G4/EBNF cannot be reconciled): NOT TRIGGERED.
