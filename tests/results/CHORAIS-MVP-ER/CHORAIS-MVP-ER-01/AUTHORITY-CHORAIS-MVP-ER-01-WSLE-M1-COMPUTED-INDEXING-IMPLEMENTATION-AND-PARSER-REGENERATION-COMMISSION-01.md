# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-COMPUTED-INDEXING-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-01

Typed Computed Indexing, Canonical Reference Resolution, Strict Parser Regeneration and Production Conformance

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Milestone: LE-M1
Classification: Bounded language and runtime implementation commission
Execution model: FM-M7 Fugue-Fast
Production-conformance methodology: FM-M9
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
WS-7 Final Workstream Closure and Successor Handover.
WS-LE Workstream Opening and LE-M0 Release.
WS-7 → WS-LE Dependency and Acceptance Gate Map.
LE-M0 Entry, Scope and Iteration-Contract Assessment Commission.
LE-M0 Error-Handling Assessment Addendum.
LE-M0 Acceptance, Milestone Ratification and with Realisation Determination.
WS6-D D2 Consolidated Language Implementation and Parser Regeneration Commission.
WS6-D D2-L5 Ordinal Indexing Acceptance.
Applicable XM8, M7, FCQR, standing-pause and parser-generation instruments.

Accepted design evidence

WSLE-M0-ENTRY-SCOPE-AND-ITERATION-CONTRACT-ASSESSMENT-REPORT-01.md

The accepted assessment identifies the grammar, AST, IR and runtime integration points for computed indexing, including reuse of the existing typed expression evaluator and WS-3 resolver.

## 1. Purpose

The Authority commissions LE-M1 to implement deterministic, typed computed indexing within Chord references.

The implementation SHALL:

- Preserve existing literal ordinal indexing.
- Accept evaluated index expressions in authorised reference positions.
- Require non-negative integer index values.
- Reject invalid index types explicitly.
- Preserve existing WS-3 reference semantics.
- Reuse the accepted D2 expression evaluator.
- Preserve immutable lexical binding.
- Preserve deterministic evaluation order.
- Preserve governance admission and refusal.
- Preserve journal and replay integrity.
- Execute through the canonical production Chord pathway.
- Complete strict parser regeneration and full regression.
- Demonstrate golden, dark and integration conformance.
- Return an LE-M1 acceptance recommendation.

No second evaluator, resolver or scheduler may be introduced.

## 2. Binding Language Contract

### 2.1 Existing accepted syntax

Literal ordinal indexing remains valid.

    ${stages.Search.results[0].title}

The existing zero-based indexing semantics SHALL remain unchanged.

### 2.2 Proposed computed indexing

LE-M1 SHALL introduce evaluated index expressions.

Illustrative intended form:

    let i = 2
    let title = ${stages.Search.results[i].title}

The precise grammar SHALL be reconciled with the accepted Chord expression and reference syntax before implementation.

Required semantics

- Evaluate the index operand.
- Verify its type.
- Verify its range admissibility.
- Convert it to the existing canonical ordinal path segment.
- Resolve the reference through the existing WS-3 resolver.
- Preserve the resulting typed value and provenance.

The index expression SHALL be evaluated before the reference path is resolved.

No implicit coercion is authorised.

## 3. Typed Index Admissibility

LE-M1-IDX01..IDX12

| Gate | Required behaviour |
|---|---|
| IDX01 | Integer index accepted |
| IDX02 | Zero index accepted |
| IDX03 | Positive integer index accepted |
| IDX04 | Boolean index rejected |
| IDX05 | Float index rejected |
| IDX06 | String index rejected |
| IDX07 | Null/nil index rejected |
| IDX08 | Negative evaluated index rejected |
| IDX09 | Non-finite numeric operand rejected |
| IDX10 | Missing index binding rejected |
| IDX11 | Out-of-range index rejected |
| IDX12 | Index into non-collection rejected |

Critical type rule

Python's bool subtype relationship with int SHALL NOT affect Chord semantics.

true is not a valid index merely because Python treats True as integer-like.

The accepted D2 typed-scalar dispatch SHALL remain authoritative.

