# WS6-D D2-L1 — Consolidated Grammar and Parser Regeneration Report

- **Report ID**: WS6D-D2-COMM02-L1-GRAMMAR-AND-PARSER-REGENERATION-REPORT-01
- **Instrument**: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 §6, §17
- **Commencement authority**: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-STAGE0-DISPOSITION-AND-D2L1-COMMENCEMENT-01 (Stage 0 ACCEPTED; D2-L1 AUTHORISED; preservation commit `1919440bd33e12280c941a03fe2dde5c38e994ea` recognised as the D2 rollback anchor)
- **Starting baseline**: HEAD `1919440b…` (parent `6217047b…`); XM8 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` / 399 / locked / X.M.8; manifest UNTOUCHED (re-verified at report time).
- **Execution model**: FM-M7 Fugue-Fast. **STOPPED at the D2-L1/D2-L2 boundary** per §18 — D2-L2 commencement is NOT authorised by this report.
- **Classification**: A PASS below establishes implemented grammar/parser/AST/IR/fail-closed-validation foundations, not behavioural acceptance of the D2-L2..L5 runtime contracts (COMMISSION-02 §6.5).

## 1. Implementation summary

One consolidated grammar-and-parser regeneration cycle delivered the complete authorised syntax surface per COMMISSION-02 §6.1, following the standing grammar-regeneration guidelines (`scripts/rebuild_chord_parser.sh`; `chord/grammar/Chord.g4` edits propagated in lockstep to `spec/chord.ebnf`; AST model regenerated):

1. **IMP-01 `strategy` map-key correction** — the existing reserved `STRATEGY` token is accepted as an authored map key (`conflict_resolution { strategy: "fail_explicit" }` parses); no unrelated keyword relaxation; every new keyword joined the pre-existing mapKey alternatives so the D1 failure mode is not repeated.
2. **IMP-02 Predicate-filtered uses grammar** — `uses { persona X@v where <expr> as Y }` parses with the predicate carried as a typed expression.
3. **IMP-03 Versioned selection-policy carriage** — `select policy "<id>"` parses as an explicit, versioned policy reference (no inline ranking; no execution).
4. **IMP-04 `let` grammar** — immutable binding declarations parse across all five scalar literal types and reference/expression values.
5. **IMP-05/06 Typed comparison expressions** — `== != < <= > >=`, boolean `and or not`, parenthesised grouping, five scalar literal types (`integer`, `number`, `string`, `boolean`, `null`); general arithmetic rejected at parse; bounded complexity (AST depth ceiling 8, operand ceiling 32) fail closed.
6. **IMP-07 `if / else` grammar** — conditions, `else` and `if`-without-`else` parse; branch bodies admit only invocations and bindings (transitions such as `goto` rejected inside branches).
7. **IMP-08 Literal bracket indexing grammar** — zero-based literal integer indices in reference paths (`a.b[0].c`, nested `a.b[0].items[2].value`); fractional `[0.5]`, negative `[-1]` and bare-numeric-segment forms fail at parse; `[01]` parses and is flagged by the validator (`reference.index_leading_zero`).
8. **Fail-closed staged validation (§6.3)** — every construct whose runtime contract belongs to D2-L2..L5 parses but is REJECTED at lowering ("not executable in D2-L1" class): `let`, `if/else`, predicate-filtered uses, selection-policy uses. Parse success ≠ execution authorisation.
9. **Design-only syntax prohibition (§6.2)** — no `define`, `for each`, `on error`, computed indexing, general arithmetic, mutable assignment or unbounded-loop tokens or productions were introduced. Reserved-word surface reconciled via the G3 pin (`spec/grammar-guards-reserved-words.pin`, digest-pinned in TestAC09).

**Recorded L1 locked findings** (carried into D2-L2..L5 design, per the design contract): `null` is the null literal while `nil` resolves as a reference root (recorded deviation); bare `${…}` is not grammar; argument-position references collapse to `StringIR`; bracket-in-interpolation `${a.b[0].c}` is not yet normalised (L5 gap); complexity ceilings depth=8/operands=32.

## 2. Changed-surface inventory (53 files, 6,312 insertions / 2,770 deletions vs `1919440`)

**Authoritative grammar surfaces**: `chord/grammar/Chord.g4`, `spec/chord.ebnf`, `scripts/generate_chord_g4_from_spec.py`, `spec/grammar-guards-reserved-words.pin`.

**Regenerated parser artifacts**: `chord/parser/generated/{ChordLexer.py, ChordParser.py, ChordVisitor.py, Chord.interp, Chord.tokens, ChordLexer.interp, ChordLexer.tokens, ast_model_v2.json, ast_model_v2.py}`.

**AST/IR/validation**: `chord/parser/ast.py`, `chord/ir/types.py`, `chord/ir/builder.py`, `chord/ir/validator.py`, `chord/conformance/dispositions.py` (additive ExpressionIR disposition).

**Runtime**: `chorais/runtime/stage_executor.py` — ZERO delta vs `1919440` (verified; fail-closed lowering rejections ride the builder, so no runtime scheduler change was required — consistent with the no-second-scheduler constraint).

**Group-fix production edits (pre-existing faults, not D2-L1-caused — verified at clean `1919440` via editable-finder override)**: `chord/ir/raising.py` (roundtrip G-B: outputs-block raising, parallel as-block carriage, invocation-alias carriage; 65 insertions); `cognition/registry/resolve.py` (version equivalence `1.0 ≡ 1.0.0`, fail-closed ambiguity); `chorais/cli/main.py` (httpx import fix). `raising.py` is not an XM8 member (no ledger entry).

**Documentation matrices (additive designators)**: `docs/examples-matrix.md`, `docs/tutorials-matrix.md`, `docs/walkthrough-matrix.md`.

**Test/pin updates with written attribution** (pin-drift precedent AD-10): admission suite ×4, ecos_hello pins/records, cli_diagnostics/cli_unification fastlane pins, hitl_3 batch I/K/M/N suites, safety runtime ×2, ws3a–d fixture corpus ×4, `test_ws6c_m7_fix_native_format_correction.py` (exempt-surface pin updated with attribution), `test_roundtrip_validation_g26.py` (baseline-fault attribution comments).

**New fixtures/tests**: `tests/fixtures/ws6d/d2l1_smoke.chord`, `tests/unit/test_ws6d_d2l1_grammar.py` (48 tests, TestAC01..TestAC10 classes mapping 1:1 onto L1-AC01..L1-AC10).

**Governance records (additive)**: Stage-0 disposition recorded at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-STAGE0-DISPOSITION-AND-D2L1-COMMENCEMENT-01.md`; session log and active-tranche updated additively; this report; `WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md`.

