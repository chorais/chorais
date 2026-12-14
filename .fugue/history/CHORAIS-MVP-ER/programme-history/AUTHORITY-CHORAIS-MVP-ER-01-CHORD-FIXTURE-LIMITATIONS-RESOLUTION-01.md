# AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01

Recorded verbatim in programme history by the Executor (Zed) on 2026-12-14, immediately prior to execution. Provenance: transmitted by the Authority (figurativelycthulhu); recorded byte-faithful below.

---

AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01
Authority Commission: Chord Sanity Tooling, Negative-Conformance Enforcement and Fixture Corpus Finalisation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Classification: Bounded corrective implementation, future-concern disposition and acceptance reassessment
Status: DRAFT FOR AUTHORITY ISSUE
Sequence: Before WS-5 commissioning
Implementation authority: Limited to the explicitly authorised tooling, fixture and test surfaces

1. Purpose

The Authority commissions Zed to resolve or formally schedule the five limitations identified during the Chord Fixture Corpus Preservation Commission.

The original commission established a passing structural corpus of 95 Chord files, comprising 87 positive fixtures and eight marked parser-negative fixtures. Its completion recommendation was PASS WITH RECORDED LIMITATIONS.

The Authority now requires those limitations to receive explicit technical or governance dispositions before WS-5 begins.

This commission SHALL:

Implement the bounded corrections for L-1, L-3 and L-5.
Confirm and formally disposition L-2 as an intentional validation boundary.
Route L-4 through the authoritative Fugue future-concern mechanism.
Preserve the accepted language, parser and runtime baselines.
Revalidate the complete fixture corpus.
Require Zed to reassess and re-recommend the original fixture-corpus commission against the resulting evidence.

The purpose is not to reopen completed language implementation.

It is to ensure that the accepted Chord fixture corpus provides reliable, understandable and enforceable regression protection.

2. Authority Principles
2.1 No silent validation gaps

A fixture carrying an expected-failure declaration SHALL NOT be counted as successfully validated unless the expected failure is actually exercised.

2.2 Correct validation layer

Parser, lowering, domain-validation and runtime failures SHALL remain distinguishable.

The sanity mechanism SHALL NOT represent successful parsing as proof of semantic or runtime correctness.

2.3 Preserve accepted language

No grammar, parser, AST, EffectiveIR or runtime semantic modification is authorised.

2.4 Preserve historical evidence

Existing fixtures and acceptance records SHALL NOT be silently rewritten, removed or reclassified.

2.5 No automatic concern closure

A limitation may be:

Technically resolved.
Accepted as an intentional boundary.
Formally deferred.
Returned for further Authority determination.

These outcomes SHALL remain distinct.

3. Limitation Disposition Matrix
Limitation	Authority direction	Target outcome
L-1	Implement a supported chord-sanity-all invocation	RESOLVED
L-2	Confirm separation of structural sanity and semantic validation	ACCEPTED BOUNDARY
L-3	Enforce expected IR and validation failures	RESOLVED
L-4	Preserve and route Level-S strategy authorability	DEFERRED WITH OWNER
L-5	Clarify legacy fanout and race fixture intent	RESOLVED

No limitation SHALL be marked complete without the evidence specified below.

4. Work Unit A: L-1 Canonical Sanity Invocation
4.1 Finding

The original assessment established that chord-sanity-all is an invocation convention rather than a separately registered command.

The existing mechanism uses the Chord sanity implementation to scan the tests/ directory recursively.

4.2 Required implementation

The Executor SHALL establish a supported invocation named:

chord-sanity-all

It SHALL delegate to the existing canonical sanity implementation.

The implementation SHALL NOT duplicate:

Parser invocation.
File discovery.
Lowering.
Round-trip validation.
Expected-failure classification.
Reporting.
4.3 Preferred approach

The Executor SHALL inspect existing packaging, command wrappers and developer tooling before selecting the smallest implementation.

A wrapper or packaging entry point is preferred over a new validation implementation.

4.4 Acceptance criteria

L1-AC-01: chord-sanity-all is invocable in the supported development environment.

