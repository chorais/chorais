AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01
Immutable Execution-Scope Publication, Typed Binding, Deterministic Evidence, Strict Parser Regeneration and Production Conformance

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Milestone: LE-M2
Classification: Bounded language/runtime implementation commission
Execution model: FM-M7 Fugue-Fast
Production-conformance methodology: FM-M9
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
WS-7 Final Workstream Closure and Successor Handover.
WS-LE Workstream Opening and LE-M0 Release.
WS-7 → WS-LE Dependency and Acceptance Gate Map.
LE-M0 Acceptance and Milestone Ratification.
LE-M1 Computed Indexing Implementation Commission.
LE-M1 Final Acceptance and M2 Progression Disposition.
WS6-D D2 Immutable Lexical Binding Contracts.
Applicable XM8, M7, FCQR, EMR and standing-pause instruments.
Pre-LE-M1 Preservation Anchor and Final Workstream Preservation Requirement.

1. Purpose

The Authority commissions LE-M2 to implement the define construct as a deterministic, immutable publication mechanism.

The implementation SHALL:

Introduce authored define syntax.
Preserve existing let semantics.
Establish an execution-scope publication namespace.
Enforce single-assignment publication.
Reject duplicate publication.
Preserve typed values.
Preserve source provenance.
Support later-stage consumption.
Preserve governance admission.
Journal publication evidence.
Support recorded replay without reinvocation.
Preserve computed indexing.
Preserve future LE-M3 compatibility.
Demonstrate production CLI conformance.
Complete strict parser regeneration.
Return a milestone acceptance recommendation.

No mutable global variables or general state mutation are authorised.

2. Binding define Contract
2.1 Proposed authored form

The intended syntax is:

stage Prepare {
    define answer = ${stages.Generate.output.response}
}


This is the commissioned target form, subject to exact grammar reconciliation.

Semantics

A define statement SHALL:

Evaluate its expression using the accepted typed evaluator.
Resolve any references through the existing binding architecture.
Preserve the typed result.
Publish the value once into the execution-scoped publication namespace.
Make the value available to authorised downstream stages.
Record publication identity and provenance.
Reject subsequent attempts to overwrite the same published identity.
Important distinction
Construct	Scope	Mutation
let	Stage/branch lexical scope	Immutable
define	Execution publication scope	Immutable, single assignment
Stage output	Existing accepted result scope	Existing contract unchanged
Memory	Existing governed memory scope	Existing governance unchanged

define SHALL NOT be implemented as a hidden memory write.

3. Publication Namespace

The Authority requires one canonical publication namespace.

Candidate reference form
${definitions.answer}


This is a proposed reference contract, not a declaration that definitions is currently an accepted WS-3 root.

Before implementing it, Zed SHALL verify the existing reserved-root vocabulary and determine the minimum compatible namespace addition.

Mandatory properties
Execution-local ownership.
Immutable published values.
Deterministic lookup.
No cross-execution leakage.
No implicit memory persistence.
No mutable global registry.
Explicit missing-binding errors.
Explicit duplicate-publication errors.
Provenance preservation.
Replay-safe identity.
Namespace restriction

The implementation SHALL not introduce a second general-purpose resolver.

Any new publication root must be integrated into the accepted WS-3 reference-resolution contract.

4. Publication Identity and Lifetime

A publication SHALL have a stable identity comprising:

Execution identity.
Publication name.
Originating stage.
Source-order position.
Typed value identity.
Provenance reference.
Lifetime

A publication SHALL remain available for the duration of its originating execution, subject to the accepted execution lifecycle.

It SHALL NOT automatically persist into another execution.

Duplicate publication

A second attempt to publish the same execution-scoped name SHALL fail with a typed canonical error.

No last-write-wins behaviour is authorised.

Parallelism

Parallel publication conflicts SHALL fail closed.

No nondeterministic winner selection is authorised.

5. Evaluation and Binding

LE-M2 SHALL reuse:

D2 immutable lexical let.
D2 typed scalar expressions.
LE-M1 computed indexing.
Existing WS-3 reference resolution.
Existing deterministic stage execution.
Required ordering

Evaluate → validate → publish → journal → expose downstream.

Publication SHALL be atomic at the accepted publication boundary.

A failed evaluation SHALL NOT create a partially published value.

Forward references

The minimum contract SHALL prohibit consumption of a publication before it exists.

