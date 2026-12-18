# WS6-D D2-L5: Literal Ordinal Indexing and D2 Integration — Implementation Report 01

**Instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 (§12), L4 checkpoint disposition §5–8
**Executor:** Zed
**Milestone:** D2-L5 (final D2 milestone)
**Baseline:** commit `cecf2896` (L4 checkpoint `81793d61` + hash-record), clean tracked tree
**Status:** COMPLETE — submitted for Authority L5/final-D2 checkpoint acceptance

## 1. Headline determination

**D2-L5 required zero product-source modification.** Literal zero-based bracket
indexing was verified as delivered by construction across the accepted D2
implementation stack:

| Layer | Surface | D2-L5 evidence |
|---|---|---|
| Grammar | `chord/grammar/Chord.g4` `reference : mapKey referenceSuffix*`, suffix `DOT mapKey \| LBRACKET NUMBER_LITERAL RBRACKET` | `a.b[0].c` parses in let and condition positions; `[-1]`/`[0.5]`/bare `.0` are parse errors (D2-L1 regeneration, unmodified) |
| AST | `chord/scena/ast.py` `_validate_literal_index_text` | fractional/signed/empty index text gated at parse; leading-zero admitted to validator/runtime by design |
| Lowering | `chord/ir/builder.py` | operand dicts carry `path` + `segment_kinds` with `"index"` kinds; lexical deep-walk indexing statically rejected (lexical values are scalar) |
| Runtime | `chorais/runtime/stage_executor.py` `_resolve_binding_reference_operand` → `_ws3a_resolve_authored_value` → `_lookup_path` → `WS6C_SEQUENCE_INDEX_RE` | zero-based `(list, tuple)` indexing through the single reconstructed-marker WS-3 resolver; mappings resolve by key first |
| Conditionals | D2-L4 conditional pre-pass | indexed references and indexed comparisons evaluate as ordinary typed operands; Boolean-only admissibility preserved |

No file outside `tests/` was touched. Consequently **zero new XM8 drift** was
created (drift-ledger L5 addendum) and every L4 fixed pin is preserved
byte-identically.

## 2. Changed-surface inventory

| Path | Change |
|---|---|
| `tests/unit/test_ws6d_d2l5_indexing.py` | NEW — 28 tests + 6 subtests (F-L5-01..F-L5-28, L5-AC01..AC10) |
| `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6D-D2-COMM02-L5-INDEXING-INTEGRATION-REPORT-01.md` | NEW — this report |
| `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md` | APPENDED — L5 addendum (zero new entries) |
| `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/D2L5-full-run-final.txt` | NEW — final D2 full-regression artifact |

Product source, XM8 manifest, generated parser artifacts, grammar
specifications, Registry, consensus engine: **unmodified** (`git status` shows
zero tracked-file modifications).

## 3. L5-AC01..AC10 acceptance matrix

| Gate | Requirement | Fixtures | Result |
|---|---|---|---|
| L5-AC01 | Literal `[0]` indexing works | F-L5-01..03 | **PASS** |
| L5-AC02 | Nested indexing works | F-L5-04 | **PASS** |
| L5-AC03 | Bracket/numeric-segment compatibility preserved | F-L5-05..07 | **PASS** |
| L5-AC04 | Mapping-key semantics unchanged | F-L5-08, F-L5-09 | **PASS** |
| L5-AC05 | Negative/fractional indices rejected | F-L5-10..14 | **PASS** |
| L5-AC06 | Out-of-range access fails explicitly | F-L5-15, F-L5-16 | **PASS** |
| L5-AC07 | Unsupported-container indexing fails explicitly | F-L5-17..19 | **PASS** |
| L5-AC08 | Indexing works with let and if | F-L5-20..23 | **PASS** |
| L5-AC09 | WS-3 resolver and replay compatibility preserved | F-L5-24..26 | **PASS** |
| L5-AC10 | Targeted integration regression passes | F-L5-27, F-L5-28 + §5 suites | **PASS** |

**10/10 PASS.**

## 4. Fixture evidence highlights (F-L5-01..F-L5-28)

All 28 fixtures carry executable assertions; none passes on parse success
alone. File: `tests/unit/test_ws6d_d2l5_indexing.py`.