L1-AC-02: It scans the same intended corpus as the existing canonical invocation.

L1-AC-03: Both invocations produce equivalent discovered, evaluated, passed and failed counts.

L1-AC-04: Exit codes remain equivalent.

L1-AC-05: Expected-failure handling remains equivalent.

L1-AC-06: No duplicate sanity implementation is introduced.

L1-AC-07: Existing command behaviour remains unchanged.

Outcome

L-1: RESOLVED, CLOSURE RECOMMENDED, subject to validation.

5. Work Unit B: L-2 Validation Boundary
5.1 Finding

The original assessment established that structural sanity does not exercise every domain-validation or runtime-negative condition.

Those behaviours are covered through separate pytest families where available.

5.2 Authority determination

The Authority ACCEPTS the distinction between:

Parser validity.
AST construction.
IR and EffectiveIR validity.
Domain validation.
Runtime materialisation.
Runtime execution.

The sanity command is not required to execute every runtime-negative scenario.

5.3 Required work

Zed SHALL produce a validation-boundary matrix identifying:

Negative fixture family.
Expected failure layer.
Responsible test suite.
Current enforcement status.
Evidence reference.
Any uncovered behaviour.

Where a claimed validation test does not exist or does not enforce the expected failure, the gap SHALL be recorded separately.

5.4 Acceptance criteria

L2-AC-01: Every existing semantic-negative family has an identified validation owner.

L2-AC-02: Existing enforcement claims are verified.

L2-AC-03: Parser sanity does not claim runtime coverage.

L2-AC-04: Uncovered negative behaviours are explicitly recorded.

L2-AC-05: No runtime implementation is introduced.

Outcome

L-2: ACCEPTED AS AN INTENTIONAL VALIDATION BOUNDARY.

This is an administrative disposition, not a claim that every possible negative test exists.

6. Work Unit C: L-3 Negative-Conformance Enforcement
6.1 Finding

The existing corpus includes:

tests/golden/errors/ir_error.chord
tests/golden/errors/validation_error.chord

The original assessment found that their expected-error declarations were not enforced by the sanity mechanism.

6.2 Required implementation

The Executor SHALL extend the existing sanity implementation to recognise and enforce expected failures at the appropriate validation layer.

At minimum, investigate support for:

@expect_parse_error
@expect_ir_error
@expect_validation_error

The existing parser-negative behaviour SHALL remain unchanged.

6.3 Expected-failure semantics

For every supported expected-failure marker:

Expected failure occurs at the correct layer: PASS.

Expected failure does not occur: FAIL with UnexpectedSuccess or the existing equivalent diagnostic.

Failure occurs at the wrong layer: FAIL.

Unexpected exception occurs: FAIL.

A fixture SHALL NOT pass merely because some unrelated exception was raised.

6.4 Existing fixture integrity

Before changing the sanity mechanism, Zed SHALL determine:

What the historical fixtures were intended to test.
Which validation entry points are authoritative.
Whether the fixtures currently trigger their intended failures.
Whether the existing markers accurately describe their expected outcomes.

If an existing fixture no longer represents the intended invalid behaviour, Zed SHALL report the discrepancy before modifying it.

No automatic re-baseline is authorised.

6.5 Acceptance test matrix
Test	Scenario	Expected result
L3-01	Existing parser-negative fixture	PASS when parsing fails
L3-02	Parser-negative unexpectedly parses	FAIL
L3-03	Expected IR failure occurs	PASS
L3-04	Expected IR failure does not occur	FAIL
L3-05	Expected validation failure occurs	PASS
L3-06	Expected validation failure does not occur	FAIL
L3-07	Failure occurs at incorrect layer	FAIL
L3-08	Unrecognised expectation marker	Explicit diagnostic
L3-09	Valid positive fixture	PASS
L3-10	Mixed positive and negative corpus	Correct aggregate status
L3-11	Repeated execution	Stable results
L3-12	Existing parser-negative corpus	No regression
6.6 Stop condition

If enforcing the existing fixtures requires changing their accepted language semantics, parser behaviour or domain-validation contracts, the Executor SHALL stop and return to the Authority.

Outcome

