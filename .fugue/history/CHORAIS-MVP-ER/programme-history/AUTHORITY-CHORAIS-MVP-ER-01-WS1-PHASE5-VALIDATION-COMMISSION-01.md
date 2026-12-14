AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE5-VALIDATION-COMMISSION-01
Authority Commission: Entry-Point Parity, Final Conformance, Regression and Preservation Assessment

Commissioning Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-1, Chord and Chorais Execution Alignment
Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Preceding Disposition: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-ACCEPTANCE-DISPOSITION-01
Classification: Bounded validation, conformance and preservation-preparation commission
Date: 12 December 2026
Status: DRAFT FOR ISSUE

1. Purpose

The Authority commissions Phase 5 of WS-1.

Phase 4 established System Probe execution through the canonical Chord runtime.

Phase 5 SHALL determine whether that capability is consistently available through the intended user-facing execution pathways and whether the implementation is sufficiently validated and preserved for WS-1 acceptance.

The commission SHALL:

Complete SP-15 entry-point parity.
Validate the complete System Probe execution pathway.
Verify governance and refusal parity.
Complete wider regression testing.
Verify provenance and replay.
Reconcile the freeze-digest ledger.
Prepare the consolidated XM8 re-freeze request.
Confirm standing-pause and R-17-6 compliance.
Establish the evidence-supported R5 realisation level.
Prepare a final WS-1 acceptance recommendation.

Phase 5 does not authorise WS-1 closure or an XM8 re-freeze.

2. Authority Basis

The commission SHALL consume:

Consolidated MVP ratification.
G-14 Option A′ + D.
EBC-1A..I.
CS-B certified-surface ratification.
A-1 version-carrier ruling.
A-2 bridge ruling.
I-11 loader disposition.
Phase 4 acceptance disposition.
R-17-6 sixteen-concern ledger.
All thirteen standing-pause dispositions.
Existing WS-1 implementation acceptance addenda.

The accepted Phase 4 evidence is the starting baseline.

No previously accepted evidence shall be silently reclassified.

3. Phase 5 Scope

Phase 5 SHALL focus on validation and preservation.

Permitted activities include:

Running existing execution pathways.
Adding conformance tests.
Adding test-only fixtures.
Inspecting traces and execution evidence.
Diagnosing parity failures.
Preparing regression reports.
Reconciling freeze digests.
Preparing an Authority re-freeze request.
Updating implementation evidence and concern registers.

Corrective production changes remain limited to the previously authorised WS-1 surfaces and purposes.

No new implementation authority is granted.

4. SP-15 Entry-Point Parity
4.1 Required entry points

The Executor SHALL assess:

ID	Entry point	Required result
EP-01	chord run	Canonical Chord execution
EP-02	chorais run default mode	Canonical Chord execution
EP-03	run_chord_source	Canonical programmatic execution
EP-04	run_chord_file	Canonical file-based execution
EP-05	Sutarti POST /api/execute	Canonical HTTP execution

These are the accepted SP-15 parity targets.

4.2 Parity dimensions

For every entry point, validate:

Chord source interpretation.
Plugin discovery.
Plugin admission.
Capability resolution.
Provider identity.
Authored argument carriage.
Governance.
Subprocess invocation.
Result propagation.
Failure typing.
Provenance.
Trace correlation.

4.3 Equivalent semantics

Equivalent Chord declarations SHALL produce equivalent operational behaviour.

The following may differ:

Transport response formatting.
CLI presentation.
HTTP response envelopes.
Environment-specific outputs.
Execution timestamps.

The following SHALL NOT differ without an explicit, authorised contract:

Plugin identity.
Selected capability.
Authored arguments.
Governance decision.
Refusal-before-execution ordering.
Failure classification.
Invocation provenance.

