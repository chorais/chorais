# RECEIPT-RECORD — VERBATIM AUTHORITY COMMISSION

**Recorded by:** Zed (Executor), FM-M7 Fugue-Fast
**Recorded:** 2026-12-17
**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02
**Baseline at recording:** HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`; XM8 manifest `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, membership 399 (verified via the manifest `files` dict — not naive top-level key counting), status `locked`, version X.M.8 — independently verified before recording, with all 14 protected-surface digests recomputed against the WS6D interim drift ledger: 13 exact-match against pre-change pins, `stage_executor.py` exact-match against the authorised D1-1 post-digest `7567ff5b96b091c685095d5c24d08c786eaad7f1c159b3e1be7c028390c62d0a`. Zero unexplained drift. D2 design baseline LANG-D01..D19 / LANG-AP01..AP44 44/44 accepted per Authority review of record.
**Posture:** D2 DESIGN ACCEPTED; consolidated D2 implementation COMMISSIONED (D2-L1..L5 binding milestones with mandatory Authority checkpoint stops). One consolidated parser-regeneration cycle authorised subject to mandatory full regression (§16, §6.4). Immutable lexical bindings, typed scalar expressions, Boolean-only conditional admissibility, F-C01..F-C32 fixture package and literal bracket indexing mandatory. WS-LE formally designated post-WS-7 (§13; tranche-map amendment recorded at `.fugue/state/CHORAIS-MVP-ER/tranche-map.md` addenda `:01-ws-le-designation`). XM8 locked at 399; D3 progression not authorised; no remote push. COMM02-AC01..AC24 and COMM02-D01..D18 mandatory. **Authority postscript (commit preservation) recorded verbatim at the foot of this document and governs the pre-D2 preservation commit.**

---

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02
Chord Language Evolution: Consolidated Grammar Implementation, Typed Expressions, Immutable Bindings, Conditional Execution and Ordinal Indexing

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-6, Cluster and Collective Cognition
Phase: WS6-D
Milestone: D2
Execution model: FM-M7 Fugue-Fast
Classification: Binding implementation commission with staged Authority checkpoints
Status: DRAFT FOR AUTHORITY ISSUE

1. Governing Instruments

This commission operates under:

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-EXPANDED-LANGUAGE-SCOPE-AND-ARCHITECTURAL-DESIGN-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-ORDINAL-INDEX-PARSING-AND-EVALUATION-ADDENDUM-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-NUMERIC-LITERALS-AND-TYPED-COMPARISON-ADDENDUM-02
The completed WS6-D D2 consolidated language-design package, LANG-D01..D19.
WS6D-WSLE-SCHEDULING-NOTE-01
The accepted WS6-D D1 checkpoint.
All applicable preservation, certified-surface and standing-pause restrictions.

Where this commission explicitly expands D2 implementation authority, its provisions govern that expansion.

All unaffected restrictions remain binding.

2. Starting Baseline

The Executor SHALL independently verify the following before implementation.

Anchor	Required value
Repository HEAD	6217047b1753cb224bf1e887cace9e41903f4dbe
XM8 manifest	tests/fixtures/mvp/lockdown_manifest.json
XM8 SHA-256	88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922
XM8 membership	399
XM8 status	X.M.8 LOCKED
Protected surfaces	14/14 reconciled against interim drift ledger
D1 implementation	Preserved
D1 checkpoint	GREEN
D2 design assessment	LANG-AP01..AP44 PASS

Existing working-tree modifications SHALL be reconciled against the accepted interim drift ledger.

Pre-existing M flags are not, by themselves, evidence of unauthorised modification.

However, every protected-surface content digest SHALL be accounted for.

Any unexplained drift is a stop condition.

3. Authority Acceptance of D2 Design

The Authority accepts:

LANG-D01..D19 as the implementation-design baseline.
LANG-AP01..AP44 as completed design-assessment gates.
The consolidated grammar-regeneration approach.
Immutable lexical scoping.
Typed expression evaluation.
Deterministic conditional execution.
Literal bracket indexing.
Existing WS-3 resolver reuse.
Existing execution scheduler reuse.
Fail-closed treatment of unsupported language constructs.

The design assessment is closed for implementation purposes.

Material architectural departures require renewed Authority approval.

4. Implementation Authority

The Authority commissions the following executable language capabilities.

ID	Capability	Implementation requirement
IMP-01	strategy	Correct reserved-token map-key parsing
IMP-02	Predicate-filtered uses	Typed Registry candidate filtering
IMP-03	Selection-policy carriage	Explicit, versioned policy references
IMP-04	let	Immutable lexical bindings
IMP-05	Typed expressions	Scalar evaluation and comparison
IMP-06	Numeric comparisons	Integer/float comparison semantics
IMP-07	if / else	Deterministic conditional execution
IMP-08	Literal bracket indexing	Zero-based sequence addressing
IMP-09	Finite-number validation	Reject non-finite numeric values
IMP-10	Replay evidence	Deterministic binding and branch evidence
Existing capabilities to preserve
Integer literals.
Floating-point literals.
Signed numeric literals.
Exponent notation.
Multiline invocations.
Existing numeric-segment indexing.
Existing WS-3 binding semantics.
Existing Registry/PPRST identity resolution.
Existing governance admission.
Existing EMR replay guarantees.

No additional general-purpose language capability is authorised.

5. Implementation Architecture

The Executor SHALL preserve the accepted Chord architecture.

5.1 Single reference-resolution system

Lexical bindings SHALL use the existing stage-local binding and WS-3 reference-resolution machinery.

No second reference resolver is authorised.

5.2 Single execution scheduler

Conditional branches SHALL lower onto the existing sequential invocation-row execution model.

No independent conditional scheduler is authorised.

5.3 Immutable lexical bindings

A let binding SHALL:

Be created once within its lexical scope.
Be immutable within that scope.
Permit controlled nested shadowing.
Reject duplicate definitions in the same scope.
Reject invalid forward references.
Preserve typed values.
Preserve source provenance.
Be replayable without provider rediscovery.

5.4 Namespace separation

Lexical variables and PPRST Registry symbols SHALL remain distinct.

A local binding SHALL NOT silently alter Registry-object identity resolution.

5.5 No implicit coercion

The expression evaluator SHALL dispatch on Chord's typed-value model.

It SHALL NOT rely on Python's Boolean/integer equivalence.

6. D2-L1: Consolidated Grammar and Parser Regeneration

Objective: Establish the complete authorised syntax through one coordinated grammar-regeneration cycle.

6.1 Required implementation

The Executor SHALL:

Correct strategy map-key recognition.
Introduce predicate-filtered uses grammar.
Introduce referenced selection-policy syntax.
Introduce let grammar.
Introduce typed comparison expressions.
Introduce if / else grammar.
Introduce literal bracket indexing.
Reconcile authoritative grammar specifications.
Regenerate parser and lexer artifacts.
Establish AST and IR representation.
Preserve existing Chord authoring compatibility.
Keyword handling

Every newly reserved keyword SHALL be assessed against existing map-key productions.

The D1 strategy failure SHALL NOT be repeated for newly introduced tokens.

No blanket keyword relaxation is authorised.

6.2 Design-only syntax prohibition

The following SHALL NOT be added as executable grammar constructs:

define
for each
on error
Computed indexing
General arithmetic
Mutable assignment
Unbounded loops

Documentation-level reservations remain permissible.

6.3 Fail-closed staged implementation

Although the consolidated grammar may recognise syntax for later D2 milestones, executable validation SHALL reject any construct whose runtime contract is not yet implemented and accepted.

A successful parse SHALL NOT imply execution authorisation.

6.4 Mandatory testing

Because D2-L1 modifies the authoritative grammar and generated parser, the Executor SHALL run:

