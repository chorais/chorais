# AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P3-CONFORMANCE-AND-PP16-CORRECTIVE-DIRECTION-01

Recorded verbatim upon issue. Recorded by Zed (Executor). Recording action only; no implementation commenced at time of recording.

---

AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P3-CONFORMANCE-AND-PP16-CORRECTIVE-DIRECTION-01
Authority Direction: Phase P3 Participant Conformance, Refusal Classification and PP-16 Field-Level Reference Resolution

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Phase: WS5-B, Parallel Persona Participation
Classification: Bounded implementation, conformance and corrective-investigation direction
Status: DRAFT FOR AUTHORITY ISSUE

Parent commission:
AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01

Governing disposition:
AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CERTIFIED-SURFACE-AND-IMPLEMENTATION-DIRECTION-01

1. Purpose

The Authority directs Zed to complete WS5-B Phase P3.

P3 SHALL:

Complete the outstanding parallel-persona acceptance tests.
Preserve the passing P2 strategy tests.
Investigate Level-S governance-refusal classification.
Investigate and, where authorised, correct PP-16 field-level participant-result authorability.
Preserve existing WS-3 reference-resolution semantics.
Preserve WS-4 coordination and participant-selection behaviour.
Prepare the P4 authored end-to-end fixture population.

No new language construct, binding resolver or coordination mechanism is authorised.

2. P2 Evidence Acceptance

The Authority ACCEPTS P2 AS TARGETED CONFORMANCE COMPLETE.

The accepted Executor-reported results are:

Population	Result
New P2 acceptance tests	8/8 PASS
WS-4 loop and WS5-A dispatch	56 PASS
WS3-B binding	29 PASS
Tier 1 regression	1,008 PASS
Chord sanity	149/149 PASS
XM8	Three authorised discrepancies
Unexplained drift	Zero

The Authority confirms that the QUORUM straggler's recorded terminal_status=abandoned is consistent with the observed decision-time behaviour.

The mandatory property is that the participant remains excluded from the selected result population.

3. P3 Implementation and Conformance Scope

The Executor SHALL complete the following acceptance population.

Test	Required outcome
PP-01	Two parallel personas execute
PP-02	Authored identity and version preserved
PP-03	Provider resolution attributable per participant
PP-04	Governance admission evaluated independently
PP-10	Participant failure correctly attributed
PP-11	Governance refusal classified and excluded
PP-12	Timeout semantics preserved
PP-13	Cancellation integrity preserved
PP-14	Late-result exclusion demonstrated
PP-15	Join evidence and selection attribution preserved
PP-19	Unsupported configurations fail explicitly
PP-20	Existing WS-4 behaviour remains unchanged

The previously passing PP-05..PP-09 and PP-16 populations SHALL remain regression-protected.

4. Governance Refusal Classification
4.1 Finding

The Executor reports that Level-S governance-refused personas currently receive terminal status:

failed

rather than:

refused

The existing coordinator identifies refusal through the accepted runtime-policy classification.

The persona execution path instead reports a persona-execution failure with admission metadata.

4.2 Authority direction

Zed SHALL determine whether the accepted WS-4 contract requires a distinct refusal classification at the flush locus.

The investigation SHALL establish:

The original refusal event.
The persona admission decision.
The runtime error classification.
The participant terminal status.
The join-selection consequence.
The provenance and replay consequence.

Mandatory safety property

A governance-refused participant SHALL NOT enter the successful selected-result population.

4.3 Corrective authority

Zed MAY correct refusal classification only if the change:

Uses an existing accepted classification.
Remains within the authorised WS5-B certified surfaces.
Preserves the original refusal evidence.
Does not modify coordinator selection.
Does not create a new error taxonomy.

Otherwise, Zed SHALL return a narrow Authority decision input.

No broad refusal-system redesign is authorised.

5. PP-16 Colon-Path Investigation
5.1 Problem statement

The accepted participant-level reference works:

${joins.J.participants.Ana}

The reported field-level form is not authorable:

${joins.J.participants.Ana.stage:…}

The colon is interpreted as an interpolation filter delimiter.

The Authority directs investigation of whether this represents:

An incorrect author-facing reference.
Leakage of an internal runtime identity dialect.
A missing field projection.
A limitation in the existing interpolation contract.
A genuine language-authoring gap.

