AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-ACCEPTANCE-DISPOSITION-01
Authority Disposition: Phase 4 Acceptance, RC-I11-2 Closure and Phase 5 Continuation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-1, Chord and Chorais Execution Alignment
Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Phase Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-PROCEED-01
Classification: Authority acceptance and continuation disposition
Date: 12 December 2026
Status: DRAFT FOR AUTHORITY ISSUE

1. Purpose

The Authority considers the completed Phase 4 implementation and conformance evidence.

The Authority determines:

Acceptance of Phase 4.
Acceptance of the System Probe canonical execution evidence.
Closure of RC-I11-2.
Preservation of residual concerns.
Authorisation to proceed to Phase 5.
The remaining conditions for WS-1 acceptance.

This disposition does not close WS-1.

2. Evidence Considered

The Authority consumes:

WS1-PHASE4-RECORD.md, P4-D1..P4-D8.
WS1-RESIDUAL-CONCERNS-REGISTER.md.
Phase 4 conformance tests.
System Probe execution evidence.
Governance refusal and process-non-start evidence.
Provenance and replay evidence.
Regression results.
WS-1 freeze-digest ledger.

The Authority recognises that the Executor has not self-certified acceptance or closure.

3. Phase 4 Acceptance

The Authority ACCEPTS Phase 4 as PASS WITH RESIDUAL CONCERNS.

The following findings are accepted:

P4-1: Canonical execution

All four System Probe operations execute from actual Chord compositions through the canonical Chorais runtime.

P4-2: Independent process execution

The operations execute through the independently installed System Probe distribution and its shell subprocess boundary.

P4-3: Invocation fidelity

Authored provider identity, operation and arguments survive the execution pathway.

P4-4: Governance enforcement

The canonical runtime refuses prohibited operations before subprocess execution.

P4-5: Provenance

Plugin identity, version, capability identity and invocation attribution are preserved.

P4-6: Replay evidence

The required deterministic invocation identity and replay-related evidence are demonstrated within Phase 4 scope.

P4-7: Regression

The Executor reports:

23 Phase 4 conformance tests passing.
9,988 unit tests passing.
12 skipped.
Zero unit-test failures.

P4-8: Authority compliance

No excluded certified surface was modified.

All thirteen standing pauses remain in force.

The R-17-6 concern ledger remains preserved.

These findings are supported by the Phase 4 evidence record.

4. System Probe Realisation Determination

The Authority determines:

SYSTEM PROBE: R4 RUNTIME-REALISED WITHIN THE ACCEPTED PHASE 4 SCOPE.

This determination is supported by:

Canonical Chord-source execution.
Canonical plugin admission.
Governed capability invocation.
Actual independent subprocess execution.
Result propagation.
Provenance and trace evidence.

The Authority does not yet determine R5 END-USER-REALISED.

R5 remains subject to Phase 5 entry-point parity and final acceptance evidence.

5. RC-I11-2 Closure
5.1 Concern

RC-I11-2: Invocation Refusal and Process-Non-Start Evidence

5.2 Evidence determination

The Authority accepts the Executor's assessment that RC2-01 through RC2-10 have all passed.

In particular:

Refusal originates from a canonical Chord execution.
The plugin is admitted.
The requested capability is valid.
The refusal is produced by runtime governance.
Governance refusal precedes invocation.
Independent subprocess-start observation records zero starts.
No fallback provider executes.
The refusal is attributable.
An equivalent authorised invocation succeeds.
Applicable regression tests remain passing.

5.3 Closure determination

The Authority CLOSES RC-I11-2 WITH QUALIFICATIONS.

The closure applies to the original concern:

Whether an admitted System Probe capability can be refused by canonical runtime governance before its shell subprocess starts, with independently attributable evidence.

That question is resolved.

5.4 Mandatory qualification

The Authority preserves the distinction:

SP-08 proves refusal before the shell subprocess starts. It does not prove that Python plugin import was prevented.

The accepted evidence establishes that:

The plugin may be imported during authorised discovery and admission.
Runtime governance can subsequently refuse invocation.
The prohibited shell subprocess does not start.

Post-load admission is not equivalent to pre-load security verification.

5.5 Attribution limitation

The Authority recognises RC-I11-2-Q1.