Authoritative parser regeneration.
Grammar/specification reconciliation guards.
Chord sanity.
Targeted parser and lexer tests.
AST/IR construction tests.
Validator tests.
Existing Chord fixture compatibility tests.
The complete mandatory unit regression suite.
XM8 preservation and drift attribution.
D2-L1 acceptance

L1-AC01..L1-AC10

Gate	Requirement
L1-AC01	strategy parses correctly
L1-AC02	Predicate-filtered uses parses
L1-AC03	Selection-policy references parse
L1-AC04	let parses
L1-AC05	Typed expressions parse
L1-AC06	if / else parses
L1-AC07	Literal bracket indexing parses
L1-AC08	Existing language fixtures remain compatible
L1-AC09	Parser regeneration and full regression pass
L1-AC10	Unsupported execution remains fail-closed

D2-L1 SHALL stop for Authority checkpoint acceptance.

7. D2-L2: Predicate-Filtered uses and Selection-Policy Carriage

Objective: Implement the authorised candidate-discovery and filtering language contract.

7.1 Required separation

The implementation SHALL distinguish:

Registry stewardship.
Candidate discovery.
Predicate filtering.
Candidate Selection Process.
Resolution evidence.

7.2 Required semantics

Typed predicate evaluation.
Explicit Registry object types.
Deterministic candidate sets.
Versioned selection-policy identity.
Explicit missing-policy failure.
Explicit ambiguity handling.
No silent first-match.
No random selection.
No Registry mutation.
PPRST compatibility.
Replayable resolution evidence.

Selection-policy carriage SHALL NOT create an unauthorised policy-execution mechanism.

Actual selection execution remains governed by the accepted WS6-D milestone allocation.

7.3 Acceptance

L2-AC01..L2-AC08

Gate	Requirement
L2-AC01	Predicate syntax lowers correctly
L2-AC02	Typed filtering is deterministic
L2-AC03	Candidate identity is preserved
L2-AC04	Selection-policy reference is versioned
L2-AC05	Missing or invalid policies fail explicitly
L2-AC06	Ambiguity is not silently resolved
L2-AC07	PPRST and Registry contracts remain preserved
L2-AC08	Resolution evidence and targeted regression pass

D2-L2 SHALL stop for Authority checkpoint acceptance.

8. D2-L3: Typed Expressions and Immutable let

Objective: Implement Chord's bounded scalar expression evaluator and lexical binding model.

8.1 Scalar types

The evaluator SHALL recognise:

Integer.
Number/float.
String.
Boolean.
Null/nil.

Values SHALL preserve their Chord type through parsing, AST, IR, evaluation and binding.

8.2 Operators

The authorised comparison operators are:

==
!=
<
<=
>
>=

The authorised Boolean operators are:

and
or
not

Parenthesised grouping is authorised.

General arithmetic is not.

8.3 Numeric semantics

The evaluator SHALL implement:

Numeric integer/float comparison.
3 == 3.0 evaluates to true.
-0.0 == 0.0 evaluates to true.
IEEE exact comparison without implicit epsilon.
No implicit string-to-number coercion.
No implicit Boolean-to-number coercion.
Explicit invalid-type errors.
Explicit non-finite-number rejection.

The existing _parse_number("1e400") non-finite-value hazard SHALL be corrected through finite-value validation.

The implementation SHALL ensure Python's True == 1 behaviour does not leak into Chord equality semantics.

8.4 Lexical bindings

Illustrative syntax:

let temperature = 0.8
let threshold = 0.75

Bindings SHALL be:

Immutable.
Lexically scoped.
Deterministically resolved.
Type-preserving.
Provenance-bearing.
Replay-compatible.

8.5 Acceptance

L3-AC01..L3-AC12