The investigation SHALL establish the actual cause before proposing a correction.

6. PP-16 Architectural Requirements

The Authority confirms:

Authors SHALL NOT be required to use internal runtime identity keys merely to retrieve participant-result fields.

The preferred solution SHALL use the accepted WS-3 qualified-reference model.

Zed SHALL determine:

The actual structure of joins.J.participants.Ana.
Which fields are available.
Which fields are governed.
Whether those fields can already be addressed using accepted dotted references.
Whether a projection through the existing binding model is sufficient.
Whether the colon-bearing path is an internal representation rather than an authoring contract.

No new persona-specific namespace is authorised.

7. PP-16 Correction Decision

The Authority establishes three possible outcomes.

Outcome A: Existing syntax sufficient

If an accepted qualified-reference form already addresses the required field:

AUTHORISE DOCUMENTATION AND CONFORMANCE CORRECTION.

Zed SHALL:

Record the canonical authoring form.
Add positive and negative Chord fixtures.
Demonstrate field-level consumption.
Preserve existing filter semantics.
Correct relevant documentation designators additively.

No runtime change is required.

Outcome B: Bounded existing-contract correction

If the field exists but requires a small projection or carriage correction within an already authorised WS5-B surface:

AUTHORISE SUBJECT TO EXACT SURFACE VERIFICATION.

The correction SHALL:

Reuse the existing WS-3 resolver.
Preserve existing participant identity.
Preserve join eligibility.
Preserve value types.
Avoid introducing new syntax.
Avoid modifying grammar or parser.
Avoid a second resolver.

Any correction outside the certified-surface schedule requires separate Authority approval.

Outcome C: Language or interpolation change required

If correct authorability requires changing:

Chord grammar.
Parser behaviour.
Interpolation delimiter semantics.
The accepted qualified-reference contract.
Frozen binding structures.

STOP AND RETURN TO THE AUTHORITY.

Zed SHALL prepare a narrow language-evolution decision input.

No implementation is authorised under Outcome C.

8. PP-16 Acceptance Tests
ID	Requirement	Acceptance
PP16-F01	Whole participant result	Existing reference remains operational
PP16-F02	Field-level access	Supported field individually addressable
PP16-F03	Filter syntax	Existing delimiter behaviour preserved
PP16-F04	Unknown participant	Explicit attributable failure
PP16-F05	Missing field	Explicit attributable failure
PP16-F06	Internal identity dialect	Not required in authored Chord
PP16-F07	Resolver	Existing WS-3 resolver reused
PP16-F08	Regression	WS3-B and WS5-A tests remain green
PP16-F09	Chord fixture	Actual authored field consumption demonstrated
PP16-F10	Language preservation	No unauthorised grammar/parser change

Acceptance rule

PP16-F01..F10 SHALL be individually assessed.

A whole-participant reference passing does not establish field-level authorability.

A test requiring reserved language authority SHALL be classified BLOCKED, not PASS.

9. P3 Acceptance Gates
Gate	Requirement
P3-01	PP-01..04 and PP-10..15/19/20 assessed
P3-02	Refusal classification investigated
P3-03	Refused participants excluded from selection
P3-04	Timeout and cancellation integrity
P3-05	Late-result exclusion
P3-06	Join evidence attributable
P3-07	PP-16 cause established
P3-08	PP16-F01..F10 assessed
P3-09	Grammar and parser unchanged
P3-10	XM8 drift fully attributed
P3-11	Targeted regression green
P3-12	Authority decision inputs returned
P3-13	P4 authored-fixture requirements established

P3 may complete with a documented PP-16 language limitation only if the Authority expressly accepts the limitation and its successor routing.

10. P4 Fixture Preparation

The Executor SHALL prepare the next authored Chord evidence population:

E2E-B1: ALL.
E2E-B2: ANY.
E2E-B3: QUORUM.
E2E-B4: Governance refusal.
E2E-B5: Timeout and late-result exclusion.
E2E-B6: Downstream participant-result consumption.

Where feasible, E2E-B6 SHALL demonstrate the accepted field-level reference form.

No unsupported syntax may be represented as a passing fixture.

11. Tiered Regression

The existing WS5-B testing policy remains binding.

During P3

Run targeted:

Persona participant tests.
WS-4 coordination tests.
WS3-B binding tests.
Governance and refusal tests.
Relevant negative-path tests.

At P4 integration

Run:

Authored Chord end-to-end fixtures.
Chord sanity.
XM8 lockdown.
Relevant integration suites.

At closure review

Run the complete unit regression against the final implementation baseline.

The full suite SHALL run earlier only where a broad contract change, unexplained regression or applicable Authority condition requires it.

12. XM8 Preservation

The accepted WS5-A manifest remains the baseline:

761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab

Membership: 398.

Zed SHALL:

Preserve existing drift-ledger rows 1–3.
Record any additional authorised changes.
Recompute exact file digests.
Reconcile lockdown discrepancies.
Stop on unexplained drift.
Prepare a separate re-freeze request after implementation stabilises.

No manifest modification is authorised.

13. Future Concerns

The Authority confirms:

R-17 remains OPEN.
C-7b remains OPEN under FCQR Stream G.
RC-WS5A-TOOL-BINDING-01 remains OPEN.
WS-3 C-8a/C-8b qualifications remain binding.
Provider/model authorability remains separately governed.
WS5-C remains a potential materialisation phase.
WS-6 remains unopened.

A genuine PP-16 language gap SHALL be routed through the existing Chord language-evolution process.

No new concern may be created without an equivalence check.

14. Required Deliverables

P3-D1: Participant Conformance Report.

P3-D2: Governance Refusal Classification Assessment.

P3-D3: PP-16 Root-Cause and Authorability Assessment.

P3-D4: PP16-F01..F10 Acceptance Matrix.

P3-D5: Existing-Contract Correction Record, if authorised and necessary.

P3-D6: Targeted Regression and XM8 Report.

P3-D7: P4 Fixture and Evidence Plan.

P3-D8: Residual Concerns and Authority Decision Briefing.

P3-D9: Phase P3 Completion Recommendation.

15. Stop Conditions

Zed SHALL stop the affected activity if:

Grammar or parser modification is necessary.
A second binding resolver is required.
Existing WS-3 reference semantics must change.
Coordinator selection must change.
An excluded certified surface requires modification.
Refused participants become eligible for successful selection.
Participant identity or provenance is lost.
A frozen contract requires unauthorised modification.
Unexplained XM8 drift appears.
A standing pause prohibits the work.

The smallest corrective Authority decision SHALL be returned.

16. Recording Direction

Zed SHALL:

Record this direction verbatim in programme history.
Append the P3 work-unit entry to the tranche session log.
Update active-tranche Working State additively.
Execute the bounded P3 conformance population.
Investigate PP-16 before selecting a correction.
Apply only an authorised Outcome A or B correction.
Preserve all concern identifiers and ownership.
Return P3-D1..D9.
Leave WS5-C and WS-6 unopened.
Make no remote Git push.

No new .fugue/work/ population is authorised.

17. Final Authority Determination

D-1: WS5-B P2 is ACCEPTED.

D-2: WS5-B P3 is AUTHORISED TO PROCEED.

D-3: PP-16 field-level authorability SHALL be INVESTIGATED NOW.

D-4: Existing qualified-reference syntax is the PREFERRED SOLUTION.

D-5: Bounded correction within existing authorised surfaces is CONDITIONALLY AUTHORISED.

D-6: Grammar, parser and interpolation-contract changes are NOT AUTHORISED.

D-7: Governance-refusal classification requires CONTRACT ASSESSMENT.

D-8: Existing participant-selection safety properties SHALL remain binding.

D-9: Targeted regression remains mandatory; full unit regression is reserved for closure review by default.

D-10: XM8 re-freeze requires separate Authority.

D-11: R-17 and C-7b remain OPEN.

D-12: WS5-C and WS-6 remain UNOPENED.

Sign-off

Authority: figurativelycthulhu
Disposition: AUTHORISE WS5-B P3 AND PP-16 CORRECTIVE INVESTIGATION
PP-16 correction: EXISTING-CONTRACT SOLUTION PREFERRED
Certified surfaces: EXISTING BOUNDED AUTHORITY ONLY
Grammar/parser: UNCHANGED
XM8 re-freeze: NOT AUTHORISED
Remote push: NOT AUTHORISED

End of Authority Direction.
