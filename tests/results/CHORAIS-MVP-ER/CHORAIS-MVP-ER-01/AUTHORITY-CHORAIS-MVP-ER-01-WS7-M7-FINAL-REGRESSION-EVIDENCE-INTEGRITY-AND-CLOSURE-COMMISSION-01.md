# AUTHORITY-CHORAIS-MVP-ER-01-WS7-M7-FINAL-REGRESSION-EVIDENCE-INTEGRITY-AND-CLOSURE-COMMISSION-01

*Recorded verbatim. Recorded by Zed (FM-M7 Fugue-Fast) on 2026-12-21 at commit `deb80d8d` prior to execution.*

---

AUTHORITY-CHORAIS-MVP-ER-01-WS7-M7-FINAL-REGRESSION-EVIDENCE-INTEGRITY-AND-CLOSURE-COMMISSION-01
Final WS-7 Regression, Governance and Provenance Reconciliation, FM-M9 Production Conformance and Workstream Closure Readiness

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-7, Governance, Provenance and Execution Evidence
Milestone: W7-M7
Classification: Final regression, evidence-integrity and closure-assessment commission
Execution model: FM-M7 Fugue-Fast
Production-conformance methodology: FM-M9
Status: DRAFT FOR AUTHORITY ISSUE

Governing authority
WS-7 D0 Architectural Determinations.
W7-M1 through W7-M6 implementation and Authority acceptance instruments.
AD-5 Production Architecture Synthesis Determination.
MVP-R1 and MVP-R2 Authority Acceptances.
RC-WS5A Option C Implementation Acceptance.
FM-M9 Adoption and Official Agent-Skill Promotion.
Pre-W7-M6 Full-Unit Regression Acceptance.
Applicable XM8, M7, FCQR, EMR and standing-pause instruments.

1. Purpose

The Authority commissions W7-M7 to determine whether WS-7's accepted implementation and evidence contracts remain coherent across the complete production execution architecture.

W7-M7 SHALL:

Execute the mandatory complete unit-test suite.
Verify W7-M1 through W7-M6 regression compatibility.
Verify governance admission and refusal.
Verify provider/model attribution.
Verify source-of-origin provenance.
Verify canonical error and termination evidence.
Verify journal integrity.
Verify recorded replay.
Verify RC-WS5A production CLI binding.
Verify MVP-R1/R2 compatibility.
Verify Sutarti execution delegation.
Reconcile XM8 and M7 preservation.
Review all outstanding WS-7 concerns and qualifications.
Apply FM-M9 production-surface reconciliation.
Produce a final WS-7 closure recommendation.

W7-M7 SHALL NOT introduce new runtime functionality.

2. Entry Conditions
W7-M7-ENTRY01..ENTRY12
Gate	Required condition
ENTRY01	W7-M1 through W7-M6 implementation records complete
ENTRY02	W7-M6 Authority acceptance recorded
ENTRY03	RC-WS5A Option C Authority acceptance recorded
ENTRY04	MVP-R1 and MVP-R2 accepted
ENTRY05	FM-M9 methodology binding and discoverable
ENTRY06	Current HEAD and tracked tree verified
ENTRY07	XM8 manifest SHA and membership verified
ENTRY08	Nineteen attributed XM8 discrepancies reconciled
ENTRY09	M7 and DS18 preservation failures attributed
ENTRY10	Thirteen standing pauses verified binding
ENTRY11	FCQR concern states independently verified
ENTRY12	No unauthorised implementation or remote push

12/12 PASS required before the final regression sweep.

A missing Authority acceptance record SHALL be reported rather than inferred from an implementation report.

3. Mandatory Full-Unit Regression

Zed SHALL execute the complete unit suite:

.venv/bin/python -m pytest tests/unit -q -p no:warnings

Baseline comparison

The accepted pre-M6 baseline was:

Metric	Result
Passed	11,575
Failed	4
Skipped	12
Subtests	373
Errors	0
Subtest failures	0

The four failures were:

M7 exempt-surface digest.
Persona M7 pin.
DS18 stale-manifest assertion.
x7t fixture-contract conflict.

The x7t fixture correction has since been accepted.

Expected current failure population

The three remaining known preservation failures are:

M7 exempt-surface digest.
Persona M7 pin.
DS18 stale-manifest constant.

These are expected qualifications, not permission to ignore other failures.

Required execution evidence

Record:

Exact command.
Starting HEAD.
Python version.
Pytest version.
Start and completion timestamps.
Total passed.
Total failed.
Total skipped.
Total subtests.
Exact failing node IDs.
Failure classifications.
Raw output artifact.
Any collection or execution errors.

Execution policy

Run the complete suite once against the verified baseline.

Targeted reruns are permitted for attribution.

A second full-suite run requires a specific, documented reason.

No failure may be silently deselected, skipped or marked xfail.

4. Failure Attribution
W7-M7-REG01..REG10
Gate	Required result
REG01	Every failing test identified
REG02	Known M7 exempt-surface failure attributed
REG03	Persona M7 pin failure attributed
REG04	DS18 stale-manifest failure attributed
REG05	x7t fixture correction verified
REG06	New failures distinguished from known failures
REG07	No unexplained governance regression
REG08	No unexplained replay-integrity regression
REG09	No unexplained provider-binding regression
REG10	Complete failure-attribution register produced

10/10 evidenced assessments required.

A regression gate may PASS by correctly identifying a blocking failure.

This does not make the underlying failure acceptable for WS-7 closure.

5. W7-M1..M6 Contract Reconciliation

Zed SHALL reconcile each accepted milestone against current source and tests.

Milestone	Required verification
W7-M1	Governance evidence and admission/refusal
W7-M2	Canonical error taxonomy
W7-M3	Error propagation, termination and non-fabrication
W7-M4	Routing, priority and transition-selection evidence
W7-M5	Provider/model attribution and source-of-origin provenance
W7-M6	Actual error-termination replay-harness consumption

Required cross-contract checks

Governance refusal remains fail-closed.
Canonical error identity remains stable.
Original diagnostic identity remains preserved.
Missing evidence is never fabricated.
Transition selection remains deterministic.
Actual selected-model identity remains attributable.
Source provenance remains evidence-grounded.
Journal digests remain verifiable.
Historical governance remains distinct from current admission.
Recorded replay performs no provider/tool reinvocation.
Replay performs no Registry/CSP rediscovery.
Legacy EMR and collective-outcome replay remain compatible.

6. RC-WS5A Production-Conformance Verification

The accepted Option C implementation SHALL be included in the final WS-7 evidence population.

Mandatory verification

Declared provider identities remain discoverable.
provider.default binds through the ordinary CLI.
Bound llm_generate execution succeeds under the authorised simulated-provider pathway.
Typed results remain observable.
Undeclared providers remain rejected.
Disabled providers remain rejected.
Capability mismatches remain rejected.
Governance refusal remains effective.
Synthetic "default" does not silently substitute a provider.
No general defaults framework has been introduced.

MVP-R2 fixtures

The ten graduated examples SHALL remain ordinary positive conformance tests.

No permanent strict-xfail classification is acceptable for the corrected provider-binding defect.

A plugin-only success SHALL NOT substitute for plain-CLI conformance.

7. Sutarti and Production-Surface Verification

The accepted execution topology is:

Sutarti web API → Sutarti runtime delegation → Chorais bootstrap → governed execution.

W7-M7 SHALL verify that:

Sutarti delegates Chord execution to the canonical bootstrap path.
No second provider-binding implementation exists in Sutarti.
The Option C identity join is available through delegated execution.
Governance and provenance are not bypassed.
CLI and delegated execution share the same accepted execution semantics.

