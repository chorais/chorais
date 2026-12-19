# AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D3-ACCEPTANCE-AND-D4A-PROGRESSION-01

Candidate Selection Process Acceptance, Certified-Surface Reconciliation and Successor Milestone Direction

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Phase: WS6-D
Milestone: D3, Candidate Selection Process
Classification: Milestone acceptance and successor commencement direction
Status: DRAFT FOR AUTHORITY ISSUE

Governing commission

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D3-CANDIDATE-SELECTION-PROCESS-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01

Evidence of record

WS6D-D3-CANDIDATE-SELECTION-PROCESS-IMPLEMENTATION-REPORT-01.md, including D01..D12, IMP01..IMP16, AC01..AC20 and F01..F24.

1. Implementation Acceptance

The Authority ACCEPTS D3 AS GREEN WITH RECORDED QUALIFICATIONS.

Acceptance population	Result
D3-IMP01..IMP16	16/16 PASS
D3-AC01..AC20	20/20 PASS
D3-F01..F24	24/24 PASS
D3 unit tests	28/28 PASS
D2-L2 compatibility	49/49 PASS
Targeted regression	887 passed, 446 subtests
Known XM8 lockdown failures	13 attributed
New non-lockdown failures	Zero
New XM8 drift	Zero

The 13 lockdown failures remain recorded failures pending the separately authorised D7 preservation cycle.

They are not reclassified as passing tests.

2. Accepted Candidate Selection Contract

The Authority accepts the consumer-side CSP implementation.

Supported ordering
canonical_identity
payload_attribute
Supported directions
ascending
descending
Supported tie rules
ambiguous
lowest_canonical_identity
Supported outcomes
selected
no_candidate
ambiguous
policy_unavailable
policy_invalid
refused

These form the accepted bounded D3 vocabulary.

No arbitrary policy execution or random selection is authorised.

Architectural determination

The Registry remains the custodian of registered objects and policy definitions.

CSP remains a consumer-side operation over eligible Candidate Sets.

Predicate filtering and ranking remain distinct.

No second resolver or execution scheduler is accepted.

3. Certified-Surface Acceptance

The Authority accepts the reported changes to:

chorais/runtime/candidate_selection.py
chorais/runtime/uses_resolution.py

The new candidate_selection.py implementation remains unpinned.

The modified uses_resolution.py also remains outside the current XM8 manifest.

D7 preservation direction

Both SHALL be included in the D7 certified-surface membership assessment, alongside:

chorais/runtime/expression_evaluator.py

No new XM8 membership is authorised by this disposition.

4. D3 Implementation Determinations
4.1 Selection evidence

The Authority ACCEPTS the additive selection_evidence field in UsesResolutionRecord.

Conditions:

It remains optional and defaulted.
Existing D2 records retain their accepted serialisation.
Candidate-set and selection-result digests remain reproducible.
Historical replay verifies the complete recorded selection evidence.
Missing or tampered evidence fails explicitly.
4.2 Canonical ordering direction

The Authority ACCEPTS the corrected canonical_identity ordering-direction behaviour.

An explicitly declared descending direction SHALL be honoured.

No silent fallback to ascending ordering is permitted.

4.3 Policy-definition schema

The Authority accepts the bounded policy-definition schema established through the existing generic Registry interface.

The schema SHALL remain:

Closed.
Versioned through its Registry reference.
Deterministic.
Fail-closed on unsupported declarations.
Separate from Registry selection execution.

No Registry API change is authorised.

4.4 No-candidate classification

The Authority acknowledges that the runtime's existing predicate-empty failure occurs before CSP execution.

The no_candidate CSP outcome remains accepted at component level.

This is an explicit coverage qualification, not permission to fabricate runtime evidence.

5. Preservation

The Authority accepts the reported preservation posture:

XM8 manifest SHA-256:

88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922

Membership: 399
Status: X.M.8 LOCKED