Gate	Requirement
L3-AC01	All five scalar types recognised
L3-AC02	Integer and float values preserved
L3-AC03	Typed comparisons execute correctly
L3-AC04	Mixed integer/float comparison works
L3-AC05	Boolean/numeric coercion rejected
L3-AC06	String/numeric coercion rejected
L3-AC07	Non-finite numeric values rejected
L3-AC08	let bindings remain immutable
L3-AC09	Lexical scope and shadowing work
L3-AC10	Invalid forward references fail
L3-AC11	Binding evidence supports replay
L3-AC12	Targeted regression passes

D2-L3 SHALL stop for Authority checkpoint acceptance.

9. D2-L4: Conditional Execution

Objective: Implement deterministic, typed if / else execution.

This milestone carries an additional mandatory fixture-design requirement.

9.1 Conditional contract

The implementation SHALL support conditions containing:

A Boolean literal.
A Boolean lexical binding.
A Boolean WS-3 reference.
A typed comparison expression.
A compound Boolean expression.

A condition SHALL NOT require an arithmetic or comparison operator merely to be valid.

For example:

let decision = stages.Deliberate.collective_outcome.decision

if ${decision.reached} {
    system_probe.greet(
        name: "Decision reached"
    )
} else {
    system_probe.greet(
        name: "Decision not reached"
    )
}

The syntax is illustrative until confirmed by the regenerated grammar.

9.2 Mandatory scalar-evaluation rule

The evaluator SHALL parse and type all five scalar categories even when the condition consists of only one scalar.

Boolean is the only directly admissible conditional type.

The following SHALL fail explicitly:

if 1 {
    // Invalid condition type
}

if 0.8 {
    // Invalid condition type
}

if "true" {
    // Invalid condition type
}

if nil {
    // Invalid condition type
}

Likewise, zero, negative zero and empty strings SHALL NOT acquire implicit false semantics.

The evaluator SHALL return a typed, machine-readable error rather than crash or coerce.

9.3 Execution semantics

Exactly one branch executes.
Unselected branches make zero provider calls.
Unselected branches produce no execution side effects.
Branch-local bindings remain isolated.
Branch selection is deterministic.
Governance applies to executable actions.
Missing references fail explicitly.
Invalid conditions fail before branch execution.
Branch selection is journalled.
Replay reproduces the accepted branch without rediscovery.
Valid collective non-convergence remains an ordinary value, not an exception.

10. Mandatory D2-L4 Acceptance Fixture Draft

Zed SHALL draft, implement and execute a dedicated D2-L4 conditional-evaluation fixture package.

The fixture specification SHALL be submitted as part of the L4 evidence package.

The following cases are mandatory minimum coverage.

10.1 Positive scalar-condition fixtures
Fixture	Condition	Expected result
F-C01	if true	True branch
F-C02	if false	Else branch
F-C03	Boolean let binding	Correct branch
F-C04	Boolean WS-3 reference	Correct branch
F-C05	${decision.reached} is true	True branch
F-C06	${decision.reached} is false	Else branch
F-C07	0.8 >= 0.75	True branch
F-C08	3 == 3.0	True branch
F-C09	Compound Boolean expression	Correct branch
F-C10	Nested conditional	Correct nested branch

10.2 Negative scalar-condition fixtures
Fixture	Condition	Expected result
F-C11	Integer 1	Typed condition error
F-C12	Integer 0	Typed condition error
F-C13	Float 0.8	Typed condition error
F-C14	Float 0.0	Typed condition error
F-C15	Float -0.0	Typed condition error
F-C16	String "true"	Typed condition error
F-C17	Empty string ""	Typed condition error
F-C18	Null/nil	Typed condition error
F-C19	Missing reference	Explicit reference error
F-C20	Invalid comparison types	Explicit expression-type error
F-C21	Non-finite numeric literal	Explicit finite-number error
F-C22	Boolean/integer equality	No implicit numeric equivalence

For F-C22, the evaluator SHALL demonstrate that Boolean values are not treated as numeric values. The exact false-result versus typed-error policy SHALL follow the accepted D2 expression contract and be fixed in the fixture oracle.

