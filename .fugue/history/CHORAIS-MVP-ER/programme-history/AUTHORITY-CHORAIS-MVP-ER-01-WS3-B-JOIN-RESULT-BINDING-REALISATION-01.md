# AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01

*Recorded verbatim from Authority transmittal. Historical evidence; not retrospectively rewritten.*

---

AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01
Authority Implementation Commission: Participant Results, Join-Selected Bindings and Downstream Value Consumption

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS3-B, Participant and Join-Result Binding
Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
Classification: Bounded implementation and conformance commission
Status: DRAFT FOR ISSUE
Implementation authority: Effective upon formal issue and opening-gate satisfaction

1. Purpose

The Authority commissions WS3-B to resolve C-8b.

The objective is:

Chord-authored downstream stages SHALL be able to consume the actual eligible results of completed parallel and aggregate joins through the accepted WS3-A binding contract.

WS3-B SHALL:

Expose participant-qualified outputs.
Expose join-selected results.
Preserve participant identity.
Prevent failed, refused, abandoned or late participants from becoming successful result values.
Support downstream tool consumption.
Preserve governance, provenance and replay.
Resolve the stage-identity ergonomics concern RC-WS3A-1.
Demonstrate real consumption through System Probe.

The design package specifies that join eligibility must derive from join_evidence, not from unrestricted scanning of runtime output storage.

2. Binding Architectural Decisions
B-1: One binding model

WS3-B SHALL consume the five-root model established by WS3-A.

It SHALL NOT introduce another resolver.

B-2: Join-selected eligibility

The joins. root SHALL expose only results eligible under the completed join decision.

Failed, refused, abandoned and late participants may appear in attribution evidence but SHALL NOT silently become selected values.

B-3: Participant identity

Author-facing participant identities SHALL use understandable Chord identities.

Internal runtime keys such as stage:A and tool:echo#0 SHALL remain implementation details.

B-4: Aggregate-body boundary

The Authority adopts the preferred Alternative 2:

Parallel participants → join result → subsequent tool stage.

WS3-B SHALL not introduce direct tool invocation inside aggregate bodies.

Existing explicit refusal of unsupported aggregate-body invocations remains binding.

B-5: No new language syntax

WS3-B SHALL use existing qualified reference syntax.

No grammar, parser, AST or EffectiveIR schema change is authorised.

3. Required Result Model

The Executor SHALL define and implement mappings for:

Reference category	Meaning
stages.<id>	Completed stage output
joins.<id>.winner	Winning eligible participant, where defined
joins.<id>.selected	Selected eligible result population
joins.<id>.participants.<key>	Eligible participant-qualified result
joins.<id>.evidence	Attributable join decision metadata, subject to governance

These are logical author-facing paths.

The Executor SHALL validate the exact field vocabulary against D5 before implementation.

No arbitrary runtime-state object may be exposed merely because it is present internally.

4. Mandatory Opening Gate

Before implementation, Zed SHALL:

Confirm WS3-A's accepted implementation baseline.
Verify the WS3-A fixture-completion condition.
Consume the MVP residual-concern register.
Reconcile the interim XM8 ledger.
Inspect existing join-result and stage-output storage.
Verify the actual join_evidence contract.
Identify permitted implementation surfaces.
Verify all thirteen standing pauses.
Run Chord sanity and relevant regression baselines.
Confirm no implementation requires an excluded surface.

Gate WS3-B0: Opening scope and dependencies accepted.

If WS3-A fixture completion remains outstanding, only read-only WS3-B preparation may proceed.

5. Implementation Scope
5.1 Join-result binding

Implement the joins. root using existing runtime join evidence.

5.2 Participant-qualified results

Expose selected participant outputs through stable, qualified author-facing identities.

5.3 Stage identity mapping

Resolve RC-WS3A-1 by mapping Chord-authored stage identities to existing runtime plan identities.

No silent fallback to arbitrary plan IDs is permitted.