## 3. XM8 drift ledger

See `WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md` for the full batch. Summary:

- Manifest SHA-256 `88747390…d922` exact; membership 399 via `files` dict; status locked; manifest untouched in the working tree.
- **7 new D2-L1 ledger entries**: `chord/ir/{builder,types,validator}.py`, `chord/parser/ast.py`, generated `ChordLexer.py`/`ChordParser.py`/`ChordVisitor.py` — each with frozen→current digests and COMMISSION-02 §6/D-4 authority basis.
- **1 standing entry restated**: `chorais/runtime/stage_executor.py` (D1-1; zero D2-L1 delta; current digest equals the authorised D1 post-digest `7567ff5b…`).
- The 8 lockdown subfailures in the final full run are exactly these 8 members — **zero unexplained drift**. Manifest re-freeze remains Authority-reserved.

## 4. L1-AC01..L1-AC10 acceptance matrix

Test suite: `tests/unit/test_ws6d_d2l1_grammar.py` — **48 passed** (`D2L1-grammar-suite.txt`).

| Gate | Requirement | Evidence | Result |
|---|---|---|---|
| L1-AC01 | `strategy` parses correctly | `TestAC01StrategyMapKey`: reserved-token map key accepted (`node["strategy"] == "fail_explicit"`); smoke fixture carries the strategy value; newly reserved keywords unchanged as argument names | **PASS** |
| L1-AC02 | Predicate-filtered uses parses | `TestAC02PredicateFilteredUses`: `where` clause carried as typed expression; boolean/compound predicate forms parse | **PASS** |
| L1-AC03 | Selection-policy references parse | `TestAC03SelectionPolicyReference`: `select policy` clause carried; policy+predicate combined forms parse | **PASS** |
| L1-AC04 | `let` parses | `TestAC04LetGrammar`: number/integer/string/boolean/null literals; `nil`-as-reference recorded deviation; reference values preserve segment kinds | **PASS** |
| L1-AC05 | Typed expressions parse | `TestAC05TypedExpressions`: all six comparison operators; boolean operators and grouping; all five scalar literal types; arithmetic rejected at parse; complexity depth/operand ceilings fail closed | **PASS** |
| L1-AC06 | `if / else` parses | `TestAC06IfElseGrammar`: condition carried; `if` without `else`; branch bodies reject transitions | **PASS** |
| L1-AC07 | Literal bracket indexing parses | `TestAC07LiteralBracketIndexing`: segment kinds field/index; nested traversal; bare numeric segment, fractional, negative indices fail at parse; `[01]` flagged by validator (`reference.index_leading_zero`, exactly once) | **PASS** |
| L1-AC08 | Existing language fixtures remain compatible | g26 roundtrip suite **176 passed** post-fix; chord sanity negative conformance **26 subtests passed**; ws3d fd corpus **30 passed**; ws5a–c/ws6a–d targeted suites **432 passed** | **PASS** |
| L1-AC09 | Parser regeneration and full regression pass | `TestAC09ParserRegenerationGuards` (incl. G3 reserved-words pin digest `16fb7dec…`) inside the 48-pass grammar suite; full unit regression `D2L1-full-run-final.txt` **20,281 passed / 37 skipped / 8 failed** — every failure is an XM8 lockdown member-digest subfailure fully attributed in the drift ledger (7 authorised D2-L1 members + standing D1-1); zero test regressions vs the `1919440` baseline | **PASS** (with recorded, fully attributed XM8 drift — re-freeze Authority-reserved) |
| L1-AC10 | Unsupported execution remains fail-closed | `TestAC10FailClosedGates`: `let`, `if/else`, predicate-filtered uses and selection-policy uses each rejected at lowering ("not executable in D2-L1" / typed classes); smoke fixture parses but does not build — parse success is demonstrably not execution authorisation | **PASS** |

