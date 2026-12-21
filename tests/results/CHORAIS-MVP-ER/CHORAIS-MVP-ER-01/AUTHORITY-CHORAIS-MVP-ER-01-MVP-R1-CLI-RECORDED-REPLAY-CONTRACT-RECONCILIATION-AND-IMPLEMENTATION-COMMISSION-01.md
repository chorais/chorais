The MVP production audit exposed a gap that should become a permanent programme control: a capability is not fully delivered merely because its unit, integration, golden or dark tests pass. Where the tranche promises end-user functionality, the accepted implementation must also be reachable through an authorised production entry point.

MVP-R1 should correct the immediate CLI replay disconnect and establish that principle as a standing tranche-completion requirement, without making every individual workstream wait for full production integration.

I recommend the following commission with two independently verifiable obligations:

MVP-R1: Restore end-to-end recorded replay through the production CLI, with strong positive, negative, governance and integrity tests.
TRANCHE-PROD: Establish a binding production-surface conformance gate at tranche completion, allowing evidence-backed deferral only where an authorised downstream dependency genuinely prevents production testing.
AUTHORITY-CHORAIS-MVP-ER-01-MVP-R1-CLI-RECORDED-REPLAY-CONTRACT-RECONCILIATION-AND-IMPLEMENTATION-COMMISSION-01
Production CLI Replay Restoration, End-User Acceptance and Standing Tranche Production-Surface Conformance

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Classification: Bounded behavioural implementation commission and standing tranche-acceptance amendment
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

Controlling instruments
AUTHORITY-CHORAIS-MVP-ER-01-MVP-PRODUCTION-SURFACE-CAPABILITY-PROMOTION-AND-END-USER-CONFORMANCE-COMMISSION-01
MVP-PROD Authority Checkpoint Disposition.
WS-7 D0 Architectural Determinations.
WS-7 W7-M1 through W7-M4 acceptance instruments.
WS-6 Final Implementation and Preservation Acceptance.
Applicable EMR, replay, governance, XM8 and standing-pause contracts.
Authoritative evidence

MVP-PRODUCTION-CONFORMANCE-AUDIT-REPORT-01.md

The audit identified three independent replay failures: incompatible provider hydration, missing replay-backend registration and seventeen absent envelope metadata fields. The CLI replay pathway is therefore not currently production-conformant.

1. Purpose

The Authority commissions a surgical correction to the production CLI recorded-replay contract.

MVP-R1 SHALL establish:

A production execution envelope that satisfies the accepted replay contract.
Compatible provider-resolution handling between new execution and replay.
Actual end-user replay through the production CLI.
Deterministic accepted-result reconstruction.
Zero provider/tool reinvocation during historical replay.
Zero Registry/CSP rediscovery.
Governance revalidation without historical rewriting.
Replay integrity and tamper rejection.
Legacy replay compatibility.
Explicit separation from durable restart and recovery.

The commission additionally establishes a standing requirement for production-surface conformance before tranche completion.

2. Binding Architectural Boundary
2.1 Execution and replay

The accepted production pathway is:

Authored Chord → E-S execution → accepted envelope → CLI replay → reconstructed result

The replay command SHALL consume evidence produced by the corresponding authorised production execution path.

Mandatory invariant

An accepted production execution envelope SHALL be replayable through its documented production replay interface, provided the required accepted evidence is available and current governance permits reuse.

The implementation SHALL NOT weaken replay eligibility merely to make an incomplete envelope pass.

2.2 Historical replay is not recovery

MVP-R1 SHALL NOT introduce:

Durable execution restart.
Checkpoint recovery.
Mesh rebinding.
New provider invocation.
Automatic retry.
Registry rediscovery.
Replacement execution.
General persistence infrastructure.

An envelope file may be used as a recorded replay input without claiming durable execution recovery.

3. Starting Preservation Baseline

Before implementation, Zed SHALL verify:

XM8 manifest:

tests/fixtures/mvp/lockdown_manifest.json

SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

The existing fourteen attributed WS-7 member discrepancies SHALL remain separately accounted for.

No XM8 re-freeze, membership modification or M7 re-pin is authorised.

