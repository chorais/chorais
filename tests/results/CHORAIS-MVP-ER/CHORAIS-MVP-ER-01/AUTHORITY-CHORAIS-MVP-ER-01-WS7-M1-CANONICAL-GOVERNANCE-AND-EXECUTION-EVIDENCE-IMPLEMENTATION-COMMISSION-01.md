# AUTHORITY-CHORAIS-MVP-ER-01-WS7-M1-CANONICAL-GOVERNANCE-AND-EXECUTION-EVIDENCE-IMPLEMENTATION-COMMISSION-01

**Recorded verbatim at Executor intake.** Authority: figurativelycthulhu. Recorded 2026-12-20.

---

WS-7 has completed architectural design and pre-implementation readiness. The next step is to move from State B, implementation-ready, to a narrowly authorised State C for W7-M1 only.

The first milestone should establish trustworthy governance and execution evidence before WS-7 changes error taxonomy, routing or provider attribution. It must also preserve the completed WS-6 baseline, especially the accepted GOV1-01..10 contracts.

Part I: WS-7 Milestone Gates
1. Implementation sequence

The accepted WS-7 runbook contains seven milestones, each ending with a mandatory Authority checkpoint. The pre-implementation report records the dependencies and certified-surface boundaries for each.

Milestone	Objective	Principal acceptance requirement	Authority gate
W7-M1	Governance and execution evidence	Decision identity, policy attribution, enforcement points, integrity, GOV1 compatibility	M1/M2
W7-M2	Canonical error taxonomy	Severity conversion, X5 identity preservation, error ownership	M2/M3
W7-M3	Error propagation and termination	Causal chains, refusal integrity, termination evidence	M3/M4
W7-M4	ON_ERROR reconciliation	Deterministic precedence, routing compatibility, ambiguity handling	M4/M5
W7-M5	Provider/model and source provenance	Actual selected-model attribution, R-29 evidence, source-origin chains	M5/M6
W7-M6	Evidence integrity and replay	Error/termination records, replay compatibility, RQ-5 disposition	M6/M7
W7-M7	Final conformance and preservation	LIVE-G0, W7-FINAL01..16, full regression, XM8 reconciliation	Final acceptance
2. Seven continuing implementation gates

The accepted readiness package identifies seven dependencies that remain binding.

Gate	Required determination	Timing
G1: RQ-5	Complete legacy CollectiveResultRecord replay compatibility assessment	Before M6
G2: Pause #6	Obtain narrow provider-path authority if required	Before affected M5 edits
G3: AD-5	Demonstrate lossless graph-to-stage routing compatibility or return for adjudication	Before M4 routing changes
G4: Retry integrity	Reconcile INV-1, INV-3, INV-5 and INV-6 without unauthorised retry changes	Before affected implementation
G5: XM8	Obtain milestone-specific protected-surface authority; assess new membership candidates	Each affected milestone
G6: AD-7	Authorise dormant-branch removal and associated re-pin	M4
G7: Routing ambiguity	Ratify the final precedence and ambiguity rule against compatibility evidence	M4
Regression policy
M1–M6: Affected tests and tight blast-radius regression.
Parser regeneration: Mandatory complete unit suite.
M7: Complete unit suite against the final behavioural baseline.
Every milestone: Explicit Authority stop.
XM8 re-freeze: Separately authorised.
Part II: Formal W7-M1 Implementation Commission
AUTHORITY-CHORAIS-MVP-ER-01-WS7-M1-CANONICAL-GOVERNANCE-AND-EXECUTION-EVIDENCE-IMPLEMENTATION-COMMISSION-01
Governance Decision Identity, Enforcement-Point Attribution, Evidence Integrity and Execution Provenance

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-7, Governance, Provenance and Execution Evidence
Milestone: W7-M1
Classification: Bounded behavioural implementation commission with certified-surface restrictions
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
AUTHORITY-CHORAIS-MVP-ER-01-WS7-SCOPE-AND-IMPLEMENTATION-ENTRY-READINESS-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-GOVERNANCE-PROVENANCE-AND-EXECUTION-EVIDENCE-DESIGN-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-DESIGN-ACCEPTANCE-ARCHITECTURAL-DETERMINATIONS-AND-IMPLEMENTATION-ENTRY-DIRECTION-01
WS-7 State B Readiness Authority Checkpoint.
Applicable WS-6 closure, FCQR, XM8 and standing-pause instruments.
Authoritative implementation evidence