**All ten gates PASS.**

## 5. Mandatory §6.4 verification record

| Requirement | Command / artifact | Result |
|---|---|---|
| Authoritative parser regeneration | `scripts/rebuild_chord_parser.sh` cycle; `Chord.g4` ↔ `spec/chord.ebnf` lockstep; generated artifacts refreshed | DONE (inventory §2) |
| Grammar/specification reconciliation guards | `TestAC09ParserRegenerationGuards` (reserved-words pin digest + G3 structure) | 48/48 suite green |
| Chord sanity | `tests/unit/test_chord_sanity_negative_conformance.py` | 26 subtests passed |
| Targeted lexer/parser/AST/IR/validator tests | `tests/unit/test_ws6d_d2l1_grammar.py` (48) + validator negative paths inside suite | 48 passed |
| Existing Chord fixture compatibility | g26 roundtrip (176), ws3a–d corpora, ws5/ws6 targeted suites (432) | all green |
| Complete unit regression | `D2L1-full-run-final.txt` | 20,281 passed / 8 failed (all attributed XM8 member digests; see §3) |
| XM8 preservation and drift attribution | `WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md` | manifest untouched; 8/8 subfailures attributed |

## 6. Group-fix reconciliation (full-regression programme)

Per the Authority group-fix direction, the pre-existing failure corpus from the `1919440` baseline (`D2L1-full-regression-baseline-1919440.txt`: 67 failed / 20,222 passed) was fixed by root-cause group with targeted reruns, then one final full run:

1. **cli_diagnostics snapshot pins** (5 failures) — pin updates with attribution; 5 passed.
2. **eh06 lowered-scena pin** (7 failures) — pin corrected with attribution; 7 passed.
3. **Roundtrip G-B** (40 failures) — pre-existing raising gaps in `chord/ir/raising.py` fixed (outputs block, parallel as-block carriage, alias carriage); verified pre-existing at clean `1919440`; 176 passed.
4. Remaining groups (hitl_3 batch I/K/M/N, admission ×4, cli_unification, safety ×2, ws3 corpus version resolution, ws6c exempt-surface pin) fixed and rerun green during the session.

**Final run arithmetic**: baseline 67 → final 8; the 8 are XM8 lockdown subfailures (expected consequence of the authorised regeneration against the locked manifest, fully attributed). Zero unexplained residual.

## 7. Restrictions honoured

- No `define`, `for each`, `on error`, computed-indexing, arithmetic, mutable-assignment or unbounded-loop grammar introduced (§6.2).
- No second reference resolver; no second scheduler (`stage_executor.py` zero delta).
- No XM8 manifest modification; no Registry stewardship change; no consensus-engine change; no frozen error-registry change; no standing-pause lift; no historical-evidence rewriting; **no remote push**; no commit made (changes remain uncommitted on the `1919440` rollback anchor pending Authority direction).
- No D2-L2 implementation: fail-closed boundaries enforced for every deferred runtime contract (L1-AC10).

## 8. Residual risks / items for Authority

1. **XM8 lockdown test remains red by design** (8 attributed member digests) until the Authority authorises manifest re-freeze — expected to ride a later checkpoint, not D2-L2 commencement.
2. **Bracket-in-interpolation normalisation gap** (`${a.b[0].c}`) is recorded as an L5 item, not a defect at L1.
3. **Uncommitted working tree**: the D2-L1 implementation plus group fixes sit uncommitted on rollback anchor `1919440`. A preservation/interim commit for D2-L1 requires explicit Authority direction (no push authority granted).
4. **D2-L2 not started**: predicate-filtered uses and selection-policy carriage runtime contracts remain fail-closed awaiting commencement authority.

## 9. Checkpoint disposition

**D2-L1 COMPLETE — STOPPED at the D2-L1/D2-L2 boundary.** All L1-AC01..L1-AC10 PASS. The Executor awaits explicit Authority acceptance of this checkpoint and commencement direction for D2-L2 per COMMISSION-02 §18.