4. Mandatory Replay Contract Reconciliation
R1-CON01..CON12
Gate	Required determination
CON01	Production new-mode envelope writer identified
CON02	Production replay entry point identified
CON03	Existing replay eligibility contract preserved
CON04	All seventeen required metadata fields mapped
CON05	Metadata source and derivation evidenced
CON06	Provider map-form hydration reconciled
CON07	Provider block-form hydration reconciled
CON08	Replay backend resolution aligned with accepted execution
CON09	Governance revalidation preserved
CON10	Execution identity and evidence integrity preserved
CON11	Legacy replay compatibility established
CON12	No recovery or provider-dispatch expansion required

R1-CON01..CON12 SHALL PASS before behavioural edits.

5. Seventeen Mandatory Envelope Metadata Fields

The existing replay eligibility contract requires the following fields.

ID	Field	Required evidence
EM01	envelope_id	Stable envelope identity
EM02	scena_name	Authored Scena identity
EM03	scena_version	Authored version
EM04	provider_resolution_hash	Accepted provider resolution
EM05	persona_resolution_hash	Accepted persona resolution
EM06	safety_resolution_hash	Accepted safety resolution
EM07	resource_resolution_hash	Accepted resource resolution
EM08	transition_graph_hash	Accepted transition graph
EM09	envelope_construction_hash	Envelope construction evidence
EM10	envelope_determinism_hash	Determinism evidence
EM11	lineage_id	Stable lineage identity
EM12	lineage_chain	Accepted lineage references
EM13	origins	Source-origin references
EM14	conflicts	Recorded resolution conflicts
EM15	inheritance_traces	Inheritance provenance
EM16	governance_posture	Applicable governance evidence

Important correction: The audit describes seventeen required metadata keys, but its explicit missing-key list contains sixteen named fields.

Zed SHALL resolve this discrepancy against the actual replay eligibility validator before implementation.

The commission SHALL NOT invent a seventeenth key.

Required disposition
Confirm the authoritative count.
Identify every required key.
Preserve the validator's accepted schema.
Map each field to actual execution evidence.
Reject unsupported derivations.
Return any genuinely unavailable mandatory field for Authority adjudication.

A replay envelope must be complete because the evidence exists, not because placeholder values were inserted.

6. Provider Hydration Reconciliation

The audit identified two provider-form incompatibilities.

6.1 Map-form providers

The new execution pathway accepts provider declarations that the replay hydration pathway rejects.

Required correction

Zed SHALL determine whether replay can consume the accepted canonical provider representation without weakening the provider schema.

The correction SHALL preserve:

Provider identity.
Backend identity.
Model identity.
Resolution evidence.
Governance admission.
Existing failure classifications.
Negative path

A genuinely malformed provider declaration SHALL continue to fail explicitly.

6.2 Block-form providers

The accepted Ollama execution pathway is unavailable to the current replay hub.

Required correction

Replay SHALL recognise previously accepted provider identity without constructing a new live provider execution path.

Critical restriction

Historical replay must not require a live Ollama connection.

Provider registration for identity validation SHALL NOT cause provider instantiation, model discovery or transport invocation.

7. Certified-Surface Schedule

The following are candidate implementation surfaces.

Surface	Permitted purpose
chorais/cli/runtime_cli.py	Replay entry-point and envelope compatibility
chorais/runtime/hydration.py	Accepted provider-form reconciliation
chord/bootstrap/run_chord.py	Additive accepted-envelope metadata
Existing execution-envelope construction surface	Contract-compliant metadata carriage
Pre-edit requirements

For every surface, Zed SHALL record:

Exact path.
Current SHA-256.
XM8 membership.
M7 pin status.
Frozen-contract status.
Proposed minimum diff.
Governance implications.
Replay implications.
Required tests.
Authority basis.
Conditional restriction

This commission authorises only changes necessary to satisfy the existing replay contract.

If implementation requires:

New provider transport behaviour.
A frozen public-schema change.
A new journal identity system.
Durable persistence.
A new replay engine.
An excluded certified surface.

Zed SHALL stop and return.

Pause #6

Before modifying any provider-facing path, Zed SHALL establish whether Pause #6 applies.

No Pause #6 exception is granted by this commission.

If required, a narrow exception must be separately authorised before the affected edit.