The thirteen existing discrepancies remain attributable.

No manifest modification or re-freeze is authorised.

6. D3 Closure

The Authority determines:

D3 has satisfied its authorised Candidate Selection Process implementation, conformance, governance, replay and interim preservation obligations.

D3: ACCEPTED AND CLOSED WITH RECORDED QUALIFICATIONS.

No additional D3 behavioural work is authorised under this milestone.

7. D4a Progression

The Authority AUTHORISES D4a TO COMMENCE, subject to the implementation controls in Instrument 2.

D4a SHALL establish:

Explicit weighted agreement.
Member-level participation and weighting.
Governed veto policy.
Deterministic tie and deadlock handling.
Typed decision projection.
Explicit non-converged outcomes.
Attributable decision evidence.

CCE engine integration remains reserved to D4b.

8. Recording Direction

Zed SHALL:

Record this disposition verbatim.
Mark D3 CLOSED WITH QUALIFICATIONS.
Preserve D3-D01..D12.
Record the accepted selection_evidence extension.
Record the canonical-ordering correction.
Preserve the policy-definition schema qualification.
Preserve the 13 attributed XM8 failures.
Record the three D7 new-pin candidates.
Append the D3 closure milestone to the session log.
Update Working State additively.
Begin D4a only under Instrument 2.
Stop at the D4a/D4b checkpoint.
Make no remote push.
9. Final Authority Determinations

D-1: D3 is ACCEPTED AND CLOSED.

D-2: CSP remains CONSUMER-OWNED.

D-3: D3's bounded policy vocabulary is ACCEPTED.

D-4: The selection_evidence extension is RATIFIED.

D-5: Canonical ordering-direction correction is ACCEPTED.

D-6: The 13 XM8 discrepancies remain ATTRIBUTED AND UNRESOLVED.

D-7: D4a progression is AUTHORISED SUBJECT TO INSTRUMENT 2.

D-8: CCE wiring remains RESERVED TO D4b.

D-9: No XM8 re-freeze, remote push or publication is authorised.

Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT D3; AUTHORISE CONTROLLED D4a PROGRESSION

D3: CLOSED
D4a: NEXT AUTHORISED MILESTONE
D4b: NOT RELEASED
XM8: 399 MEMBERS, LOCKED
Remote push: NOT AUTHORISED

End of Instrument 1.

---

# AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4A-WEIGHTED-AGREEMENT-AND-GOVERNED-VETO-IMPLEMENTATION-COMMISSION-01

D4a Implementation Guidance, Mandatory Acceptance and Milestone-End Authority Checkpoint

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Phase: WS6-D
Milestone: D4a, Advanced Agreement and Governed Veto
Classification: Bounded behavioural implementation commission
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
WS6-D Certified Implementation and Milestone Execution Commission.
WS6-D D0 Three-Mode Decision Design Commission.
WS6-D D0 Decision Outcome and Scena Binding Addendum.
D0 Authority Review and F07/F07a/F24 Corrections.
D3 Acceptance and D4a Progression, Instrument 1 above.
1. Purpose

The Authority commissions the bounded implementation of weighted agreement and governed veto.

D4a SHALL extend the accepted WS6-C Equal-Voice decision foundation without activating the CCE consensus engine.

The implementation SHALL establish:

Explicitly authored weighting.
One participation unit per eligible member.
Deterministic weighted agreement.
Member-level dissent evaluation.
Governed veto.
Explicit deadlock and non-convergence.
Typed decision evidence.
Compatibility with the future three-mode adapter.

D4a SHALL NOT implement CCE-Only or Both-mode dispatch.

Those remain D4b obligations.

2. Architectural Boundary

The Authority confirms three distinct operations.

Equal-Voice

Existing WS6-C agreement over typed member decision values.

Weighted agreement

A separately configured procedure applying explicitly authorised weights to eligible member decisions.

CCE ranking