WS7-PRE-IMPLEMENTATION-EVIDENCE-REPORT-01.md, particularly D08, D10, D12 and D14.

1. Authority Purpose

The Authority commissions the first bounded WS-7 behavioural implementation milestone.

W7-M1 SHALL establish an attributable governance-evidence contract across the accepted canonical execution pathway.

The implementation SHALL deliver:

Governance-decision identity.
Policy identity and version attribution.
Explicit enforcement-point classification.
Governed subject and resource identity.
Execution/stage/invocation correlation.
Admission and refusal provenance.
Governance evidence integrity.
Replay-compatible evidence.
Deterministic trace correlation.
Legacy governance compatibility.

W7-M1 SHALL NOT change which execution actions governance permits or refuses.

Its purpose is to make accepted governance decisions more attributable and verifiable, not to expand governance authority.

2. Binding Implementation Principles
2.1 Evidence must describe actual enforcement

A governance record SHALL identify:

What decision was made.
Which subject and resource it concerned.
Which policy applied.
Where enforcement occurred.
Which execution event was affected.
What disposition followed.
Which evidence supports the decision.

No policy identity, version or enforcement point may be fabricated.

2.2 Evidence is not authority

Adding an evidence field SHALL NOT:

Admit a previously refused invocation.
Change a policy decision.
Make a refusal retryable.
Authorise an error handler.
Bypass governance.
Alter execution ceilings.
2.3 Historical versus current governance

Historical governance evidence SHALL remain immutable.

Current replay-admission decisions SHALL be recorded separately.

A new governance decision SHALL NOT rewrite the historical decision.

3. W7-M1 Governance Evidence Contract
3.1 Proposed logical record

The following illustrates the required information, not a frozen public schema:

{
  "governance_evidence": {
    "schema_version": "ws7-governance-evidence:1.0",
    "decision_id": "governance:execution:stage:invocation",
    "execution_id": "execution-example",
    "stage_id": "stage-example",
    "invocation_id": "invocation-example",
    "subject_id": "member-example",
    "resource_id": "resource-example",
    "policy": {
      "identity_present": true,
      "identity": "policy-example",
      "version_present": true,
      "version": "1.0"
    },
    "enforcement_point": "runtime_admission",
    "decision": "refused",
    "execution_disposition": "not_dispatched",
    "evidence_digest": "<sha256>"
  }
}


The example is synthetic.

Zed SHALL reconcile the representation against existing accepted journal, trace and governance contracts.

Mandatory absence semantics

If policy identity or version is unavailable:

Record explicit presence indicators.
Omit unavailable optional values.
Preserve the absence reason.
Do not invent a default policy version.

This preserves the accepted WS-3 omission/discriminator approach.

4. Enforcement-Point Vocabulary

The Authority adopts the following bounded design vocabulary for M1.

Value	Meaning
authoring_validation	Authored contract or IR validation
runtime_admission	Governance admission before execution
dispatch_validation	Final governed validation before invocation
replay_revalidation	Current governance decision before recorded reuse
Required rules
The enforcement point must reflect the actual enforcement operation.
The same decision must not be duplicated merely because multiple evidence consumers observe it.
Separate enforcement decisions require separate identities.
An unknown enforcement point fails validation.
The vocabulary must not change existing admission ordering.
Legacy records remain compatible.

The four-tier classification is an evidence contract, not a new enforcement pipeline.