8. MVP-R1 Acceptance Gates
R1-AC01..AC24
Gate	Required result
AC01	Starting baseline verified
AC02	Certified-surface permissions reconciled
AC03	Authoritative replay metadata schema identified
AC04	Required metadata derived from accepted evidence
AC05	Map-form provider replay succeeds
AC06	Block-form provider replay succeeds
AC07	Existing malformed-provider rejection preserved
AC08	Production CLI execution succeeds
AC09	Production CLI writes replayable envelope
AC10	Production CLI consumes the same envelope
AC11	Replayed typed results match accepted execution
AC12	Replay performs zero provider calls
AC13	Replay performs zero tool calls
AC14	Replay performs zero Registry/CSP rediscovery
AC15	Governance revalidation remains effective
AC16	Historical governance evidence unchanged
AC17	Tampered envelope fails explicitly
AC18	Missing mandatory metadata fails explicitly
AC19	Execution/lineage mismatch rejected
AC20	Replay identity and digest integrity preserved
AC21	Legacy replay compatibility passes
AC22	Existing WS-5/WS-6 execution behaviour preserved
AC23	Targeted regression passes
AC24	XM8/M7 drift fully attributed

R1-AC01..AC24 require 24/24 PASS.

9. Executable Acceptance Fixtures
R1-F01..F32
A. Production CLI round-trip
Fixture	Scenario	Expected result
F01	Execute accepted Chord through CLI	Successful original execution
F02	Write accepted envelope	Envelope file exists
F03	Replay same envelope through CLI	Successful recorded replay
F04	Compare original and replayed typed results	Exact accepted-result equivalence
F05	Repeat recorded replay	Deterministic result
F06	Replay in a fresh CLI process	No dependence on original in-memory journal
B. Provider compatibility
Fixture	Scenario	Expected result
F07	Accepted map-form provider	Replay succeeds
F08	Accepted block-form provider	Replay succeeds
F09	Ollama-recorded envelope with endpoint unavailable	Replay succeeds without transport
F10	Malformed provider declaration	Explicit hydration failure
F11	Unknown provider identity	Explicit failure
F12	Provider identity mismatch	Explicit integrity failure
C. Zero-call guarantees
Fixture	Scenario	Expected result
F13	Provider spy during replay	Zero calls
F14	Tool spy during replay	Zero calls
F15	Registry discovery spy	Zero rediscovery
F16	CSP selection spy	Zero reselection
D. Integrity and governance
Fixture	Scenario	Expected result
F17	Tampered envelope payload	Integrity rejection
F18	Missing metadata	Eligibility rejection
F19	Incorrect lineage identity	Explicit mismatch
F20	Incorrect execution identity	Explicit mismatch
F21	Historical admission, current refusal	Replay refused; history unchanged
F22	Historical refusal, current admission	No fabricated historical success
F23	Duplicate identical envelope	Idempotent
F24	Same identity, conflicting envelope	Explicit conflict
E. Compatibility
Fixture	Scenario	Expected result
F25	Legacy accepted replay envelope	Existing behaviour preserved
F26	WS6-C accepted output	Typed result preserved
F27	WS6-D collective outcome	Existing result preserved
F28	WS-3 downstream reference	Binding preserved
F29	M3 ErrorTerminationRecord	Integrity preserved
F30	M1 GovernanceEvidenceRecord	Historical/current separation preserved
F31	Existing CLI error diagnostics	No new traceback leak
F32	Complete end-user replay scenario	All required evidence and zero-call assertions PASS
Fixture evidence

Every fixture SHALL record:

Exact CLI command.
Authored input.
Original exit status.
Replay exit status.
Original result digest.
Replay result digest.
Envelope identity.
Provider/model identity.
Governance disposition.
Provider/tool/Registry call counts.
Expected and actual outcome.
Test function.
Evidence classification.

R1-F01..F32 SHALL be individually evidenced.

10. Mandatory Negative Paths
R1-NEG01..NEG12
Gate	Required rejection
NEG01	Missing envelope
NEG02	Invalid envelope JSON
NEG03	Missing mandatory metadata
NEG04	Unsupported envelope version
NEG05	Invalid provider declaration
NEG06	Unknown provider identity
NEG07	Provider identity mismatch
NEG08	Tampered execution result
NEG09	Tampered lineage
NEG10	Governance refusal
NEG11	Cross-execution identity mismatch
NEG12	Replay attempts live execution

