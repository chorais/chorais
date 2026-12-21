# AUTHORITY-CHORAIS-MVP-ER-01-WS7-PRE-M6-FULL-UNIT-REGRESSION-AND-BASELINE-RECONCILIATION-ADDENDUM-01
# Exceptional Full Regression Sweep, Failure Attribution and W7-M6 Entry Evidence

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-7
Classification: Narrow regression-execution and evidence-only authority
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
WS-7 W7-M5 Implementation Commission.
MVP-R2 Anchored Tool-Stage Production-Conformance Commission.
W7-M5 and MVP-R2 Authority Checkpoint Review.
WS-7 D0 Architectural Determinations.
Applicable XM8, M7, FCQR and standing-pause instruments.
Evidence baseline
WS7-M5-IMPLEMENTATION-REPORT-01.md
MVP-R2-IMPLEMENTATION-REPORT-01.md

The accepted targeted results identify preservation-related failures and a separately attributed x7t failure involving the error-termination record's non-empty stage identity requirement.

1. Purpose

The Authority authorises one exceptional complete unit-regression sweep before W7-M6.

The sweep SHALL:

Establish the current full-unit baseline.
Detect regressions not covered by targeted testing.
Reconcile known preservation failures.
Investigate the x7t failure.
Identify any ScenaExecutor or execution-boundary regressions.
Verify W7-M1 through W7-M5 compatibility.
Verify MVP-R1/R2 compatibility.
Preserve governance and replay integrity.
Produce a W7-M6 entry-readiness recommendation.

This addendum authorises testing and analysis only, not behavioural remediation.

2. Starting Baseline

Before execution, Zed SHALL verify:

Current complete repository HEAD.
Tracked working-tree state.
Current certified-surface digests.
Existing interim drift ledger.
Relevant M7 pin status.
XM8

Manifest SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

The sixteen attributed XM8 discrepancies SHALL remain recorded failures until separately authorised preservation reconciliation.

No re-freeze or test-pin correction is authorised.

3. Mandatory Regression Population
Full unit suite

Zed SHALL execute:

.venv/bin/python -m pytest tests/unit -q -p no:warnings

The command SHALL run against the verified current source baseline.

Required evidence

Record:

Exact command.
Repository HEAD.
Python and pytest versions.
Start and completion times.
Total passed.
Total failed.
Total skipped.
Subtest count.
Warning count, where available.
Exact failing node IDs.
Failure classifications.
Test artifact location.
Execution policy

Run the complete suite once.

Do not rerun a passing suite merely to increase confidence.

If a material failure is discovered, preserve the original evidence and perform targeted diagnosis.

A second full-suite run requires an identified reason, such as authorised behavioural remediation that materially changes the tested baseline.

4. Mandatory Failure Reconciliation
REG-F01..F12
Gate	Required determination
F01	Existing M7 exempt-surface digest failure attributed
F02	Persona-executor M7 pin failure attributed
F03	DS18 stale-manifest assertion attributed
F04	x7t failure reproduced or independently classified
F05	ErrorTerminationRecord non-fabrication guard preserved
F06	W7-M1 governance evidence compatible
F07	W7-M2 taxonomy compatible
F08	W7-M3 error propagation compatible
F09	W7-M4 routing compatible
F10	W7-M5 model attribution compatible
F11	MVP-R1/R2 production interfaces compatible
F12	All newly discovered failures independently classified
Failure classifications

Every failure SHALL be classified as:

KNOWN PRESERVATION FAILURE
KNOWN PRE-EXISTING FUNCTIONAL FAILURE
NEW FUNCTIONAL REGRESSION
TEST/FIXTURE DEFECT
ENVIRONMENTAL FAILURE
CONTRACT CONFLICT
UNDETERMINED

A failure SHALL NOT be classified as pre-existing without supporting baseline evidence.

5. x7t Investigation

The specific failing test is:

test_tool_invocation_convergence_x7t.py::TestT2FailureProjection::test_projection_preserves_prior_metadata_contract

The observed failure involves an empty stage_id reaching the ErrorTerminationRecord validation boundary.

Zed SHALL determine:

Whether the fixture constructs an invalid stage identity.
Whether the caller omits an available canonical stage identity.
Whether the error-termination guard is correct.
Whether the failure existed before W7-M5.
Whether the correction belongs in a fixture or production source.
Whether the required change affects XM8 or frozen contracts.

No fabricated stage identity is authorised.

Any proposed correction SHALL return for separate Authority approval.

6. ScenaExecutor Compatibility

The full-suite analysis SHALL explicitly assess tests covering:

Production Scena execution.
DAG ordering.
Stage/node identity.
Error propagation.
Governance admission.
Provider/tool invocation.
Termination.
Accepted output materialisation.
Replay and provenance.
CLI execution.
Important distinction

The full-unit sweep provides broad regression evidence.

It does not, by itself, prove production CLI or end-user conformance.

FM-M9 production-surface evidence remains separately binding at tranche completion.

7. Acceptance Checklist
REG-AC01..AC12
Gate	Required result
AC01	Baseline and XM8 verified
AC02	Full unit suite executed
AC03	Complete test counts recorded
AC04	All failures individually identified
AC05	Known preservation failures attributed
AC06	x7t failure independently assessed
AC07	ScenaExecutor regression population assessed
AC08	Governance/refusal compatibility assessed
AC09	Journal/replay compatibility assessed
AC10	No source or fixture modification
AC11	XM8 and historical evidence preserved
AC12	W7-M6 entry recommendation returned

REG-AC01..AC12 require 12/12 evidenced assessments.

A gate may PASS by correctly identifying a blocking regression.

Passing the assessment does not mean the suite is fully green.

8. Required Deliverables

REG-D01: Opening Baseline and XM8 Verification.

REG-D02: Complete Unit-Suite Execution Artifact.

REG-D03: Failure and Attribution Matrix.

REG-D04: x7t Contract Assessment.

REG-D05: ScenaExecutor and Production-Path Compatibility Assessment.

REG-D06: W7-M1..M5 and MVP-R1/R2 Regression Reconciliation.

REG-D07: Preservation and Standing-Pause Compliance.

REG-D08: Final W7-M6 Entry-Readiness Recommendation.

9. W7-M6 Release Criteria

The Authority SHALL consider W7-M6 entry after receiving the regression return.

Eligible for CONTINUE
Complete unit suite executed.
Every failure attributed.
No unexplained functional regression.
No unexplained protected-surface drift.
Governance and replay integrity preserved.
x7t ownership determined.
Outstanding production gaps explicitly assigned.
HOLD

Required where:

A material functional regression remains unexplained.
Governance integrity is uncertain.
Replay integrity is weakened.
A protected-surface discrepancy is unexplained.
The x7t failure reveals an unresolved identity-contract defect affecting M6.
Important qualification

An attributed preservation failure does not automatically block W7-M6 design or implementation preparation.

Any behavioural remediation remains separately authorised.

10. Restrictions

This addendum SHALL NOT authorise:

Product-source modification.
Test or fixture correction.
ScenaExecutor refactoring.
ErrorTerminationRecord contract changes.
Retry or recovery changes.
Provider transport changes.
Chord grammar/parser changes.
XM8 re-freeze.
M7 test-pin correction.
Standing-pause exceptions.
FCQR mutation.
WS-LE opening.
Remote push.
Historical rewriting.
11. Recording and Authority Return

Zed SHALL:

Record this addendum verbatim.
Verify the current baseline.
Execute the complete unit suite once.
Preserve the full execution artifact.
Complete REG-F01..F12.
Complete REG-AC01..AC12.
Produce REG-D01..D08.
Reconcile the current drift ledger.
Append the regression checkpoint to the session log.
Update Working State additively.
Return GREEN / AMBER / RED.
Request CONTINUE / HOLD / RETURN / STOP.
STOP before W7-M6 implementation.
12. Final Authority Determinations

D-1: One exceptional pre-W7-M6 complete unit-regression sweep is AUTHORISED.

D-2: The sweep SHALL use the verified current source baseline.

D-3: All failures SHALL be individually attributed.

D-4: The x7t stage-identity failure SHALL be investigated without modifying the non-fabrication guard.

D-5: ScenaExecutor compatibility SHALL be explicitly assessed.

D-6: FM-M9 production conformance remains separately binding.

D-7: No behavioural remediation is authorised.

D-8: REG-F01..F12 and REG-AC01..AC12 are mandatory.

D-9: XM8 re-freeze and M7 pin correction remain separately authorised.

D-10: W7-M6 requires an explicit subsequent Authority direction.

D-11: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE EXCEPTIONAL FULL UNIT REGRESSION AND W7-M6 ENTRY-BASELINE RECONCILIATION

Full unit suite: AUTHORISED ONCE
Failure attribution: MANDATORY
ScenaExecutor compatibility: MANDATORY ASSESSMENT
Behavioural remediation: NOT AUTHORISED
XM8: 405 MEMBERS, LOCKED
W7-M6: NOT RELEASED
Remote push: NOT AUTHORISED

End of Authority Addendum.