5. Governance Decision Identity
5.1 Required properties

Every newly recorded governance decision SHALL have an identity that is:

Deterministic within the execution.
Stable across recorded replay.
Distinct across independent decisions.
Associated with its execution scope.
Associated with its enforcement point.
Integrity-verifiable.
Identity dimensions

The design SHALL consider:

execution_id
stage_id
invocation_id
subject_id
resource_id
enforcement_point
decision_sequence


Zed SHALL determine the minimum accepted identity tuple.

Restrictions
No process-global mutable counter.
No random identity generation.
No change to existing journal identity keys.
No silent re-keying of WS6-D collective outcomes.
No second execution identity system.
6. Policy Attribution

The accepted governance envelope already carries policy information in some contexts.

W7-M1 SHALL extend attributable policy information to the applicable decision evidence.

Required fields
Policy identity.
Policy version.
Evidence source.
Presence/absence classification.
Applicable execution scope.
Mandatory distinction

Policy identity is not the same as policy decision identity.

One policy may produce multiple independently attributable decisions.

Missing policy metadata

Where a decision has no available policy version:

Preserve the decision.
Record the metadata limitation.
Do not fabricate a version.
Do not silently classify the decision as invalid solely because historical metadata is absent.
7. Governance Refusal and Exclusion

W7-M1 SHALL preserve the existing refusal vocabulary and enforcement behaviour.

Required evidence

For a refused operation, record:

Governed subject.
Refused resource.
Enforcement point.
Available policy identity.
Original refusal classification.
Execution disposition.
Whether dispatch was prevented.
Relevant evidence reference.
Mandatory invariants
Refused operations do not execute.
Refusal does not become agreement dissent.
Refusal does not confer retry eligibility.
Refusal does not become handler-eligible through evidence conversion.
Refusal does not silently become a generic successful outcome.
Ingress qualification

The existing ingress-stage policy-event carve-out is a known contract conflict.

M1 SHALL assess and test that behaviour, but SHALL NOT silently narrow it.

Any behavioural change to the carve-out requires a separate Authority determination.

8. Governance Evidence Integrity
8.1 Digest requirements

New evidence SHALL use the accepted canonical-JSON SHA-256 conventions.

The implementation SHALL demonstrate:

Deterministic serialisation.
Stable evidence digests.
Write-time verification.
Same-identity/same-digest idempotency.
Same-identity/different-digest conflict.
Explicit tamper rejection.
Execution-scope isolation.

Important restriction

The existing accepted-output journal identity and digest contracts SHALL remain unchanged.

A new governance-evidence record or additive evidence field may be used only where it preserves those contracts.

8.2 Replay

Recorded replay SHALL:

Preserve historical governance evidence.
Perform current governance revalidation.
Distinguish both events.
Make zero provider calls for recorded reuse.
Avoid Registry/CSP rediscovery.
Reject tampered evidence.
Reject mismatched execution identities.

No historical governance decision may be silently recalculated and substituted.

9. Certified-Surface Authority
9.1 Permitted M1 implementation population

The Authority grants narrowly bounded modification permission for the six surfaces identified in PIE §14.1.

Surface	Starting SHA-256	Permitted purpose
chorais/runtime/stage_executor.py	a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65	Governance attribution at existing dispatch boundaries
chorais/runtime/accepted_output_journal.py	0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b	Additive governance evidence and integrity
chorais/runtime/admissibility.py	ed242a1325051dbeed22d37a2dbd4aa446726814d6b644e8dc3f3145dde17aee	Existing admission evidence carriage
chorais/runtime/trace_governance.py	1538c455c65fc45d85b28a20117381610ff8adc068d1715b8268da110bf1d80c	Trace correlation and evidence consistency
chorais/runtime/runtime_classes.py	a18713dec7e1ed623dabfe6fd31e0b3d8b0e0007dce656d958d2e6f663f2ec63	Additive typed evidence representation
chorais/runtime/policy_violation_handler.py	96d216a85aab84ad53b294922772f1116a4816a2d549c3ba923105ca72bc614f	Refusal attribution without changing enforcement
Scope restrictions