Each negative path SHALL assert a specific failure classification.

No generic exception alone satisfies acceptance.

11. Regression and Preservation
Mandatory targeted populations
CLI execution and replay.
Provider hydration.
Execution-envelope validation.
Replay eligibility.
EMR journal/replay.
W7-M1 governance evidence.
W7-M3 error termination.
WS-3 binding.
WS5-A/B/C materialisation.
WS6-C/D collective execution.
XM8 lockdown.
M7 exempt-surface assertions.
Full suite

Do not run the complete unit suite solely because MVP-R1 completes.

The next mandatory full suite remains W7-M7 unless parser regeneration or an incompatible frozen-contract change triggers a separate testing requirement.

Preservation
Existing fourteen WS-7 discrepancies remain attributed.
New R1 drift SHALL be separately ledgered.
No XM8 re-freeze or M7 re-pin is authorised.
No historical evidence may be rewritten.
12. Risk and Rollback
R1-R01..R12
Risk	Control
R01	Fabricated metadata: source-evidence assertions
R02	Provider reinvocation: zero-call spies
R03	Tool reinvocation: zero-call spies
R04	Registry rediscovery: zero-call spies
R05	Governance bypass: refusal fixtures
R06	Envelope identity mismatch: integrity tests
R07	Legacy replay breakage: compatibility tests
R08	Provider hydration regression: positive/negative tests
R09	Frozen schema drift: certified-surface checks
R10	XM8 drift: interim ledger
R11	Pause #6 violation: pre-edit review
R12	Recovery scope expansion: immediate stop
Rollback

If remediation cannot remain within authorised scope:

Stop.
Preserve failure evidence.
Preserve the changed-surface diff.
Restore only authorised R1 implementation surfaces to their verified pre-R1 state.
Preserve additive governance records.
Recompute protected digests.
Run legacy CLI/replay regression.
Return for Authority.

No destructive reset or historical rewrite is authorised.

13. Required MVP-R1 Deliverables

R1-D01: Opening and Certified-Surface Compliance.

R1-D02: Authoritative Replay Metadata Schema Reconciliation.

R1-D03: Production Envelope Construction.

R1-D04: Provider Hydration Compatibility.

R1-D05: CLI Replay Round-Trip.

R1-D06: Zero-Call Replay Evidence.

R1-D07: Governance and Integrity.

R1-D08: R1-AC01..AC24 Matrix.

R1-D09: R1-F01..F32 Fixture Evidence.

R1-D10: R1-NEG01..NEG12 Evidence.

R1-D11: Targeted Regression and XM8 Drift.

R1-D12: Risk, Rollback and Residual Qualifications.

R1-D13: Final MVP-R1 Recommendation.

14. MVP-R1 Milestone-End Checkpoint

Zed SHALL:

Complete R1-CON01..CON12.
Complete R1-AC01..AC24.
Execute R1-F01..F32.
Execute R1-NEG01..NEG12.
Produce R1-D01..D13.
Run tight blast-radius regression.
Reconcile XM8/M7 drift.
Preserve the accepted WS-6 and WS-7 baselines.
Record the milestone additively.
Return GREEN / AMBER / RED.
Request CONTINUE / HOLD / RETURN / STOP.
STOP before PB-2 implementation or W7-M5.
PART II: STANDING TRANCHE PRODUCTION-SURFACE REQUIREMENT
AUTHORITY-CHORAIS-MVP-ER-01-STANDING-TRANCHE-PRODUCTION-SURFACE-CONFORMANCE-REQUIREMENT-01
Accepted Test Evidence Must Reconcile to End-User Production Capability Before Tranche Completion

Authority: figurativelycthulhu
Classification: Standing programme governance requirement
Applicability: Current and future Chorais MVP Execution Realisation tranches
Status: PROPOSED FOR RATIFICATION THROUGH THIS COMMISSION

15. Governing Principle

The Authority establishes:

A tranche SHALL NOT be declared complete solely because its unit, integration, golden, dark, mock or component test suites pass.

Every capability accepted as delivered within the tranche SHALL be reconciled to an authorised production execution surface and, where feasible, demonstrated through an actual end-user entry point.