5.4 Downstream tool consumption

A subsequent Chord tool stage SHALL consume an eligible join result through the existing WS3-A reference resolver.

5.5 Provenance

Record:

Join identity.
Strategy.
Participant identity.
Selection status.
Producing invocation.
Consuming stage.
Binding path.
Resolved type.
Governance outcome.

5.6 Replay

Equivalent join evidence SHALL produce equivalent eligible binding populations and stable identity attribution.

6. C-8b Acceptance Test Matrix
ID	Scenario	Required outcome
C8B-01	One participant output	Addressable
C8B-02	Two participants	Distinct identities preserved
C8B-03	ANY join	Only eligible selected result exposed
C8B-04	QUORUM join	Selected result population accessible
C8B-05	Failed participant	Not treated as success
C8B-06	Late participant	Cannot alter completed bindings
C8B-07	Missing participant result	Explicit failure or defined absence
C8B-08	Join result passed to tool	Actual value consumed
C8B-09	Chord-source execution	Complete source-to-runtime evidence
C8B-10	Governance	Result access restrictions preserved
C8B-11	Same field from two participants	No silent collision
C8B-12	Replay	Selected population reproducible
Gate WS3-B1

All C8B-01..12 must pass within their accepted contracts.

7. System Probe End-to-End Tests

Use three existing delayed_echo participants:

Participant	Delay
A	0.6 seconds
B	0.2 seconds
C	0.4 seconds
SP-B1: ALL

All eligible results become available.

SP-B2: ANY

The selected successful result is available.

SP-B3: QUORUM(2)

Two eligible results are available.

SP-B4: Late-result exclusion

A late or abandoned participant cannot modify the completed binding population.

SP-B5: Join-to-tool hand-off

Pass a selected participant identifier to greet.

Pass: The independent shell subprocess receives the actual selected identifier.

Gate WS3-B2

SP-B1..SP-B5 must demonstrate real execution through Chord and the canonical System Probe pathway.

Direct coordinator tests are insufficient.

8. Negative-Path Tests
ID	Scenario	Required behaviour
NB-01	Unknown join ID	Explicit failure
NB-02	Unknown participant	Explicit failure
NB-03	Failed participant value requested	Refusal or defined absence
NB-04	Abandoned participant requested	No selected-value exposure
NB-05	Late result requested	No post-join mutation
NB-06	Ambiguous unqualified result	Explicit failure
NB-07	Reserved runtime key requested	Access refused
NB-08	Missing governance context	Fail closed
NB-09	Aggregate body contains tool invocation	Existing loud refusal preserved
NB-10	Join result unavailable before completion	Explicit failure

9. User-Facing Authoring Tests

Zed SHALL provide complete Chord examples demonstrating:

Named stage output consumption.
ANY winner consumption.
QUORUM selected-result consumption.
Participant-qualified value access.
Missing participant diagnostics.

Each example SHALL explain:

What the reference means.
Which participant produced it.
Why it is eligible.
When it becomes available.
How to inspect its provenance.

The author must not need to understand internal runtime keys.

Gate WS3-B3

The examples must be understandable and structurally valid.

10. Fixture Corpus

Add or reuse fixtures under the established runtime fixture hierarchy.

At minimum:

Stage-output reference.
ANY winner reference.
QUORUM selected results.
Participant-qualified reference.
Join-to-tool hand-off.
Missing participant negative case.

Run:

chord-sanity-all


And verify the canonical underlying sanity invocation.

No fixture may be silently excluded or weakened.

11. Governance and Replay

WS3-B SHALL preserve MVP-GOV1-01 enforcement.

The Executor SHALL ensure:

Binding-source eligibility is checked before value return.
Reserved runtime keys remain inaccessible.
Failed and refused participant values are not exposed as successful outputs.
Governance decisions are attributable.
Join evidence and binding provenance remain correlated.
Replay does not introduce a different selected-result population.
Gate WS3-B4

