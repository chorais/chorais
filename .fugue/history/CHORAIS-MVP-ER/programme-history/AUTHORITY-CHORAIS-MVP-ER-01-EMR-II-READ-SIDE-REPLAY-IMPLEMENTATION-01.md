# AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-READ-SIDE-REPLAY-IMPLEMENTATION-01

Recorded VERBATIM on receipt, before any verification, selection or implementation act (per §14 and established programme practice). Additive programme-history record. No historical document rewritten.

---

AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-READ-SIDE-REPLAY-IMPLEMENTATION-01
Authority Commission: EMR-II-A Same-Process Accepted-Output Replay

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Classification: Bounded certified-surface implementation under Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

Parent: AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-OPENING-ACCEPTANCE-01

Implementation objective: Same-process journal-backed replay of accepted persona outputs.

Implementation authority: Limited to the surfaces and behaviours expressly authorised below.

1. Purpose

The Authority commissions Zed to implement the smallest replay-consumption capability that reuses accepted EMR-I journal values without regenerating them.

Required outcome

An accepted persona output SHALL be retrievable during authorised same-process replay, with:

Original typed value preserved.
Deterministic record selection.
Governance revalidation.
No provider reinvocation.
Explicit failure semantics.
Original provenance preserved.
Replay reuse separately attributable.

The existing outcome-only replay simulation SHALL remain available and unchanged when journal-backed replay is not selected.

2. Implementation Opening Gate

Before modifying code, Zed SHALL:

Verify repository HEAD and working-tree attribution.
Verify the accepted EMR-I XM8 baseline.
Verify the current replay-surface digests.
Confirm EMR-I journal integrity.
Inspect the original execution identity chain.
Test R-B identity-chain derivation.
Determine whether R-B provides unambiguous journal selection.
Select R-B if fully compliant; otherwise use R-A.
Record the selection and its evidence.
Confirm the exact permitted modification surfaces.
R-B acceptance conditions

R-B may be selected only if:

Original execution identity is present.
Identity is attributable to the correct execution.
Multiple same-Scena executions remain distinguishable.
No process-local object identity is used as the replay-selection identity.
Existing frozen replay identity remains unchanged.

If these conditions cannot be demonstrated, Zed SHALL use R-A.

A compliant R-A implementation does not require another Authority round-trip.

3. Certified-Surface Determination

The Authority AUTHORISES A NARROW EMR-II-A CERTIFIED-SURFACE EXCEPTION.

Permitted surfaces
Surface	Authorised modification
chorais/runtime/replay_contract.py	Additive optional journal carriage and strictly necessary compatible failure representation
chorais/runtime/replay_harness.py	Post-admissibility journal consumption and reuse provenance
Additive tests and fixtures	EMR-II conformance

The existing replay contract SHALL remain backward-compatible.

Protected surfaces

The accepted pre-change digests are:

replay_contract.py

0903ab4602a4112ad00f9fc25229e94133427a813616fd05abfbd3136bee0010

replay_harness.py

c9d33b09e785439ebfc5757d715577a611fc2ebbb3f2405bac8a116fdfed1e09

Zed SHALL recompute these before modification.

Excluded modifications
runtime_loop.py
runtime_classes.py
stage_executor.py
persona_executor.py
accepted_output_journal.py
natos/execution_identity.py
Provider adapters and transports.
Chord grammar and parser.
XM8 manifest.

Any required modification outside the authorised surfaces triggers a stop and Authority return.

4. Replay Consumption Contract

Journal-backed replay SHALL be an explicitly selected mode.

The implementation SHALL:

Re-evaluate governance.
Refuse replay where current admission fails.
Select the accepted journal record.
Verify its integrity.
Verify identity and compatibility.
Retrieve the accepted typed value.
Preserve original invocation attribution.
Record a distinct reuse event.
Avoid provider invocation.
Return the result through the accepted replay contract.
Mandatory safeguard

Journal-backed replay SHALL NOT silently fall back to outcome simulation or provider regeneration when a required record is missing.