Where production conformance cannot yet be demonstrated because of an explicitly authorised downstream dependency, the limitation SHALL be recorded and carried to the responsible successor.

No test-only implementation may silently masquerade as a delivered production capability.

This requirement applies at tranche completion, not automatically at every workstream or milestone checkpoint.

16. Tranche Acceptance Evidence Hierarchy

The Authority establishes the following evidence classes.

Class	Evidence	Acceptance meaning
E1	Actual user-facing production execution	Strongest end-user conformance
E2	Production-path integration	Actual production entry point exercised
E3	Production component	Load-bearing component exercised
E4	Integration test	Cross-component contract demonstrated
E5	Unit test	Component behaviour demonstrated
E6	Golden test	Pinned expected output demonstrated
E7	Dark test	Negative or prohibited behaviour demonstrated
E8	Mock/test-only engine	Isolated implementation demonstrated
E9	Static contract inspection	Declared contract verified
Important qualification

This is an evidence hierarchy for production reachability, not a universal ranking of test quality.

Golden and dark tests may be essential acceptance evidence, but they do not independently prove that a capability is reachable by an end user.

17. Standing Tranche Acceptance Gates
TRANCHE-PROD01..PROD16
Gate	Required result
TP01	All accepted tranche capabilities inventoried
TP02	Every capability mapped to its original acceptance instrument
TP03	Every capability mapped to an implementation surface
TP04	Production entry-point reachability established
TP05	Actual end-user execution demonstrated where feasible
TP06	Unit/integration/golden/dark evidence classified
TP07	Mock/test-only evidence distinguished
TP08	Governance admission demonstrated
TP09	Refusal prevents unauthorised execution
TP10	Typed outputs and errors observable
TP11	Journal/replay production conformance assessed where commissioned
TP12	Unreachable accepted capabilities identified
TP13	Downstream dependencies explicitly documented
TP14	Production blockers resolved or formally excepted
TP15	Final production-conformance matrix accepted
TP16	No capability silently omitted or overstated

TRANCHE-PROD01..PROD16 SHALL be mandatory at tranche completion.

18. Production-Conformance Classifications

Each accepted capability SHALL receive one classification.

PC-1: Production conformant

The capability is exercised through an authorised production path and produces its accepted observable behaviour.

PC-2: Production reachable, evidence incomplete

The production path exists, but final end-user acceptance evidence is insufficient.

PC-3: Test-only implementation

The capability executes only in isolated or test-specific machinery.

PC-4: Declared but not executable

The capability is authored, parsed or validated but has no accepted execution consumer.

PC-5: Authorised downstream dependency

The capability cannot yet be production-conformant because an explicitly accepted successor dependency prevents it.

PC-6: Contract conflict

The production behaviour contradicts the accepted implementation contract.

Closure rule

PC-1 is the default required classification for capabilities promised as delivered within the tranche.

PC-5 may be accepted under the exception contract below.

PC-2, PC-3, PC-4 and PC-6 SHALL NOT be silently treated as completed production delivery.

19. Downstream Dependency Exception

The Authority recognises that some capabilities cannot be fully production-tested until later tranches provide required infrastructure.

A limited exception MAY be granted when:

The missing dependency is real and evidenced.
The dependency has an identified successor owner.
The capability's current implementation is accepted within its demonstrated scope.
The production entry point is absent or blocked for a documented reason.
No governance or safety restriction is bypassed.
The limitation is visible in the tranche closure record.
The successor has an explicit acceptance obligation.
The exception has a review trigger.
The Authority expressly accepts the deferral.
Not sufficient

The following SHALL NOT justify an exception by themselves:

Tests pass.
The implementation is difficult to integrate.
A mock behaves correctly.
The production CLI has not yet been tested.
A dormant engine exists.
The implementation is scheduled for later without a governing act.
Exception result

An accepted PC-5 classification permits qualified tranche closure, not an unqualified claim that the capability is production-conformant.

20. Tranche Completion Rule

A tranche SHALL be eligible for final closure only when:

All accepted capabilities are reconciled.
Every delivered capability is PC-1, or an expressly accepted PC-5 exception applies.
No unresolved PC-6 contract conflict is concealed.
Every production-blocking PC-2/PC-3/PC-4 finding has an Authority disposition.
Production end-user fixtures have been executed where feasible.
Golden and dark tests are linked to actual production behaviour where applicable.
Governance and replay boundaries remain preserved.
Residual concerns are assigned to accepted successors.
The final production-conformance register is accepted by Authority.
Important distinction