5. SP-15 Acceptance Test Matrix
Test	Scenario	Pass condition
P5-01	chord run executes greet	Correct output and plugin identity
P5-02	chorais run executes greet	Equivalent canonical execution
P5-03	run_chord_source executes greet	Equivalent execution and trace
P5-04	run_chord_file executes greet	Equivalent execution and trace
P5-05	Sutarti HTTP executes greet	Equivalent execution and governance
P5-06	Zero-argument operation	system_name succeeds across required paths
P5-07	Fixed fixture retrieval	read_fixture content preserved
P5-08	Delayed execution	delayed_echo executes sequentially and correctly
P5-09	Governance refusal	Equivalent refusal semantics across required paths
P5-10	Unknown capability	Explicit failure, no fallback
P5-11	Unadmitted plugin	Fail-closed behaviour
P5-12	Invalid arguments	Explicit validation failure
P5-13	Provider identity	probe@0.1.0 preserved
P5-14	Invocation identity	Stable deterministic identity
P5-15	Trace correlation	Execution evidence attributable across interfaces
P5-16	Replay	Applicable replay evidence remains valid
Gate P5-A

SP-15 PASS requires all mandatory entry points to demonstrate the accepted canonical execution semantics.

A passing programmatic test alone is insufficient.

6. Governance Parity

The Executor SHALL repeat the authorised and refused System Probe scenarios across the required execution pathways.

6.1 Positive control

An authorised greet invocation SHALL:

Pass governance.
Execute the subprocess.
Return the expected result.
Preserve plugin identity.
Produce attributable evidence.

6.2 Negative control

An otherwise equivalent invocation with an applicable tool denial SHALL:

Be refused by runtime governance.
Not start the shell subprocess.
Produce an explicit refusal outcome.
Preserve refusal attribution.
Avoid fallback execution.

6.3 Transport differences

Where CLI and HTTP surfaces represent errors differently, the Executor SHALL determine whether the differences are:

Presentation-only.
Contractually permitted.
Loss of diagnostic information.
Loss of governance semantics.

A presentation difference does not automatically constitute a parity failure.

However, a surface that conceals refusal as successful execution SHALL fail acceptance.

Gate P5-B

Governance and refusal semantics are equivalent across the required entry points.

7. Provenance and Replay

Phase 5 SHALL verify:

Distribution identity.
Plugin identity and version.
Capability identity.
Authored arguments.
Invocation identity.
Execution result.
Governance decision.
Trace correlation.
Replay evidence.

7.1 Deterministic identity

Equivalent canonical invocations SHALL produce stable invocation identities under the accepted identity contract.

7.2 Environmental variation

The Executor SHALL distinguish environmental values from deterministic execution semantics.

For example, different operating systems may produce different uname results without violating invocation determinism.

7.3 Failure replay

Refused or failed invocations SHALL remain attributable in the relevant replay evidence.

Replay SHALL NOT be interpreted as permission to bypass current governance.

Gate P5-C

Applicable provenance and replay requirements PASS.

8. Wider Regression

The Executor SHALL run:

System Probe conformance tests.
Plugin admission tests.
Provider binding tests.
Tool governance tests.
Chord parsing and materialisation tests.
Runtime execution tests.
Golden tests.
Replay tests.
Full unit suite.
Applicable integration tests.

8.1 Baseline

The accepted Phase 4 unit baseline is:

9,988 passed, 12 skipped, zero failures.

Any subsequent difference SHALL be attributed.

8.2 Existing failures

The 61 pre-existing batch/integration failures remain under M-1.

The Executor SHALL determine their current disposition.

WS-1 SHALL NOT be recommended for closure while their required disposition remains outstanding.

8.3 No silent fixture rewriting

Existing golden or certified fixtures SHALL not be rewritten merely to obtain passing tests.

Any authorised fixture change must be separately attributable and recorded.

Gate P5-D

Regression results are complete, attributable and consistent with the accepted implementation baseline.

9. XM8 Freeze and Preservation

The Executor SHALL reconcile the complete WS-1 freeze ledger.

The ledger includes authorised modifications to pinned runtime and admission surfaces, including the Phase 4 I-4 correction.