No speculative or lazy evaluation is authorised.

6. Journal and Replay

LE-M2 SHALL introduce only the minimum evidence carriage required for publication.

Required publication evidence
Execution ID.
Stage ID.
Publication name.
Source-order identity.
Typed value classification.
Value digest.
Provenance reference.
Publication disposition.
Journal identity.
Integrity digest.
Replay contract

Recorded replay SHALL:

Locate the accepted publication record.
Verify record integrity.
Verify execution isolation.
Verify publication identity.
Reconstruct the published value.
Preserve the original provenance.
Reject conflicting records.
Reject tampered records.
Avoid provider/tool reinvocation.
Avoid Registry/CSP rediscovery.
Closed journal vocabulary

The accepted journal event-kind vocabulary is closed.

Any extension SHALL be explicitly documented as an additive schema change.

No existing event kind may be silently repurposed.

7. Future LE-M3 Compatibility

LE-M2 SHALL establish a publication contract compatible with the future combined:

for each bounded iteration.
Persona-scoped with fan-out.
Mandatory restrictions
Iteration-local let remains local.
Published values cannot be overwritten by later iterations.
Duplicate publication from multiple iterations fails.
Persona fan-out cannot create nondeterministic publication winners.
No implicit parallel publication.
No hidden collection accumulator.
No mutable loop-carried state.

LE-M2 SHALL NOT implement for each or with.

Their implementation remains reserved for LE-M3.

8. Certified-Surface Assessment

The following are candidate implementation surfaces.