Governance and replay integrity demonstrated.

12. XM8 Preservation

WS3-B remains subject to the interim XM8 deferral.

Before modifying a pinned surface:

Record its current digest.
Identify the authorising commission.
Add or extend its interim ledger row.
Record the intended modification.
Preserve the original manifest.

At each implementation gate:

Run XM8 lockdown.
Recompute all affected digests.
Reconcile failures by exact path and digest.
Stop on unexplained drift.

No manifest re-freeze is authorised.

13. Explicit Exclusions

WS3-B SHALL NOT:

Modify grammar or parser.
Introduce new interpolation syntax.
Introduce another binding resolver.
Change join strategies.
Change coordinator selection semantics.
Expose raw runtime-state dictionaries.
Expose failed or late results as selected values.
Introduce aggregate-body tool execution.
Modify System Probe.
Implement persistent memory.
Implement new interpolators.
Activate persona or cluster execution.
Execute XM8 re-freeze.
Push commits remotely.

14. Stop Conditions

The Executor SHALL stop if:

The join evidence cannot establish eligible results.
The result mapping requires coordinator semantic changes.
A new reference syntax is required.
Internal runtime keys cannot be mapped without ambiguity.
Governance cannot be enforced before value access.
Failed or late results leak into selected bindings.
An excluded surface requires modification.
System Probe requires an extension.
Unexplained XM8 drift appears.
Existing WS3-A reference semantics regress.
A standing pause prohibits the work.

15. Required Deliverables

D1: Opening Baseline and Dependency Record.

D2: Join-Result Binding Implementation Report.

D3: Participant Identity Mapping Report.

D4: C8B-01..12 Acceptance Matrix.

D5: SP-B1..SP-B5 End-to-End Evidence.

D6: Negative-Path and Governance Report.

D7: Authoring Examples and Chord Fixtures.

D8: Provenance and Replay Report.

D9: Regression and Interim XM8 Ledger.

D10: Residual Concerns Update.

D11: Authority Completion Recommendation.

16. Acceptance Gates
Gate	Requirement
WS3-B0	Opening dependencies satisfied
WS3-B1	C8B-01..12 passing
WS3-B2	SP-B1..SP-B5 passing
WS3-B3	User-facing authoring and fixtures
WS3-B4	Governance and replay
WS3-B5	Stage identity mapping
WS3-B6	No selected-result leakage
WS3-B7	WS3-A compatibility
WS3-B8	Regression and XM8 reconciliation

All gates are mandatory.

17. Completion Determination

Zed SHALL recommend:

PASS
PASS WITH RESIDUAL CONCERNS
RETURN FOR CORRECTION
BLOCKED

The report SHALL identify:

C-8b closure eligibility.
RC-WS3A-1 disposition.
Binding and participant identity status.
Governance and replay status.
Fixture-corpus status.
Interim XM8 status.
Remaining WS3-C/WS3-D dependencies.

The Executor SHALL NOT self-close C-8b or WS3-B.

18. Final Authority Direction

The Authority commissions bounded WS3-B implementation.

The intended outcome is:

CHORD CAN ADDRESS JOIN-SELECTED PARTICIPANT RESULTS.

DOWNSTREAM TOOLS CONSUME ACTUAL ELIGIBLE VALUES.

FAILED, REFUSED AND LATE PARTICIPANTS CANNOT SILENTLY LEAK INTO SELECTED RESULTS.

SYSTEM PROBE PROVIDES END-TO-END EXECUTION EVIDENCE.

NO COMPETING BINDING OR GOVERNANCE SYSTEM IS INTRODUCED.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01
Classification: BOUNDED IMPLEMENTATION
C-8b: MANDATORY
System Probe: EXISTING OPERATIONS ONLY
XM8: INTERIM LEDGER, RE-FREEZE DEFERRED
WS3-C/D: NOT OPENED
WS-5: NOT OPENED

End of Commission.