10.3 Branch-isolation fixtures
Fixture	Requirement
F-C23	Unselected branch makes zero provider calls
F-C24	Unselected branch produces no side effects
F-C25	Branch-local binding does not leak
F-C26	Nested shadowing preserves outer binding
F-C27	Invalid condition prevents both branches executing
F-C28	Governance refusal cannot be bypassed by branching
F-C29	Branch selection journalled deterministically
F-C30	Replay selects same branch with zero provider rediscovery
F-C31	Valid collective non-convergence follows ordinary conditional logic
F-C32	Existing sequential invocation ordering preserved

10.4 Fixture evidence requirements

For each fixture, Zed SHALL record:

Fixture identifier.
Authored Chord input.
Expected parse result.
Expected typed value.
Expected branch or failure.
Expected error classification where applicable.
Actual result.
Provider-call count.
Relevant journal evidence.
PASS/FAIL disposition.

F-C01..F-C32 SHALL be individually evidenced.

A fixture SHALL NOT pass solely because parsing succeeds.

The expected runtime or fail-closed behaviour must be demonstrated.

11. D2-L4 Acceptance Gates

L4-AC01..L4-AC14

Gate	Requirement
L4-AC01	Boolean literal conditions execute
L4-AC02	Boolean lexical bindings execute
L4-AC03	Boolean WS-3 references execute
L4-AC04	Single-scalar conditions supported
L4-AC05	All five scalar categories parse and type
L4-AC06	Non-Boolean conditions fail explicitly
L4-AC07	No implicit truthiness
L4-AC08	Comparison conditions execute
L4-AC09	Compound Boolean conditions execute
L4-AC10	Exactly one branch executes
L4-AC11	Branch-local scope isolation preserved
L4-AC12	Governance admission preserved
L4-AC13	Branch journalling and replay verified
L4-AC14	F-C01..F-C32 and targeted regression pass

D2-L4 SHALL stop for Authority checkpoint acceptance.

12. D2-L5: Literal Ordinal Indexing and Integration

Objective: Implement explicit zero-based bracket indexing and complete D2 language integration.

12.1 Required syntax

Illustrative examples:

let first = a.b[0].result

let value = a.b[0].items[2].value

if ${a.b[0].result} {
    // Execute when result is Boolean true
}

12.2 Required semantics

Zero-based sequence indexing.
Non-negative integer literal indices.
Nested field/index traversal.
Typed path representation.
Existing numeric-segment compatibility.
No numeric mapping-key reinterpretation.
Explicit out-of-range errors.
Explicit missing-field errors.
Explicit wrong-container-type errors.
No second WS-3 resolver.
Deterministic replay.

Computed indexing such as [i] is excluded from D2.

12.3 Acceptance

L5-AC01..L5-AC10

Gate	Requirement
L5-AC01	Literal [0] indexing works
L5-AC02	Nested indexing works
L5-AC03	Bracket and numeric-segment forms agree
L5-AC04	Mapping-key semantics preserved
L5-AC05	Negative/fractional indices rejected
L5-AC06	Out-of-range access fails explicitly
L5-AC07	Wrong-container access fails explicitly
L5-AC08	Indexing works with let and if
L5-AC09	WS-3 resolver and replay compatibility preserved
L5-AC10	Integration regression passes

D2-L5 SHALL stop for Authority checkpoint acceptance.

13. WS-LE Tranche-Map Amendment

The Authority adopts the WS-LE scheduling designation recorded in:

WS6D-WSLE-SCHEDULING-NOTE-01

This commission SHALL serve as the formal Authority amendment to the tranche's workstream schedule.

13.1 Designation

WS-LE: Chord Language Evolution

Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01

13.2 Sequencing

The binding sequence is:

WS6-D D2-L1..L5.
WS6-D D3..D7.
Formal WS6-D closure.
WS-7 opening and prerequisite delivery.
WS-LE opening under separate Authority commission.