- **F-L5-01** `let first = stages.Src.outputs[0]` lowers to path
  `["stages","Src","outputs","0"]`, kinds `["field","field","field","index"]`;
  runtime resolves the typed string `"ship it"` through the reconstructed
  marker `${stages.src.outputs.0}` (journalled `binding_resolved`,
  `provenance: lexical_binding`).
- **F-L5-02** integer `3` and float `0.8` survive indexed access; binding
  metadata carries the shared Chord category `number` for both (D2 shared
  `_type_category` vocabulary) while the ws3a resolved events evidence
  preserved Python identity (`resolved_type: "int"` / `"float"`).
- **F-L5-03** zero-based addressing: `[1]` returns the second element.
- **F-L5-04** `stages.Src.items[0].items[2].value` lowers with interleaved
  `index`/`field` kinds (7 segments, 7 kinds) and resolves the nested value.
- **F-L5-05** bracket lowering produces exactly the dotted path the WS6-C
  numeric-segment carrier uses — the two surfaces agree by construction.
- **F-L5-06/F-L5-07** the bound value and the equivalent interpolation marker
  argument (`${stages.src.outputs.0.statement}`,
  `${stages.src.items.0.items.2.value}`) resolve to the identical value at
  dispatch through the same WS3-A contract (single resolver).
- **F-L5-08** a `"0"` mapping key resolves by key — indexing never
  reinterprets numeric mapping keys as positions.
- **F-L5-09** mapping without the `"0"` key → canonical
  `binding.reference.unresolved_path`; no silent reinterpretation.
- **F-L5-10..12** `[-1]`, `[0.5]`, bare `.0` are parse errors in BOTH let and
  condition positions (6 subtests).
- **F-L5-13** `[01]` parses (lexer admits the token shape) but is never a
  canonical index: runtime fails closed with
  `binding.reference.unresolved_path` against a two-element sequence (no
  fallback to index 1).
- **F-L5-14** on the interpolation carrier, the IR validator flags
  `reference.index_leading_zero` at `path[2]` (standing WS6-C guard).
- **F-L5-15** `[5]` out-of-range let binding: canonical unresolved-path
  error, lexical `binding_refused` event, zero provider calls.
- **F-L5-16** out-of-range condition reference: fails closed before any
  branch executes; zero provider calls.
- **F-L5-17/F-L5-18** indexing into a string and into a scalar integer both
  fail explicitly (`binding.reference.unresolved_path`; strings are never
  indexable per `WS6C_SEQUENCE_INDEX_RE` discipline).
- **F-L5-19** lexical deep-walk indexing `let b = a[0]` is statically
  rejected at lowering (`ValueError`; lexical values are scalar, L3
  contract).
- **F-L5-20/F-L5-21** indexed comparison `stages.src.metrics[0] >= 0.75`
  selects then (0.8) / else (0.5) through the typed expression evaluator;
  condition evidence journalled as Boolean.
- **F-L5-22** indexed condition resolving to a string → typed
  `expression.condition_not_boolean` before any branch executes.
- **F-L5-23** branch-local `let` with an indexed reference resolves within
  the branch scope (`scope: "branch"` evidence event) and does not leak.
- **F-L5-24** single-resolver evidence: the journalled ws3a resolved event
  carries the reconstructed dotted marker `stages.src.outputs.0.statement`
  with `origin: "authored_marker"` — the L3 single-resolver rule exercised
  through an index segment.
- **F-L5-25** deterministic double-run: identical binding evidence and
  identical provider requests.
- **F-L5-26** replay performs exactly the selected tool call and zero memory
  interaction (recording memory adapter raises on ANY access) — zero
  provider rediscovery.
- **F-L5-27** composite scena (let indexing + bracket-indexed if/else +
  branch invocations) parses, builds and validates (`RunChorusIR` run block
  supplied); IR carries the index kinds on both the binding decl and the
  conditional operand.
- **F-L5-28** WS6-C alias-indexed addressing unregressed: the M2 demo
  reference `stages.Deliberate.members.Rev.outputs.0.statement` resolves
  identically in dotted-carrier and bracket-let forms.

## 5. Regression results

