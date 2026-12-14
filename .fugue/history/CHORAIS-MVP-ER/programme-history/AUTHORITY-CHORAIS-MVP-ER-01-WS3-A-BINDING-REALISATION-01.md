# AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01

Recorded verbatim from the Authority instrument of 14 December 2026. Append-only programme-history record; no alteration to prior accepted evidence.

Provenance and instrument relationship (Executor note, not part of the instrument): this commission is the operative Stage-1 WS-3 implementation instrument. It carries the same Stage-1 scope as the earlier-issued `AUTHORITY-CHORAIS-MVP-ER-01-WS3A-REFERENCE-RESOLUTION-IMPLEMENTATION-01.md` (same directory) and governs where the two overlap; the earlier instrument remains on record as issued, and the MVP-GOV1-01 determination it incorporated (`MVP-GOV1-01-RESOLUTION-LOCUS-DETERMINATION-AND-DESIGNATION-01.md`) carries forward unchanged. The Authority attached one pre-issue governance safeguard (reproduced after the instrument text below); its verification outcome is recorded in the opening record, not by altering this instrument.

---

AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
Authority Implementation Commission
Canonical Reference Resolution, Invocation Bindings and Data-Flow Integrity

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-3A, Binding and Reference Resolution
Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
Classification: Bounded implementation and conformance commission
Status: DRAFT FOR AUTHORITY ISSUE
Implementation authority: Effective upon formal issue, subject to opening gates

1. Purpose

The Authority commissions the first implementation stage of WS-3.

WS3-A SHALL establish one canonical reference-resolution pathway connecting Chord-authored values to existing Chorais runtime binding consumers.

The implementation SHALL:

Resolve C-8a.
Activate the existing invocation-binding channel.
Preserve authored literal values.
Prevent unresolved references from silently reaching tools.
Support qualified, understandable reference identities.
Preserve typed values.
Produce binding provenance.
Preserve governance and replay.
Demonstrate actual consumption through System Probe.
Establish a reusable binding foundation for WS3-B, WS3-C, WS3-D and WS-5.

Primary acceptance statement:

A Chord-authored reference SHALL resolve to its intended runtime value, or fail explicitly before the dependent operation executes.

2. Authority Decisions

The following decisions are adopted for WS3-A implementation.

AD-1: Canonical Qualified Reference Vocabulary

The Authority adopts five author-facing roots:

Root	Purpose
inputs.	Composition inputs
stages.	Outputs of completed stages
joins.	Eligible results of completed joins
memory.	Governed memory values
error.	Attributable error information

These are logical reference namespaces.

They SHALL map onto existing runtime structures rather than create competing runtime-state objects.

Important: This does not introduce execution-memory namespaces or amend PF-MEM-002.

WS3-A implementation boundary

WS3-A SHALL establish the shared root vocabulary and implement the roots required for C-8a.

joins. consumption belongs to WS3-B.

memory. consumption belongs to WS3-D.

Their presence in the vocabulary does not establish that they are already operational.

AD-2: Marker-Bearing References

The Authority determines that authored interpolation markers represent references requiring resolution.

Existing ${...} and {{...}} forms SHALL consume the same underlying reference contract.

Unresolved references SHALL NOT silently become literal strings.

The existing WS-1 silent-carriage disposition is superseded only for the authorised WS3-A reference-resolution pathway.

Both identified serialisation surfaces must receive consistent treatment.

No general change to unrelated interpolation contexts is authorised.

AD-3: Literal and Optional-Absence Semantics

The Authority defers new escape and optional-absence syntax.

Until separately authorised:

Ordinary literal strings remain literals.
Recognised reference expressions require resolution.
Missing references fail explicitly.
Literal marker-shaped text lacking an accepted escape form must not silently masquerade as a resolved reference.
Optional absence is not inferred from missing values.

Any requirement for new escape syntax SHALL return to the Authority.

AD-12: MVP-GOV1-01

The Authority confirms the designation:

MVP-GOV1-01: Binding-Level Governance and Admission

This concern belongs to CHORAIS-MVP-ER-01, not the historical GOV programme.

WS3-A SHALL preserve existing governance checks and prevent unauthorised values from reaching consumers.

No independent governance engine or new trust doctrine is authorised.

AD-16: Hosted Input Carriage

WS3-A SHALL establish how supplied composition inputs enter the canonical binding environment.

The implementation must preserve existing invocation and hosted-input contracts.

It SHALL NOT silently reinterpret unrelated query or request parameters as composition inputs.

3. Mandatory Opening Gate

Before modifying production code, Zed SHALL:

Verify the current repository HEAD and working-tree state.
Confirm the accepted WS-3 design baseline.
Reconcile the interim XM8 drift ledger.
Inspect the actual binding producer and consumer interfaces.
Identify all proposed implementation files.
Classify each file as pinned, unpinned or excluded.
Verify the current System Probe distribution.
Run the existing Chord sanity baseline.
Record the current regression baseline.
Confirm no standing pause prohibits the proposed work.

Opening deliverable

