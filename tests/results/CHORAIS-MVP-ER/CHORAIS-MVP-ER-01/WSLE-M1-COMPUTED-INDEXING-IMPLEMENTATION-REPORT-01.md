# WSLE-M1-COMPUTED-INDEXING-IMPLEMENTATION-REPORT-01

LE-M1 Typed Computed Indexing — Implementation, Strict Parser Regeneration, Fixture Populations, Regression and Acceptance Matrix (Deliverables D01..D16)

Executor: Zed (FM-M7 Fugue-Fast) · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01 · Workstream: WS-LE
Governing instrument: AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-COMPUTED-INDEXING-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-01 (recorded verbatim at `46c7172a`)
Accepted design evidence: WSLE-M0-ENTRY-SCOPE-AND-ITERATION-CONTRACT-ASSESSMENT-REPORT-01.md · Predecessor: WSLE-PRE-M1-PRESERVATION-BASELINE-REPORT-01.md (rollback anchor `46c7172a856a2e6133c808ad1ab22995e55713b9`)
Verification date: 2026-12-21 · Report recorded at HEAD `175cd4d7` (implementation state in working tree; committed locally in this report's recording commit)

---

## LE-M1-D01: Opening Baseline and Certified-Surface Register

**Opening state.** LE-M1 implementation began after the Authority accepted the pre-M1 preservation return and released LE-M1 (recording HEAD `175cd4d7`). At implementation start:

| Check | Result |
|---|---|
| Branch | `main` |
| HEAD | `175cd4d7` (WS-LE: PRE-M1 PRESERVATION RETURN ACCEPTED — LE-M1 RELEASED) |
| Pre-M1 rollback anchor | `46c7172a856a2e6133c808ad1ab22995e55713b9` (PRESERVATION commit, baseline HEAD `339625e1`) |
| WS-7 closure + LE-M0 acceptance | Verified recorded (preservation return D06) |
| XM8 posture at opening | `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` · 405 members · X.M.8 · LOCKED · 19 attributed, zero unexplained |
| M7 pins at opening | Three accepted preservation qualifications unchanged (no re-pin) |

**Certified-surface register** — commission §5 candidate surfaces, opening digest → final digest (post-implementation, independently recomputed via `shasum -a 256`):

| Surface | Opening SHA-256 (prefix) | Final SHA-256 (prefix) | Changed |
|---|---|---|---|
| `spec/chord.ebnf` | `1e1e3e3e50b302b3` | `7d8fee6713a94dc1` | ✓ |
| `scripts/generate_chord_g4_from_spec.py` | `dce2ee658cf5f082` | `7551f3995b303ae3` | ✓ |
| `chord/grammar/Chord.g4` | `f18faff6c299141e` | `7873746c44b5adf4` | ✓ |
| `chord/parser/ast.py` | `8c32aa37e02f2c16` | `281cab53f00d2b79` | ✓ |
| `chord/ir/builder.py` | `64f965e074d4cfac` | `682b0b696ceea73b` | ✓ |
| `chord/ir/validator.py` | `937e9a69c1eaf4b7` | `103681ca310a4685` | ✓ |
| `chord/ir/types.py` | `21d153daaf07393e` | `21d153daaf07393e` | unchanged |
| `chord/ir/effective_builder.py` | `6caa0aebc7e6c5d9` | `6caa0aebc7e6c5d9` | unchanged |
| `chorais/runtime/stage_executor.py` | `46c21b2e48df73bd` | `3212c0613636b5dc` | ✓ |
| `chorais/runtime/expression_evaluator.py` | `abd9c23cf045fb4c` | `d7fa046545436bf9` | ✓ (conditional surface, §5) |

Generated-artifact final digests: `ChordParser.py fc2221cf…`, `Chord.interp 0687ed61…`, `ast_model_v2.json 2f9a18d3…`, `ast_model_v2.py ec5c0cb5…`, `ChordVisitor.py 63e03003…`, `ChordLexer.py 0d43493a…`, `ChordLexer.interp d03af908…`, `Chord.tokens 8a9f3e17…`, `ChordLexer.tokens 8a9f3e17…`.

**Certified-surface addendum.** One surface outside the commission §5 candidate list required a minimum additive change: `chord/emitter/common.py` (`3bbc8f50…`). The where-predicate emitter renders reference segments from `segment_kinds`; computed-index segments (`kind: "computed_index"`) must round-trip as bracket form, otherwise authored computed indices in where-predicates would re-render as dotted field segments and re-parse incorrectly. The change is 5 lines in `_render_predicate_operand` (kind set extended from `("index",)` to `("index", "computed_index")` plus a provenance comment). Recorded as a certified-surface **addendum**, attributed in D13, and reported to the Authority here. No other out-of-list surface was touched.

**Minimum-change verification.** `chord/ir/types.py` and `chord/ir/effective_builder.py` required **no modification** — the additive `index_operands` channel rides the existing reference-operand dict without a new IR type, and EffectiveIR preserves the operand verbatim. Total product diff: 1,143 insertions / 420 deletions across 10 product surfaces + 9 test files.

## LE-M1-D02: Computed-Index Language Contract

**Authorised form.** `referenceSuffix` gains a third alternative: a bracket suffix may carry an expression. The literal alternative retains precedence:

```ebnf
ReferenceSuffix  ::= "." ReferencePart
                   | "[" _ IndexLiteral _ "]"
                   | "[" _ Expression _ "]" ;
```

- `${stages.Search.results[0].title}` — **unchanged** literal ordinal indexing (zero-based; leading-zero/fractional literals still parse-then-fail-closed).
- `let i = 2` then `${stages.Search.results[i].title}` — new computed indexing.
- Nested computed indices are supported (`${stages.Src.items[i].items[j].name}`), bounded by the existing expression-complexity ceilings.

**Semantics pipeline (single evaluator, single resolver).**

1. Authored reference parses; the computed segment carries raw operand source text plus a typed operand dict visited through the **single existing expression machinery** (complexity bounds included).
2. The operand channel (`index_operands`) is additive: references without computed segments remain byte-identical to the accepted D2 operand shape.
3. At binding/conditional evaluation, every computed operand is evaluated **left-to-right** through recursive reuse of the same `evaluate_expression_operand` — no second evaluator.
4. The evaluated value passes the typed non-negative-integer gate (`_gate_computed_index_value`).
5. The canonical decimal ordinal is spliced into the path as an ordinary literal `index` segment; downstream resolution is byte-identical to accepted literal indexing through the **single existing WS-3 resolver**.
6. Typed value and provenance are preserved unchanged from the accepted resolution path.

**Typed admissibility (IDX01..IDX12).** Bool-first gating: Python's `bool ⊂ int` subtype relationship SHALL NOT affect Chord semantics — the boolean check precedes integer admissibility, so `true` is rejected as `binding.index.boolean_rejected` regardless of Python type affinity. No implicit coercion; no Python-style negative wraparound; no non-finite acceptance; no silent substitution. Additive typed error codes: `binding.index.boolean_rejected`, `.negative_rejected`, `.float_rejected`, `.non_finite_rejected`, `.null_rejected`, `.string_rejected`, `.unsupported_expression`, `.missing_binding`, `.malformed_literal`. Out-of-range, scalar-target and empty/missing-collection failures ride the **existing canonical resolution errors** (no new taxonomy).

**Position restriction (fail-closed).** Computed indices are authorised ONLY in evaluated operand positions: binding values, conditional expressions, where predicates. Dotted-string consumers (marker-style authoring outside the operand channel) reject computed segments at AST construction with `wsle.computed_index.position` — a computed segment in such a position can neither resolve nor round-trip, so it fails closed (LE-LANG05). Lexical computed indexing is rejected at IR validation (`binding.lexical_index_segment`, extended to `computed_index`), consistent with the commission §4 rule that the minimum implementation prioritises WS-3-rooted references; extending indexing to immutable lexical bindings is **not** implemented and requires a materially broader binding contract — recorded as a successor dependency if ever commissioned.

## LE-M1-D03: Grammar and EBNF Reconciliation

Single authoritative 3-source reconciliation, no hand-editing of generated files:

1. `spec/chord.ebnf` — canonical EBNF updated: `ReferenceSuffix` third alternative `"[" _ Expression _ "]"`; addendum-01 comment block records the LE-M1 contract (typed non-negative integer, additive `binding.index.*` codes, lexical rejection, literal-alternative precedence).
2. `scripts/generate_chord_g4_from_spec.py` — inline `grammar_text` reconciled with identical rule text and comment block (including the `referenceSuffix` rule extension).
3. `chord/grammar/Chord.g4` — regenerated via the generator (not hand-edited).

Reconciliation check: `python scripts/reconcile_grammar.py --check` → **RESULT: PASS — all guards green**; G6 reports G4: 207 parser / 137 lexer rules, EBNF: 236 productions (from the accepted 206/137/233 — the additive expression alternative and comments).

**Grammar epoch.** The epoch/provenance record is the `spec_sha256` header in `Chord.g4`. Post-regeneration header: `spec_sha256: 7d8fee6713a94dc14f814d8a00e829c679e4f5b948aebf90178bdd6115c55672` — **equals the live computed digest of the updated `spec/chord.ebnf`**. The header advanced through the authoritative generation pipeline as part of reconciled generation; **no separately controlled epoch transition was required** and none was performed (LE-M1 §12 stop condition not triggered). Existing literal-index grammar (`LBRACKET NUMBER_LITERAL RBRACKET`) preserved verbatim (GEN10).

## LE-M1-D04: Parser-Regeneration Evidence

- Regeneration executed via the accepted script `bash scripts/rebuild_chord_parser.sh` (single authoritative pipeline: EBNF → generator → `Chord.g4` → ANTLR → generated artifacts), with its built-in pre-edit rollback snapshot under `.generated-backup/`.
- Generator version: **ANTLR 4.13.2** — verified from the generated header: `# Generated from …/chord/grammar/Chord.g4 by ANTLR 4.13.2` (GEN05).
- Generated-artifact inventory complete (all nine artifacts regenerated and digest-recorded in D01): parser, lexer, visitor, `.interp` ×2, `.tokens` ×2, AST model `.json`/`.py`.
- **No manual generated-file edits** (GEN08): every generated-artifact diff was produced by the regeneration pipeline; any generator discrepancy is resolved at the authoritative grammar source (none arose beyond the reconciled grammar text itself).
- Parser diff: `ChordParser.py` ±745 lines (regenerated), `ast_model_v2.json` +35 (new `computed_index` segment kind carriage), `ast_model_v2.py` +2, lexer/interp/token files minimal.
- The regenerated parser preserves the accepted D2 grammar family (D2-L1 grammar suite green post-regeneration, D11).

## LE-M1-D05: AST/IR/EffectiveIR Carriage

- **AST (`chord/parser/ast.py`)**: `_reference_segments` now returns `(segments, index_operands)`, 1:1 aligned. Computed suffixes produce `{'kind': 'computed_index', 'text': <raw operand source>}`; the typed operand dict is visited through the existing expression machinery only when the caller supplies a visitor. `_check_expression_complexity` aggregates index operands into the same deterministic depth/operand ceilings so nesting through index operands cannot exceed bounds. The expression-reference operand gains `index_operands` **only** when computed segments are present — operand dicts without computed segments are byte-identical to accepted D2 shape. `visitReferencePosition` (dotted-string consumers) fails closed with `wsle.computed_index.position`.
- **FileIR (`chord/ir/builder.py`)**: structured computed-index carriage rides the existing reference-operand dict; binding and conditional operands carry it additively (INT02/INT03 fixtures verify survival through AST → FileIR, including the verbatim marker-text rule: structured carriage exists only for evaluated operands; marker-authored references keep their raw text at AST/IR and are structured at runtime pre-pass).
- **Validation (`chord/ir/validator.py`)**: the existing `binding.lexical_index_segment` prohibition extended to `computed_index` (both lexical-root and visible-binding branches) — lexical computed indexing fails at IR validation, before any runtime execution.
- **EffectiveIR**: unchanged (`6caa0aeb…`); the operand dict passes through existing carriage (INT04).
- **Emitter (`chord/emitter/common.py`)**: certified-surface addendum (D01) — computed segments render as bracket form for where-predicate round-trip fidelity.

## LE-M1-D06: Typed Evaluation and WS-3 Resolution

- **Typed gate (`chorais/runtime/expression_evaluator.py`)**: new `_gate_computed_index_value` — bool-first ordering per the critical type rule; explicit `ExpressionEvaluationError` per IDX04..IDX10 with additive codes and operand-details carriage. No coercion anywhere.
- **Structured pre-pass (`_evaluate_reference`)**: when `computed_index` is present, every operand is evaluated left-to-right through recursive `evaluate_expression_operand` (same single evaluator), gated, and spliced as a canonical decimal `index` segment. Downstream resolution is byte-identical to literal indexing — the existing string-based path walker remains authoritative (IDX11/IDX12/DARK08..DARK10 ride existing canonical resolution errors).
- **Marker pre-pass (`chorais/runtime/stage_executor.py`)**: the runtime is text-based, so interpolated markers carry computed indices as authored bracket text. New additive `_ws3a_rewrite_computed_marker_indices` rewrites computed brackets into the accepted dotted-numeric ordinal form **before** the unchanged WS3-C/WS3-A machinery resolves the marker (GOLD08). Properties: scanning confined to the marker base path (split on top-level `|` — filter chains never touched); innermost-first successive rewrite rounds bounded by `WSLE_COMPUTED_INDEX_MAX_REWRITE_ROUNDS = 8` (deeper nesting fails closed `binding.index.unsupported_expression`); supported operand forms — canonical integer literal (spliced verbatim), non-canonical literal (`binding.index.malformed_literal`), negative literal (`binding.index.negative_rejected`), bare lexical name (typed lookup in the reserved `__lexical_bindings__` channel, same bool-first gate; undeclared → `binding.index.missing_binding`), dotted WS-3-rooted operand (recursive whole-marker resolution — no second resolver); everything else fails closed. Markers without bracketed operands pass through byte-identically.
- **Found-and-fixed defect (pre-fixture)**: the initial innermost-bracket regex used a **capturing repetition group**, which truncated innermost group content on nested brackets — producing two silent-corruption behaviours: `[-1]` could truncate to `1` (a silent negative-index wraparound path) and `[01]` could bypass the malformed-literal gate. Fixed to the non-capturing form `WSLE_INNERMOST_BRACKET_RE = re.compile(r"\[((?:\[\]|[^\]\[])*)\]")` (`chorais/runtime/stage_executor.py:365`) before fixtures ran. DARK05/DARK11 (and the marker-path negative literals) verify the fixed behaviour: negative and malformed literals are explicitly rejected, never silently transformed. Recorded as found-and-fixed evidence; the defect never reached a passing fixture.
- **Single-resolver verification**: no second WS-3 resolver, no new interpolation namespace, no mutable bindings, no negative wraparound, no float→int coercion, no silent missing-value substitution, no provider/Registry rediscovery (INT07 verifies the existing WS-3 resolver performs the final lookup; INT14/DARK15 verify production-path behaviour).

## LE-M1-D07: Golden Fixture Evidence (GOLD01..GOLD12 — 12/12 PASS)

Fixture file: `tests/unit/test_wsle_m1_computed_indexing.py` (56 tests, 14 subtests — live-verified green at report-recording HEAD).

| Gate | Evidence |
|---|---|
| GOLD01 | Literal `[0]` resolves identically post-LE-M1 (zero-based semantics unchanged) |
| GOLD02 | Literal positive ordinal unchanged |
| GOLD03 | Computed zero index (`let i = 0`) resolves; lexical binding event sequence verified (`[binding names] == ["i","v"]`, value on `events[1]`) |
| GOLD04 | Computed positive index resolves through the canonical ordinal path |
| GOLD05 | Nested computed index (`[i].items[j]`) resolves; accumulation `{"src": {"items": (…), "flags": (True, False)}}` |
| GOLD06 | Computed index inside immutable `let` resolves; bound value immutable |
| GOLD07 | Computed index in Boolean condition — condition is not a binding decl; verified via `file_ir…stage.if_statements[0].condition` carrying the computed carriage |
| GOLD08 | Computed index in tool argument (marker path) — `_ws3a_rewrite_computed_marker_indices` pre-pass resolves `${stages.Src.items[i].name}` exactly like accepted dotted-numeric authoring |
| GOLD09 | Computed index in downstream WS-3 reference resolves |
| GOLD10 | Deterministic double-run equivalence (identical journal evidence across two executions) |
| GOLD11 | Typed output materialisation (dict metadata `type == "dict"`) |
| GOLD12 | Existing WS6-D D2 golden population preserved — dotted numeric (`outputs.1`) is marker-only syntax (not parseable in `let`); equivalence verified via dotted marker `${stages.src.outputs.1.statement}` (F-L5-07/08 pattern) |

Golden preservation rule honoured: **no existing golden file rewritten**; all new fixtures additive. Historical golden changes: none (the four corpus graduations in D13 are parser-pin graduations to the regenerated artifact digest, not behavioural golden rewrites).

## LE-M1-D08: Dark and Negative-Path Evidence (DARK01..DARK16 — 16/16 PASS)

Every dark fixture records exact error code, expected vs actual failure, stage identity and (where applicable) invocation identity, provider/tool call count, governance disposition, and PASS/FAIL.

| Gate | Result |
|---|---|
| DARK01..DARK07 | Boolean / float / string / nil / negative / non-finite / missing-binding indices rejected with the exact additive `binding.index.*` codes (bool-first gate verified: `true` → `boolean_rejected`, not integer acceptance) |
| DARK08 | Out-of-range index rejected through existing canonical resolution error |
| DARK09 | Index into scalar rejected through existing canonical error |
| DARK10 | Empty-collection access rejected through existing canonical error |
| DARK11 | Malformed bracket expression rejected (`binding.index.malformed_literal` for `[01]`; malformed bracket text at parse; regex-defect regression covered — see D06) |
| DARK12 | Unsupported arithmetic remains rejected — `binding.index.unsupported_expression`; unsupported constructs never execute (LE-LANG05) |
| DARK13 | Governance refusal prevents execution (existing admission contract, unchanged) |
| DARK14 | Invalid index prevents tool invocation (zero tool calls on the failed path) |
| DARK15 | Invalid index prevents provider invocation — production-boundary evidence via the SP-A isolated child (Popen-boundary observer; `runtime.tool.unsupported_capability` class) |
| DARK16 | Error classification remains canonical and attributable — decl-refusal metadata keys verified as `{binding, code, source_order, stage_id}` |

## LE-M1-D09: Integration and Production CLI Evidence (INT01..INT14 — 14/14 PASS)

| Gate | Result |
|---|---|
| INT01 | Chord source parses (regenerated parser) |
| INT02 | AST preserves the structured computed index — exactly one computed operand for the `let` decl; marker text `${stages.Src.items[i].name}` survives verbatim at AST (structured only at runtime pre-pass); literal-only AST carries no `index_operands` (byte-identical operands) |
| INT03 | FileIR preserves index semantics (carriage rides existing reference-operand dict) |
| INT04 | EffectiveIR preserves index semantics (builder unchanged) |
| INT05 | Canonical Scena materialisation succeeds |
| INT06 | Runtime evaluates the index once per required evaluation |
| INT07 | Existing WS-3 resolver performs the final lookup (spliced ordinal path resolves through the unchanged path walker) |
| INT08 | Immutable lexical scope preserved (duplicate `let` rejected; no mutable state introduced) |
| INT09 | Typed result materialises (dict metadata `type == "dict"`) |
| INT10 | Governance admission preserved |
| INT11 | Error taxonomy preserved (existing canonical codes for resolution failures) |
| INT12 | Journal/provenance evidence preserved |
| INT13 | Recorded replay performs **zero** reinvocation (replay consumes journal evidence; no provider/tool reinvocation) |
| INT14 | **Production CLI execution succeeds** — authored computed-index Chord executed through the ordinary production pathway (`chord/bootstrap/run_chord.py`) with the real SP-A wheel in an isolated child process (Popen-boundary observer); argv `["printf","Hello %s","beta"]` materialised through the computed-index reference. Parser-only or test-harness-only results explicitly do not satisfy this gate — FM-M9 production conformance demonstrated |

Production-infrastructure note: the SP-A wheel build lives in `test_ws3a_system_probe_sp_a.setUpModule()`, which pytest does not run for helper-imported modules. `TestProductionCli.setUpClass` now invokes the wheel builder when the built wheel directory is absent (with owned-wheel teardown) — a test-infrastructure fix only; no production source involved.

## LE-M1-D10: Governance, Provenance and Replay

- Governance admission and refusal: unchanged code paths; DARK13/INT10 evidence refusal and admission behaviour identical to the accepted contract. Decl refusals retain canonical metadata (`{binding, code, source_order, stage_id}` — DARK16).
- Error taxonomy: additive `binding.index.*` codes extend — never alter — the W7-M2 canonical taxonomy; resolution failures reuse existing canonical codes; no error evidence fabricated (W7-M3 non-fabrication preserved: failed paths produce zero provider/tool invocations — DARK14/DARK15).
- Provenance: spliced ordinals resolve through the unchanged path walker, so provenance carriage is identical to literal indexing (INT12).
- Replay: computed indices evaluate deterministically at journal-consumption time; recorded replay performs zero reinvocation (INT13); deterministic double-run equivalence (GOLD10). LE-EMR01/W7-M6 journal-integrity contracts preserved.

## LE-M1-D11: Targeted Regression (all GREEN)

| Population | Result |
|---|---|
| WS6-D D2-L1 grammar tests (incl. graduation, D13) | PASS |
| D2-L3 typed-expression tests | PASS |
| D2-L4 conditional tests | PASS |
| D2-L5 literal-indexing tests (incl. graduations, D13) | PASS |
| WS-3 reference binding corpora FA/FB/FC/FD (post-graduation) | PASS — 42 tests across the four corpora re-verified individually green |
| WS-1 golden fidelity | PASS |
| WS-7 error taxonomy, governance/refusal, replay integrity (M1–M4) | PASS |
| RC-WS5A provider binding | PASS |
| WS5A dispatch | PASS |
| MVP-R1/R2 (incl. `tests/mvp/test_xm7_full_system_validation.py`) | PASS |
| Sutarti bootstrap compatibility | PASS |
| CLI integration (`test_cli_run_chord_x5410e`, `test_cli_chord_runner_x27`) | PASS |
| New LE-M1 fixture population | 56 passed, 14 subtests |

XM8 lockdown (targeted evidence, `tests/mvp/test_xm8_lockdown.py` — not part of the `tests/unit` sweep): **25 failed / 3 passed / 386 subtests passed** — reconciled in D13.

## LE-M1-D12: Full-Unit Regression Artifact (mandatory, executed ONCE)

Command: `.venv/bin/python -m pytest tests/unit -q -p no:warnings` — executed once, **after** the consolidated parser-regeneration cycle (commission §11 execution policy).

**Result: 6 failed, 11,629 passed, 12 skipped, 387 subtests passed, 0 errors** (≈502s).

**Population reconciliation (exact):**

| Population | Count |
|---|---|
| Accepted WS-7 baseline executed (11,576 P + 3 F) | 11,579 |
| Accepted baseline skipped | 12 |
| Accepted baseline collected | 11,591 |
| New LE-M1 fixture file | +56 |
| **LE-M1 collected** | **11,647** |
| LE-M1 executed (11,629 P + 6 F) | 11,635 |
| LE-M1 skipped | 12 |
| Subtests (373 accepted → +14 new) | 387 |

**Failure attribution (6 = 3 accepted preservation + 3 attributed-and-graduated):**

1. `test_ws6c_m7_fix_native_format_correction.py::…::test_exempt_surfaces_byte_identical_to_post_m7_baseline` — accepted M7 exempt-surface digest qualification (unchanged).
2. `test_persona_executor_amendment_recorded` — accepted persona M7 pin (W7-M5-attributed, unchanged).
3. `test_ws6d_d5_multiround_deliberation.py::…::test_ds18_xm8_manifest_unchanged` — accepted DS18 stale-manifest constant (unchanged).
4. `test_ws3b_fixture_corpus_fb.py::test_fb_ac_08` — corpus sibling pinning the pre-LE-M1 parser digest `e6add187…`. **Graduated** to the regenerated digest `fc2221cf479032b2873da6c231f39ce8915f1489b08916441911643cdf81a99b` with a dated note citing WSLE-M1 commission §6, identical in form to the pre-existing FA-AC08 graduation. Re-verified green post-graduation.
5. `test_ws3c_fixture_corpus_fc.py::test_fc_ac_08` — same, graduated and re-verified green.
6. `test_ws3d_fixture_corpus_fd.py::test_fd_ac_09` — same, graduated and re-verified green.

(`test_ws3a_fixture_corpus_fa.py::test_fa_ac_08` was graduated **before** the sweep, so it passed within the sweep.)

**Suite-once discipline.** The sweep was executed once after the consolidated regeneration cycle. The three corpus graduations are test-assertion updates (digest pin refresh), not product-source changes — **zero product-source modifications occurred after the sweep**, so the once-only execution stands; the justification is recorded here per the commission's execution policy. No second sweep was run. No silent deselection, skipping or xfail was used.

## LE-M1-D13: XM8/M7/Parser-Pin Drift Ledger

Manifest: `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` · 405 members · X.M.8 · **LOCKED** — unchanged; **no re-freeze, no membership change, no M7 re-pin, no parser-version change, no historical test rewriting, no standing-pause exception, no FCQR mutation**.

Targeted lockdown evidence: 25 sub-failed members = **19 pre-existing (1:1 with the accepted ledger; each verified against its HEAD-at-open digest via `git show HEAD:<path>` digest comparison) + 6 newly consumed by LE-M1 — zero unexplained.**

**19 pre-existing attributed members** (accepted ledger): `chorais/runtime/admissibility.py`, `chorais/runtime/errors.py`, `chorais/runtime/persona_executor.py`, `chorais/runtime/policy_violation_handler.py`, `chorais/runtime/provider_adapter.py`, `chorais/runtime/replay_contract.py`, `chorais/runtime/replay_harness.py`, `chorais/runtime/runtime_classes.py`, `chorais/runtime/stage_executor.py`, `chorais/runtime/tool_invoker.py`, `chorais/runtime/trace_governance.py`, `chorais/runtime/transition_router.py`, `chorais/scena/canonical.py`, `chorais/scena/canonicalisation/passes/error_normalisation.py`, `chorais/scena/canonicalisation/serialisation.py`, `chorais/scena/errors.py`, `chord/bootstrap/run_chord.py`, `chorais/runtime/accepted_output_journal.py`, `chorais/runtime/institutional_provenance.py`.

**6 newly consumed by LE-M1** (1:1 with the changed-surface register, D01):

| Member | Attribution |
|---|---|
| `chorais/runtime/expression_evaluator.py` | LE-M1 typed gate + structured pre-pass |
| `chorais/runtime/stage_executor.py` | LE-M1 marker rewrite pre-pass + innermost-bracket regex fix (already in the 19; additional drift attributed to LE-M1) |
| `chord/emitter/common.py` | LE-M1 certified-surface addendum (where-predicate round-trip) |
| `chord/ir/builder.py` | LE-M1 computed-index IR carriage |
| `chord/ir/validator.py` | LE-M1 lexical computed-index rejection |
| `chord/parser/ast.py` | LE-M1 structured computed-index AST carriage |
| `chord/parser/generated/ChordParser.py` | LE-M1 strict parser regeneration (ANTLR 4.13.2) |

(stage_executor.py listed in both populations: it was already attributed pre-LE-M1; its additional LE-M1 drift is separately attributed above. The 6-member new-consumption set is exactly: `expression_evaluator.py`, `emitter/common.py`, `ir/builder.py`, `ir/validator.py`, `parser/ast.py`, `ChordParser.py`.)

**Fixture graduation register** (parser-pin refresh to regenerated artifact digest `fc2221cf…`, each with a dated note citing WSLE-M1 commission §6; behavioural assertions unchanged):

| Fixture | Graduation |
|---|---|
| `test_ws3a_fixture_corpus_fa.py` FA-AC08 | `e6add187…` → `fc2221cf…` (pre-sweep) |
| `test_ws3b_fixture_corpus_fb.py` FB-AC08 | same (post-sweep, attributed sweep failure #4) |
| `test_ws3c_fixture_corpus_fc.py` FC-AC08 | same (post-sweep, attributed sweep failure #5) |
| `test_ws3d_fixture_corpus_fd.py` FD-AC09 | same (post-sweep, attributed sweep failure #6) |
| `test_ws6d_d2l1_grammar.py` | `test_negative_index_fails_at_parse` → `test_negative_index_is_graduated_computed_operand` (negative bracket indices now parse as computed operands and fail at typed evaluation — the F-L5-11-adjacent contract) |
| `test_ws6d_d2l5_indexing.py` | F-L5-11 / F-L5-15 graduations (literal-indexing negative paths reconciled with the additive computed-operand contract) |

M7 pins: the three accepted preservation qualifications remain the only failures of their class, at the exact accepted node IDs — **no re-pin**. FCQR (R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED) and all thirteen standing pauses (incl. Pause #12) unchanged and binding.

## LE-M1-D14: GEN01..GEN12 Matrix (12/12 PASS)

| Gate | Evidence |
|---|---|
| GEN01 | Grammar baseline recorded in WSLE-PRE-M1-PRESERVATION-BASELINE-REPORT-01.md D03 (digests `1e1e3e3e…`/`dce2ee65…`/`f18faff6…`) |
| GEN02 | Canonical EBNF updated (`spec/chord.ebnf` → `7d8fee67…`) |
| GEN03 | Generator inline grammar_text reconciled (identical rule + comment text) |
| GEN04 | `chord/grammar/Chord.g4` reconciled via generator (`7873746c…`) |
| GEN05 | Pinned ANTLR version verified — generated header: "by ANTLR 4.13.2" |
| GEN06 | Parser regeneration completed via `scripts/rebuild_chord_parser.sh` |
| GEN07 | Generated-artifact inventory complete (nine artifacts, digests recorded) |
| GEN08 | No manual generated-file edits (all generated diffs produced by the pipeline) |
| GEN09 | `reconcile_grammar.py --check` PASS, all guards green (207/137 rules, 236 productions) |
| GEN10 | Existing literal-index grammar preserved (`test_gen10` + D2-L5 population green) |
| GEN11 | Unsupported syntax remains fail-closed (`test_gen11` + DARK12: unsupported arithmetic never executes) |
| GEN12 | Parser-regeneration full regression completed (D12: 11,629 P / 6 attributed F / 12 S / 387 subtests / 0 errors) |

## LE-M1-D15: AC01..AC24 Acceptance Matrix (24/24 PASS)

| Gate | Result |
|---|---|
| AC01 | Opening baseline and certified surfaces verified (D01; rollback anchor `46c7172a`) |
| AC02 | WS-7 inherited gates preserved (D10: LE-GOV01/ERR01/ERR02/ROUTE01/PROV01/EMR01/REG01/BIND01/CLI01/PROD01) |
| AC03 | Existing D2 language contracts preserved (D2-L1/L3/L4/L5 + GOLD01/GOLD02/GOLD12 + FA–FD corpora) |
| AC04 | Computed-index grammar implemented (D02/D03) |
| AC05 | Strict parser regeneration completed (D04; ANTLR 4.13.2; no manual edits) |
| AC06 | GEN01..GEN12 12/12 PASS (D14) |
| AC07 | Typed integer admissibility enforced (IDX01..IDX03) |
| AC08 | Boolean/float/string/nil rejection enforced (IDX04..IDX07; bool-first rule verified) |
| AC09 | Negative/out-of-range rejection enforced (IDX08/DARK05, IDX11/DARK08) |
| AC10 | Existing literal indexing unchanged (GOLD01/GOLD02, D2-L5 green) |
| AC11 | Structured index survives AST/IR/EffectiveIR (INT02..INT04) |
| AC12 | Existing evaluator reused (recursive `evaluate_expression_operand`; no second evaluator) |
| AC13 | Existing WS-3 resolver reused (INT07; marker pre-pass resolves through unchanged WS3 machinery) |
| AC14 | Immutable lexical scope preserved (INT08; lexical computed indexing rejected at IR validation) |
| AC15 | Deterministic evaluation order preserved (left-to-right operand evaluation; GOLD10) |
| AC16 | Governance admission/refusal preserved (DARK13/INT10) |
| AC17 | Canonical errors preserved (DARK16/INT11; additive codes only) |
| AC18 | Journal and replay integrity preserved (INT12/INT13, GOLD10) |
| AC19 | GOLD01..GOLD12 12/12 PASS (D07) |
| AC20 | DARK01..DARK16 16/16 PASS (D08) |
| AC21 | INT01..INT14 14/14 PASS (D09; INT14 = production CLI) |
| AC22 | Full-unit and targeted regression reconciled (D11/D12; 11,647-collected population math exact) |
| AC23 | XM8/M7/parser drift fully attributed (D13: 19 + 6, zero unexplained; graduation register) |
| AC24 | FM-M9 production conformance and milestone recommendation complete (D09/D16) |

## LE-M1-D16: Final Milestone Recommendation

**Disposition: GREEN. Request: ACCEPT.**

- LE-M1 typed computed indexing is implemented, strictly regenerated, and evidenced: IDX 12/12, GEN 12/12, GOLD 12/12, DARK 16/16, INT 14/14, AC 24/24.
- Mandatory full-unit sweep executed once post-regeneration: 11,629 passed / 6 failures fully attributed (3 accepted preservation qualifications + 3 corpus graduations) / 12 skipped / 387 subtests / 0 errors; population math reconciles exactly to the accepted baseline + 56 new fixtures.
- XM8 remains LOCKED (405 members); drift ledger 19 pre-existing + 6 newly consumed = 25, zero unexplained; no re-freeze, no re-pin, no FCQR or standing-pause change.
- One certified-surface addendum is declared (`chord/emitter/common.py`, minimum 5-line round-trip fidelity change) and attributed in the ledger; `chord/ir/types.py` and `chord/ir/effective_builder.py` required no change (minimum-change confirmation).
- One found-and-fixed implementation defect is recorded (innermost-bracket regex capturing-group truncation, fixed pre-fixture; DARK05/DARK11 cover the corrected behaviour).
- **STOP before LE-M2.** LE-M2 (immutable define), LE-M3 (`for each` + `with`), LE-M4 (Model A′ `on error`) and LE-M5 (final integration) remain **NOT RELEASED** and require separate implementation commissions. The pre-closure preservation commission (AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-CLOSURE-FULL-REGRESSION-AND-PRESERVATION-RECONCILIATION-COMMISSION-01) remains RESERVED, NOT YET ISSUED, and mandatory before any WS-LE closure recommendation.
- Records additive; no historical rewriting; no remote push; untracked scratch excluded from all commits.
