AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-PROCEED-01
Authority Commission: System Probe Canonical Execution, Conformance Validation and RC-I11-2 Closure

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-1, Chord and Chorais Execution Alignment
Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Classification: Bounded implementation continuation and acceptance commission
Status: DRAFT FOR ISSUE
Date: 12 December 2026

1. Purpose

The Authority commissions Phase 4 of WS-1 following completion of the A-2 Plugin Invocation Bridge.

Phase 3 established that an admitted System Probe distribution can execute through the authorised bridge, including independent shell-process invocation, argument carriage, identity preservation and explicit failure behaviour.

The Phase 3 report records 20 passing bridge tests and a full unit regression result of 9,965 passed, 12 skipped and zero failures.

Phase 4 SHALL establish whether these capabilities are genuinely executable through the canonical Chord-to-Chorais runtime pathway.

The commission has three objectives:

Demonstrate System Probe execution from Chord declarations.
Validate the applicable System Probe acceptance requirements.
Produce sufficient evidence to close RC-I11-2.

Phase 4 SHALL NOT authorise additional runtime architecture or implementation scope.

2. Authority Basis

This commission consumes:

AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS1-I11-ACCEPTANCE-DISPOSITION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01
Ratified G-14 Option A′ + D.
Ratified EBC-1A..I.
Ratified CS-B certified-surface authority.
A-1 version-carrier ruling.
A-2 Option 1 bridge ruling.
I-11 local-developer loading restrictions.
Existing WS-1 acceptance addenda.

The completed WS1-PHASE3-BRIDGE-RECORD.md and WS1-FREEZE-DIGEST-LEDGER.md are incorporated as implementation evidence.

All existing authority restrictions remain binding.

3. Phase 4 Scope

The Executor SHALL demonstrate the complete execution pathway:

Chord source declaration.
Parsing and IR construction.
EffectiveIR materialisation.
Runtime context construction.
Canonical plugin discovery.
Plugin admission.
Capability resolution.
Runtime governance.
Plugin invocation bridge.
System Probe adapter.
Independent shell subprocess.
Result propagation.
Execution trace and provenance.

Each boundary SHALL be evidenced.

A successful direct invocation of PluginInvocationBridge.execute_tool() does not satisfy Phase 4.

The execution must originate from a Chord composition.

4. System Probe Operations

The existing chorais-probe@0.1.0 distribution SHALL remain the canonical conformance instrument.

Operation	Input	Expected behaviour
system_name	None	Return the system name from uname
greet	One string	Return Hello {value}
read_fixture	None	Return the fixed packaged file
delayed_echo	Identifier and delay	Wait for the bounded delay, then return the identifier

All four operations SHALL execute through the existing independent subprocess implementation.

No operation may be replaced by an in-process Python equivalent for the purpose of satisfying an acceptance test.

5. Mandatory Acceptance Test Matrix
5.1 Canonical Execution
Test	Requirement	Pass condition
SP-01	Independent process execution	Chord invocation reaches an actual shell subprocess
SP-02	Zero-argument invocation	system_name executes without fabricated arguments
SP-03	Argument fidelity	greet receives the exact authored value
SP-04	Fixed content retrieval	read_fixture returns the packaged fixture unchanged
SP-05	Provider identity	probe@0.1.0 remains the selected provider
SP-06	Capability resolution	The capability resolves through canonical admission and registration
SP-12	Bounded delayed execution	delayed_echo preserves identifier, delay and completion result
Additional execution requirements
No direct Python shortcut substitutes for Chord execution.
No default provider silently replaces the declared plugin.
No invocation-bearing stage reports success without execution.
The bridge consumes the admitted plugin registration.
Existing intrinsic tool execution remains unchanged.
Subprocess failures propagate explicitly.

Gate P4-A: SP-01..SP-06 and SP-12 PASS.