WS3-A-OPENING-AND-SCOPE-RECORD-01.md

No behavioural implementation SHALL begin until the opening record establishes that all proposed changes remain within the issued authority.

4. Implementation Scope
4.1 Binding Producers

The Executor SHALL activate the existing binding channel through authorised Chord-to-runtime lowering.

Preferred implementation:

Reuse chord/bootstrap/assembly_lowering.py.
Populate existing input_bindings structures.
Preserve existing invocation argument carriage.
Avoid introducing a second binding representation.

The current design assessment identifies an existing binding consumer with an effectively empty producer channel.

4.2 Runtime Resolution

The Executor SHALL reuse the existing runtime resolver.

Required behaviour:

Recognise qualified roots.
Resolve the requested value.
Preserve its type.
Validate its availability.
Apply existing governance.
Record provenance.
Return the resolved value to the consuming invocation.

No competing interpolation engine is authorised.

4.3 Silent-Carriage Correction

The Executor SHALL address both identified silent serialisation pathways:

chorais/scena/ast.py
chorais/runtime/hydration.py

The correction must distinguish actual references from ordinary literal strings.

A missing reference SHALL produce an explicit diagnostic before dependent execution.

4.4 Reserved-Key Protection

The Executor SHALL address B-G-1 before exposing the stages. root.

Internal keys, including policy and error-control values, must not become author-accessible merely because they exist in runtime state.

The correction SHALL use existing authority and provenance contracts.

4.5 Binding Provenance

The Executor SHALL record:

Binding identity.
Qualified root.
Requested path.
Producing stage or input.
Resolved type.
Consuming stage.
Invocation index.
Applicable governance outcome.

Provenance SHALL use existing execution-evidence conventions.

Any frozen trace-vocabulary change must be separately identified and authorised within the applicable preservation controls.

5. Explicit Scope Boundaries
Permitted
Binding producer wiring.
Reference resolution through existing consumers.
Loud missing-reference diagnostics.
Existing type carriage.
Binding provenance.
Reserved-key protection.
Hosted-input carriage.
Additive tests and Chord fixtures.
Excluded
Grammar or parser changes.
New declared-binding syntax.
New interpolation escape syntax.
New optional-absence syntax.
New result-binding namespaces beyond AD-1.
New memory architecture.
New join-selection semantics.
New coordinator behaviour.
New interpolator implementations.
System Probe modifications.
Persona or cluster execution.
XM8 manifest modification.
Remote Git push.

WS3-B, WS3-C and WS3-D remain separately commissioned stages.

6. C-8a Acceptance Test Matrix
ID	Scenario	Required outcome
C8A-01	Valid composition input	Correct value resolved and consumed
C8A-02	Unknown reference	Explicit pre-execution failure
C8A-03	Intentional literal	Preserved unchanged
C8A-04	Conflicting binding sources	Documented precedence or explicit refusal
C8A-05	Typed argument	Type preserved through the accepted contract
C8A-06	Replay	Binding source attributable
C8A-07	Missing optional value	Explicit failure until optional semantics are authorised
C8A-08	Prohibited reference	Governance refusal
C8A-09	Reference in tool arguments	Actual resolved value reaches provider
C8A-10	Invalid field path	Actionable diagnostic
Gate WS3-A1

All C8A-01..10 tests SHALL pass through the applicable canonical execution pathway.

Component-only resolution tests are insufficient.

7. System Probe End-to-End Tests

The existing System Probe SHALL be the primary runtime proving instrument.

No plugin extension is authorised by this commission.

SP-A1: Input to Tool

A Chord composition supplies a declared input to greet.

PASS: The independent subprocess receives the actual resolved value.

SP-A2: Tool Output to Tool Input

A Chord composition invokes system_name, then passes its result to greet.

PASS: The second subprocess receives the actual first result.

SP-A3: Unknown Reference

A Chord composition references a missing value.

PASS: The dependent subprocess does not start, and the failure identifies the missing reference.

SP-A4: Literal Preservation

A deliberately literal value is supplied.

PASS: The subprocess receives the literal unchanged.

Gate WS3-A2

SP-A1..SP-A4 SHALL establish actual runtime consumption, not merely successful parsing or binding metadata carriage.

8. Reference and Type Integrity Matrix
Requirement	Acceptance
Qualified root	Root identity preserved
Path resolution	Correct source and field selected
Type	No unintended string coercion
Missing value	Explicit diagnostic
Literal value	Preserved
Binding precedence	Existing contract honoured
Reserved key	Not exposed
Governance	Checked before consumption
Provenance	Source and consumer attributable
Replay	Equivalent binding decision reproducible
Gate WS3-A3

The same reference-resolution contract SHALL apply across supported invocation consumers.

No alternative consumer may silently retain the old unresolved-literal behaviour.

9. User-Facing Authoring Acceptance

The Executor SHALL provide complete, parser-valid Chord examples demonstrating:

Composition input to tool.
Stage output to subsequent tool.
Missing reference refusal.
Literal argument preservation.

Each example SHALL explain:

What the reference means.
Where the value originates.
When it becomes available.
How it is resolved.
What happens when resolution fails.
How the author can inspect its provenance.
Gate WS3-A4

A developer SHALL be able to understand the binding behaviour without inspecting Chorais's Python runtime implementation.

The examples SHALL use the accepted qualified-reference model rather than internal runtime keys.

10. Regression and Preservation

WS3-A SHALL operate under the ratified XM8 deferral.

The existing manifest remains unchanged until the consolidated post-WS-3 re-freeze.

For every modified pinned surface, record:

Original digest.
Current digest.
Authorising commission.
Exact modification.
Acceptance tests.
Resulting digest.
Interim ledger entry.

At every implementation gate:

Run chord-sanity-all.
Run the WS3-A conformance suite.
Run existing WS-1 execution tests.
Run WS-4 concurrency tests.
Run aggregate-strategy tests.
Run the full unit suite.
Run XM8 lockdown.
Reconcile every lockdown failure by exact path and digest.

Expected drift is not permission to ignore unexplained drift.

11. Acceptance Gates
Gate	Requirement
WS3-A0	Opening baseline and authority scope verified
WS3-A1	C8A-01..10 pass
WS3-A2	SP-A1..SP-A4 demonstrate real execution
WS3-A3	Reference, type and governance integrity
WS3-A4	User-facing authoring clarity
WS3-A5	Binding provenance and replay
WS3-A6	Reserved-key protection
WS3-A7	No silent unresolved-reference carriage
WS3-A8	Existing runtime behaviour preserved
WS3-A9	Chord fixture and sanity corpus green
WS3-A10	Regression and interim XM8 reconciliation complete

All ten gates are mandatory.

12. Stop Conditions

The Executor SHALL stop and return to the Authority if:

A grammar or parser change becomes necessary.
A new binding namespace beyond AD-1 is required.
An existing accepted literal contract cannot be preserved.
A frozen trace-vocabulary change lacks the required authority.
Governance cannot be enforced before value consumption.
A new resolver or competing binding mechanism becomes necessary.
Existing WS-1 invocation fidelity is weakened.
Existing WS-4 join behaviour changes.
System Probe requires modification.
A protected surface cannot be modified under the applicable authority.
Unexplained XM8 drift appears.
A standing pause prohibits the work.

The Executor SHALL record the smallest proposed corrective disposition.

13. Required Deliverables

D1: Opening Baseline and Authority Scope Record.

D2: Binding Producer Implementation Report.

D3: Reference Resolution and Loudness Report.

D4: Hosted-Input Carriage Report.

D5: Reserved-Key Protection Report.

D6: Binding Provenance and Replay Report.

D7: C8A-01..10 Acceptance Matrix.

D8: SP-A1..SP-A4 End-to-End Evidence.

D9: Chord Fixtures and Authoring Guidance.

D10: Regression and XM8 Interim Ledger.

D11: Residual Concerns and Successor Dependencies.

D12: Authority Completion Recommendation.

14. Completion Determination

The Executor SHALL recommend one of:

PASS
PASS WITH RESIDUAL CONCERNS
RETURN FOR CORRECTION
BLOCKED

The report SHALL separately identify:

C-8a closure eligibility.
Binding-producer realisation.
Hosted-input carriage.
Governance status.
Provenance and replay status.
Remaining WS3-B dependencies.
Any deferred syntax or optional-absence concerns.
XM8 preservation status.

The Executor SHALL NOT independently close C-8a or WS3-A.

15. Final Authority Direction

The Authority commissions bounded WS3-A implementation against the accepted WS-3 design.

The intended outcome is:

CHORD-AUTHORED REFERENCES RESOLVE INTO ACTUAL RUNTIME VALUES.

UNRESOLVED REFERENCES FAIL EXPLICITLY.

SYSTEM PROBE DEMONSTRATES REAL CONSUMPTION.

BINDING PROVENANCE IS ATTRIBUTABLE.

NO COMPETING RESOLUTION SYSTEM IS INTRODUCED.

WS3-B, WS3-C, WS3-D and WS-5 remain separately commissioned.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
Classification: BOUNDED IMPLEMENTATION
C-8a: MANDATORY ACCEPTANCE
MVP-GOV1-01: GOVERNANCE BOUNDARY PRESERVED
System Probe: EXISTING OPERATIONS ONLY
XM8: INTERIM DRIFT LEDGER, RE-FREEZE DEFERRED
WS3-B: NOT OPENED
WS-5: NOT OPENED

End of Commission.

---

## Attached governance safeguard (recorded verbatim from the Authority's transmittal)

One governance safeguard before issue

The WS-3 design package explicitly identifies AD-1 and AD-2 as blocking decisions, and MVP-GOV1-01 as an unresolved binding-level governance question.

Verify that the AD-1/AD-2 determinations in this commission are compatible with the existing governance and certified-surface restrictions before behavioural changes begin. If MVP-GOV1-01 requires new enforcement rather than consumption of existing governance, You MUST stop for a narrow Authority decision rather than silently treating it as implemented.