L-3: RESOLVED, CLOSURE RECOMMENDED, only when expected failures are genuinely enforced.

7. Work Unit D: L-4 Level-S Strategy Authorability
7.1 Finding

The existing language cannot directly express FIRST, ANY or QUORUM strategy qualifiers on Level-S > wait or > aggregate declarations.

The original fixture assessment records this limitation explicitly.

7.2 Authority disposition

L-4 SHALL BE FORMALLY DEFERRED.

No grammar or runtime implementation is authorised under this commission.

7.3 Future-concern routing

The Executor SHALL inspect the authoritative Fugue future-concern estate and determine whether L-4:

Is already represented by an existing concern.
Should extend an existing Chorais language-evolution concern.
Requires a new concern under the appropriate programme or tranche.

The Executor SHALL not assume that ECOS-J owns this language capability merely because it involves execution contracts.

7.4 Required future-concern content

The record SHALL identify:

Originating fixture-corpus limitation.
Existing Chord authoring restriction.
Runtime capabilities already realised.
Missing language representation.
Expected user-facing semantics.
Parser and grammar blast radius.
Reconsideration trigger.
Required acceptance tests.
Owning programme or tranche.
Authority required for implementation.
7.5 Acceptance criteria

L4-AC-01: Existing equivalent concerns are checked.

L4-AC-02: No duplicate concern is created.

L4-AC-03: Authoritative destination is established.

L4-AC-04: Reconsideration trigger is explicit.

L4-AC-05: Future acceptance criteria are recorded.

L4-AC-06: No grammar or parser implementation occurs.

Outcome

L-4: DEFERRED WITH EXPLICIT FUTURE-CONCERN OWNERSHIP.

L-4 remains technically unresolved.

Its disposition may be complete without its underlying capability being implemented.

8. Work Unit E: L-5 Legacy Strategy Fixtures
8.1 Finding

The existing parallel_strategy.chord fixture contains historical fanout and race strategy identifiers.

These parse successfully but fall outside the currently accepted runtime strategy vocabulary.

8.2 Required treatment

The Executor SHALL preserve the historical fixture.

It SHALL distinguish:

Structurally valid Chord.
Runtime-supported strategy.
Runtime-rejected strategy.
Historical fixture intent.
8.3 Required implementation

Zed SHALL:

Inspect the historical fixture and its consumers.
Preserve its existing source unless a separately justified change is necessary.
Document that fanout and race are not accepted runtime strategies.
Add or identify tests proving their explicit runtime refusal.
Ensure supported strategy examples remain available in the positive corpus.
Link the fixture to its historical and current conformance status.
8.4 Acceptance criteria

L5-AC-01: Historical fixture preserved.

L5-AC-02: Runtime-supported and runtime-rejected strategies distinguished.

L5-AC-03: Unsupported strategies fail explicitly.

L5-AC-04: No silent fallback to ALL or another strategy.

L5-AC-05: Accepted strategy fixtures remain green.

L5-AC-06: No runtime vocabulary extension occurs.

Outcome

L-5: RESOLVED THROUGH FIXTURE-INTENT CLARIFICATION AND NEGATIVE CONFORMANCE.

9. Permitted Implementation Surfaces

The commission permits narrowly scoped changes to:

Existing Chord sanity command wrappers or entry-point declarations.
Existing Chord sanity implementation.
Additive sanity conformance tests.
Additive or appropriately classified fixture tests.
Fixture documentation and manifests.
Relevant .fugue/work/ evidence.
Authorised .fugue/future/ concern records.

The Executor SHALL inspect the current repository structure and identify exact files before modification.

Any required modification to a pinned, frozen or otherwise protected surface must be returned for Authority approval unless existing authority explicitly covers it.

10. Explicit Exclusions

The commission SHALL NOT authorise:

Chord grammar changes.
Parser regeneration.
Parser AST changes.
IR or EffectiveIR schema changes.
Runtime scheduling changes.
Plugin admission changes.
New strategy implementations.
System Probe modifications.
Golden re-baselining without separate authority.
XM8 manifest modification.
Reopening WS-1 or WS-4.
WS-5 implementation.
Reassignment of existing Future Concerns without authority.
11. Regression and Preservation