A deterministic delegated-execution fixture may satisfy this verification.

A live web-server test is not mandatory solely for topology verification.

8. Remaining Concern Dispositions

W7-M7 SHALL provide an explicit disposition for every outstanding item.

8.1 R-29

Current status: OPEN.

W7-M5 implementation evidence and W7-M6 replay evidence are accepted.

Zed SHALL determine whether the original R-29 concern-closure requirements are now fully satisfied.

Return one of:

CLOSURE RECOMMENDED
RETAIN OPEN WITH EVIDENCED GAP
AUTHORITY ADJUDICATION REQUIRED

No FCQR mutation is authorised.

8.2 Model-level authorisation

Provider/model attribution does not establish model-level admission.

The absence of model-level authorisation SHALL remain separately recorded.

No new model-admission policy is authorised.

8.3 Prompt-stage attribution

Request-resolved and effective-wire identities remain unavailable at the prompt-stage seam.

The limitation SHALL retain:

Evidence classification.
Affected production surface.
Security/transport implications.
Successor owner.
Required Authority exception, if applicable.

Pause #6 remains binding.

8.4 Tool-stage journal/replay

The W7-M6 verdict remains:

COMPATIBLE WITH ADDITIVE EXTENSION.

Outstanding obligations include:

Tool-stage accepted-output journalling.
Provider evidence in the CLI envelope's provider-resolution hash.
Full mixed provider/tool replay integrity.

These remain EMR successor obligations.

8.5 NEG11 nondeterminism

The recorded shared concurrent invocation_count ordinal qualification SHALL remain visible.

Zed SHALL determine whether the issue:

Affects only fixture determinism.
Affects evidence uniqueness.
Affects execution isolation.
Requires a future identity-contract amendment.

No provider-adapter modification is authorised.

8.6 x7t production identity sourcing

The fixture correction is accepted.

The separate positional-versus-request stage_id sourcing inconsistency remains a recorded production qualification.

The non-fabrication guard SHALL remain unchanged.

8.7 RQ-5

RETAIN AS LEGACY CONTRACT.

No retirement is authorised.

8.8 RC-WS5A

CLOSED for the documented plain-CLI provider-binding pathway.

General defaults and Minor Chord materialisation remain deferred to DX.

9. FM-M9 Production-Surface Reconciliation

The final WS-7 checkpoint SHALL apply FM-M9 explicitly.

Every material capability SHALL be classified as:

PRODUCTION-CONFORMANT
INTERNAL-ONLY
AUTHORISED DOWNSTREAM DEPENDENCY
TEST-ONLY
PRODUCTION GAP
CONTRACT CONFLICT

Mandatory production evidence

Where applicable:

Intended user or consumer.
Expected interface.
Actual production interface.
Evidence of reachability.
Governance admission.
Provider/model identity.
Typed output.
Error behaviour.
Replay qualification.
Successor ownership.

Critical restriction

FM-M9 SHALL NOT be interpreted as requiring automatic CLI, API or web exposure of every internal capability.

Security, governance and platform restrictions remain binding.

10. XM8 and M7 Preservation
XM8 baseline

SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

Current attributed drift
Source	Members
Earlier WS-7	14
W7-M5	2
W7-M6	2
RC-WS5A Option C	1
Total	19

Zed SHALL:

Verify manifest integrity.
Verify membership.
Recompute protected digests.
Reconcile all nineteen attributed members.
Identify any additional drift separately.
Preserve existing M7 pins.
Preserve DS18 historical assertions.
Avoid re-freezing XM8.

No unexplained protected-surface drift may be accepted.