Persona-contribution ranking performed by the existing CCE engine.

D4a implements the second operation only.

It SHALL NOT replace Equal-Voice or duplicate CCE ranking.

3. Authored Configuration

D4a SHALL use the accepted WS6-D configuration-carriage contract.

Conceptual representation
collective_decision:
  mode: equal_voice

  agreement:
    procedure: weighted_majority
    decision_field: verdict

  weighting:
    policy: explicit_member_weights
    members:
      Rev: 2
      Analyst: 1
      Skeptic: 1

  veto:
    enabled: true
    policy: member_dissent_threshold
    threshold: 0.66


This is a conceptual contract, not a claim that these exact keys are currently authorable.

Zed SHALL reconcile the exact keys with the accepted D0 closed vocabulary before implementation.

Mandatory configuration rules
Weights must be explicit.
Weighting must be authorised.
Unknown members fail validation.
Duplicate member weights fail.
Negative or non-finite weights fail.
Missing required weights fail.
Invalid thresholds fail.
Unsupported procedures fail before dispatch.
No implicit weighted mode is introduced.
Legacy mode-absent clusters remain unchanged.
4. Member-Level Participation

The Authority ratifies the D0 INV-M1..INV-M5 invariants.

INV-M1

Each eligible member contributes exactly one participation unit.

INV-M2

Document-level and member-level dissent ratios remain distinct.

The member-level ratio is authoritative for institutional veto.

INV-M3

Multiple outputs from one member must reconcile to one typed decision value.

If they cannot, the member is excluded with an attributable reason.

INV-M4

Multiple outputs may affect future CCE candidate ranking but SHALL NOT multiply agreement participation.

INV-M5

The collective outcome SHALL record:

eligible_member_count
candidate_count

These counts SHALL NOT be silently conflated.

5. Weighted Agreement Semantics
5.1 Eligible population

The implementation SHALL establish eligibility after:

Governance admission.
Member execution.
Failure/refusal exclusion.
Typed decision projection.
Abstention classification.

Only eligible, non-abstaining members participate in weighted agreement.

5.2 Weight calculation

For each distinct typed decision value:

support_weight = sum(weights of eligible members supporting that value)


Total participating weight:

total_weight = sum(weights of eligible non-abstaining members)


A strict weighted majority requires:

support_weight > total_weight / 2

Deadlock

A 50/50 weighted split SHALL produce DEADLOCK.

No implicit tie-break or Arbiter appointment is authorised.

Insufficient agreement

Where no decision satisfies the threshold, the outcome SHALL remain non-converged.

6. Dissent and Veto
6.1 Member-level dissent

Dissent SHALL be explicitly attributable.

Non-selection SHALL NOT automatically constitute dissent.

A refused or failed member SHALL NOT count as dissent.

Ratio

The member-level dissent ratio SHALL be calculated over the explicitly defined eligible population.

Zed SHALL specify the denominator and treatment of abstentions before implementation.

6.2 Veto

A veto SHALL require:

An explicitly authored veto policy.
Governance authorisation.
A valid threshold.
Attributable dissent evidence.
Deterministic evaluation.
A recorded veto result.
Mandatory distinction

The CCE engine's document-level dissent_ratio SHALL remain separate evidence.

It SHALL NOT silently become the binding institutional veto.

No automatic veto

A dissenting member does not automatically receive blocking authority.

The veto mechanism operates only under an authorised policy.

7. Valid Non-Convergence

D4a SHALL preserve the accepted WS6-D outcome contract.

Valid unresolved outcomes
NO_AGREEMENT
DEADLOCK
VETOED

These SHALL NOT automatically be runtime failures.

Required outcome fields

The implementation SHALL preserve:

execution_status
decision_status
decision.reached
decision.value_present
reason.code
Eligible-member count.
Candidate count.
Agreement evidence.
Dissent evidence.
Applied policy identity.

Where no decision is reached:

decision.value SHALL be omitted.
No successful selected member shall be fabricated.
The calling Scena SHALL be able to inspect the reason.
8. WS-3 Addressability

D4a SHALL preserve the accepted single WS-3 resolver.

Required references
${stages.Deliberate.collective_outcome.decision_status}

${stages.Deliberate.collective_outcome.decision.reached}

${stages.Deliberate.collective_outcome.reason.code}

Weighted evidence

The design SHALL provide addressable fields for:

Applied weighting policy.
Eligible member weights.
Support weights.
Total participating weight.
Agreement threshold.
Dissent ratio.
Veto status.

The exact nested representation SHALL be reconciled against the D0 outcome schema.

No second resolver is authorised.

9. D4a Pre-Implementation Checklist
D4A-IMP01..IMP12
Gate	Requirement
IMP01	D3 closure recorded
IMP02	Current HEAD and working tree attributed
IMP03	XM8 baseline verified
IMP04	Existing 13 drift entries reconciled
IMP05	Exact D4a certified surfaces identified
IMP06	Accepted WS6-C agreement baseline verified
IMP07	D0 INV-M1..M5 mapped to implementation
IMP08	Weight and threshold contract specified
IMP09	Member-level dissent denominator specified
IMP10	Governance and veto authority confirmed
IMP11	Negative-path fixtures prepared
IMP12	No CCE wiring or excluded modification required

D4A-IMP01..IMP12 SHALL PASS before behavioural edits.

10. Mandatory D4a Acceptance Gates
D4A-AC01..AC20
Gate	Required result
AC01	Explicit weighted configuration accepted
AC02	Invalid configuration fails before dispatch
AC03	Equal-Voice legacy behaviour unchanged
AC04	One participation per eligible member
AC05	Multiple outputs do not multiply voting weight
AC06	Typed decision projection preserved
AC07	Weighted support calculated correctly
AC08	Strict weighted majority enforced
AC09	Weighted 50/50 produces DEADLOCK
AC10	Abstentions handled under explicit denominator
AC11	Failed/refused members excluded
AC12	Dissent attributable and not inferred
AC13	Member-level dissent ratio correct
AC14	Veto requires explicit authorised policy
AC15	VETOED is a valid non-converged outcome
AC16	Decision evidence is deterministic
AC17	Calling Scena can inspect outcome
AC18	Journal and replay preserve outcome
AC19	CCE engine remains unchanged and unwired
AC20	Targeted regression and XM8 attribution pass

All twenty gates SHALL be individually evidenced.

11. Mandatory D4a Fixtures
D4A-F01..F24
Fixture	Scenario	Expected result
F01	Explicit weights, valid majority	DECIDED
F02	Weighted unanimous agreement	DECIDED
F03	Weighted 50/50	DEADLOCK
F04	Three-way split, no majority	NO_AGREEMENT
F05	Abstention reduces participating weight	Correct threshold
F06	Refused high-weight member	Excluded
F07	Failed high-weight member	Excluded
F08	Three outputs from one member	One participation
F09	Conflicting outputs from one member	Excluded with reason
F10	Missing member weight	Pre-dispatch failure
F11	Negative weight	Pre-dispatch failure
F12	Non-finite weight	Pre-dispatch failure
F13	Unknown member alias	Pre-dispatch failure
F14	Duplicate weight declaration	Pre-dispatch failure
F15	Invalid threshold	Pre-dispatch failure
F16	Explicit dissent below veto threshold	No veto
F17	Member-level dissent meets veto threshold	VETOED
F18	Document-level/member-level ratios differ	Member-level authoritative
F19	Non-selection without dissent	No dissent
F20	Governance-refused veto claimant	Cannot veto
F21	No veto policy authored	No implicit veto
F22	Valid unresolved outcome consumed downstream	Typed status/reason
F23	Journalled unresolved outcome replay	Zero provider calls
F24	Legacy WS6-C cluster	Byte-compatible behaviour