| Suite | Result |
|---|---|
| `tests/unit/test_ws6d_d2l5_indexing.py` | 28 passed + 6 subtests |
| D2 targeted (L1 49, L2 48, L3 70, L4 37, WS6C 21) | 225 passed |
| Chord sanity (`test_chord_sanity_negative_conformance.py`) | 23 passed |
| **Final D2 full unit regression (COMMISSION-02 §15)** | **13 failed / 20,469 passed / 37 skipped / 1,630 subtests passed** (760.77 s) |

The 13 full-regression failures are exactly the 13 previously attributed XM8
lockdown subfailures (drift ledger: 1 × D2L4-1 `runtime_classes.py`, 7 ×
superseded D2-L3/L2 digests, 5 × unchanged carried-forward). **Zero new
failures, zero unexplained drift.** They remain recorded failures pending the
Authority-reserved (D7) re-freeze disposition — no relabelling.

Full-regression deltas vs L4 (20,441 passed / 13 failed): +28 passed (the new
L5 fixture file); failure count unchanged at 13.

## 6. Qualifications and recorded limitations (no product change)

1. **Uses-predicate index segments (accepted L2 contract).** The D2-L2
   candidate-attribute predicate evaluator intentionally rejects index
   segments (`uses_resolution.py` "index segments are not supported in
   candidate-attribute references" — typed error). This is an accepted L2
   boundary, recorded as a qualification; expanding predicate evaluation to
   indexed candidate attributes would be WS-LE scope.
2. **`${...}` in condition position (L4 disposition §6/D-8 assessment).**
   Supporting authored `${...}` markers in condition position would require a
   new grammar production (conditions author bare references). Smallest
   Authority proposal: **none needed** — the bare-reference form
   (`if stages.Src.items[0].reached`) is the accepted, fully functional
   condition surface; interpolation remains the argument/argument-container
   carriage. No grammar expansion implemented.
3. **Lexical deep-walk indexing statically rejected.** `let x = ...; x[0]` is
   rejected at lowering (lexical values are scalar, L3). Consistent with
   LANG-D18: the dotted form `a.b.01`-style runtime rejection applies to
   bracket carriers (`[01]` → `binding.reference.unresolved_path`).
4. **Binding metadata numeric category.** WS-3-carried numeric bindings carry
   the shared Chord category `number` for both ints and floats (D2 shared
   `_type_category`); Python identity is preserved and evidenced on the ws3a
   resolved event (`resolved_type: "int"`/`"float"`). Literal-authored
   bindings distinguish `integer`/`number` (L3 F-L3-01/F-L3-02). Recorded as
   an observation of the accepted shared-vocabulary carriage; no
   inconsistency in equality/comparison semantics (F-L3-16..19 all PASS).
5. **Smoke-fixture qualifications (carried from L4 §7).** Unversioned
   selection-policy reference and hyphenated provider key remain diagnostic
   qualifications; final disposition is recorded in the COMM02 completion
   return.
6. **Successor items (post-D2, recorded).** Documentation-corpus update for
   the new language/cluster directives, and the `stage Fan : tool` per-row
   `tool` prefix assessment — both recorded as post-D2 successors, not D2-L5
   work.

## 7. Certified-surface recommendation

Carried unchanged from L3/L4: `chorais/runtime/expression_evaluator.py`
remains a new, currently non-XM8-locked implementation surface. Recommendation
for the D7 certified-surface and re-freeze assessment: admit it as a certified
surface together with the D2 changes already ledgered (13 members). No
manifest expansion performed by this commission (prohibited).

## 8. Compliance statement

- No second WS-3 resolver; no second scheduler (F-L5-24 evidence).
- No computed indexing, general arithmetic, mutable assignment, `define`,
  `for each`, `on error` — all remain fail-closed.
- XM8 manifest untouched: SHA-256 `88747390c108…922`, 399 members, LOCKED.
- Standing pauses binding; no remote push; D3 not commenced.

**D2-L5 is complete and ready for Authority acceptance at the final D2
checkpoint. The commission-wide COMM02-AC01..AC24 matrix and D01..D18
completion package follow in WS6D-D2-COMM02-COMPLETION-RETURN-D01-D18-01.md.**