Admission-level refusal reasons, including version mismatch, are not always carried into the final Chord-visible error.

This limitation does not invalidate the demonstrated governance refusal or subprocess non-start.

It remains separately recorded under RC-P4-1.

RC-I11-2: CLOSED WITH QUALIFICATIONS.

6. Residual Concern RC-I11-1

RC-I11-1 / DG-I11-1: Admitted Plugin Identity Collision

Disposition: REMAINS OPEN.

The Authority preserves:

Existing collision evidence.
ECOS-J Plugin Formalisation as the proposed destination.
Explicit collision refusal as the preferred future resolution.
The prohibition on claiming safe arbitration of duplicate admitted identities.

No collision-handling implementation is authorised by this disposition.

7. Residual Concern RC-P4-1

RC-P4-1: Admission-Refusal Reason Not Carried into Canonical Error

Disposition: OPEN, PRESERVED AND ROUTED.

The Authority determines:

The concern affects diagnostic attribution fidelity.
The existing fail-closed admission behaviour remains valid.
The concern does not block Phase 5.
The concern SHALL remain visible in subsequent realisation and acceptance reports.
Correction requires a separately authorised implementation activity.

Proposed destination: ECOS-J Plugin Formalisation or a narrowly commissioned bridge-diagnostic correction.

No change to the existing bridge's empty-provider behaviour is authorised.

8. Phase 4 Defect Correction

The Authority accepts the recorded correction to authored tool_denylist carriage.

The correction addressed the difference between Chord's tuple materialisation and the runtime converter's previous list-only handling.

The Authority recognises that the correction was made within the authorised I-4 surface and recorded in the freeze ledger.

The correction SHALL remain separately attributable within the consolidated XM8 re-freeze request.

No further implementation authority is implied.

9. Phase 5 Continuation

The Authority AUTHORISES CONTINUATION TO PHASE 5 under the existing WS-1 implementation authority.

Phase 5 SHALL address:

SP-15 entry-point parity.
Wider regression validation.
Remaining provenance and replay validation.
Frozen API compatibility.
Consolidated XM8 preservation preparation.
M-1 maintenance disposition.
Final System Probe R5 realisation assessment.
WS-1 completion evidence.

The detailed Phase 5 scope and acceptance criteria SHALL be governed by the separately issued Phase 5 commission.

10. Continuing Restrictions

The Authority confirms:

All thirteen standing pauses remain in force.
No persona or cluster dispatch is authorised.
No parallel scheduler is authorised.
No MCP transport is authorised.
No Lattice integration is authorised.
No frontend implementation is authorised.
No new plugin architecture is authorised.
No additional certified-surface modification is authorised.
R-17-6 preservation remains binding.
XM8 re-freeze remains subject to separate Authority action.

11. Final Determination

The Authority determines:

D-1: Phase 4 is ACCEPTED: PASS WITH RESIDUAL CONCERNS.

D-2: System Probe is R4 RUNTIME-REALISED within the accepted scope.

D-3: RC-I11-2 is CLOSED WITH QUALIFICATIONS.

D-4: RC-I11-1 remains OPEN.

D-5: RC-P4-1 remains OPEN.

D-6: The I-4 governance-carriage correction is ACCEPTED WITH FREEZE OBLIGATIONS OUTSTANDING.

D-7: Phase 5 is AUTHORISED TO PROCEED UPON ISSUE.

D-8: Final R5 realisation and WS-1 closure remain reserved to the Authority.

12. Recording Direction

Zed SHALL:

Record this disposition in the authoritative programme history.
Update RC-I11-2 to CLOSED WITH QUALIFICATIONS.
Preserve the RC-I11-2-Q1 qualification through RC-P4-1.
Preserve RC-I11-1 as OPEN.
Update the WS-1 implementation session record.
Preserve the freeze ledger.
Commence Phase 5 only within the separately issued commission's scope.

No historical evidence shall be rewritten.

Sign-off

Authority: figurativelycthulhu
Disposition: PHASE 4 ACCEPTED
RC-I11-2: CLOSED WITH QUALIFICATIONS
Continuation: PHASE 5 AUTHORISED
WS-1 closure: NOT AUTHORISED

End of Authority Disposition