WS-LE SHALL NOT open merely because D2 completes.

13.3 Scheduled WS-LE scope
Capability	Allocation
Computed indexing [i]	First candidate
define	Immutable published bindings
for each	Bounded deterministic iteration
on error	Governed error-handler language
General arithmetic	Low-priority backlog
Preconditions
Computed indexing requires accepted D2 expression evaluation.
define requires proven lexical scope and journal carriage.
for each requires accepted conditional/scalar evaluation and bounded iteration evidence.
on error requires WS-7 error-code taxonomy consolidation and ON_ERROR transition-contract assessment.
Standing pause #12 remains binding.
General arithmetic requires a separate exact-Decimal carriage decision.

These items are scheduled, not implemented or opened.

13.4 Permanent exclusions

The following remain excluded from the language programme:

Mutable variables.
Unbounded loops.

Reconsideration requires a new Authority act.

No implicit future implementation permission is granted.

13.5 Recording requirement

Zed SHALL amend the authoritative tranche-map record additively, identifying:

WS-LE designation.
Post-WS-7 dependency.
Scheduled capabilities.
Preconditions.
Permanent exclusions.
Separate opening authority.

No existing workstream SHALL be silently renumbered or displaced.

14. Certified-Surface and Preservation Controls

Implementation SHALL be restricted to the surfaces required by the accepted D2 design and certified-surface schedule.

Zed SHALL reconcile each proposed modification against LANG-D13 before editing.

Authorised categories, subject to that reconciliation

Chord grammar and authoritative specification.
Parser-generation artifacts.
AST and IR representations.
Validation and expression evaluation.
Lexical binding carriage.
Existing stage-execution integration.
Required additive evidence and journal record classes.
Targeted tests and fixtures.
Additive governance records.

This commission does not grant unrestricted modification authority over those categories.

Prohibited without separate Authority

XM8 manifest modification.
Registry stewardship changes.
Consensus-engine changes.
Independent scheduling machinery.
Second WS-3 resolver.
Frozen error-registry modification.
Runtime Resilience implementation.
Standing-pause lift.
Historical evidence rewriting.
Unapproved certified-surface changes.
Remote push.

Any required change outside the accepted certified-surface schedule SHALL be returned for Authority disposition before implementation.

15. Regression Policy

The existing WS6-D regression policy remains binding.

Mandatory full-suite events

A complete unit regression SHALL run:

Following the consolidated D2-L1 parser-regeneration cycle.
At final D2 implementation acceptance.
Following any subsequent authorised grammar or parser regeneration.

Targeted milestone regression

D2-L2, L3, L4 and L5 SHALL run the targeted suites appropriate to their changed surfaces.

Each milestone SHALL also run:

Relevant negative-path fixtures.
Preservation checks.
Drift attribution.
Relevant governance tests.
Relevant replay tests.
Existing affected-fixture compatibility checks.

A failure SHALL be remediated and the affected suite rerun.

No failed acceptance gate may be waived implicitly.

16. Commission-Wide Acceptance Criteria

The following gates govern acceptance of COMMISSION-02 as a whole.

COMM02-AC01..COMM02-AC24

