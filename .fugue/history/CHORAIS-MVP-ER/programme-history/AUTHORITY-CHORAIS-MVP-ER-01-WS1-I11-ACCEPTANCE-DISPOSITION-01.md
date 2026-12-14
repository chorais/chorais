AUTHORITY-CHORAIS-MVP-ER-01-WS1-I11-ACCEPTANCE-DISPOSITION-01
Authority Disposition: I-11 Loader Realisation Acceptance, Residual Concerns and Phase 3 Continuation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-1, Chord and Chorais Execution Alignment
Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Classification: Authority acceptance and continuation disposition
Date: 12 December 2026
Status: FOR AUTHORITY ISSUE AND RECORDING

1. Purpose

The Authority considers the completed I-11 implementation and conformance report:

WS1-I11-LOADER-DISPOSITION-REPORT.md

Recorded under:

.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/

The report assesses implementation of the previously authorised D-OPT-1 loader disposition, including local developer ownership, workspace participation, canonical admission, strict third-party refusal and real-distribution conformance.

The Authority determines acceptance, residual-concern treatment and authorisation to continue WS-1 implementation.

2. Evidence Acceptance

The Authority ACCEPTS the I11-D1 through I11-D7 deliverables.

The following evidence is recognised:

26 new I-11 tests passing.
66 existing targeted tests passing.
9,945 unit tests passing, 12 skipped and zero failures.
Real-distribution tests RD-1 through RD-3 passing.
Authorised and unauthorised loading demonstrated using the same installed System Probe distribution.
Strict third-party loading behaviour preserved.
No excluded certified surfaces modified.
XM8 manifest unchanged pending authorised re-freeze.

The implementation is classified:

I-11: PASS WITH RESIDUAL CONCERNS.

This acceptance concerns the bounded I-11 loader implementation only.

It does not establish completion of System Probe runtime execution or WS-1.

3. D-OPT-1 Implementation Acceptance

The Authority determines that the bounded LOCAL-DEVELOPER loading implementation satisfies the authorised D-OPT-1 scope.

The following principles remain binding:

Local developer eligibility requires explicit authorisation.
Installed distribution identity and version must be validated.
Workspace namespace does not establish ownership.
Installation does not establish trust.
Missing signature evidence remains missing, never verified.
Non-eligible third-party distributions retain strict loading behaviour.
Successful loading does not confer canonical admission.
Successful admission does not confer execution authority.

The Authority confirms that the implementation is not a general relaxation of provider trust policy.

4. Residual Concern RC-I11-1: Admitted Identity Collision
4.1 Finding

The Authority acknowledges DG-I11-1.

The existing provider registration mechanism permits two admitted entry points with the same name to overwrite one another through last-wins behaviour.

This behaviour predates I-11 and was not modified under the commission.

4.2 Disposition

RC-I11-1: OPEN, PRESERVED AND ROUTED.

The Authority determines that explicit collision refusal is the preferred future behaviour.

However, implementation of collision handling is not authorised under the current I-11 scope.

4.3 Required treatment

The Executor SHALL:

Record DG-I11-1 as an outstanding correctness concern.
Preserve the existing evidence.
Route the concern to ECOS-J Plugin Formalisation for architectural consideration, or a separately authorised corrective commission.
Ensure System Probe uses collision-free identities.
Avoid claiming that duplicate admitted identities are safely arbitrated.
Preserve existing registry precedence contracts until a separate determination is issued.

The Authority does not adopt WONT-FIX-WITH-RECORD.

4.4 Acceptance impact

DG-I11-1 does not block Phase 3, provided no collision occurs in the authorised System Probe execution path.

Any observed collision affecting System Probe SHALL trigger an implementation stop and Authority referral.

5. Residual Concern RC-I11-2: Invocation Refusal Evidence
5.1 Finding

Tests I11-15 and I11-23 remain dependent on SP-08.

They have not yet established refusal-before-subprocess-start through the complete canonical execution pathway.

5.2 Disposition

RC-I11-2: OPEN, MANDATORY PHASE 4 ACCEPTANCE GATE.

The Executor SHALL demonstrate:

An admitted plugin capability is requested.
Runtime governance refuses the invocation.
The prohibited shell subprocess does not start.
The refusal is attributable.
The refusal evidence is retained.
The execution outcome accurately represents the refusal.

5.3 Security distinction

The acceptance report SHALL explicitly state:

SP-08 proves refusal before the shell subprocess starts. It does not prove that Python plugin import was prevented.

These are separate security properties.

Post-load admission SHALL NOT be represented as equivalent to pre-load verification.

5.4 Closure condition

RC-I11-2 may be recommended for closure only after SP-08 and the associated I11-15/I11-23 tests pass through the authorised runtime pathway.

6. Workspace Plugin Participation

The Authority accepts the workspace-precedence assessment as evidence.

The following distinctions are preserved:

Workspace registration establishes a candidate's declared origin, not automatic trust.
Workspace discovery remains subject to existing roots and registration contracts.
Version validation remains fail-closed.
Workspace registration does not bypass canonical admission.
Workspace participation does not override runtime governance.

