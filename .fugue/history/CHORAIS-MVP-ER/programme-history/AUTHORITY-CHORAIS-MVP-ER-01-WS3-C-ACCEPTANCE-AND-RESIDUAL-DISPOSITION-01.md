AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01
Authority Disposition: WS3-C Acceptance, Residual-Concern Routing and Test-Estate Triage

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS3-C, Interpolator Consumption and Typed Transformation
Classification: Implementation acceptance, future-concern disposition and maintenance-triage direction
Status: DRAFT FOR AUTHORITY ISSUE

1. Purpose

The Authority considers the completed WS3-C implementation and D1–D12 evidence package.

This disposition determines:

WS3-C implementation acceptance.
The achieved realisation level.
Disposition of RC-WS3C-1 through RC-WS3C-3.
Preservation of existing WS3-A governance and authoring concerns.
Future-concern ownership and closure requirements.
The commissioning sequence for WS3-D and separate maintenance triage.

No additional implementation authority is granted.

2. Implementation Acceptance

The Authority ACCEPTS WS3-C AS PASS WITH RESIDUAL CONCERNS.

The following Executor-reported evidence is accepted:

Evidence	Result
WS3-C acceptance gates C0–C8	SATISFIED
Full unit regression	10,398 passed, 12 skipped, zero failures
Chord sanity	124/124
Supported transformation vocabulary	13 FilterRegistry built-ins
System Probe conformance	Demonstrated within WS3-C scope
Grammar/parser/AST changes	None
XM8	14 individually attributed discrepancies; zero unexplained drift

The Authority accepts the implementation as:

R4: RUNTIME-REALISED.

No R5 end-user parity determination is made.

3. RC-WS3C-1: default and exists
Determination

OPEN, REQUIRED WS3-D DEPENDENCY.

The Authority confirms that these filters are declared but not yet runtime-consumed through the WS3-C transformation pathway. Unsupported use currently fails explicitly.

WS3-D requirements

WS3-D SHALL determine and implement the accepted semantics for:

Missing versus null values.
Empty versus absent values.
default fallback eligibility.
exists boolean results.
Type preservation.
Filter chaining.
Memory-root consumption.
Governance refusal.
Provenance and replay.
Binding safety rule

A governance refusal SHALL NOT be converted into a successful default value.

Closure criteria

RC-WS3C-1 may be recommended for closure only when:

Both filters execute through the canonical WS3-C chain.
Their absence semantics are accepted.
Invalid inputs fail explicitly.
Governance refusal remains distinct from absence.
Chord fixtures and System Probe end-to-end tests pass.
Provenance and replay evidence is retained.

WS3-D is not opened by this disposition.

4. RC-WS3C-2: Quoted Filter Arguments
Determination

OPEN, DEFERRED TO CHORD LANGUAGE EVOLUTION.

The current Chord string-literal authoring form cannot express embedded quoted filter arguments without encountering the string boundary.

The Authority directs a separate, read-only language assessment.

It SHALL examine:

Existing escaping support.
Alternative literal forms.
Parser and AST representation.
IR and EffectiveIR carriage.
Round-trip fidelity.
User-facing readability.
Grammar blast radius.
Compatibility with existing fixtures.
Preferred outcome

Reuse existing syntax if a clear, unambiguous solution is available.

If a language change is required, it SHALL be separately commissioned using:

scripts/rebuild_chord_parser.sh

with G4-first amendment, EBNF equivalence, AST preservation and parser-regression controls.

Closure criteria

Either:

An accepted and implemented authoring contract with end-to-end evidence; or
An explicit Authority determination retaining the limitation, with documented diagnostics and future ownership.

No grammar change is authorised here.

5. RC-WS3C-3: Legacy Non-Unit Test Population
Determination

OPEN, SEPARATE TRIAGE REQUIRED.

The recorded population comprises 39 failures and one error outside WS3-C's unit-regression scope. Its reported causes include historical HITL-3 registry behaviour, identity-version mismatches and environment-dependent tests.

The Authority directs a narrowly scoped post-WS-3 triage.

Triage matrix
Population	Proposed owner	Required treatment
Current plugin identity/admission failures	Existing ECOS-J concerns	Confirm overlap; route without duplication
Current tool execution failures	WS-2	Identify genuine implementation defects
HITL-3 historical tests	Authority-reserved	Recommend RETAIN, RE-TARGET or RETIRE
Environment-dependent failures	Test/developer maintenance	Establish reproducibility and prerequisites
Current WS-3 regressions, if identified	WS-3 corrective work	Return for immediate disposition
Legacy interpolation registry code	HITL-3 retirement review	Assess retained consumers and removal risks
Mandatory triage requirements

The Executor SHALL:

Reproduce or explicitly classify all 40 reported outcomes.
Deduplicate shared root causes.
Compare failures against the accepted baseline.
Identify current production consumers.
Distinguish genuine defects from obsolete tests.
Assign an authoritative owner.
Recommend FIX, RE-TARGET, RETAIN or RETIRE.
Identify required Authority decisions.
Preserve the green unit-regression population.
Avoid weakening tests solely to obtain passing results.
Legacy modules

The following are included for assessment only:

chord/ir/filter_evaluator.py
chord/ir/interpolation_validator.py

No removal, replacement or retirement is authorised.

Closure criteria

RC-WS3C-3 requires an accepted itemised triage and routing disposition.

Universal remediation is not a prerequisite for WS3-C acceptance.

6. Residual Concerns Routing Matrix
Concern	Status	Owner / destination	Closure requirement	Blocks WS3-D?
RC-WS3C-1	OPEN, REQUIRED	WS3-D	Operational default/exists, governance and tests	Yes, WS3-D acceptance
RC-WS3C-2	OPEN, DEFERRED	Chord language evolution	Authoring contract or explicit unsupported disposition	No
RC-WS3C-3	OPEN, TRIAGE	Post-WS-3 maintenance; ownership determined per failure	Accepted itemised triage	No
RC-WS3A-1	DEFERRED	Declared-binding authoring phase	Readable, stable authoring contract	No
RC-WS3A-2	OPEN	MVP-GOV1-01	Binding-root permission authoring and enforcement contract	Review dependency
RC-I11-1	OPEN	ECOS-J	Plugin identity collision determination	No
RC-P4-1	OPEN	ECOS-J / bridge diagnostics	Admission-refusal attribution	No

These are routing decisions, not implementation authorisations.

7. Fugue and MVP Register Recording

Zed SHALL:

Inspect existing .fugue/future/ records.
Reuse existing concern identifiers.
Avoid duplicate future-concern creation.
Preserve existing programme ownership.
Record the WS3-D destination for RC-WS3C-1.
Route RC-WS3C-2 to the appropriate Chord language-evolution destination.
Record RC-WS3C-3 as a triage obligation, not automatically an ECOS-J implementation concern.
Update the MVP residual-concerns register additively.
Record reconsideration triggers and measurable closure conditions.
Preserve historical dispositions unchanged.

No closed programme shall be reopened merely for future-concern recording.

8. XM8 Preservation

The Authority accepts the existing interim XM8 posture.

Fourteen discrepancies remain individually attributed.
No unexplained drift is accepted.
The lockdown manifest remains unchanged.
Consolidated re-freeze remains deferred until WS-3 completion.

The Executor SHALL continue exact path-and-digest reconciliation during WS3-D.

No XM8 re-freeze is authorised by this disposition.

9. WS3-C Completion

The Authority determines that all mandatory WS3-C implementation acceptance gates have been satisfied.

WS3-C: ACCEPTED AND COMPLETE WITH CARRIED CONCERNS.

No further implementation activity remains authorised under WS3-C.

Its accepted binding and transformation contracts become mandatory inputs to WS3-D.

10. WS3-D Commissioning Direction

The Authority directs preparation of the separate:

AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-AND-PERSISTENCE-REALISATION-01

The commission SHALL:

Consume WS3-A reference resolution.
Consume WS3-B result binding.
Consume WS3-C transformation chains.
Implement governed memory. root consumption.
Establish persistent retrieval across executions.
Address RC-WS3C-1.
Preserve existing memory architecture and governance.
Use System Probe for end-to-end evidence.
Maintain Chord fixture and documentation-matrix coverage.
Preserve interim XM8 discipline.

WS3-D remains unopened pending separate Authority issue.

11. Required Executor Recording

Zed SHALL return a recording report confirming:

WS3-C acceptance recorded.
RC-WS3C-1..3 individually routed.
MVP residual register updated.
Relevant Fugue records reconciled.
No duplicate concerns created.
Existing documentation designators preserved.
Interim XM8 ledger unchanged except attributable additions.
WS3-D commissioning inputs prepared.
12. Final Determination

WS3-C: ACCEPTED AND COMPLETE.

REALISATION: R4 RUNTIME-REALISED.

RC-WS3C-1: MANDATORY WS3-D REQUIREMENT.

RC-WS3C-2: DEFERRED TO LANGUAGE EVOLUTION.

RC-WS3C-3: SEPARATE TRIAGE REQUIRED.

MVP-GOV1-01: PRESERVED.

XM8 RE-FREEZE: DEFERRED.

WS3-D: NEXT COMMISSION, NOT OPENED.

WS-5: NOT OPENED.

Sign-off

Authority: figurativelycthulhu
Disposition: WS3-C ACCEPTED WITH CARRIED CONCERNS
Implementation authority: NO ADDITIONAL SCOPE
Next workstream: WS3-D

End of Authority Disposition.

AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01