The Executor SHALL preserve the accepted fixture baseline.

At commission opening, verify:

Current fixture count.
Current marked-negative population.
Current parser and AST digests.
Current XM8 manifest digest.
Current sanity results.
Current relevant regression results.

The original accepted corpus baseline is 95 .chord files, with 87 positives and eight marked parser negatives.

The Executor SHALL use the actual opening repository state if it has advanced beyond that baseline.

11.1 Required regression

Run:

Canonical sanity invocation.
New chord-sanity-all invocation.
Parser-negative conformance.
IR-negative conformance.
Validation-negative conformance.
Existing Chord round-trip tests.
Existing concurrency fixture tests.
Relevant golden tests.
Full unit regression suite.
XM8 lockdown verification.
11.2 No fixture weakening

The Executor SHALL NOT:

Remove a failing fixture.
Change an expected failure into an expected success merely to obtain a green run.
Silently alter a historical fixture.
Reduce validation depth.
Hide failed files from discovery.
Reclassify a failure without evidence.
12. Required Deliverables
D1: Opening Baseline and Scope Record

Repository state, affected surfaces, protected files and test baseline.

D2: L-1 Sanity Command Implementation

Supported invocation, compatibility and equivalence evidence.

D3: L-2 Validation Boundary Disposition

Negative-family ownership and enforcement matrix.

D4: L-3 Negative-Conformance Implementation

Expected IR/validation failure enforcement and test evidence.

D5: L-4 Future-Concern Routing

Actual authoritative identifier, destination, path and reconsideration trigger.

D6: L-5 Legacy Fixture Clarification

Historical fixture preservation and explicit runtime-refusal evidence.

D7: Consolidated Acceptance Matrix

L1-AC, L2-AC, L3-AC, L4-AC and L5-AC results.

D8: Regression and Preservation Report

Sanity, parser, lowering, golden, runtime-adjacent and full unit results.

D9: Updated Fixture and Limitation Register

Current corpus inventory and individual limitation dispositions.

D10: Original Commission Reassessment

Reassessment of:

AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01

D11: Authority Decision Briefing

Remaining limitations, concerns, implementation risks and recommended next actions.

13. Mandatory Reassessment of the Original Commission

This is a binding terminal deliverable.

Upon completion of D1–D9, Zed SHALL reassess the original fixture-corpus preservation commission.

The reassessment SHALL consume:

Original D1–D10.
Original fixture manifest.
Original FC-01..FC-16 criteria.
Original FC-G1..FC-G7 gates.
The five recorded limitations.
All corrective implementation evidence.
Updated fixture and sanity results.
Future-concern dispositions.
13.1 Required questions

Zed SHALL answer:

Does the corpus remain complete within its accepted scope?
Is the supported sanity invocation now unambiguous?
Are parser-negative expectations enforced?
Are IR-negative expectations enforced?
Are validation-negative expectations enforced?
Are runtime-only negatives correctly separated?
Are legacy strategy fixtures accurately classified?
Is Level-S strategy authorability formally deferred?
Are all remaining limitations owned and traceable?
Does the corpus remain suitable as the pre-WS-5 parser-regeneration baseline?
13.2 Reassessment rule

The Executor SHALL NOT simply repeat the original PASS recommendation.

The report must identify:

What changed.
What remains unchanged.
Which limitations are technically resolved.
Which limitations are dispositioned but technically unresolved.
Whether the original acceptance conditions remain satisfied.
Whether the revised evidence supports a stronger completion recommendation.
13.3 Required recommendation

Select one:

ACCEPT AND COMPLETE

All mandatory requirements satisfied; remaining concerns formally owned and non-blocking.

ACCEPT WITH CARRIED CONCERNS

Mandatory requirements satisfied, with explicitly routed residual technical limitations.

RETURN FOR CORRECTION

One or more mandatory acceptance requirements remain unsatisfied within authorised scope.

BLOCKED

Further Authority decisions are necessary.

The Executor SHALL provide a reasoned recommendation.

It SHALL NOT self-certify completion or alter the original Authority disposition.

