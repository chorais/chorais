# WS6-D D4a: Authority Checkpoint Disposition

Authority: figurativelycthulhu
Executor: Zed
Milestone: D4a, Weighted Agreement and Governed Veto
Disposition: GREEN, ACCEPTED WITH SIX RECORDED QUALIFICATIONS. CONTINUE TO D4b.

The completed WS6D-D4A-WEIGHTED-AGREEMENT-AND-GOVERNED-VETO-IMPLEMENTATION-REPORT-01.md supports D4a acceptance. The implementation establishes weighted agreement, member-level veto and valid non-convergence without modifying or activating the CCE engine.

1. D4a Acceptance
Population	Accepted result
D4A-IMP01..IMP12	12/12 PASS
D4A-AC01..AC20	20/20 PASS
D4A-F01..F24	24/24 PASS
D4a suite	29 passed, 4 subtests
WS6-B/C/D regression	317 passed
Dispatch compatibility	72 passed, 4 subtests
XM8 lockdown	13 attributed failures
New non-lockdown failures	Zero

The Authority accepts D4a's bounded implementation and targeted regression evidence. The XM8 failures remain outstanding pending D7 preservation.

2. Accepted Decision Semantics

The Authority confirms:

Weighted majority: Supporting weight must exceed half the eligible, non-abstaining total.
50/50: Produces DEADLOCK, without implicit arbitration.
Insufficient agreement: Produces NO_AGREEMENT.
Member participation: One participation unit per eligible member, regardless of output count.
Conflicting member outputs: Excluded with an attributable reason.
Governance refusal or failure: Excludes the member from weighting and dissent.
Veto: Requires an explicitly authored, valid member_dissent_threshold policy.
Dissent: Derived only from the authored dissent field.
Non-convergence: DEADLOCK, NO_AGREEMENT and VETOED remain valid typed collective outcomes.
Replay: Recorded unresolved outcomes are reconstructable without provider calls.

The accepted configuration vocabulary is weighted_majority, explicit_member_weights and member_dissent_threshold.

3. Six Carried Qualifications

The Authority preserves the following findings.

Qualification	Determination
Q-D4A-1	Duplicate authored weight keys collapse during AST/IR normalisation before validation. Preserve as a diagnostic limitation; do not claim duplicate detection.
Q-D4A-2	Negative/non-finite weight rejection is component-tested, not demonstrated through authored Chord.
Q-D4A-3	Without an authored dissent field, dissent remains unavailable and is not inferred.
Q-D4A-4	equal_voice is activated; cce_only and both remain fail-closed pending D4b.
Q-D4A-5	Valid unresolved outcomes retain the accepted terminated stage-boundary status.
Q-D4A-6	Thirteen attributed XM8 lockdown failures remain unresolved pending D7.

D4a is accepted with these qualifications, not as an unqualified capability claim.

Executor recording note: Q-D4A-2 is carried as recorded above; the separately recorded corrective addendum WS6D-D4A-Q-D4A-2-CORRECTIVE-ADDENDUM-01.md stands as supplementary evidence that the negative-weight rejection IS additionally demonstrated through authored Chord (authored `Analyst: -1` reaches the D4a validator and fails closed with `runtime.stage.collective_decision_weighting_invalid`), while the non-finite half remains genuinely component-route. No conflict with this disposition; the addendum supplements, not supersedes.

4. XM8 Preservation

The Authority accepts the D4A-1 interim drift attribution:

chorais/runtime/stage_executor.py

Before:

2d4385db99c81c095ce2a8668bfa19173f263f399699722317fb6786a8265477

After:

5a4258ba083de6b157cba100aa09b8bb70b3463a7e0cdfe1300264b1219be2e2

The manifest remains:

SHA-256: 88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922
Membership: 399
Status: LOCKED

The thirteen discrepancies are ledger-attributed, with zero unexplained drift. No re-freeze is authorised.

5. D4b Commencement Authority

The Authority explicitly directs CONTINUE TO D4b, under the existing narrow WS6-D O-R10 activation authority and pause #5 exception.

D4b SHALL implement:

A. CCE-Only
Invoke the existing CCE engine through a bounded adapter.
Preserve ranked-candidate evidence.
Preserve document-level dissent evidence.
Preserve member/output identities.
Treat ranking as distinct from collective agreement.
Handle ranking ties and veto explicitly.
B. Both Mode
Evaluate CCE and Equal-Voice independently.
Preserve both evaluations.
Apply the accepted typed decision projection.
Detect incompatible outcomes as MODEL_CONFLICT.
Preserve valid non-convergence.
Apply only authorised conflict-resolution rules.
C. Member-Level Integrity

The adapter SHALL preserve INV-M1..INV-M5:

One participation unit per eligible member.
Multiple documents may become ranking candidates without multiplying voting influence.
Member-level dissent remains authoritative for governed veto.
Document-level and member-level dissent ratios remain separately attributable.
Candidate count and eligible-member count remain distinct.
D. Compatibility

The existing mode-absent WS6-C pathway and D4a Equal-Voice implementation SHALL remain compatible.

The D1-era interim activation gate must be retired only for successfully implemented and authorised modes.

6. Mandatory D4b Acceptance

Zed SHALL demonstrate:

Gate	Required outcome
D4B-01	Existing CCE engine remains byte-identical
D4B-02	CCE-Only dispatch succeeds
D4B-03	Both-mode dispatch succeeds
D4B-04	Equal-Voice evaluation remains independent
D4B-05	Typed decision projection is correct
D4B-06	CCE ranking ties are explicit
D4B-07	CCE veto and governed veto remain distinguishable
D4B-08	Member-level participation is not multiplied
D4B-09	Both-mode conflict produces MODEL_CONFLICT
D4B-10	Deadlock and non-convergence remain valid outcomes
D4B-11	No implicit Arbiter or Chairman activation
D4B-12	Governance refusal remains effective
D4B-13	Calling Scena can inspect both evaluations
D4B-14	Journal and replay preserve decision evidence
D4B-15	Legacy WS6-C/D4a compatibility passes
D4B-16	All protected drift is attributable
Regression

Use affected and tight blast-radius suites.

The complete unit suite remains scheduled for D7, unless D4b requires an authorised parser-regeneration cycle.

7. Mandatory Stop Conditions

Zed SHALL stop if:

The CCE engine itself requires modification.
An excluded certified surface must change.
Ranking silently becomes institutional authority.
Multiple outputs increase member voting influence.
Engine dissent is mistaken for the authoritative member-level veto.
Governance refusal can be overridden.
An unresolved collective outcome is converted into an execution failure.
Historical replay requires provider reinvocation or Registry rediscovery.
An unexplained XM8 discrepancy appears.
A frozen contract requires an incompatible change.

Any required expansion SHALL return for separate Authority determination.

8. D4b Checkpoint Return

At D4b completion, Zed SHALL return:

WS6D-D4B-CCE-INTEGRATION-IMPLEMENTATION-REPORT-01.md

Including:

Adapter and changed-surface inventory.
CCE-Only conformance.
Both-mode conformance.
Typed projection and model-conflict evidence.
Member-level weighting and veto evidence.
Non-convergence and deadlock tests.
Governance/refusal results.
Journal and replay evidence.
Targeted regression counts.
XM8 drift reconciliation.
Carried qualifications and concerns.
GREEN / AMBER / RED recommendation.

D5 SHALL NOT COMMENCE WITHOUT AN EXPLICIT AUTHORITY CONTINUE DIRECTION.

Final Authority Determination

D-1: D4a is ACCEPTED WITH SIX RECORDED QUALIFICATIONS.

D-2: D4a implementation authority is complete.

D-3: D4b CCE integration is AUTHORISED TO COMMENCE within existing certified-surface and pause restrictions.

D-4: The CCE engine SHALL remain unchanged.

D-5: O-R10 and pause #5 exceptions remain narrowly bounded to WS6-D.

D-6: D4b acceptance evidence and targeted regression are mandatory.

D-7: XM8 re-freeze remains reserved for D7.

D-8: D5 and later milestones remain subject to separate checkpoint authority.

D-9: No remote push or publication is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT D4a; AUTHORISE CONTROLLED D4b CCE INTEGRATION

D4a: ACCEPTED
D4b: AUTHORISED
D5: NOT RELEASED
XM8: 399 MEMBERS, LOCKED
Remote push: NOT AUTHORISED

End of D4a Authority Checkpoint.