Outcome-only simulation remains a separate, explicitly selected behaviour.

5. Identity and Compatibility

The replay-selection identity SHALL use the accepted deterministic dimensions.

Zed SHALL verify:

Scena identity.
Stage identity.
Invocation index.
Persona identity and version.
Input digest.
Schema identity.

The journal's original execution identity remains provenance evidence.

The synthesised replay identity:

replay:{scena_id}:{effective_ir_hash[:8]}

SHALL remain unchanged.

No new frozen identity model is authorised.

6. Governance Re-entry

The existing RuntimeAdmissibilityEngine.evaluate_admissibility pathway remains authoritative.

Journal consumption SHALL occur only after successful admissibility evaluation.

Required behaviour
Current governance is re-evaluated.
Changed policy may refuse reuse.
Refused replay publishes no accepted output.
The journal does not confer execution authority.
Reuse provenance records the current governance decision.

No new governance engine is authorised.

7. Explicit Failure Contract
Condition	Required behaviour
Missing record	Explicit journal-reuse failure
Corrupted record	Explicit integrity failure
Output digest mismatch	Explicit failure
Schema mismatch	Explicit incompatibility failure
Execution-plan mismatch	Explicit incompatibility failure
Persona-version mismatch	Explicit incompatibility failure
Governance refusal	Existing admissibility failure
Conflicting records	Explicit failure
Wrong execution	Explicit isolation failure
Failed/refused original output	Not eligible for reuse

The implementation SHALL use existing failure conventions where compatible.

Any new failure classification SHALL be narrowly scoped and backward-compatible.

8. Acceptance Tests
EMJ-R01..R12
ID	Required outcome
EMJ-R01	Accepted record retrieved by identity
EMJ-R02	Typed output reused
EMJ-R03	Provider not reinvoked
EMJ-R04	Missing record fails explicitly
EMJ-R05	Corrupted record fails explicitly
EMJ-R06	Schema mismatch fails explicitly
EMJ-R07	Execution-plan mismatch fails explicitly
EMJ-R08	Governance revalidation enforced
EMJ-R09	Original provenance preserved
EMJ-R10	Reuse event attributable
EMJ-R11	Existing simulation distinguished
EMJ-R12	Existing replay regression preserved

All twelve are mandatory.

End-to-end acceptance
ID	Scenario
E2E-J1	Accepted persona output reused
E2E-J2	Structured types preserved
E2E-J3	Missing record rejected
E2E-J4	Corrupted record rejected
E2E-J5	Changed governance refuses reuse
E2E-J6	Existing replay without journal remains compatible

At least E2E-J1 SHALL use a Chord-authored persona execution that writes an actual EMR-I record before replay.

Component-only journal tests are insufficient.

9. Regression Requirements

Zed SHALL run targeted regression during implementation.

Mandatory integration populations:

Existing EMR-I journal tests.
Replay golden scenarios.
Concurrent replay tests.
Security replay enforcement.
Admission replay tests.
Provenance and replay-inspector tests.
WS5-A/B/C compatibility tests.
Chord sanity.
XM8 lockdown.

The complete unit suite SHALL ordinarily run once at final EMR-II closure review.

An unexplained regression or broad contract change may require an earlier full run.

10. XM8 Preservation

Accepted manifest SHA-256:

7c3451c53d6fbb05bf636b3771d91e98583a2e229f374693022241393ec65035

Membership: 398.

Zed SHALL:

Record pre-change digests.
Establish attributable drift-ledger entries.
Record resulting digests.
Run XM8 lockdown.
Reconcile every discrepancy.
Stop on unexplained drift.
Prepare the consolidated re-freeze request.

No manifest modification or automatic re-freeze is authorised.

11. Fugue-Fast Execution Discipline

The Authority directs application of FM-M7 Fugue-Fast, subject to existing governance.

Consolidated execution

Zed SHOULD perform the following as one bounded implementation cycle:

Opening verification.
R-B/R-A selection.
Authorised implementation.
Targeted tests.
End-to-end tests.
Regression and XM8 reconciliation.
Evidence recording.
Completion recommendation.

