# AUTHORITY-CHORAIS-MVP-ER-01-MVP-PRODUCTION-SURFACE-CAPABILITY-PROMOTION-AND-END-USER-CONFORMANCE-COMMISSION-01

Recorded verbatim from the Authority Checkpoint Disposition of 2026-12-21. Instrument 2 (WS7-M5) was published in the same disposition as DRAFT FOR ISSUE AFTER INSTRUMENT 1 CHECKPOINT and is NOT issued; it is NOT recorded by this act and SHALL NOT commence until its entry conditions are satisfied and it is separately issued.

---

MVP Production-Surface Capability Promotion Audit

The AD-5 synthesis has exposed a potentially serious MVP acceptance gap: capabilities developed and tested in isolated execution engines may not be reachable through the actual user-facing production pathways.
This must be addressed before WS-7 closes. A capability that passes component tests but cannot be exercised by an end user cannot be counted as delivered MVP functionality.

I recommend two commissions, with a strict dependency between them:

MVP Production-Surface Capability Promotion Audit: Establish which capabilities are production-reachable, which are test-only, and which require surgical promotion into E-S or E-N.
W7-M5 Provider/Model and Source Provenance: Implement the accepted provenance contract, amend R-29 acceptance, and prepare the post-WS-7 convergence handover.

The first commission must not assume every dormant capability should be promoted. It must establish what the MVP actually promised, then identify and authorise the smallest corrective work.

INSTRUMENT 1
AUTHORITY-CHORAIS-MVP-ER-01-MVP-PRODUCTION-SURFACE-CAPABILITY-PROMOTION-AND-END-USER-CONFORMANCE-COMMISSION-01
MVP Capability Inventory, Production Reachability, Surgical Promotion and End-User Acceptance

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Classification: Mandatory production-capability audit and conditional remediation commission
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

Governing evidence
AD5-PRODUCTION-ARCHITECTURE-SYNTHESIS-REPORT-01.md
AD5-ROUTING-ARCHITECTURE-INVESTIGATION-REPORT-01.md
Accepted WS-1 through WS-6 implementation and closure instruments.
WS-7 D0 architectural determinations.
Applicable FCQR, XM8 and standing-pause instruments.

The AD-5 synthesis identifies two production execution surfaces, E-S and E-N, and two test-only execution surfaces, E-A and E-G. It also establishes that the production pathways and dormant engines have different governance, error and evidence capabilities.

1. Purpose

The Authority commissions a programme-wide verification of MVP capability delivery.

The commission SHALL establish:

Every capability accepted during WS-1 through WS-6.
Its original acceptance obligation.
Its implementation location.
Its production entry point.
Whether it is reachable through E-S or E-N.
Whether its existing tests exercise production code.
Whether its behaviour is actually observable by an end user.
Whether it exists only in E-A or E-G.
Whether it is intentionally dormant or deferred.
Whether surgical promotion is necessary.
The minimum certified-surface modifications required.
The acceptance evidence needed before declaring the MVP capability delivered.
Binding principle

MVP capability acceptance requires an executable production path from an authorised user-facing entry point to the implemented behaviour, with observable results and applicable governance.

Component-level and test-only evidence may support implementation confidence but SHALL NOT substitute for production-path conformance.

2. Execution-Surface Classification

The following classification is adopted for the audit.

ID	Surface	Status
E-S	DefaultRuntimeLoop / DefaultStageExecutor	Production
E-N	ScenaExecutor	Production
E-A	AssemblyExecutor	Test-only
E-G	SyncExecutionEngine / ErrorRouter / EventRouter	Test-only

These classifications reflect the observed call-path evidence, not assumptions based on class names.

Production entry points

The audit SHALL examine:

Chord CLI execution.
Scena CLI execution.
Ensemble onboarding.
Sutarti persona/Scena delegation.
LSP execution entry points.
Any other accepted MVP user-facing interface.

Each entry point SHALL be traced to its actual execution implementation.

3. Mandatory Capability Inventory
MVP-CAP01..CAP16

The audit SHALL cover at least:

ID	Capability family
CAP01	Chord authoring, parsing and compilation
CAP02	Scena execution
CAP03	Persona execution
CAP04	Provider/model dispatch
CAP05	Tool invocation
CAP06	Assembly/DAG execution
CAP07	Parallel execution
CAP08	Governance admission and refusal
CAP09	WS-3 binding and joins
CAP10	WS-4 coordination
CAP11	WS5-A/B/C structured materialisation
CAP12	WS6-A/B/C cluster execution
CAP13	WS6-D institutional collective decisions
CAP14	Candidate Selection Process
CAP15	Journal, provenance and replay
CAP16	Authored error/event routing