## 4. Reference Resolution

The implementation SHALL preserve the single accepted resolution architecture.

Required flow

Authored reference → structured index operand → typed evaluation → canonical ordinal segment → WS-3 resolution.

The existing string-based path walker SHALL remain authoritative for final collection access.

Mandatory restrictions

- No second WS-3 resolver.
- No new global interpolation namespace.
- No mutable lexical bindings.
- No Python-style negative-index wraparound.
- No implicit float-to-integer conversion.
- No silent missing-value substitution.
- No provider or Registry rediscovery.
- No alteration to unrelated stage binding.

Lexical references

The assessment identified a separate existing prohibition on lexical index segments.

LE-M1 SHALL distinguish:

- Computed indexing on WS-3-rooted references.
- Computed indexing on immutable lexical bindings.

The minimum implementation SHALL prioritise the first.

Lexical indexing MAY be included only if the exact IR and binding contract can be extended without weakening immutable scope or creating a second resolver.

If it requires a materially broader contract change, Zed SHALL record it as a successor dependency and return for Authority.

## 5. Certified Implementation Surfaces

The following are candidate authorised surfaces, subject to exact digest verification.

| Surface | Permitted change |
|---|---|
| spec/chord.ebnf | Canonical computed-index grammar |
| scripts/generate_chord_g4_from_spec.py | Grammar-source reconciliation |
| chord/grammar/Chord.g4 | Generated/reconciled grammar |
| chord/parser/generated/* | Regenerated parser artifacts only |
| chord/parser/ast.py | Structured index representation |
| chord/ir/builder.py | Computed-index IR carriage |
| chord/ir/validator.py | Typed/reference admissibility |
| chord/ir/types.py | Minimum additive typed index representation, if necessary |
| chord/ir/effective_builder.py | EffectiveIR preservation, if necessary |
| chorais/runtime/stage_executor.py | Typed index evaluation at the accepted binding seam |

Runtime integration point

The preferred integration point is:

_resolve_binding_reference_operand

This is where structured reference segments can be evaluated before passing the canonical path to the existing WS-3 resolver.

Conditional surface

chorais/runtime/expression_evaluator.py

Modification is permitted only if the existing evaluator cannot support the required index operand contract without a minimal additive extension.

Surface restrictions

No provider transport, Registry, governance admission, replay harness, tool execution or unrelated runtime surface may be modified.

A candidate surface is not blanket modification authority.

Zed SHALL establish the minimum exact changed-surface register before editing.

## 6. Strict Grammar and Parser Regeneration

This section is mandatory and takes precedence over implementation convenience.

### 6.1 Single authoritative grammar source

Zed SHALL reconcile:

- spec/chord.ebnf
- The inline grammar_text in scripts/generate_chord_g4_from_spec.py
- chord/grammar/Chord.g4

No independent hand-editing of generated parser files is authorised.

### 6.2 Mandatory generation sequence

The implementation SHALL use the accepted scripts:

    python scripts/reconcile_grammar.py --check

    bash scripts/rebuild_chord_parser.sh

The generator and regeneration tooling SHALL use the accepted pinned ANTLR version.

ANTLR 4.13.2 remains the expected generator version, subject to verification against the current repository's pinned tooling.

### 6.3 Generated-artifact verification

Zed SHALL verify:

- Parser.
- Lexer.
- Visitor.
- Token files.
- Interpreter artifacts.
- AST model artifacts.
- Grammar digest.
- Generated-source consistency.
- Reconciliation script PASS.

Mandatory negative rule

No generated parser artifact may be edited manually to satisfy a test.

Any generator discrepancy SHALL be resolved at the authoritative grammar source.

## 7. Grammar Regeneration Acceptance

LE-M1-GEN01..GEN12

| Gate | Required evidence |
|---|---|
| GEN01 | Grammar baseline recorded |
| GEN02 | Canonical EBNF updated |
| GEN03 | Generator grammar text reconciled |
| GEN04 | Chord.g4 reconciled |
| GEN05 | Pinned ANTLR version verified |
| GEN06 | Parser regeneration completed |
| GEN07 | Generated artifact inventory complete |
| GEN08 | No manual generated-file edits |
| GEN09 | Grammar reconciliation check passes |
| GEN10 | Existing literal-index grammar preserved |
| GEN11 | Unsupported syntax remains fail-closed |
| GEN12 | Parser-regeneration full regression completed |

12/12 PASS required.

## 8. Golden Acceptance

Golden tests SHALL verify accepted language behaviour without weakening historical golden contracts.

LE-M1-GOLD01..GOLD12

| Fixture | Expected result |
|---|---|
| GOLD01 | Literal [0] unchanged |
| GOLD02 | Literal positive ordinal unchanged |
| GOLD03 | Computed zero index resolves |
| GOLD04 | Computed positive index resolves |
| GOLD05 | Nested computed index resolves |
| GOLD06 | Computed index inside immutable let |
| GOLD07 | Computed index in Boolean condition |
| GOLD08 | Computed index in tool argument |
| GOLD09 | Computed index in downstream WS-3 reference |
| GOLD10 | Deterministic double-run equivalence |
| GOLD11 | Typed output materialisation |
| GOLD12 | Existing WS6-D D2 golden population preserved |

Golden preservation

Existing golden files SHALL NOT be rewritten merely to accommodate new behaviour.

New computed-index fixtures SHALL be additive.

Any historical golden change requires separate Authority disposition.

12/12 PASS required.

## 9. Dark and Negative-Path Acceptance

Dark tests SHALL verify rejection, non-execution and absence of unauthorised side effects.

LE-M1-DARK01..DARK16

| Fixture | Expected result |
|---|---|
| DARK01 | Boolean index rejected |
| DARK02 | Float index rejected |
| DARK03 | String index rejected |
| DARK04 | Nil index rejected |
| DARK05 | Negative index rejected |
| DARK06 | Non-finite operand rejected |
| DARK07 | Missing index binding rejected |
| DARK08 | Out-of-range index rejected |
| DARK09 | Index into scalar rejected |
| DARK10 | Empty collection access rejected |
| DARK11 | Malformed bracket expression rejected |
| DARK12 | Unsupported arithmetic remains rejected |
| DARK13 | Governance refusal prevents execution |
| DARK14 | Invalid index prevents tool invocation |
| DARK15 | Invalid index prevents provider invocation |
| DARK16 | Error classification remains canonical and attributable |

Mandatory evidence

Every dark fixture SHALL record:

- Exact error code.
- Expected and actual failure.
- Stage identity.
- Invocation identity where applicable.
- Provider/tool call count.
- Governance disposition.
- PASS/FAIL.

16/16 PASS required.

## 10. Integration Acceptance

LE-M1-INT01..INT14

| Fixture | Required integration |
|---|---|
| INT01 | Chord source parses |
| INT02 | AST preserves structured index |
| INT03 | FileIR preserves index semantics |
| INT04 | EffectiveIR preserves index semantics |
| INT05 | Canonical Scena materialisation succeeds |
| INT06 | Runtime evaluates index once per required evaluation |
| INT07 | Existing WS-3 resolver performs final lookup |
| INT08 | Immutable lexical scope preserved |
| INT09 | Typed result materialises |
| INT10 | Governance admission preserved |
| INT11 | Error taxonomy preserved |
| INT12 | Journal/provenance evidence preserved |
| INT13 | Recorded replay performs zero reinvocation |
| INT14 | Production CLI execution succeeds |

Production requirement

At least one integration fixture SHALL execute an authored computed-index Chord through the ordinary production CLI.

A parser-only or test-harness-only result SHALL NOT satisfy INT14.

14/14 PASS required.

## 11. Regression Requirements

Mandatory targeted populations

Zed SHALL execute:

- WS6-D D2-L1 grammar tests.
- D2-L3 typed-expression tests.
- D2-L4 conditional tests.
- D2-L5 literal-indexing tests.
- WS-3 reference binding.
- WS-1 golden fidelity.
- WS-7 error taxonomy.
- WS-7 governance/refusal.
- WS-7 replay integrity.
- RC-WS5A provider binding.
- MVP-R1/R2.
- Sutarti bootstrap compatibility.
- Relevant CLI integration tests.
- XM8 lockdown and M7 preservation.

Mandatory full-unit regression

Because LE-M1 changes the Chord grammar and generated parser, a complete unit-suite sweep is mandatory.

    .venv/bin/python -m pytest tests/unit -q -p no:warnings

The latest accepted WS-7 baseline is:

- 11,576 passed
- 3 attributed preservation failures
- 12 skipped
- 373 subtests
- 0 errors

The three accepted preservation failures remain:

- M7 exempt-surface digest.
- Persona M7 pin.
- DS18 stale-manifest constant.

Any additional failure SHALL be individually attributed.

Execution policy

Run the full suite once after the consolidated parser-regeneration cycle.

A second full sweep requires an identified material change and explicit justification.

No silent deselection, skipping or xfail is authorised.

## 12. XM8, M7 and Parser-Pin Preservation

XM8

Manifest SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

Starting drift ledger

19 attributed members, zero unexplained.

LE-M1 SHALL separately attribute:

- Grammar/parser changes.
- AST changes.
- IR changes.
- Runtime changes.
- Generated artifacts.
- Any additional protected-surface discrepancies.

Mandatory restrictions

- No XM8 re-freeze.
- No manifest membership change.
- No M7 re-pin.
- No silent parser-version change.
- No historical test rewriting.
- No standing-pause exception by implication.
- No FCQR mutation.

Grammar epoch

The accepted LE-M0 assessment identified an existing locked grammar epoch.

Zed SHALL verify whether computed-index grammar regeneration requires an Authority-controlled epoch transition.

If an epoch change is mandatory, Zed SHALL stop before changing the epoch and return the exact minimum Authority request.

This commission does not silently override a frozen grammar epoch.

## 13. LE-M1 Acceptance Criteria

LE-M1-AC01..AC24

| Gate | Mandatory acceptance |
|---|---|
| AC01 | Opening baseline and certified surfaces verified |
| AC02 | WS-7 inherited gates preserved |
| AC03 | Existing D2 language contracts preserved |
| AC04 | Computed-index grammar implemented |
| AC05 | Strict parser regeneration completed |
| AC06 | GEN01..GEN12 PASS |
| AC07 | Typed integer admissibility enforced |
| AC08 | Boolean/float/string/nil rejection enforced |
| AC09 | Negative/out-of-range rejection enforced |
| AC10 | Existing literal indexing unchanged |
| AC11 | Structured index survives AST/IR/EffectiveIR |
| AC12 | Existing evaluator reused |
| AC13 | Existing WS-3 resolver reused |
| AC14 | Immutable lexical scope preserved |
| AC15 | Deterministic evaluation order preserved |
| AC16 | Governance admission/refusal preserved |
| AC17 | Canonical errors preserved |
| AC18 | Journal and replay integrity preserved |
| AC19 | GOLD01..GOLD12 PASS |
| AC20 | DARK01..DARK16 PASS |
| AC21 | INT01..INT14 PASS |
| AC22 | Full-unit and targeted regression reconciled |
| AC23 | XM8/M7/parser drift fully attributed |
| AC24 | FM-M9 production conformance and milestone recommendation complete |

24/24 PASS required.

## 14. Required Deliverables

LE-M1-D01: Opening Baseline and Certified-Surface Register.

LE-M1-D02: Computed-Index Language Contract.

LE-M1-D03: Grammar and EBNF Reconciliation.

LE-M1-D04: Parser-Regeneration Evidence.

LE-M1-D05: AST/IR/EffectiveIR Carriage.

LE-M1-D06: Typed Evaluation and WS-3 Resolution.

LE-M1-D07: Golden Fixture Evidence.

LE-M1-D08: Dark and Negative-Path Evidence.

LE-M1-D09: Integration and Production CLI Evidence.

LE-M1-D10: Governance, Provenance and Replay.

LE-M1-D11: Targeted Regression.

LE-M1-D12: Full-Unit Regression Artifact.

LE-M1-D13: XM8/M7/Parser-Pin Drift Ledger.

LE-M1-D14: GEN01..GEN12 Matrix.

LE-M1-D15: AC01..AC24 Acceptance Matrix.

LE-M1-D16: Final Milestone Recommendation.

## 15. Stop Conditions

Zed SHALL stop if:

- Grammar reconciliation cannot be achieved.
- Parser regeneration produces unexplained artifacts.
- A locked grammar epoch requires an ungranted amendment.
- A second evaluator or resolver becomes necessary.
- WS-3 semantics would change incompatibly.
- Immutable lexical binding would be weakened.
- Governance admission would change.
- Replay requires provider/tool reinvocation.
- An excluded certified surface requires modification.
- An unexplained XM8 discrepancy appears.
- A frozen M7 contract requires unauthorised re-pin.
- A standing pause prohibits the proposed edit.
- Historical golden evidence would require rewriting.
- The implementation expands into LE-M2, LE-M3 or LE-M4.

## 16. Milestone-End Direction

Zed SHALL:

- Record this commission verbatim.
- Verify the starting baseline.
- Verify certified surfaces and grammar epoch.
- Implement the minimum computed-index grammar and carriage.
- Execute the strict parser-regeneration sequence.
- Complete IDX01..IDX12.
- Complete GEN01..GEN12.
- Execute GOLD01..GOLD12.
- Execute DARK01..DARK16.
- Execute INT01..INT14.
- Run targeted regression.
- Run the mandatory full-unit suite.
- Reconcile XM8/M7/parser drift.
- Complete AC01..AC24.
- Produce D01..D16.
- Append the session log and active tranche additively.
- Return GREEN / AMBER / RED.
- Request ACCEPT / HOLD / RETURN / STOP.
- STOP before LE-M2.

## 17. Final Authority Determinations

- D-1: LE-M1 computed-indexing implementation is COMMISSIONED.
- D-2: The accepted D2 literal-indexing contract remains binding.
- D-3: Computed indices SHALL be typed non-negative integers.
- D-4: The existing expression evaluator and WS-3 resolver SHALL be reused.
- D-5: No second evaluator, resolver or scheduler is authorised.
- D-6: Strict grammar reconciliation and parser regeneration are mandatory.
- D-7: Golden, dark and integration acceptance populations are mandatory.
- D-8: The complete unit suite is mandatory after parser regeneration.
- D-9: FM-M9 production CLI conformance is mandatory.
- D-10: Existing WS-7 governance, provenance and replay contracts remain binding.
- D-11: XM8 remains locked; M7 pins remain unchanged.
- D-12: Any mandatory grammar-epoch amendment requires separate Authority disposition.
- D-13: LE-M2, LE-M3 and LE-M4 remain unreleased.
- D-14: All thirteen standing pauses remain binding.
- D-15: FCQR statuses remain unchanged.
- D-16: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE LE-M1 TYPED COMPUTED INDEXING, STRICT PARSER REGENERATION AND FULL REGRESSION

LE-M1: AUTHORISED SUBJECT TO ENTRY AND CERTIFIED-SURFACE GATES
Computed indexing: IMPLEMENTATION AUTHORISED
Literal indexing: PRESERVED
Parser regeneration: MANDATORY
Golden tests: 12/12 REQUIRED
Dark tests: 16/16 REQUIRED
Integration tests: 14/14 REQUIRED
Full-unit regression: MANDATORY
XM8: 405 MEMBERS, LOCKED
LE-M2: NOT RELEASED
LE-M3: for each + with RESERVED
LE-M4: MODEL A′ RESERVED
Remote push: NOT AUTHORISED

End of Authority Instrument.

---

Drafting rationale

This commission carries forward the accepted LE-M0 implementation design while adding explicit golden, dark and integration evidence requirements.

The regeneration controls are deliberately strict because Chord grammar changes affect a protected chain of generated parser, AST, IR and runtime contracts.

The implementation must therefore demonstrate not only that computed indexing works, but that literal indexing, immutable bindings, governance refusal, provenance, replay and production execution remain unchanged wherever the new feature does not apply.

The next Authority checkpoint is LE-M1 acceptance. No progression into immutable define or the combined for each/with milestone is implied.