14. Acceptance Gates
Gate CL-G1: Sanity Command

The canonical chord-sanity-all invocation works without duplicating validation machinery.

Gate CL-G2: Negative-Conformance Integrity

Expected parser, IR and validation failures are enforced at the correct layer.

Gate CL-G3: Corpus Integrity

All accepted positive and negative fixtures retain their intended behaviour.

Gate CL-G4: Legacy Fixture Clarity

Unsupported historical strategies are explicitly classified and tested.

Gate CL-G5: Future-Concern Discipline

L-4 is routed through the authoritative Fugue mechanism without duplicate ownership or implicit implementation authority.

Gate CL-G6: Preservation

No grammar, parser, AST, IR, runtime or protected-surface drift occurs.

Gate CL-G7: Original Commission Reassessment

The original fixture-corpus commission is reassessed against the complete corrected evidence.

15. Stop Conditions

The Executor SHALL stop and return to the Authority if:

ST-01: The sanity command cannot enforce IR/validation negatives without changing parser or lowering semantics.

ST-02: Existing fixtures require substantive re-baselining.

ST-03: A protected or excluded surface requires modification.

ST-04: An accepted positive fixture becomes invalid.

ST-05: A marked negative unexpectedly succeeds.

ST-06: Historical fixture behaviour must be removed to obtain passing tests.

ST-07: The implementation requires a new runtime validation framework.

ST-08: L-4 cannot be routed without a new programme or authority decision.

ST-09: A required change affects the XM8 manifest or frozen API.

ST-10: A new regression cannot be attributed and resolved within scope.

Every stop condition SHALL be recorded with evidence and the smallest proposed corrective disposition.

16. Completion Criteria

The corrective commission may be recommended for acceptance only when:

L-1 implemented and validated.
L-2 accepted with an explicit validation boundary.
L-3 implemented and validated.
L-4 formally deferred and routed.
L-5 fixture intent clarified and tested.
Canonical sanity corpus passes.
Expected failures are genuinely enforced.
No unexpected fixture success occurs.
Existing runtime behaviour remains unchanged.
Relevant regression suites remain green.
Protected digests remain consistent.
All future-concern records are traceable.
D1–D11 delivered.
The original fixture-corpus commission has been reassessed.
No unauthorised implementation occurred.
17. Recording Requirements

The Executor SHALL:

Record implementation evidence in the commission's Working State directory.
Preserve the original fixture-corpus evidence unchanged.
Record individual L-1..L-5 dispositions.
Update the applicable future-concern records.
Produce an updated fixture manifest.
Record current sanity and regression baselines.
Produce the original-commission reassessment.
Return the complete package for Authority review.

The Executor SHALL NOT:

Rewrite the original completion recommendation.
Reopen WS-1 or WS-4.
Close future concerns without authority.
Modify unrelated programme records.
Open WS-5.
Self-certify acceptance.
18. Final Authority Direction

The Authority commissions the bounded correction and disposition of the five fixture-corpus limitations.

The intended terminal state is:

CHORD FIXTURE CORPUS CORRECTIVE PACKAGE COMPLETE

The Executor SHALL return:

Verified corrections for L-1, L-3 and L-5.
An accepted validation boundary for L-2.
A formal future-concern destination for L-4.
A fully attributed regression and preservation package.
A fresh recommendation on the original fixture-corpus preservation commission.

The Authority reserves final acceptance and any change to the original commission's completion determination.

WS-5 SHALL REMAIN UNOPENED PENDING THE AUTHORITY'S REVIEW OF THIS PACKAGE.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01
Classification: BOUNDED CORRECTIVE IMPLEMENTATION
Scope: SANITY TOOLING, NEGATIVE-CONFORMANCE ENFORCEMENT, FIXTURE CLARIFICATION AND FUTURE-CONCERN ROUTING
Grammar/parser changes: NOT AUTHORISED
Original commission reassessment: MANDATORY
WS-5 opening: RESERVED

End of Commission.

---

Recorded by the Executor (Zed), 2026-12-14. Execution begins after this recording; opening baseline verification is deliverable D1.
