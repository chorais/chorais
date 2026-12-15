# D2: Grammar and Rebuild Script Assessment
Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01

## scripts/rebuild_chord_parser.sh — verified behaviour (§4/D2 of RC-WS4-6 discipline)

1. **Backup** — unconditionally snapshots `chord/grammar/Chord.g4`, `spec/chord.ebnf`,
   `scripts/generate_chord_g4_from_spec.py` and the whole `chord/parser` tree
   (excluding `__pycache__`) into `.generated-backup/<date>/<time>/` before any
   change. The script backup is **supplementary**; the git HEAD `12ae3728` baseline
   plus pre-change digests in D1 are the independent preservation mechanism.
2. **Reconcile hard gate** — `scripts/reconcile_grammar.py --check` runs BEFORE
   regeneration. Verified guard semantics: G1 is **keyword-surface equality**
   (G4 word-keyword/punctuation literals vs EBNF word keywords). This commission
   reuses the existing `strategy` keyword (`scenaStrategyQualifier`) and
   introduces **no new tokens**, so the keyword surface is unchanged by the
   amendment; the gate is insensitive to qualifier-structure changes and passes
   with both sources amended. Sequence implication: the generator's inline
   grammar_text is amended first (G4-first), EBNF aligned second, then the
   rebuild runs (identical to the accepted RC-WS4-6 interpretation).
3. **Generation** — deletes stale `chord/parser/generated/Chord*` artifacts, then
   runs `generate_chord_g4_from_spec.py` (writes `chord/grammar/Chord.g4` from the
   inline grammar_text — the authoritative G4 source) and
   `generate_ast_model_from_spec.py` (writes `ast_model_v2.{json,py}`).
4. **ANTLR** — `antlr` (or `antlr4`) generates Python3 parser bindings with
   `-visitor -no-listener` into `chord/parser/generated`. ANTLR verified present:
   `/opt/homebrew/bin/antlr`. Post-check ensures no artifacts leak outside
   `chord/parser/generated`.
5. **Post sanity** — runs `scripts/chord-sanity tests --summary` at the end.
6. **Files NOT touched by the script** — `chord/parser/ast.py` (hand-maintained),
   `chord/ir/builder.py`, `chorais/**`. Manual edits to those files are the
   Executor's responsibility and are digest-tracked in D1/D14.

## Grammar sources located (G4-first change point)

- **Authoritative G4 source**: inline `grammar_text` in
  `scripts/generate_chord_g4_from_spec.py` (~L495–540). Current:
  `scenaAggregateQualifier : GT AGGREGATE (timeoutClause)? ;`
- **Generated G4**: `chord/grammar/Chord.g4` (generated artifact, digest
  `caf62473…` matches accepted frozen baseline).
- **EBNF**: `spec/chord.ebnf` L487–488 `ScenaAggregateQualifier ::= ">" _ "aggregate" _ (TimeoutClause)? ;`

## Carriage chain verified present (reuse targets)

- `chord/parser/ast.py`: `AggregateQualifierAST` (L648, carries RC-WS4-6 timeout
  fields), visitor `visitScenaAggregateQualifier` (L1528), parallel precedent
  `visitScenaParallelQualifier` strategy extraction (L1496–1499).
- `chord/ir/builder.py`: `_extract_parallel_qualifier` (strategy precedent
  L1549–1554), `_extract_level_s_timeout` (RC-WS4-6 Level-S fallback pattern
  L1635–1659), StageIR field `parallel_strategy` (L1179).
- `chorais/scena/ast.py` `from_effective_ir` L431–436: writes `parallel_strategy`
  into `stage_scheduling_keys` **generically for any stage**.
- `chorais/runtime/runtime_loop.py` `_flush_deferred_participants` L896–928:
  aggregate branch already parses `join_cfg["parallel_strategy"]` via
  `parse_strategy` and passes `strategy`/`quorum_n` to `ParallelCoordinator().join`.
- Coordinator deciders `_decide_all/first/any/named/quorum` (L317–391) — no
  coordinator changes required.

## Script authority compliance (§5.2)

The canonical script is used as-is. No ad hoc generation, no script modification,
no selective regeneration. Exit code treated as necessary, not sufficient
(AST preservation gate in D5).
