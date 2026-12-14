# D5: Parser Regeneration and AST Preservation Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed · Date: 2026-12-14

## §5.4 Pre-regeneration preservation

- Pre-change `chord/parser/ast.py` digest:
  `d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768`
  (matches the accepted RC-WS4-6 re-freeze baseline).
- Previously accepted manual AST modifications: the RC-WS4-6 Level-S timeout
  carriage in the wait/aggregate qualifier visitors (timeout fields) and all
  earlier accepted AST behaviour.
- Independent recoverable copy: the canonical rebuild script's mandatory
  step-0 backup — `.generated-backup/2026-12-14/120542/` (full snapshot of
  `chord/parser/`, `chord/grammar/`, `spec/`, `scripts/` created before any
  regeneration; backup behaviour inspected in D2).
- Backup copy digest verified equal to the pre-change digest
  (`d466f393…`) before regeneration proceeded.

## Regeneration

- Single canonical invocation: `bash scripts/rebuild_chord_parser.sh`
  (§5.2). Exit 0. Backup: `.generated-backup/2026-12-14/120542/`.
- Reconcile hard gate passed (D4). ANTLR regenerated `ChordParser.py`,
  `ChordVisitor.py`, `ChordLexer.py`, `Chord.interp`, `ast_model_v2.{json,py}`
  into `chord/parser/generated/` only.

## §5.4 Post-regeneration comparison

`diff .generated-backup/2026-12-14/120542/chord/parser/ast.py chord/parser/ast.py`
— **13 diff lines total**, all attributable to the RC-FCP-1 strategy carriage:

1. `AggregateQualifierAST.strategy: str | None = None` field plus
   conditional serialisation into `to_dict()` (`result['strategy']`) — the
   `strategy` key is present **only when authored** (preserves the accepted
   no-strategy AST shape for every existing form).
2. Aggregate visitor: extraction of the optional strategy identifier via
   `ctx.scenaStrategyQualifier().IDENTIFIER().getText()`, mirroring the
   existing parallel-qualifier visitor pattern.

**No other AST change.** All previously accepted AST modifications (RC-WS4-6
timeout carriage and earlier) remain byte-identical: they appear in both the
backup and the regenerated-with-manual-carriage file. The existing parallel
qualifier visitor is unchanged.

## Generated-parser integrity

| File | Pre (D1) | Post | Status |
|---|---|---|---|
| `ChordParser.py` | `6345a102…` | `9d5ba6c2…` | regenerated (authorised) |
| `ast_model_v2.py` | `11a23069…` | `463dcee8…` | regenerated (authorised) |
| `ast_model_v2.json` | — | changed | regeneration byproduct |
| `Chord.interp` | — | changed | regeneration byproduct |
| `ChordVisitor.py` | recorded `87f3a29e…cf**3**…`* | `87f3a29e…cf**2**…` | **UNCHANGED in git** — D1's recorded value carries a one-character transcription error (footnoted in D1); `git diff HEAD` shows the file unmodified, so the on-disk file equals its pre-change state |
| `ChordLexer.py` | `cfc9c0c6…` | `cfc9c0c6…` | **UNCHANGED** — no new tokens (§5.3) |

\* see D1 footnote.

## Preservation test evidence

- Existing AST and parser regression suites: green (full unit run, D14 —
  10,247 passed / 12 skipped, 0 failures), including the 33 LST conformance
  tests, 87 round-trip tests, 240 RC-WS4-6 regression tests and the tree-sitter
  corpus 8/8 where exercised by the unit suite.
- New strategy chain tests (`TestAggregateStrategyChain`, AG-01..06,
  AG-10..12) prove the aggregate AST receives `strategy` exactly when
  authored and that wait/parallel qualifiers are unchanged
  (`test_ag_wait_and_parallel_qualifiers_unchanged`).

## Conclusion

A successful rebuild exit code was NOT treated as sufficient evidence; the
byte-level AST comparison, unchanged-lexer/pinned-surface digests and the
green regression suites together satisfy §5.4 and AG-G2. ST-02 (existing AST
modifications lost during regeneration): NOT TRIGGERED.