Intermediate reports MAY be consolidated into the final evidence package.

Mandatory Authority returns

Zed SHALL return immediately if:

A stop condition is triggered.
An excluded surface requires modification.
An existing frozen contract must change incompatibly.
A standing pause is implicated.
A new storage backend becomes necessary.
An unexplained preservation discrepancy appears.

Reserved decisions

Fugue-Fast SHALL NOT bypass:

Certified-surface scope.
XM8 re-freeze authority.
Final implementation acceptance.
Concern ownership.
ADR-0162 restrictions.

No discretionary approval checkpoint is required between compliant implementation stages.

12. Required Deliverables

EMRII-A-D1: Opening Baseline and R-B/R-A Selection Record.

EMRII-A-D2: Certified-Surface Implementation Report.

EMRII-A-D3: Replay Identity and Journal-Selection Contract.

EMRII-A-D4: Governance Re-entry Evidence.

EMRII-A-D5: Failure and Compatibility Matrix.

EMRII-A-D6: EMJ-R01..R12 Results.

EMRII-A-D7: E2E-J1..J6 Evidence.

EMRII-A-D8: Existing Replay Regression Report.

EMRII-A-D9: XM8 Interim Preservation Report.

EMRII-A-D10: S-1/S-2 Durability Boundary.

EMRII-A-D11: Residual Concerns and Successor Dependencies.

EMRII-A-D12: Authority Completion Recommendation.

13. Stop Conditions

Zed SHALL stop the affected work if:

An excluded certified surface requires modification.
A frozen contract must change incompatibly.
Stable replay selection cannot be established.
Governance revalidation cannot be preserved.
Missing records trigger silent regeneration.
Original provenance is lost.
Journal isolation is weakened.
Existing simulation semantics change unexpectedly.
S-2 durable storage becomes necessary.
ADR-0162 recovery becomes implicated.
Unexplained XM8 drift appears.
A standing pause prohibits implementation.
A new record class or working surface becomes necessary.

The Executor SHALL return the smallest corrective Authority request.

14. Recording Direction

Zed SHALL:

Record both instruments verbatim in programme history.
Record EMR-II opening acceptance.
Append the implementation milestone to the tranche session log.
Update active-tranche Working State additively.
Verify R-B before selecting R-A.
Implement only the authorised surfaces.
Complete EMJ-R01..R12 and E2E-J1..J6.
Execute targeted regression and XM8 checks.
Preserve all existing concerns.
Return EMRII-A-D1..D12.
Leave WS-5 closed and WS-6/WS-7 unopened.
Make no remote Git push.

No new .fugue/work/ population is authorised.

15. Final Authority Determination

EMR-II OPENING: ACCEPTED.

EMR-II-A IMPLEMENTATION: AUTHORISED UPON ISSUE.

R-B VERIFICATION: MANDATORY.

R-A: AUTHORISED FALLBACK.

S-1: SAME-PROCESS ONLY.

S-2: RESERVED.

GOVERNANCE REVALIDATION: MANDATORY.

EMJ-R01..R12 AND E2E-J1..J6: MANDATORY.

FUGUE-FAST: APPLY WHERE SAFE AND GOVERNANCE-PERMITTED.

XM8 RE-FREEZE: SEPARATE AUTHORITY.

EMR-II ACCEPTANCE: AUTHORITY-RESERVED.

WS-5: CLOSED.

WS-6 / WS-7: NOT OPENED.

Sign-off

Authority: figurativelycthulhu
Disposition: ACCEPT EMR-II OPENING AND COMMISSION BOUNDED READ-SIDE REPLAY
Implementation: EMR-II-A, SAME-PROCESS JOURNAL REUSE
Execution model: FM-M7 FUGUE-FAST, GOVERNANCE-BOUNDED
Durable replay: NOT AUTHORISED
Recovery: NOT AUTHORISED
Remote push: NOT AUTHORISED

End of Authority Commission.