Gate	Mandatory acceptance requirement
COMM02-AC01	Starting HEAD and XM8 anchors independently verified
COMM02-AC02	All protected surfaces reconciled; zero unexplained drift
COMM02-AC03	D1 implementation and accepted WS6-C baseline preserved
COMM02-AC04	LANG-D01..D19 design contracts respected
COMM02-AC05	strategy map-key correction implemented
COMM02-AC06	Predicate-filtered uses implemented
COMM02-AC07	Versioned selection-policy carriage implemented
COMM02-AC08	Immutable lexical let implemented
COMM02-AC09	Typed scalar expression evaluation implemented
COMM02-AC10	Numeric and Boolean comparison semantics verified
COMM02-AC11	Non-finite numeric rejection verified
COMM02-AC12	if / else execution implemented
COMM02-AC13	All five scalar types supported by condition evaluation
COMM02-AC14	Boolean-only conditional admissibility enforced
COMM02-AC15	F-C01..F-C32 individually PASS
COMM02-AC16	Branch isolation, governance and replay verified
COMM02-AC17	Literal bracket indexing implemented
COMM02-AC18	Existing WS-3 resolver and scheduler preserved
COMM02-AC19	Unsupported/deferred constructs remain fail-closed
COMM02-AC20	Consolidated parser regeneration and mandatory full suite PASS
COMM02-AC21	Final D2 integration and full unit regression PASS
COMM02-AC22	WS-LE tranche-map amendment recorded correctly
COMM02-AC23	XM8 and standing-pause restrictions preserved
COMM02-AC24	Final evidence package complete; D3 not started

COMM02-AC01..AC24 SHALL be individually evidenced.

Commission-wide acceptance requires:

All 24 gates PASS.
All milestone acceptance gates PASS.
All mandatory fixtures PASS.
No unresolved regression failure.
No unexplained protected-surface drift.
No unauthorised implementation.
No unauthorised progression into D3.

A design-only PASS cannot substitute for an implementation PASS.

17. Required Evidence Package

Zed SHALL return the following deliverables.

Deliverable	Required content
COMM02-D01	Baseline and protected-surface verification
COMM02-D02	Consolidated grammar and parser-regeneration report
COMM02-D03	strategy correction evidence
COMM02-D04	Predicate-filtered uses implementation report
COMM02-D05	Selection-policy carriage evidence
COMM02-D06	Lexical binding and scope implementation report
COMM02-D07	Typed expression and numeric comparison report
COMM02-D08	Conditional execution implementation report
COMM02-D09	D2-L4 fixture specification, F-C01..F-C32
COMM02-D10	D2-L4 fixture execution matrix
COMM02-D11	Ordinal indexing implementation report
COMM02-D12	Governance, journal and replay evidence
COMM02-D13	Parser and full-regression evidence
COMM02-D14	Certified-surface and drift reconciliation
COMM02-D15	WS-LE tranche-map amendment receipt
COMM02-D16	D2-L1..L5 milestone acceptance register
COMM02-D17	COMM02-AC01..AC24 acceptance matrix
COMM02-D18	Final implementation checkpoint and Authority return

Every report SHALL identify actual evidence paths, test commands, results and relevant digests.

Unsupported claims of PASS are not sufficient.

18. Execution Sequence and Checkpoint Discipline

Zed SHALL execute under FM-M7 Fugue-Fast.

The authorised sequence is:

Stage 0: Preparation
Record COMMISSION-02 verbatim.
Verify baseline.
Reconcile certified surfaces.
Establish implementation evidence locations.
Record WS-LE tranche-map amendment.

Stage 1: D2-L1

Implement consolidated grammar and parser foundations.

Run mandatory parser regeneration and full regression.

STOP. Return L1 checkpoint.

Stage 2: D2-L2

Implement predicate-filtered uses and selection-policy carriage.

Run targeted regression.

STOP. Return L2 checkpoint.

Stage 3: D2-L3

Implement typed expressions and immutable let.

Run targeted regression.

STOP. Return L3 checkpoint.

Stage 4: D2-L4

Implement conditional execution.

Draft F-C01..F-C32 fixture specifications before executing the fixture suite.

Verify scalar typing, branch isolation, governance and replay.

Run targeted regression.

STOP. Return L4 checkpoint.

Stage 5: D2-L5

Implement literal ordinal indexing.

Run integration regression and final full unit suite.

Complete COMM02-AC01..AC24.

STOP. Return final D2 checkpoint.

No milestone may silently advance past its Authority checkpoint.

19. Stop Conditions

Zed SHALL stop immediately if:

Baseline integrity cannot be established.
Protected-surface drift is unexplained.
Grammar regeneration creates unapproved compatibility changes.
A deferred construct becomes executable.
A second resolver or scheduler becomes necessary.
Lexical binding introduces mutable shared state.
Boolean/numeric coercion cannot be prevented.
Non-Boolean conditions execute through implicit truthiness.
Unselected branches execute provider calls.
Governance refusal can be bypassed.
Replay requires provider rediscovery.
Required error classifications cannot be represented safely.
A frozen-contract change lacks Authority.
XM8 modification becomes necessary.
A mandatory regression fails and cannot be remediated within authorised scope.

The Executor SHALL return the failure evidence and proposed remediation.

No silent scope expansion is authorised.

20. Final Authority Determinations

D-1: The completed expanded D2 design assessment is ACCEPTED.

D-2: COMMISSION-02 authorises the bounded executable language subset specified in §4.

D-3: D2-L1..L5 are established as binding implementation milestones.

D-4: One consolidated parser-regeneration cycle is authorised, subject to mandatory full regression.

D-5: Immutable lexical bindings are mandatory.

D-6: Typed scalar expressions and comparisons are mandatory.

D-7: Boolean-only conditional admissibility is mandatory.

D-8: The D2-L4 F-C01..F-C32 fixture package is mandatory.

D-9: Literal bracket indexing is mandatory.

D-10: Existing WS-3 resolution and scheduling architecture SHALL be preserved.

D-11: Unsupported language constructs SHALL remain fail-closed.

D-12: WS-LE is formally designated as a post-WS-7 workstream of CHORAIS-MVP-ER-01.

D-13: Computed indexing, define, bounded for each, on error and general arithmetic are scheduled into WS-LE, subject to their respective gates.

D-14: Mutable variables and unbounded loops remain excluded.

D-15: WS-LE implementation and opening are not authorised.

D-16: COMM02-AC01..AC24 and COMM02-D01..D18 are mandatory.

D-17: XM8 remains locked at 399 members.

D-18: All standing pauses remain binding except existing expressly authorised narrow exceptions.

D-19: WS6-D and WS-6 closure remain Authority-reserved.

D-20: No remote push or publication authority is granted.

21. Authority Sign-off

Authority: figurativelycthulhu

Disposition: COMMISSION WS6-D D2 CONSOLIDATED LANGUAGE IMPLEMENTATION AND PARSER REGENERATION

Implementation: D2-L1..L5 authorised
Grammar: One consolidated regeneration cycle
Language foundation: Immutable lexical scoping
Expressions: Typed, deterministic, bounded
Numeric evaluation: Integer/float comparison, finite values only
Conditionals: Boolean-only execution
D2-L4 fixtures: F-C01..F-C32 mandatory
Ordinal indexing: Literal bracket indexing authorised
WS-LE: Formally scheduled post-WS-7
Deferred capabilities: Preserved in WS-LE schedule
Permanent exclusions: Mutable variables and unbounded loops
Commission acceptance: COMM02-AC01..AC24
Milestone checkpoints: Mandatory Authority stops
XM8: 399 members, locked
D3 progression: Not authorised
Remote push: Not authorised

End of Authority Commission.

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02

---

## Authority Postscript — Pre-D2 Implementation Commit Preservation (recorded verbatim)

Pre-D2 implementation commit preservation

Given the extent of the changes and the fact they have a large effect on grammar and parser regeneration, you are authorised to commit but not push the existing code, making note of the commit, as a potential rollback. You will abide by the existing grammar regeneration guidelines (scripts/rebuild_chord_parser.sh, edits into chord.g4, equivalents copied into chord.ebnf).

*Postscript note: the grammar regeneration guidelines bind D2-L1 — the regeneration cycle SHALL use `scripts/rebuild_chord_parser.sh`, with grammar edits made into `chord/grammar/Chord.g4` and equivalents copied into `spec/chord.ebnf` in lockstep. The preservation commit is local only: NO remote push.*