Zed SHALL NOT:

Change admission decisions.
Change refusal eligibility.
Change retry behaviour.
Change error-routing selection.
Change provider dispatch.
Change execution ceilings.
Change existing accepted journal identity keys.
Introduce new recovery behaviour.
Protected-surface condition

All six surfaces are XM8 members.

stage_executor.py and accepted_output_journal.py are additionally M7-pinned.

Every authorised modification SHALL be recorded in the interim drift ledger.

No XM8 manifest edit or M7 test-pin correction is authorised during M1.

10. Pre-Implementation Checklist
W7-M1-IMP01..IMP16
Gate	Requirement
IMP01	Commission recorded verbatim
IMP02	Current HEAD and working tree attributed
IMP03	XM8 digest and 405 membership verified
IMP04	Eight M7 pins independently verified
IMP05	Six certified-surface digests verified
IMP06	WS-6 closure baseline preserved
IMP07	Existing governance admission order baselined
IMP08	Existing refusal classifications baselined
IMP09	GOV1-01..10 tests identified and baselined
IMP10	Governance identity contract specified
IMP11	Enforcement-point mapping specified
IMP12	Policy metadata absence semantics specified
IMP13	Journal identity/integrity compatibility verified
IMP14	Replay governance boundary verified
IMP15	Targeted regression baseline recorded
IMP16	No excluded surface requires modification

W7-M1-IMP01..IMP16 SHALL PASS before behavioural edits.

11. W7-M1 Acceptance Gates
W7-M1-AC01..AC16
Gate	Required result
AC01	Governance decision identity deterministic
AC02	Policy identity and version attributable where available
AC03	Missing policy metadata represented explicitly
AC04	Enforcement point correctly classified
AC05	Governed subject/resource identity preserved
AC06	Execution/stage/invocation correlation correct
AC07	Admission/refusal semantics unchanged
AC08	Governance evidence digest reproducible
AC09	Duplicate identical evidence idempotent
AC10	Conflicting same-identity evidence rejected
AC11	Tampered governance evidence rejected
AC12	Historical and current replay governance distinct
AC13	Replay makes zero provider/Registry rediscovery calls
AC14	GOV1-01..10 non-regression passes
AC15	Legacy WS-1..WS-6 compatibility passes
AC16	XM8/M7 drift fully attributed

All sixteen gates SHALL be individually evidenced.

12. Executable Acceptance Fixtures
W7-M1-F01..F24
A. Identity and policy evidence
Fixture	Scenario	Expected result
F01	Governance admission with complete policy metadata	Attributable decision
F02	Governance refusal with complete policy metadata	Attributable refusal
F03	Missing policy version	Explicit absence, no fabrication
F04	Missing policy identity	Explicit absence classification
F05	Repeated deterministic execution	Stable evidence identity
F06	Two decisions under one policy	Distinct decision IDs
B. Enforcement-point classification
Fixture	Scenario	Expected result
F07	Authored validation refusal	authoring_validation
F08	Runtime admission refusal	runtime_admission
F09	Dispatch-time refusal	dispatch_validation
F10	Replay governance refusal	replay_revalidation
C. Governance integrity
Fixture	Scenario	Expected result
F11	Same identity, same digest	Idempotent
F12	Same identity, different digest	Explicit conflict
F13	Tampered evidence payload	Integrity failure
F14	Execution identity mismatch	Isolation failure
F15	Invalid enforcement point	Typed validation failure
F16	Invalid governance decision vocabulary	Typed validation failure
D. Refusal and replay
Fixture	Scenario	Expected result
F17	Refused member before dispatch	Zero provider calls
F18	Governance refusal in collective evaluation	Excluded, not dissent
F19	Historical admission followed by current replay refusal	Historical decision unchanged
F20	Historical refusal followed by current permissive policy	No fabricated historical admission
F21	Replay with valid governance evidence	Correct reconstruction, zero provider calls
F22	Replay with tampered governance evidence	Explicit failure
E. Compatibility and preservation
Fixture	Scenario	Expected result
F23	Existing GOV1-01..10 population	All pass unchanged
F24	Legacy WS6-C/D collective execution	Behaviour unchanged
Mandatory evidence