D4A-F01..F24 SHALL be individually evidenced.

12. Regression Policy

D4a is a normal behavioural milestone.

Zed SHALL run:

D4a weighted-agreement tests.
WS6-C governed-agreement tests.
WS6-C R-28 multiple-output tests.
WS6-B collective-result compatibility.
D1 institutional configuration validation.
D2 language and binding tests affected by the changes.
Governance and refusal tests.
Journal/replay tests.
Relevant WS-3 downstream binding tests.
Targeted XM8 lockdown.
Full suite

Do not run the complete unit suite solely because D4a completes.

The next mandatory full-suite run remains D7, unless an authorised grammar/parser regeneration occurs.

Preservation

The existing 13 XM8 discrepancies remain outstanding and attributed.

New D4a drift SHALL be recorded separately.

No manifest modification is authorised.

13. D4a Deliverables

D4A-D01: Opening and Certified-Surface Compliance.

D4A-D02: Weighted Agreement Contract.

D4A-D03: Member Participation and Multiplicity Evidence.

D4A-D04: Dissent and Veto Contract.

D4A-D05: Typed Collective Outcome and WS-3 Binding.

D4A-D06: Governance and Refusal Conformance.

D4A-D07: Journal and Replay Evidence.

D4A-D08: D4A-AC01..AC20 Acceptance Matrix.

D4A-D09: D4A-F01..F24 Fixture Evidence.

D4A-D10: Targeted Regression and XM8 Drift.

D4A-D11: Residual Concerns and Qualifications.

D4A-D12: Final Milestone Recommendation.

14. Stop Conditions

Zed SHALL stop if:

CCE engine wiring becomes necessary.
An excluded certified surface requires modification.
A frozen public contract must change.
Member output multiplicity changes participation count.
Weighting silently affects legacy Equal-Voice.
A veto is activated without authored authority.
Governance refusal can be overridden.
A non-converged outcome becomes a runtime failure.
A second resolver or scheduler becomes necessary.
Replay requires provider reinvocation.
Unexplained XM8 drift appears.
Historical evidence would require rewriting.

Return the smallest corrective Authority decision input.

15. Milestone-End Checkpoint

At D4a completion, Zed SHALL:

Produce D4A-D01..D12.
Report D4A-IMP01..IMP12.
Report D4A-AC01..AC20.
Report D4A-F01..F24.
Reconcile all targeted regression results.
Reconcile XM8 interim drift.
Record the milestone additively.
Return GREEN / AMBER / RED.
Request CONTINUE / HOLD / RETURN / STOP.
STOP before D4b.

No silent progression is authorised.

16. Final Authority Determinations

D-1: D4a weighted-agreement implementation is COMMISSIONED.

D-2: Member-level participation and veto semantics are mandatory.

D-3: Weighted 50/50 deadlock is a valid non-converged outcome.

D-4: No implicit veto or institutional authority is authorised.

D-5: Existing WS6-C Equal-Voice semantics remain authoritative.

D-6: CCE engine wiring remains reserved to D4b.

D-7: D4A-IMP01..IMP12, D4A-AC01..AC20 and D4A-F01..F24 are mandatory.

D-8: Tight blast-radius regression applies.

D-9: XM8 re-freeze remains reserved for D7.

D-10: D4b commencement requires separate Authority approval.

D-11: No remote push or publication is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE D4a WEIGHTED AGREEMENT AND GOVERNED VETO UNDER MANDATORY ACCEPTANCE

D4a: AUTHORISED
D4b: NOT RELEASED
CCE: UNWIRED
XM8: 399 MEMBERS, LOCKED
Regression: Targeted, tight blast radius
Remote push: NOT AUTHORISED

End of Instrument 2.

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4A-WEIGHTED-AGREEMENT-AND-GOVERNED-VETO-IMPLEMENTATION-COMMISSION-01