The existing workspace mechanism may be used as a secondary conformance scenario.

The independently installed chorais-probe distribution remains the primary WS-1 conformance instrument.

No new workspace trust or precedence semantics are authorised.

7. Phase 3 Continuation

The Authority AUTHORISES CONTINUATION TO PHASE 3 of:

AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01

This continuation is limited to the previously authorised A-2 Option 1 plugin-invocation bridge.

7.1 Permitted work

The Executor MAY:

Implement the new unpinned plugin-invocation bridge module.
Connect the bridge through the authorised workspace-adapter seam.
Make the narrowly permitted injection changes in chord/bootstrap/run_chord.py.
Add associated conformance tests.
Consume existing canonical admission, capability-resolution and governance mechanisms.

7.2 Mandatory precondition

Before modifying run_chord.py, the Executor SHALL record its original digest in the WS-1 freeze ledger under I-4.

7.3 Authority boundary

Phase 3 SHALL NOT modify:

Frozen intrinsic tool vocabulary.
provider_backed_tools.py specifications.
tool_invoker.py.
tool_governance.py.
provider_adapter.py.
admission_security_gate.py.
chorais/execution/hub.py.
Any other excluded certified surface.

No new runtime, registry or admission mechanism is authorised.

8. Freeze and Preservation

The Authority confirms:

I-3 and I-11 remain separately attributable.
The recorded admission.py digest must remain traceable.
I-4 must receive its own original and resulting digest evidence.
The consolidated XM8 re-freeze remains pending.
No lockdown manifest modification is authorised by this disposition.
Frozen API and deterministic-path requirements remain binding.

The Executor SHALL preserve the existing freeze ledger and record any subsequent authorised modifications separately.

9. Standing Pauses and R-17-6

All thirteen standing pauses remain in force.

No pause is lifted.

The accepted R-17-6 sixteen-concern ledger remains binding by reference.

No concern is reopened, reassigned, absorbed or silently closed.

The existing R-17-4 serial commissioning requirements remain unchanged.

10. Implementation Stop Conditions

Phase 3 SHALL stop and return to the Authority if:

The bridge requires an excluded-surface modification.
Canonical admission or governance must be bypassed.
A plugin capability silently resolves to an unrelated intrinsic tool.
Unknown or unauthorised capabilities silently succeed.
A plugin identity collision affects execution.
The bridge requires changes to frozen intrinsic vocabulary.
XM8 integrity cannot be preserved within the authorised scope.
Persona, cluster or parallel execution becomes necessary.
The implementation introduces a competing runtime or plugin registry.
Existing governance or provenance guarantees would be weakened.

Technical necessity does not constitute additional authority.

11. Required Phase 3 Evidence

The Executor SHALL produce:

Bridge implementation and boundary report.
I-4 freeze-digest record.
Canonical plugin registration-to-invocation trace.
Provider identity and argument-carriage evidence.
Explicit failure-path evidence.
Governance boundary verification.
Regression results.
Updated System Probe conformance status.
Residual-concern register.

Phase 3 completion does not automatically establish R5 end-user realisation.

That determination remains subject to the subsequent System Probe and entry-point parity acceptance gates.

12. Final Authority Determination

The Authority determines:

D-1: I11-D1..D7 are ACCEPTED.

D-2: I-11 implementation status is PASS WITH RESIDUAL CONCERNS.

D-3: The bounded LOCAL-DEVELOPER loader posture is ACCEPTED.

D-4: Strict third-party provider loading remains UNCHANGED.

D-5: DG-I11-1 is OPEN, with explicit collision refusal preferred for future realisation.

D-6: RC-I11-2 remains OPEN, requiring SP-08 evidence during Phase 4.

D-7: Workspace plugin participation remains a secondary conformance pathway, not an admission bypass.

D-8: Phase 3 A-2 Plugin Invocation Bridge is AUTHORISED TO CONTINUE.

D-9: No additional certified-surface scope is granted.

D-10: XM8 freeze requirements, standing pauses and R-17-6 concern preservation remain binding.

D-11: Final WS-1 implementation acceptance and closure remain reserved to the Authority.

13. Recording Direction

Zed SHALL:

Record this disposition in the authoritative CHORAIS-MVP-ER programme history.
Reference the accepted I-11 report without altering its evidence.
Update the WS-1 implementation session record.
Record RC-I11-1 and RC-I11-2 with their respective destinations and acceptance gates.
Preserve the current freeze ledger.
Resume Phase 3 only within the existing implementation commission's authorised boundaries.

No retrospective modification of historical Authority records is permitted.

14. Sign-off

Authority: figurativelycthulhu
Disposition: I-11 ACCEPTED WITH RESIDUAL CONCERNS
Continuation: PHASE 3 AUTHORISED
Additional scope: NONE
WS-1 closure: NOT AUTHORISED

End of Authority Disposition

AUTHORITY-CHORAIS-MVP-ER-01-WS1-I11-ACCEPTANCE-DISPOSITION-01