The audit SHALL also include every additional capability explicitly accepted by an MVP Authority instrument.

No accepted capability may be omitted merely because it is absent from the current production path.

4. Capability Classification

Each capability SHALL receive exactly one primary classification.

Classification	Meaning
P1: PRODUCTION-CONFORMANT	Reachable and accepted through a user-facing production path
P2: PRODUCTION-REACHABLE, EVIDENCE INCOMPLETE	Executable in production, but acceptance evidence insufficient
P3: TEST-ONLY IMPLEMENTATION	Executable only through test or isolated engine pathways
P4: DECLARED BUT UNEXECUTABLE	Authored/validated but no production consumer
P5: INTENTIONALLY DEFERRED	Explicitly excluded or scheduled for a successor
P6: CONTRACT CONFLICT	Production behaviour contradicts an accepted contract
Critical rule

P3 and P4 SHALL NOT be represented as completed production capabilities.

Where an earlier acceptance claim relied solely on P3/P4 evidence, Zed SHALL identify the precise acceptance discrepancy.

Historical acceptance instruments SHALL remain unchanged.

5. Surgical Promotion Assessment

For each P2, P3, P4 or P6 item, Zed SHALL determine:

Whether the MVP actually requires the capability.
Whether E-S or E-N is the appropriate production destination.
Whether an existing production implementation already satisfies it.
Whether a thin adapter is sufficient.
Whether the dormant implementation can be reused safely.
Whether governance admission is preserved.
Whether canonical error identity is preserved.
Whether execution identity and provenance are preserved.
Whether replay evidence is required.
Whether a frozen public contract must change.
Whether XM8 membership is affected.
Whether a standing-pause exception is necessary.
Whether the promotion should occur before WS-7 closure.
Whether the capability belongs to WS-LE or Runtime Resilience instead.
Required result

Zed SHALL identify the smallest exact implementation seam.

No general execution-engine refactor is authorised.

6. Promotion Priority

The Authority establishes three priority classes.

Priority A: MVP acceptance blockers

Capabilities explicitly accepted as delivered but unavailable through all authorised production entry points.

These SHALL be returned for immediate Authority adjudication.

Priority B: Production evidence gaps

Capabilities that execute in production but lack adequate end-user or governance evidence.

These require targeted conformance evidence before closure.

Priority C: Deferred or optional capabilities

Capabilities that were never commissioned for production or were explicitly excluded.

These SHALL remain deferred unless separately authorised.

Important restriction

The presence of an implemented test-only capability does not automatically make it an MVP obligation.

7. Production Conformance Tests
MVP-PROD01..PROD16
Gate	Required evidence
PROD01	Every accepted MVP capability inventoried
PROD02	Every production entry point traced
PROD03	E-S execution conformance demonstrated
PROD04	E-N execution conformance demonstrated
PROD05	E-A test-only reachability confirmed
PROD06	E-G test-only reachability confirmed
PROD07	Accepted capability-to-entry-point mapping complete
PROD08	User-facing output observable
PROD09	Governance admission preserved
PROD10	Refusal prevents unauthorised execution
PROD11	Canonical error identity preserved where required
PROD12	Provider/tool execution attributable
PROD13	Journal/replay acceptance demonstrated where commissioned
PROD14	Test-only acceptance claims identified
PROD15	Surgical promotion plan prepared
PROD16	No accepted MVP capability silently omitted

MVP-PROD01..PROD16 require 16/16 evidenced assessments.

A gate may PASS by correctly identifying a production gap.

A PASS does not mean every capability is production-conformant.

8. Mandatory End-User Acceptance Matrix
MVP-E2E01..E2E12
Fixture	Required scenario
E2E01	Authored Chord executed through production CLI
E2E02	Authored Scena executed through production CLI
E2E03	Persona invocation with actual production provider binding
E2E04	Governed tool invocation
E2E05	Assembly/DAG execution through an accepted production entry point
E2E06	Parallel execution and deterministic join
E2E07	WS-3 reference and downstream binding
E2E08	WS6-C multiple-output and alias addressing
E2E09	WS6-D three-mode collective execution
E2E10	Governance refusal with zero unauthorised provider calls
E2E11	Accepted-output journalling and recorded replay
E2E12	Error/termination evidence and user-visible diagnostics
Evidence requirement