5.2 Governance and Negative Paths
Test	Scenario	Pass condition
SP-08A	Authorised invocation	Governance admits execution and the subprocess starts
SP-08B	Unauthorised invocation	Governance refuses before subprocess start
SP-08C	Refusal attribution	Evidence identifies the governing decision
SP-08D	Process non-start	Independent evidence proves no prohibited subprocess started
SP-08E	Permitted continuation	Subsequent permitted work follows existing execution policy
SP-09A	Unknown capability	Explicit failure, no fallback
SP-09B	Unadmitted plugin	Strict refusal
SP-09C	Malformed arguments	Explicit validation failure
SP-09D	Version mismatch	Fail-closed admission
SP-09E	Missing local authorisation	Strict loading posture retained
Mandatory negative-path controls

The Executor SHALL verify:

Governance evaluation occurs before subprocess invocation.
A refused operation cannot invoke the shell command.
No fallback provider executes the prohibited operation.
The refusal is distinguishable from an execution failure.
The refusal is preserved in execution evidence.
No synthetic success result is produced.
Missing signature evidence is never represented as verified.

Gate P4-B: SP-08 and SP-09 PASS with independently attributable refusal evidence.

5.3 Provenance and Replay
Test	Requirement	Pass condition
SP-10A	Plugin identity	Distribution, plugin identity and version retained
SP-10B	Capability attribution	Invoked operation identifiable
SP-10C	Invocation identity	Stable invocation identifier preserved
SP-10D	Process attribution	Result identifies independent subprocess execution
SP-11A	Replay evidence	Execution trace contains required replay information
SP-11B	Deterministic identity	Equivalent inputs produce stable invocation identity
SP-11C	Failure replay	Refusal/failure remains attributable
SP-11D	No provenance fabrication	Missing signature evidence remains missing

The Executor SHALL distinguish deterministic orchestration evidence from environmental outputs that may vary between systems.

For example, uname may legitimately return different values on different operating systems.

Gate P4-C: SP-10 and SP-11 PASS.

6. RC-I11-2 Closure Criteria
6.1 Concern

RC-I11-2: Invocation Refusal and Process-Non-Start Evidence

Origin:

WS1-I11-LOADER-DISPOSITION-REPORT.md

The concern preserves two incomplete acceptance tests:

I11-15: An admitted plugin is refused invocation.
I11-23: Refusal prevents the shell subprocess from starting.

These tests were explicitly gated on SP-08 rather than reported as passing during I-11 acceptance.

6.2 Closure requirements

RC-I11-2 SHALL NOT be recommended for closure unless all requirements below are satisfied.

RC2-01: Canonical entry point

The refusal test originates from an actual Chord composition executed through the canonical runtime.

RC2-02: Admitted plugin

The System Probe distribution has passed the applicable authorised local-development loading and canonical admission requirements.

RC2-03: Valid capability

The requested capability exists and would otherwise be executable.

A refusal caused merely by an unknown tool or missing plugin does not satisfy this requirement.

RC2-04: Explicit governance denial

The refusal originates from the applicable runtime governance mechanism.

The refusal must not be simulated by the plugin adapter.

RC2-05: Refusal-before-execution ordering

The execution evidence establishes that governance denied the invocation before the shell subprocess could start.

RC2-06: Independent process-non-start proof

The Executor SHALL provide evidence independent of the final returned status.

Suitable approaches include an isolated subprocess-start observer or an invocation-counting process boundary.

The evidence must demonstrate that the prohibited operation did not start.

RC2-07: No fallback execution

The refusal must not cause an alternative provider, intrinsic tool or plugin to execute the prohibited operation.

RC2-08: Attribution

The evidence SHALL identify:

Requested capability.
Plugin identity.
Invocation identity.
Governance decision.
Refusal reason or code.
Resulting execution outcome.

RC2-09: Permitted execution control

An otherwise equivalent authorised invocation SHALL execute successfully.

This establishes that the refusal is caused by governance rather than a broken plugin pathway.

RC2-10: Regression

Existing governance, plugin admission and runtime regression tests remain passing.

6.3 Mandatory Security Distinction

The closure report SHALL state:

SP-08 proves refusal before the shell subprocess starts. It does not prove that Python plugin import was prevented.

The Executor SHALL separately record:

Whether the Python plugin was imported during discovery or admission.
Whether the shell subprocess was started.
Whether runtime governance authorised invocation.

These are separate security properties.

Successful post-load admission cannot be presented as equivalent to pre-load verification.

6.4 Closure Evidence Matrix
Evidence	Mandatory
Chord source fixture	Yes
Canonical execution trace	Yes
Admitted plugin identity	Yes
Governance refusal record	Yes
Process-non-start proof	Yes
Successful authorised control	Yes
No-fallback evidence	Yes
Invocation identity correlation	Yes
Regression results	Yes
Import-versus-execution distinction	Yes

6.5 Closure determination

The Executor SHALL classify RC-I11-2 as:

CLOSURE RECOMMENDED: All criteria pass.
CLOSURE RECOMMENDED WITH QUALIFICATIONS: All mandatory criteria pass, with explicitly bounded residual observations.
OPEN: One or more mandatory criteria remain incomplete.
BLOCKED: A required criterion cannot be satisfied within existing authority.

The Executor SHALL NOT independently close RC-I11-2.

Final closure remains reserved to the Authority.

7. Evidence Checklist

The Phase 4 report SHALL contain the following evidence.

7.1 Source and configuration
Exact Chord source used.
System Probe distribution identity and version.
Plugin manifest reference.
Local-development authorisation configuration.
Runtime configuration.
Repository commit and working-tree state.

7.2 Execution
Chord parsing and materialisation evidence.
Provider identity carriage.
Authored argument carriage.
Capability-resolution outcome.
Governance decision.
Bridge invocation.
Subprocess execution evidence.
Returned result.
Failure and refusal outcomes.

7.3 Provenance
Plugin origin.
Distribution version.
Capability identity.
Invocation identifier.
Trace correlation.
Replay evidence.
No fabricated signature or trust evidence.

7.4 Validation
SP-01..SP-06 results.
SP-08..SP-12 results.
I11-15 result.
I11-23 result.
Targeted regression tests.
Full unit regression results.
Excluded-surface verification.
Updated residual-concern register.

8. Evidence Integrity Rules

The Executor SHALL distinguish:

Observed: Behaviour demonstrated through the actual execution pathway.

Component-tested: Behaviour established only through isolated tests.

Structurally verified: Behaviour supported by implementation inspection but not directly executed.

Deferred: Behaviour reserved for a later workstream.

No component-level evidence may be promoted to end-user realisation without a successful canonical execution test.

Test doubles may support component validation but SHALL NOT substitute for the real installed System Probe distribution in the mandatory canonical-path tests.

9. Implementation Boundaries

Phase 4 SHALL consume the implementation completed during Phases 1–3.

The Executor MAY:

Add System Probe Chord fixtures.
Add conformance tests.
Add test-only instrumentation.
Correct defects within the existing authorised implementation surfaces.
Record execution evidence.
Update implementation and residual-concern records.

The Executor SHALL NOT:

Modify excluded certified surfaces.
Extend intrinsic tool vocabulary.
Introduce another plugin registry.
Bypass canonical admission.
Bypass runtime governance.
Implement persona or cluster dispatch.
Implement parallel scheduling.
Implement advanced join semantics.
Develop MCP transport.
Introduce Lattice integration.
Modify frontend surfaces.
Silently update XM8 hashes.

Any required change outside the authorised envelope SHALL trigger the existing stop conditions.

10. Freeze and Regression Requirements

The Executor SHALL preserve the existing freeze ledger.

The Phase 3 I-4 change to run_chord.py is already recorded with original and resulting digests. The consolidated XM8 re-freeze remains pending.

Phase 4 SHALL:

Record any additional authorised pinned-file modifications.
Attribute each change separately.
Preserve the lockdown manifest until authorised re-freeze.
Verify frozen API compatibility.
Run applicable targeted tests.
Run the full unit regression suite.
Report any new failures against the accepted baseline.