9.1 Required reconciliation

For each modified pinned file:

Original digest.
Intermediate digests, where applicable.
Final on-disk digest.
Authorised change.
Associated tests.
Required freeze action.
Evidence reference.

9.2 Pre-existing drift

Pre-existing stale manifest entries SHALL remain distinguishable from WS-1 implementation changes.

No pre-existing drift may be retrospectively attributed to WS-1.

9.3 Consolidated re-freeze

The Executor SHALL prepare:

WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01

The request SHALL identify the complete proposed manifest update and supporting evidence.

Phase 5 does not authorise execution of the re-freeze.

That remains a separate Authority decision.

Gate P5-E

The freeze ledger is reconciled and the consolidated re-freeze request is ready for Authority consideration.

10. Residual Concerns
10.1 RC-I11-2

The Phase 4 Authority disposition closes RC-I11-2 with qualifications.

Phase 5 SHALL preserve that closure and its recorded security distinction.

No reopening is implied.

10.2 RC-I11-1

Remains OPEN.

Destination: ECOS-J or separately authorised corrective work.

10.3 RC-P4-1

Remains OPEN.

The Executor SHALL preserve the admission-refusal attribution limitation and its proposed destination.

10.4 New concerns

Any new concern SHALL include:

Identifier.
Evidence.
Impact.
Owner or proposed destination.
Acceptance consequence.
Required Authority action.

No concern may be silently absorbed into WS-1.

11. R1–R5 Realisation Assessment

The Executor SHALL assess System Probe against the ratified realisation model.

Level	Required evidence
R1 DESIGN-REALISED	Accepted design
R2 CONTRACT-REALISED	Ratified plugin and execution contracts
R3 COMPONENT-REALISED	Independent plugin execution
R4 RUNTIME-REALISED	Canonical Chord runtime execution
R5 END-USER-REALISED	Accepted user-facing entry-point execution

11.1 R5 requirements

R5 SHALL require:

At least one intended end-user CLI execution.
The accepted HTTP execution pathway, where in scope.
Equivalent governance behaviour.
Actual plugin subprocess execution.
Observable results.
Attributable provenance.
Explicit failure behaviour.

The Executor SHALL not claim R5 solely from programmatic execution.

11.2 Determination

Recommend one of:

R5 DEMONSTRATED
R5 DEMONSTRATED WITH QUALIFICATIONS
R4 RETAINED, R5 NOT YET ESTABLISHED
BLOCKED

Final realisation-level acceptance remains reserved to the Authority.

12. Required Deliverables
P5-D1: Entry-Point Parity Matrix

EP-01..EP-05 with evidence and exceptions.

P5-D2: SP-15 Conformance Report

P5-01..P5-16 results.

P5-D3: Governance Parity Report

Authorised and refused execution comparisons.

P5-D4: Provenance and Replay Report

Identity, trace and replay validation.

P5-D5: Regression Assessment

Full suite results, integration tests and baseline attribution.

P5-D6: Freeze Reconciliation

Complete digest ledger and preservation requirements.

P5-D7: Consolidated XM8 Re-freeze Request

Proposed re-freeze inputs, not an executed re-freeze.

P5-D8: Residual Concerns Register

Current status and destinations.

P5-D9: R1–R5 Realisation Assessment

Evidence-supported maturity classification.

P5-D10: WS-1 Completion Readiness Report

Final recommendation and remaining Authority actions.

13. Phase 5 Acceptance Criteria

AC-P5-01: All required entry points are inspected.

AC-P5-02: SP-15 canonical execution parity is demonstrated.

AC-P5-03: System Probe operations execute through the intended user-facing pathways.

AC-P5-04: Provider identity and authored arguments remain consistent.

AC-P5-05: Governance admission and refusal semantics remain equivalent.

AC-P5-06: No prohibited subprocess executes.

AC-P5-07: Unknown capabilities fail explicitly.