Each fixture SHALL record:

User-facing command or interface.
Authored input.
Actual production call path.
Provider/tool attribution.
Governance decision.
Typed output.
Error classification.
Journal/provenance evidence where applicable.
Test result.
Whether the fixture is production-path or test-only.

A fixture that cannot execute through production SHALL be marked BLOCKED, not simulated.

9. Conditional Remediation Authority

This commission authorises:

Read-only inventory.
Existing test execution.
Production-path conformance testing.
Surgical remediation design.
Exact certified-surface planning.
Additive evidence recording.

It does not authorise automatic promotion or behavioural source modification.

Required Authority return

For every Priority-A blocker, Zed SHALL return:

Capability and original acceptance instrument.
Production-path gap.
Proposed E-S/E-N destination.
Exact source files.
Minimum diff.
Governance implications.
Replay implications.
Acceptance fixtures.
Regression population.
XM8 impact.
Standing-pause requirement.
Recommended remediation commission.

This prevents the audit from becoming an uncontrolled implementation workstream.

10. Preservation

The starting XM8 baseline remains:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Status: X.M.8 LOCKED

The existing fourteen attributed WS-7 discrepancies remain outstanding.

No re-freeze or re-pin is authorised.

All thirteen standing pauses remain binding.

11. Required Deliverables

MVP-PROD-D01: Accepted Capability Inventory.

MVP-PROD-D02: Production Entry-Point Map.

MVP-PROD-D03: E-S/E-N Execution Conformance.

MVP-PROD-D04: E-A/E-G Test-Only Capability Register.

MVP-PROD-D05: Capability Classification Matrix.

MVP-PROD-D06: End-User Acceptance Evidence.

MVP-PROD-D07: Governance and Replay Compatibility.

MVP-PROD-D08: Priority-A Blocker Register.

MVP-PROD-D09: Surgical Promotion Schedule.

MVP-PROD-D10: Certified-Surface and Pause Assessment.

MVP-PROD-D11: Residual Qualifications.

MVP-PROD-D12: Final Production-Conformance Recommendation.

12. Stop Conditions

Zed SHALL stop if:

An accepted MVP capability is found production-unreachable and remediation would require an excluded edit.
Governance admission would need weakening.
A frozen contract requires incompatible modification.
A test-only engine would need production activation without separate authority.
An unexplained XM8 discrepancy appears.
A standing pause prohibits execution.
Historical evidence would require rewriting.

A production gap discovered during the audit is not itself a stop condition for completing the evidence-only assessment.

13. Authority Return

Zed SHALL:

Record this commission verbatim.
Complete MVP-PROD01..PROD16.
Execute or classify MVP-E2E01..E2E12.
Produce MVP-PROD-D01..D12.
Return every Priority-A blocker.
Propose surgical remediation commissions.
Preserve the XM8 baseline.
Preserve FCQR statuses.
Append the assessment to the session log.
Update Working State additively.
Make no remote push.
STOP before behavioural promotion or W7-M5 implementation.

Instrument 1: Authority Determinations

D-1: MVP production-surface capability audit is COMMISSIONED.

D-2: Production reachability is mandatory for accepted MVP functionality.

D-3: Test-only execution is insufficient for end-user acceptance.

D-4: E-S and E-N are the accepted production assessment targets.

D-5: E-A and E-G remain non-production.

D-6: Priority-A blockers require separate remediation authority.

D-7: No automatic promotion or execution-engine refactoring is authorised.

D-8: All thirteen standing pauses remain binding.

D-9: XM8 remains locked at 405 members.

D-10: W7-M5 remains held pending the production-conformance return.

D-11: No remote push or publication is authorised.

Authority: figurativelycthulhu

Disposition: COMMISSION MVP PRODUCTION-SURFACE CAPABILITY AND END-USER CONFORMANCE AUDIT

End of Instrument 1.

---

Instrument 2 (held, NOT issued, NOT commenced): AUTHORITY-CHORAIS-MVP-ER-01-WS7-M5-PROVIDER-MODEL-AND-SOURCE-PROVENANCE-IMPLEMENTATION-COMMISSION-01 — Status: DRAFT FOR ISSUE AFTER INSTRUMENT 1 CHECKPOINT. Entry conditions (audit accepted; Priority-A blockers affecting W7-M5 adjudicated; certified surfaces approved; Pause #6 exception if required; XM8 baseline and interim drift reconciled; no unresolved governance or provider-path conflict) are UNMET. W7-M5 remains HELD (D-10).