11. Final Acceptance Criteria
W7-M7-AC01..AC28
Gate	Mandatory acceptance criterion
AC01	Opening HEAD and tracked working tree verified
AC02	W7-M1..M6 Authority acceptances verified
AC03	RC-WS5A Option C acceptance verified
AC04	Full unit suite executed against current baseline
AC05	Complete suite results and raw artifact preserved
AC06	Every failure individually attributed
AC07	Known M7 and DS18 preservation failures reconciled
AC08	x7t fixture correction remains passing
AC09	W7-M1 governance evidence preserved
AC10	W7-M2 error taxonomy preserved
AC11	W7-M3 termination/non-fabrication preserved
AC12	W7-M4 routing/transition evidence preserved
AC13	W7-M5 model attribution/provenance preserved
AC14	W7-M6 replay-harness consumption preserved
AC15	Historical/current governance separation preserved
AC16	Journal integrity and execution isolation preserved
AC17	Zero-call/zero-rediscovery replay preserved
AC18	Legacy EMR, WS6-C/D and RQ-5 compatibility preserved
AC19	MVP-R1/R2 compatibility preserved
AC20	RC-WS5A plain-CLI provider binding preserved
AC21	Sutarti delegated execution compatibility verified
AC22	Governance refusal and capability restrictions preserved
AC23	FM-M9 production-surface reconciliation completed
AC24	R-29 and all residual qualifications dispositioned
AC25	XM8 manifest and nineteen-member drift ledger reconciled
AC26	M7, FCQR and thirteen standing pauses preserved
AC27	No unauthorised product-source or test modification
AC28	Final WS-7 closure recommendation returned

W7-M7-AC01..AC28 require 28/28 evidenced assessments.

A gate may PASS by correctly identifying a blocking condition, but that condition must still affect the final closure recommendation.

28/28 assessment completion does not automatically mean WS-7 closure is GREEN.

12. WS-7 Closure Decision Rules

GREEN: Closure recommended

Permitted when:

All twenty-eight acceptance assessments are complete.
Full unit regression has been executed.
All failures are attributed.
No unexplained functional regression remains.
No unexplained XM8 drift remains.
Governance and replay integrity remain intact.
Production-conformance gaps are either closed or have explicit authorised successor dispositions.
No standing-pause violation exists.
All milestone evidence is complete.

AMBER: Qualified closure or hold recommended

Required when:

A known limitation remains material to WS-7 acceptance.
A successor dependency lacks sufficient Authority disposition.
A production-conformance gap remains without accepted ownership.
Evidence is complete but a closure condition is disputed.

RED: Closure not recommended

Required when:

Governance admission is weakened.
Journal/replay integrity is compromised.
An unexplained functional regression exists.
Protected-surface drift is unexplained.
Required evidence is missing or fabricated.
A standing pause is violated.

W7-M7 does not close WS-7 automatically.

The Authority retains the final closure decision.

13. Required Deliverables

M7-D01: Opening Baseline and Entry Verification.
M7-D02: Complete Unit-Suite Execution Artifact.
M7-D03: Failure Attribution and Regression Register.
M7-D04: W7-M1..M6 Contract Reconciliation.
M7-D05: Governance and Refusal Integrity.
M7-D06: Model Attribution and Source Provenance.
M7-D07: Error, Termination and Replay Integrity.
M7-D08: Legacy EMR and RQ-5 Compatibility.
M7-D09: MVP-R1/R2 and RC-WS5A Conformance.
M7-D10: Sutarti Delegation Verification.
M7-D11: FM-M9 Production-Surface Register.
M7-D12: R-29 and Residual Qualification Dispositions.
M7-D13: XM8/M7/FCQR/Standing-Pause Preservation.
M7-D14: W7-M7-REG01..REG10 Matrix.
M7-D15: W7-M7-AC01..AC28 Matrix.
M7-D16: Final WS-7 Closure Recommendation.

14. Scope Restrictions

This commission authorises regression, inspection, evidence reconciliation and additive recording only.

It SHALL NOT authorise:

Product-source modification.
Test/fixture correction.
Chord grammar/parser changes.
Provider transport changes.
New provider/model defaults.
Model-level admission policy.
New tool-stage journalling.
Recovery/retry implementation.
Routing convergence.
GOV or DX implementation.
XM8 re-freeze.
M7 re-pin.
FCQR concern mutation.
Standing-pause release.
WS-LE opening.
Remote push.
Historical evidence rewriting.

Any required behavioural remediation SHALL return for separate Authority.

15. Stop Conditions

Zed SHALL stop and return if:

An unexplained functional regression is identified.
Governance refusal is bypassed.
Replay invokes a provider or tool.
Journal integrity fails.
Execution isolation fails.
An unexplained XM8 discrepancy appears.
A protected surface requires modification.
A frozen contract requires amendment.
A standing pause prohibits further activity.
Required evidence cannot be reproduced.
A material production gap lacks an authorised disposition.
The work would require implementation outside the commission.

A stop SHALL preserve the evidence already collected.

16. Milestone-End Recording Direction

Zed SHALL:

Record this commission verbatim.
Verify ENTRY01..ENTRY12.
Execute the full unit suite once.
Preserve the raw execution artifact.
Complete REG01..REG10.
Reconcile W7-M1..M6.
Verify MVP-R1/R2 and RC-WS5A.
Verify Sutarti delegation.
Complete FM-M9 production reconciliation.
Reconcile XM8/M7 drift.
Complete AC01..AC28.
Produce M7-D01..D16.
Append the session log and active tranche additively.
Return GREEN / AMBER / RED.
Request CLOSE / HOLD / RETURN / STOP.
STOP before WS-LE or any successor workstream implementation.

17. Final Authority Determinations

D-1: W7-M7 final regression and evidence-integrity assessment is COMMISSIONED.

D-2: The complete unit suite is mandatory.

D-3: All failures must be individually attributed.

D-4: W7-M1..M6 governance, provenance and replay contracts must remain compatible.

D-5: RC-WS5A plain-CLI provider-binding conformance must remain intact.

D-6: Sutarti delegated execution compatibility must be verified.

D-7: FM-M9 production-surface reconciliation is mandatory.

D-8: R-29 and all residual qualifications require explicit closure recommendations or successor dispositions.

D-9: RQ-5 remains a legacy contract unless separately adjudicated.

D-10: XM8 remains locked; no re-freeze or M7 re-pin is authorised.

D-11: No behavioural remediation is authorised.

D-12: W7-M7 does not itself close WS-7.

D-13: WS-LE and successor implementation require separate Authority approval.

D-14: All thirteen standing pauses remain binding.

D-15: FCQR statuses remain unchanged.

D-16: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE W7-M7 FINAL REGRESSION, EVIDENCE-INTEGRITY AND WS-7 CLOSURE-READINESS ASSESSMENT

W7-M7: COMMISSIONED
Full unit regression: MANDATORY
W7-M1..M6: CROSS-CONTRACT VERIFICATION REQUIRED
RC-WS5A: PRODUCTION CONFORMANCE REQUIRED
FM-M9: BINDING
R-29: CLOSURE ASSESSMENT REQUIRED
XM8: 405 MEMBERS, LOCKED
WS-7 closure: RESERVED FOR AUTHORITY
WS-LE: NOT OPENED
Remote push: NOT AUTHORISED

End of Authority Instrument.

AUTHORITY-CHORAIS-MVP-ER-01-WS7-M7-FINAL-REGRESSION-EVIDENCE-INTEGRITY-AND-CLOSURE-COMMISSION-01

Drafting rationale

This commission deliberately separates evidence completion from workstream closure.

It requires the full regression sweep, cross-milestone verification, production-surface conformance and explicit residual-concern dispositions, while preventing W7-M7 from becoming an uncontrolled implementation milestone.

The intended outcome is a defensible Authority decision on whether WS-7 can close and whether Chorais can progress towards the next authorised workstream without reopening deferred DX, GOV or defaults architecture.