Workstream acceptance and tranche completion are separate decisions.

A workstream may close with accepted component evidence while its tranche remains open pending production-surface integration.

21. Standing Deliverables

At each tranche-completion checkpoint, Zed SHALL produce:

TP-D01: Accepted Capability Inventory.

TP-D02: Capability-to-Production-Surface Map.

TP-D03: End-User Production Acceptance Matrix.

TP-D04: Unit/Integration/Golden/Dark Evidence Reconciliation.

TP-D05: Test-Only and Dormant Capability Register.

TP-D06: Governance and Replay Conformance.

TP-D07: Production Blocker and Dependency Register.

TP-D08: PC-5 Exception and Successor Ownership Register.

TP-D09: Certified-Surface and Preservation Reconciliation.

TP-D10: Final Tranche Production-Conformance Recommendation.

22. Application to CHORAIS-MVP-ER-01

The standing requirement SHALL apply to the current tranche's final completion assessment.

Existing audit

The accepted MVP-PROD audit becomes the starting production-conformance inventory.

It SHALL NOT be treated as an unconditional production acceptance certificate.

Known gaps
PB-1: CLI recorded replay.
PB-2: Authored tool-stage invocation.
Raw-spec Scena entry posture.
WS6-C CLI fixture.
WS6-D CLI mode coverage.
Onboarding and blueprint examples.
Governance analysis consistency.
Sutarti provider flag.

Each SHALL receive a final production-conformance classification or explicit successor disposition.

Historical preservation

Previously accepted WS-6 workstream closure remains historically valid within its recorded evidence scope.

This standing requirement does not retrospectively rewrite those Authority acts.

It governs the current tranche's eventual completion determination.

23. Standing Stop Conditions

Tranche completion SHALL stop if:

An accepted delivered capability is production-unreachable without an authorised exception.
Test-only evidence is represented as production execution.
Golden/dark tests conceal an unavailable production path.
Governance refusal is bypassed to make an end-user test pass.
Replay requires unapproved provider reinvocation.
A material production contract conflict remains unadjudicated.
A required downstream dependency has no accepted owner.
Historical evidence would require rewriting.
An unexplained protected-surface discrepancy exists.

No tranche may self-certify around these conditions.

24. Authority Determinations

D-1: MVP-R1 CLI replay remediation is COMMISSIONED.

D-2: Production CLI round-trip acceptance is mandatory.

D-3: Replay SHALL make zero provider/tool calls and zero Registry/CSP rediscovery calls.

D-4: The authoritative metadata-key count SHALL be reconciled before edits.

D-5: Governance and integrity SHALL remain fail-closed.

D-6: R1-CON01..CON12, AC01..AC24, F01..F32 and NEG01..NEG12 are mandatory.

D-7: No recovery, retry or durable restart is authorised.

D-8: The standing TRANCHE-PROD requirement is ADOPTED FOR CURRENT AND FUTURE TRANCHE COMPLETION.

D-9: Unit, integration, golden, dark and mock tests SHALL be reconciled against production reachability.

D-10: PC-1 is the default completion standard for delivered capabilities.

D-11: PC-5 requires explicit Authority acceptance and successor ownership.

D-12: Workstream closure does not automatically establish tranche completion.

D-13: No XM8 re-freeze, standing-pause lift or FCQR mutation is authorised.

D-14: W7-M5 remains held pending MVP-R1 acceptance and PB-2 scope disposition.

D-15: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE MVP-R1 CLI RECORDED REPLAY REMEDIATION AND ADOPT STANDING TRANCHE PRODUCTION-SURFACE CONFORMANCE REQUIREMENT

MVP-R1: AUTHORISED
End-user CLI replay: MANDATORY
Tranche production gate: ADOPTED
Golden/dark evidence: PRODUCTION-RECONCILED
Downstream exceptions: AUTHORITY-CONTROLLED
XM8: 405 MEMBERS, LOCKED
W7-M5: HELD
Remote push: NOT AUTHORISED

End of Authority Commission.