Every fixture SHALL record:

Authored or constructed input.
Expected typed result.
Actual result.
Decision identity.
Enforcement point.
Policy attribution.
Relevant digest.
Provider-call count.
Error classification where applicable.
Test function.
PASS/FAIL.

W7-M1-F01..F24 SHALL be individually evidenced.

Component-only evidence SHALL NOT substitute for a required canonical execution fixture.

13. Additional Governance Non-Regression
GOV1-01..GOV1-10

The accepted R-15/MVP-GOV1-01 population is a mandatory preservation boundary.

Zed SHALL:

Capture the pre-edit baseline.
Run the complete GOV1-01..10 population.
Preserve every assertion.
Preserve the original admission/refusal semantics.
Preserve governance metadata propagation.
Preserve existing WS-3 binding behaviour.
Preserve execution ordering.
Demonstrate no new governance bypass.

Any GOV1 regression blocks M1 acceptance.

14. Regression Policy

M1 is a normal behavioural milestone.

Mandatory targeted suites
W7-M1 governance evidence.
Existing governance admission/refusal.
GOV1-01..10.
WS6-D institutional governance.
WS6-C governed agreement.
WS5-A persona dispatch.
WS-3 binding.
EMR journal/replay.
Trace-governance consistency.
Relevant M7 exempt-surface and XM8 lockdown checks.
Full unit suite

Do not run the complete unit suite solely because M1 completes.

The next mandatory full suite remains W7-M7 unless an authorised parser-regeneration cycle occurs.

XM8

The manifest remains:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405.

New authorised drift SHALL be attributed.

No re-freeze is authorised.

15. Risk and Rollback Controls
W7-M1-R01..R10
Risk	Required control
R01	Governance decision changes: compare pre/post outcomes
R02	Missing policy metadata fabricated: explicit absence
R03	Decision identity collision: uniqueness tests
R04	Journal incompatibility: legacy record fixtures
R05	Trace schema drift: deterministic trace comparison
R06	Governance bypass: refusal negative paths
R07	Replay identity mismatch: isolation tests
R08	XM8 drift: interim ledger
R09	M7 pin mismatch: attribution and no premature re-pin
R10	Scope expansion: stop on excluded surface
Rollback

Zed SHALL verify the current local implementation anchor before editing.

If M1 implementation cannot be safely remediated:

Stop.
Preserve failure evidence.
Preserve the changed-surface diff.
Restore only authorised M1 implementation changes to the verified pre-M1 baseline.
Preserve additive governance records.
Recompute protected digests.
Run legacy governance regression.
Return for Authority.

No destructive reset or historical rewrite is authorised.

16. W7-M1 Deliverables

W7-M1-D01: Opening and Certified-Surface Compliance.

W7-M1-D02: Governance Decision Identity Contract.

W7-M1-D03: Policy Identity and Version Evidence.

W7-M1-D04: Enforcement-Point Attribution.

W7-M1-D05: Governed Subject and Execution Correlation.

W7-M1-D06: Governance Evidence Integrity.

W7-M1-D07: Replay Governance Separation.

W7-M1-D08: Refusal and Exclusion Conformance.

W7-M1-D09: W7-M1-AC01..AC16 Matrix.

W7-M1-D10: W7-M1-F01..F24 Fixture Evidence.

W7-M1-D11: GOV1-01..10 Non-Regression.

W7-M1-D12: Targeted Regression and XM8 Drift.