AC-P5-08: Plugin provenance is preserved.

AC-P5-09: Invocation identity remains deterministic.

AC-P5-10: Replay evidence satisfies applicable contracts.

AC-P5-11: Full unit regression passes against the accepted baseline.

AC-P5-12: Relevant integration and golden tests are assessed.

AC-P5-13: Pre-existing failures are distinguished from new regressions.

AC-P5-14: The M-1 maintenance disposition is obtained or explicitly identified as a WS-1 closure blocker.

AC-P5-15: All modified pinned files have reconciled digests.

AC-P5-16: The consolidated XM8 re-freeze request is complete.

AC-P5-17: No unauthorised manifest update occurs.

AC-P5-18: Frozen API compatibility is preserved.

AC-P5-19: All thirteen standing pauses remain respected.

AC-P5-20: R-17-6 concerns remain accounted for.

AC-P5-21: RC-I11-1 and RC-P4-1 remain correctly routed.

AC-P5-22: R5 realisation is supported by actual end-user evidence.

AC-P5-23: No excluded certified surface is modified.

AC-P5-24: No implementation scope is widened without Authority approval.

AC-P5-25: The Executor submits a completion recommendation without self-certifying WS-1 closure.

14. Explicit Exclusions

Phase 5 SHALL NOT authorise:

New runtime architecture.
Persona or cluster dispatch.
Parallel scheduling.
Advanced joins.
MCP transport development.
Lattice integration.
Frontend development.
Intrinsic tool-vocabulary changes.
Plugin trust expansion.
General registry redesign.
Unauthorised provider adapter changes.
Unauthorised frozen API changes.
XM8 re-freeze execution.
WS-1 closure.

Any required work outside the existing implementation authority SHALL be referred to the Authority.

15. Stop Conditions

The Executor SHALL stop and return to the Authority if:

Entry-point parity requires excluded-surface modification.
A required CLI or HTTP pathway bypasses canonical governance.
A refusal is represented as successful execution.
Plugin identity or version is silently substituted.
Replay or provenance guarantees are weakened.
Frozen API compatibility is broken.
A pinned file requires an unauthorised modification.
A manifest update is required before Authority re-freeze.
New regression failures cannot be attributed or resolved within scope.
A standing pause prohibits the proposed activity.
R5 cannot be demonstrated without an architectural change outside the authorised envelope.

Every stop condition SHALL be recorded with evidence and a proposed narrow disposition.

16. Phase 5 Completion Determination

The Executor SHALL recommend one of:

PASS

All mandatory Phase 5 acceptance criteria are satisfied.

PASS WITH RESIDUAL CONCERNS

All mandatory criteria are satisfied, with bounded residual concerns preserved.

RETURN FOR CORRECTION

One or more mandatory criteria fail, and correction is possible within existing authority.

BLOCKED

An Authority or architectural restriction prevents completion.

The report SHALL separately identify:

SP-15 status.
R5 status.
Regression status.
Freeze readiness.
M-1 disposition.
Remaining Authority decisions.
WS-1 closure readiness.

17. Final Authority Direction

The Authority directs Zed to execute Phase 5 within the existing bounded implementation authority.

The Executor SHALL:

Demonstrate SP-15 parity.
Complete governance, provenance and replay validation.
Execute wider regression testing.
Reconcile freeze evidence.
Prepare the consolidated XM8 re-freeze request.
Preserve residual concerns and R-17-6 obligations.
Assess System Probe against R1–R5.
Return the WS-1 completion-readiness package.

The Executor SHALL NOT:

Execute the XM8 re-freeze.
Declare R5 accepted on behalf of the Authority.
Close WS-1.
Open subsequent workstreams.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE5-VALIDATION-COMMISSION-01
Disposition: PHASE 5 AUTHORISED UPON ISSUE
Implementation scope: VALIDATION AND AUTHORISED CORRECTION ONLY
Additional certified-surface authority: NONE
WS-1 closure: RESERVED

End of Commission.