Surface	Permitted purpose
spec/chord.ebnf	Canonical define syntax
scripts/generate_chord_g4_from_spec.py	Grammar reconciliation
chord/grammar/Chord.g4	Generated/reconciled grammar
chord/parser/generated/*	Strict parser regeneration
chord/parser/ast.py	Define AST carriage
chord/ir/builder.py	Define FileIR construction
chord/ir/types.py	Additive publication representation
chord/ir/validator.py	Publication validation
chord/ir/effective_builder.py	EffectiveIR publication carriage
chorais/runtime/expression_evaluator.py	Existing typed evaluator reuse
chorais/runtime/stage_executor.py	Publication evaluation and scope
chorais/runtime/accepted_output_journal.py	Additive publication evidence
chorais/runtime/replay_contract.py	Publication replay selection
chorais/runtime/replay_harness.py	Publication replay consumption
Conditional surfaces

WS-3 binding and canonical Scena materialisation MAY require minimal additive integration.

Any such change SHALL be identified and digest-verified before editing.

Important restriction

The candidate list is not unrestricted permission.

Zed SHALL identify the exact minimum changed-surface set and certify it before implementation.

Any additional protected surface requires an explicit Authority addendum.

9. Strict Parser Regeneration

LE-M2 SHALL follow the same strict regeneration discipline accepted for LE-M1.

Mandatory sequence
Verify the current grammar baseline.
Update spec/chord.ebnf.
Reconcile inline grammar_text.
Regenerate Chord.g4 through the authoritative generator.
Run grammar reconciliation checks.
Execute scripts/rebuild_chord_parser.sh.
Verify ANTLR version 4.13.2.
Record all generated-artifact digests.
Verify no manual generated-file edits.
Execute grammar acceptance tests.
Execute the mandatory complete unit suite.
Reconcile all protected-surface drift.
Commands
python scripts/reconcile_grammar.py --check

bash scripts/rebuild_chord_parser.sh

.venv/bin/python -m pytest tests/unit -q -p no:warnings


No generated parser file may be hand-edited.

A mandatory locked-epoch transition requires separate Authority disposition.

10. Golden Acceptance Tests
LE-M2-GOLD01..GOLD14
Fixture	Required result
GOLD01	Simple scalar publication
GOLD02	String publication
GOLD03	Boolean publication
GOLD04	Integer publication
GOLD05	Float publication
GOLD06	Nil publication
GOLD07	Typed collection publication
GOLD08	Publication from existing let
GOLD09	Publication from WS-3 stage output
GOLD10	Publication from LE-M1 computed-index result
GOLD11	Downstream stage consumption
GOLD12	Deterministic double-run equivalence
GOLD13	Publication provenance preserved
GOLD14	Existing D2/LE-M1 golden behaviour unchanged

14/14 PASS required.

11. Dark and Negative-Path Tests
LE-M2-DARK01..DARK18
Fixture	Expected failure
DARK01	Duplicate publication
DARK02	Publication overwrite attempt
DARK03	Missing source binding
DARK04	Invalid expression
DARK05	Forward reference before publication
DARK06	Cross-execution publication access
DARK07	Publication name collision
DARK08	Parallel conflicting publication
DARK09	Invalid publication type
DARK10	Partial publication after evaluation failure
DARK11	Governance refusal before publication
DARK12	Publication after terminal error
DARK13	Tampered publication journal record
DARK14	Conflicting replay record
DARK15	Missing replay record
DARK16	Provider reinvocation during replay
DARK17	Registry rediscovery during replay
DARK18	Unsupported mutable assignment syntax
Mandatory assertions

Every dark fixture SHALL record:

Exact canonical error code.
Stage identity.
Publication identity.
Expected and actual disposition.
Provider/tool call count.
Journal result.
PASS/FAIL.

18/18 PASS required.

12. Integration Acceptance
LE-M2-INT01..INT16
Fixture	Required integration
INT01	Chord grammar parses define
INT02	AST preserves publication declaration
INT03	FileIR preserves publication declaration
INT04	EffectiveIR preserves publication declaration
INT05	Canonical Scena materialisation succeeds
INT06	Runtime evaluates typed expression
INT07	Publication commits atomically
INT08	Downstream WS-3 binding resolves publication
INT09	Existing lexical let remains unchanged
INT10	LE-M1 computed indexing remains compatible
INT11	Governance admission preserved
INT12	Canonical error taxonomy preserved
INT13	Journal integrity verified
INT14	Recorded replay reconstructs publication
INT15	Zero provider/tool reinvocation and Registry rediscovery
INT16	Production CLI end-to-end execution succeeds

16/16 PASS required.

A parser-only or test-harness-only demonstration SHALL NOT satisfy INT16.

13. Publication-Specific Acceptance
LE-M2-PUB01..PUB12
Gate	Required result
PUB01	Execution-scoped namespace established
PUB02	Publication identity deterministic
PUB03	Single-assignment enforced
PUB04	Duplicate publication rejected
PUB05	Typed values preserved
PUB06	Source provenance preserved
PUB07	No partial publication
PUB08	No cross-execution leakage
PUB09	No mutable global state
PUB10	Parallel conflicts fail closed
PUB11	Journal and replay integrity preserved
PUB12	LE-M3 compatibility contract documented

12/12 PASS required.

14. Regression Requirements
Targeted regression

Zed SHALL execute:

WS6-D D2-L1 grammar.
D2-L3 lexical bindings.
D2-L4 conditionals.
D2-L5 literal indexing.
LE-M1 computed indexing.
WS-3 reference resolution.
WS-1 golden fidelity.
WS-7 governance/error taxonomy.
WS-7 replay.
MVP-R1/R2.
RC-WS5A provider binding.
Sutarti delegated execution.
Relevant CLI tests.
XM8 lockdown.
M7 preservation.
Full suite

The complete unit suite is mandatory after parser regeneration.

The accepted LE-M1 baseline is:

11,629 passed
6 attributed failures at sweep time
12 skipped
387 subtests
0 errors

Three of the six failures were subsequently graduated parser-pin assertions.

The three historical preservation failures remain.

Execution policy

Execute the complete suite once after the consolidated parser-regeneration cycle.

Any subsequent test-assertion graduation SHALL be recorded and targeted-tested.

A second full sweep requires an identified material reason.

No silent skip, deselection or xfail is authorised.

15. LE-M2 Acceptance Criteria
LE-M2-AC01..AC26
Gate	Mandatory result
AC01	Opening baseline and certified surfaces verified
AC02	WS-7 inherited gates preserved
AC03	D2 and LE-M1 contracts preserved
AC04	define grammar implemented
AC05	Strict parser regeneration completed
AC06	Golden tests 14/14 PASS
AC07	Dark tests 18/18 PASS
AC08	Integration tests 16/16 PASS
AC09	Publication gates 12/12 PASS
AC10	Execution-scoped namespace implemented
AC11	Single-assignment enforced
AC12	Duplicate publication fails closed
AC13	Typed values preserved
AC14	Source provenance preserved
AC15	Downstream binding works
AC16	Forward references fail explicitly
AC17	Governance admission preserved
AC18	Canonical errors preserved
AC19	Journal integrity preserved
AC20	Replay reconstructs publication
AC21	Zero provider/tool reinvocation
AC22	No Registry/CSP rediscovery
AC23	Production CLI conformance demonstrated
AC24	Full-unit and targeted regression reconciled
AC25	XM8/M7/parser drift fully attributed
AC26	Final milestone recommendation returned

26/26 PASS required.

16. Required Deliverables

LE-M2-D01: Opening Baseline and Certified-Surface Register.

LE-M2-D02: define Language and Publication Contract.

LE-M2-D03: Grammar/Parser Regeneration Evidence.

LE-M2-D04: AST/FileIR/EffectiveIR Carriage.

LE-M2-D05: Execution-Scope Namespace and Binding.

LE-M2-D06: Typed Evaluation and Atomic Publication.

LE-M2-D07: Golden Fixture Evidence.

LE-M2-D08: Dark and Negative-Path Evidence.

LE-M2-D09: Integration and Production CLI Evidence.

LE-M2-D10: Publication Identity and Provenance.

LE-M2-D11: Journal and Replay Evidence.

LE-M2-D12: Targeted Regression.

LE-M2-D13: Full-Unit Regression Artifact.

LE-M2-D14: XM8/M7/Parser Drift Ledger.

LE-M2-D15: PUB01..PUB12 and AC01..AC26 Matrices.

LE-M2-D16: Final Milestone Recommendation.

17. Stop Conditions

Zed SHALL stop if:

A second evaluator/resolver/scheduler is required.
Publication requires mutable global state.
Existing let semantics would change.
A duplicate publication can overwrite an accepted value.
Parallel publication becomes nondeterministic.
Governance admission is weakened.
Journal integrity is compromised.
Replay requires reinvocation.
Grammar regeneration cannot be reconciled.
A locked grammar epoch requires an ungranted change.
An excluded certified surface requires modification.
An unexplained XM8 discrepancy appears.
A standing pause prohibits the proposed edit.
Historical golden evidence requires rewriting.
LE-M3 iteration or with implementation becomes necessary.
LE-M4 error handling becomes necessary.
18. Milestone-End Direction

Zed SHALL:

Record this commission verbatim.
Verify the starting baseline.
Certify the minimum changed surfaces.
Implement define.
Complete strict parser regeneration.
Execute GOLD01..GOLD14.
Execute DARK01..DARK18.
Execute INT01..INT16.
Complete PUB01..PUB12.
Run targeted regression.
Run the mandatory full-unit suite.
Reconcile XM8/M7/parser drift.
Complete AC01..AC26.
Produce D01..D16.
Append the session log and active tranche additively.
Return GREEN / AMBER / RED.
Request ACCEPT / HOLD / RETURN / STOP.
STOP before LE-M3.
19. Final Authority Determinations

D-1: LE-M2 immutable define implementation is COMMISSIONED.

D-2: define SHALL publish execution-scoped immutable values.

D-3: Existing let semantics remain unchanged.

D-4: Single-assignment and duplicate-publication rejection are mandatory.

D-5: No mutable global state is authorised.

D-6: Publication provenance, journalling and replay are mandatory.

D-7: Existing evaluator, WS-3 resolver and scheduler SHALL be reused.

D-8: Strict parser regeneration is mandatory.

D-9: Golden, dark, integration and publication-specific acceptance populations are mandatory.

D-10: The full unit suite is mandatory after parser regeneration.

D-11: FM-M9 production CLI conformance is mandatory.

D-12: LE-M3 for each and with remain separately commissioned.

D-13: LE-M4 Model A′ remains reserved.

D-14: XM8, M7, FCQR and all thirteen standing pauses remain binding.

D-15: Final WS-LE preservation remains mandatory.

D-16: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE LE-M2 IMMUTABLE DEFINE PUBLICATION, STRICT PARSER REGENERATION AND FULL ACCEPTANCE

LE-M2: AUTHORISED
Immutable publication: MANDATORY
Single assignment: MANDATORY
Golden: 14/14 REQUIRED
Dark: 18/18 REQUIRED
Integration: 16/16 REQUIRED
Publication gates: 12/12 REQUIRED
Full-unit regression: MANDATORY
XM8: 405 MEMBERS, LOCKED
LE-M3: NOT RELEASED
LE-M4: NOT RELEASED
Remote push: NOT AUTHORISED

End of Authority Instrument.