W7-M1-D13: Risk and Rollback Assessment.

W7-M1-D14: Final Milestone Recommendation.

17. Milestone-End Authority Checkpoint

At M1 completion, Zed SHALL:

Produce W7-M1-D01..D14.
Complete W7-M1-IMP01..IMP16.
Complete W7-M1-AC01..AC16.
Execute W7-M1-F01..F24.
Verify GOV1-01..10.
Run tight blast-radius regression.
Reconcile XM8/M7 drift.
Record the milestone additively.
Return GREEN / AMBER / RED.
Request CONTINUE / HOLD / RETURN / STOP.
STOP before W7-M2.

No automatic progression is authorised.

18. Stop Conditions

Zed SHALL stop if:

An excluded certified surface requires modification.
Governance admission behaviour changes.
A refusal becomes retryable or handler-eligible.
Historical governance evidence is rewritten.
Existing journal identity semantics must change.
A second governance decision engine becomes necessary.
A trace-schema change breaks frozen compatibility.
GOV1-01..10 regression fails.
Replay invokes providers or Registry rediscovery.
Unexplained XM8 drift appears.
A standing pause prohibits implementation.
Historical evidence would require rewriting.

Return the smallest corrective Authority decision input.

19. Recording Direction

Zed SHALL:

Record this commission verbatim.
Verify the starting baseline.
Complete pre-implementation gates.
Implement only the authorised M1 scope.
Execute the mandatory fixtures.
Run targeted regression.
Maintain the interim drift ledger.
Produce the milestone report.
Append the milestone to the session log.
Update Working State additively.
Preserve all standing pauses.
Preserve FCQR statuses.
Make no remote push.
STOP before M2.

No new .fugue/work/ population or historical rewriting is authorised.

20. Final Authority Determinations

D-1: W7-M1 behavioural implementation is AUTHORISED.

D-2: The certified-surface grant is limited to §9.

D-3: Governance admission/refusal semantics SHALL remain unchanged.

D-4: Governance evidence identity and integrity are mandatory.

D-5: Policy identity/version and enforcement-point attribution are mandatory.

D-6: Replay SHALL preserve historical/current governance separation.

D-7: GOV1-01..10 non-regression is mandatory.

D-8: W7-M1-IMP01..IMP16 are mandatory.

D-9: W7-M1-AC01..AC16 require 16/16 PASS.

D-10: W7-M1-F01..F24 require 24/24 PASS.

D-11: Tight blast-radius regression applies.

D-12: XM8 re-freeze remains separately authorised.

D-13: W7-M2 commencement requires separate Authority direction.

D-14: All thirteen standing pauses remain binding.

D-15: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE W7-M1 CANONICAL GOVERNANCE AND EXECUTION-EVIDENCE IMPLEMENTATION

W7-M1: AUTHORISED
W7-M2: NOT RELEASED
Certified surfaces: SIX, NARROWLY BOUNDED
GOV1-01..10: MANDATORY NON-REGRESSION
Acceptance fixtures: 24
Acceptance gates: 16
Regression: TARGETED, TIGHT BLAST RADIUS
XM8: 405 MEMBERS, LOCKED
Remote push: NOT AUTHORISED

End of Authority Implementation Commission.

AUTHORITY-CHORAIS-MVP-ER-01-WS7-M1-CANONICAL-GOVERNANCE-AND-EXECUTION-EVIDENCE-IMPLEMENTATION-COMMISSION-01

Drafting rationale

The commission deliberately restricts M1 to evidence identity, policy attribution, enforcement-point classification and integrity.

It avoids combining those changes with the more consequential error-taxonomy and ON_ERROR work scheduled for later milestones.

The 24 fixtures and GOV1-01..10 non-regression requirement provide a strong acceptance boundary, while the mandatory M1/M2 Authority checkpoint prevents unreviewed progression into canonical error-taxonomy implementation.