The 61 pre-existing batch/integration failures remain assigned to M-1 and require disposition before WS-1 closure.

11. Required Deliverables
P4-D1: Canonical Execution Evidence

Chord-to-subprocess execution trace for all four operations.

P4-D2: System Probe Conformance Matrix

SP-01..SP-06 and SP-08..SP-12 results, with evidence references.

P4-D3: Governance Refusal Report

Complete SP-08 negative-path evidence.

P4-D4: RC-I11-2 Closure Assessment

RC2-01..RC2-10 results and closure recommendation.

P4-D5: Provenance and Replay Report

Identity, invocation correlation and replay evidence.

P4-D6: Regression and Freeze Report

Test results, permitted-surface changes and digest evidence.

P4-D7: Residual Concerns Update

RC-I11-1 and RC-I11-2 status, plus any newly identified concerns.

P4-D8: Phase 4 Completion Report

Executive summary, acceptance results, limitations and Phase 5 readiness recommendation.

12. Phase 4 Acceptance Criteria

AC-P4-01: All four System Probe operations execute from Chord.

AC-P4-02: Canonical plugin admission is demonstrated.

AC-P4-03: Provider identity and authored arguments are preserved.

AC-P4-04: Actual independent subprocess execution is evidenced.

AC-P4-05: Unknown capabilities fail explicitly.

AC-P4-06: Governance refusal occurs before subprocess start.

AC-P4-07: Independent process-non-start evidence is supplied.

AC-P4-08: No fallback execution occurs after refusal.

AC-P4-09: Plugin provenance and invocation identity are preserved.

AC-P4-10: Replay evidence satisfies the applicable deterministic contracts.

AC-P4-11: I11-15 and I11-23 are tested through the canonical pathway.

AC-P4-12: RC-I11-2 closure criteria are individually assessed.

AC-P4-13: Existing regression tests remain passing, subject to recorded baseline exceptions.

AC-P4-14: No excluded surface is modified.

AC-P4-15: All thirteen standing pauses remain in force.

AC-P4-16: The R-17-6 concern ledger remains preserved.

AC-P4-17: No unsupported R5 claim is made.

AC-P4-18: The Executor submits a Phase 4 completion recommendation without self-acceptance.

13. Phase 4 Completion Determination

The Executor SHALL recommend one of:

PASS

All mandatory Phase 4 criteria are satisfied.

PASS WITH RESIDUAL CONCERNS

All mandatory criteria are satisfied, but separately bounded residual matters remain.

RETURN FOR CORRECTION

One or more criteria fail and corrective work is possible within the existing authority.

BLOCKED

A required change exceeds the authorised scope or triggers a stop condition.

The report SHALL explicitly identify whether RC-I11-2 is eligible for closure.

14. Phase 5 Boundary

Phase 4 does not establish complete WS-1 acceptance.

Phase 5 remains responsible for:

SP-15 entry-point parity.
Wider regression.
Remaining provenance and replay validation.
Freeze and preservation requirements.
Final System Probe realisation assessment.

Phase 4 evidence may contribute to R4 runtime realisation.

R5 end-user realisation remains subject to the full accepted entry-point and presentation requirements.

15. Final Authority Direction

The Authority directs Zed to proceed with Phase 4 under the existing bounded implementation authority.

The Executor SHALL:

Execute the System Probe operations through canonical Chord execution.
Complete the specified acceptance tests.
Produce explicit governance refusal and process-non-start evidence.
Assess RC-I11-2 against RC2-01..RC2-10.
Preserve existing authority and freeze boundaries.
Return the Phase 4 evidence package for Authority acceptance.

No new execution architecture is authorised.

No additional certified-surface permission is granted.

No standing pause is lifted.

Final WS-1 acceptance remains reserved.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-PROCEED-01
Disposition: PHASE 4 AUTHORISED UPON ISSUE
Scope: CANONICAL SYSTEM PROBE EXECUTION AND RC-I11-2 VALIDATION
Additional implementation authority: NONE

End of Commission.
