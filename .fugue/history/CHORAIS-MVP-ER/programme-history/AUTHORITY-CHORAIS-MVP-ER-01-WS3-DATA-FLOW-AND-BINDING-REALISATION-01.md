# AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01

**Recorded verbatim from Authority issue.**

AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
Authority Commission: Chord Data Flow, Runtime Binding, Interpolation and Memory Realisation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-3, Data Flow, Interpolation and Memory
Classification: Bounded design, architecture determination and staged implementation commission
Status: DRAFT FOR ISSUE
Implementation authority: Design and non-mutating validation initially; implementation subject to Authority acceptance of the design gates
Predecessors: WS-1 and WS-4
Successor: WS-5 Persona and Cognitive Execution

1. Purpose

The Authority commissions WS-3 to establish a coherent, comprehensible and governable data-flow model for Chord-authored compositions.

The workstream SHALL enable:

Values to enter a composition.
Tool and provider outputs to become available to subsequent stages.
Stage-local and execution-scoped values to be distinguished.
References to resolve predictably.
Interpolators to transform values through declared contracts.
Selected parallel results to become available after joins.
Values to be stored and retrieved through authorised memory capabilities.
Missing, ambiguous or prohibited references to fail explicitly.
Provenance and replay to identify the actual source of consumed values.
Primary objective

A Chord author SHALL be able to understand, declare and inspect the flow of information through a composition without needing to understand Chorais's internal runtime-state implementation.

WS-3 SHALL favour clear authoring semantics over exposing internal implementation details.

2. Scope and Workstream Structure

WS-3 SHALL comprise four coordinated areas.

Area	Responsibility	Priority
WS3-A	Invocation bindings and reference resolution	Essential
WS3-B	Stage outputs, participant results and join-result consumption	Essential
WS3-C	Interpolators and typed transformations	Essential design; implementation subject to gate
WS3-D	Persistent memory and cross-execution retrieval	Targeted implementation, with advanced semantics desirable

WS3-A and WS3-B SHALL establish the shared binding model.

WS3-C and WS3-D SHALL consume that model rather than introduce competing value-resolution systems.

3. Mandatory Design Gate: The User-Facing Value Model

Before implementation, Zed SHALL investigate and propose a user-facing value model.

The design must answer five questions.

What is this value?
Where did it originate?
Where is it available?
How does the author reference it?
What happens if it is unavailable?
3.1 Candidate value categories

At minimum, distinguish:

Category	Meaning
Input	Supplied when the composition begins
Local	Defined within the current execution scope
Stage output	Produced by a preceding stage
Tool output	Produced by a capability invocation
Participant output	Produced by an independently executing participant
Join result	Selected or aggregated output from coordinated execution
Memory reference	Retrieved from persistent storage
Interpolated value	Derived through an explicit transformation

These are proposed conceptual categories, not new canonical runtime objects.

Zed SHALL reconcile them against existing Chord and Chorais contracts.

3.2 Authoring ergonomics

The design SHALL not assume that supporting ${...} or {{...}} is sufficient.

It must establish whether authors can:

Discover available values.
Understand their scope.
Distinguish one participant's output from another's.
Inspect available fields.
Understand types.
Recognise unavailable values.
Identify where a value was produced.
Receive useful diagnostics for incorrect references.
Mandatory design alternatives

Zed SHALL compare at least three approaches:

Option A: Explicit qualified references

Conceptually:

inputs.project
stages.ResearcherA.output
joins.JoinResults.selected
memory.release_context

AND crucially how internal memory namespaces and storage qualifiers can work within this, with potential ideas that were realised in ECOS-E (memory and storage providers)
 - and consider whether namespaces are applicable AT ALL within a scenas, choruses or assembly's notion of execution memory

Option B: Declared bindings

An explicit declaration maps a source value to a meaningful local name.

Option C: Hybrid

Qualified references provide unambiguous access, while declared bindings offer readable names and reuse.

These are conceptual examples only. They are not authorised Chord syntax.

Preferred direction

The Authority prefers a hybrid model, subject to evidence.

Qualified references should provide precision.

Named bindings should make compositions readable.

Implicit unqualified references should not silently select values from multiple possible sources.

4. WS3-A: Invocation Binding and Reference Resolution
4.1 Purpose

Resolve C-8a.

The aggregate assessment found that an unresolved reference such as {{name}} can reach a tool as literal ${name} text, without an explicit error.

WS3-A SHALL distinguish:

Literal strings.
Authored references.
Resolved references.
Missing references.
Ambiguous references.
Prohibited references.
4.2 Binding contract

The design SHALL define:

Authoritative binding sources.
Reference identity.
Value scope.
Type preservation.
Resolution timing.
Precedence.
Missing-value behaviour.
Error attribution.
Governance restrictions.
Replay evidence.

An unresolved reference requiring resolution SHALL NOT silently become a literal value.

4.3 Acceptance tests
ID	Scenario	Required outcome
C8A-01	Valid composition input	Correct value consumed
C8A-02	Unknown reference	Explicit failure
C8A-03	Intentional literal	Preserved unchanged
C8A-04	Multiple possible bindings	Explicit precedence or ambiguity
C8A-05	Typed argument	Type preserved
C8A-06	Replay	Binding source attributable
C8A-07	Missing optional value	Contract-defined absence
C8A-08	Prohibited reference	Governance refusal
C8A-09	Reference used in tool arguments	Actual value reaches provider
C8A-10	Invalid field path	Actionable diagnostic

Gate WS3-A: Authored references resolve through one documented binding contract, or fail explicitly.

5. WS3-B: Stage Outputs and Join Results
5.1 Purpose

Resolve C-8b.

The existing runtime stores participant outputs under stage-qualified identities, but those values are not currently addressable from Chord-authored aggregate bodies.

WS3-B SHALL define how those results become available to subsequent execution.

5.2 Required distinctions

The design SHALL distinguish:

All authored participants.
Participants actually executed.
Participants selected by the join.
Successful participants.
Failed or refused participants.
Abandoned participants.
Late completions.

The result-binding contract must not silently expose a late or excluded participant as though it contributed to the accepted join.

5.3 Aggregate-body boundary

Zed SHALL investigate two alternatives.

Alternative 1: Aggregate body consumes results directly.

Alternative 2: Aggregate produces a result object consumed by a subsequent tool stage.

The Authority prefers Alternative 2 unless the existing runtime architecture provides a compelling reason for direct aggregate-body invocation.

This preference does not constitute an architectural decision.

5.4 Acceptance tests
ID	Scenario	Required outcome
C8B-01	One participant output	Addressable
C8B-02	Two distinct participants	Identity preserved
C8B-03	ANY join	Selected result accessible
C8B-04	QUORUM join	Eligible result set accessible
C8B-05	Failed participant	Not silently treated as success
C8B-06	Late participant	Cannot alter completed bindings
C8B-07	Missing participant result	Explicit absence or failure
C8B-08	Join result passed to tool	Actual value consumed
C8B-09	Chord-source execution	Full end-to-end evidence
C8B-10	Governance	Result access restrictions preserved
C8B-11	Same field name from two participants	No silent collision
C8B-12	Replay	Selected population reproducible

Gate WS3-B: A downstream Chord stage can consume the actual eligible results of a completed join.

6. WS3-C: Interpolators and Typed Transformations

Interpolators SHALL be treated as explicit consumers and producers of values.

The design SHALL establish:

Input contracts.
Output contracts.
Type conversion.
Transformation order.
Failure handling.
Provenance.
Composition.
Reuse.

An interpolator must not receive an unresolved reference without an explicit contract permitting literal input.

Acceptance tests
INT-01: String transformation.
INT-02: Structured input transformation.
INT-03: Chained transformations.
INT-04: Invalid input type.
INT-05: Missing reference.
INT-06: Transformation failure.
INT-07: Provenance preservation.
INT-08: Deterministic replay.

No new interpolator language syntax is authorised before the WS-3 design determination.

7. WS3-D: Memory and Persistence

WS3-D SHALL distinguish:

Execution-local values.
Composition-scoped values.
Durable memory.
Retrieved memory.
Knowledge admission.

The workstream SHALL consume existing Chorais memory contracts.

It SHALL NOT introduce a competing memory architecture.

Acceptance tests
MEM-01: Store an authorised value.
MEM-02: Retrieve it in the same execution.
MEM-03: Retrieve it in a subsequent execution.
MEM-04: Preserve value type.
MEM-05: Preserve provenance.
MEM-06: Refuse unauthorised storage.
MEM-07: Handle missing memory explicitly.
MEM-08: Preserve deterministic retrieval evidence.

Lattice integration remains desirable and outside mandatory WS-3 acceptance.

8. System Probe: Primary Runtime Conformance Instrument

The Authority directs Zed to use System Probe as the principal means of proving actual runtime value flow.

Existing operations:

system_name
greet
read_fixture
delayed_echo

The existing plugin SHALL be reused wherever possible.

8.1 WS3-A proving scenarios
SP-A1: Input to tool

A Chord-authored input supplies the argument to greet.

Pass: The shell subprocess receives the resolved value, not an unresolved interpolation token.

SP-A2: Tool output to tool input

A system_name result is consumed by a subsequent greet invocation.

Pass: The second subprocess receives the actual first result.

SP-A3: Invalid reference

A missing value is referenced.

Pass: Explicit failure before the dependent tool executes.

SP-A4: Literal preservation

An intentionally literal interpolation-like string is supplied.

Pass: It remains literal under an explicit authoring contract.

8.2 WS3-B proving scenarios

Use three delayed_echo participants:

Participant	Delay
A	0.6 seconds
B	0.2 seconds
C	0.4 seconds
SP-B1: ALL

Consume all three eligible results.

SP-B2: ANY

Consume the selected successful result.

SP-B3: QUORUM(2)

Consume the two selected successful results.

SP-B4: Late result

Demonstrate that an excluded late participant cannot alter the completed result binding.

SP-B5: Result-to-tool hand-off

Pass a selected participant identifier to greet.

Pass: The subprocess receives the actual selected identifier.

These scenarios SHALL use Chord-authored compositions, not direct coordinator calls.

9. Possible System Probe Extensions

The Executor SHALL assess whether the four existing operations can sufficiently demonstrate WS3-A and WS3-B.

If not, Zed SHALL propose the smallest additional capability.

Candidate SP-X1: Structured Echo

Accepts a structured value and returns it unchanged with identity and type evidence.

Purpose: Test typed dictionaries, lists and nested values.

Candidate SP-X2: Value Inspector

Accepts a value and reports its observed type, structure and content digest.

Purpose: Demonstrate what the external process actually received.

Candidate SP-X3: Fixture Writer/Reader Pair

Writes and retrieves a deterministic fixture through a controlled local store.

Purpose: Test persistence across independent executions.

Candidate SP-X4: Result Collector

Accepts multiple values and returns an attributable structured collection.

Purpose: Test aggregation output carriage and participant identity.

These are design candidates only.

No extension is authorised by this commission.

Before proposing one, Zed SHALL establish:

Which acceptance test cannot be satisfied using existing operations.
Why the existing plugin contract is insufficient.
The minimum proposed input/output schema.
Process-boundary requirements.
Governance implications.
Determinism and replay implications.
Required tests.
Compatibility with existing System Probe acceptance.

Any System Probe extension requires separate Authority approval.

10. User Experience and Authoring Clarity

This is a mandatory WS-3 design gate.

Zed SHALL produce at least three complete Chord examples demonstrating:

Input → tool → output.
Parallel participants → join → downstream tool.
Memory retrieval → interpolator → tool.

For each example, explain in ordinary language:

Which values exist.
Where they are available.
How they are referenced.
When they are resolved.
What happens when they are missing.
What happens when multiple values share a name.
Mandatory usability questions

The Executor SHALL answer:

Can an author understand a reference without inspecting Python runtime code?
Can a developer identify available values at a given stage?
Can a value's origin be inspected?
Are references stable under stage renaming?
Can two participant outputs with the same field name coexist?
Can the author distinguish a selected join result from all participant results?
Are missing-value diagnostics actionable?
Can the same binding model be used by tools, interpolators and memory?

A technically correct binding model that is difficult to understand SHALL NOT satisfy the WS-3 design gate.

11. Architectural Risks
Risk	Concern	Required mitigation
R-1: Competing binding models	Chord, Scena and runtime already have distinct value-resolution paths	Inventory and select one canonical contract
R-2: Silent literal carriage	C-8a permits unresolved references to reach tools	Explicit resolution/failure semantics
R-3: Result ambiguity	Multiple participants may produce identical field names	Qualified identity and collision rules
R-4: Late-result leakage	Excluded participants could influence downstream work	Join-selected result boundary
R-5: Governance leakage	Values may cross restricted actor/stage boundaries	Binding-level admission and provenance
R-6: Parser expansion	New reference syntax may require broad grammar changes	Existing syntax first; parser changes separately authorised
R-7: Replay instability	Dynamic values may alter deterministic execution evidence	Stable binding identity and source attribution
R-8: Memory conflation	Runtime state, persistent memory and Lattice knowledge may be confused	Separate storage and admission contracts
R-9: Aggregate-body execution	Tool rows inside aggregate stages have an existing execution limitation	Design and disposition before implementation
R-10: Scope expansion	Interpolators, persistence and language design could overwhelm WS-3	Staged gates and separate implementation authority
R-11: Fixture false confidence	Parser sanity passes while runtime values remain unresolved	Mandatory real System Probe execution
R-12: Preservation drift	XM8 re-freeze is intentionally deferred	Exact per-surface interim digest ledger

The aggregate assessment directly supports the existence of separate interpolation and result-access gaps.

12. Implementation and Authority Boundaries
Initially authorised
Repository and contract inspection.
Bidirectional binding-path audit.
Design alternatives.
Chord authoring examples.
Read-only execution tests.
System Probe sufficiency assessment.
Acceptance-test design.
Risk and dependency analysis.
Interim XM8 ledger preparation.
Not initially authorised
Grammar or parser changes.
New interpolation syntax.
New binding namespaces.
Runtime binding changes.
System Probe extensions.
Memory architecture changes.
Aggregate-body execution changes.
Lattice integration.
XM8 manifest re-freeze.
WS-5 implementation.

The Executor SHALL return the WS-3 design package for Authority determination before implementing behavioural changes.

13. Required Deliverables
ID	Deliverable
D1	Current Binding and Data-Flow Architecture Audit
D2	User-Facing Value and Scope Model
D3	Binding Design Options and Decision Matrix
D4	C-8a Reference Resolution Contract
D5	C-8b Participant and Join-Result Contract
D6	Interpolator Consumption Design
D7	Memory and Persistence Integration Design
D8	System Probe Sufficiency and Extension Assessment
D9	User-Facing Chord Examples and Authoring Guidance
D10	End-to-End Acceptance Test Specification
D11	Risk, Dependency and Authority Register
D12	Interim XM8 Preservation Ledger
D13	Proposed Implementation Sequence and Commission Boundaries
D14	Executive Architecture Recommendation
14. Design Acceptance Gates
WS3-G1: Binding Model

One coherent value-resolution model is proposed.

WS3-G2: Authoring Clarity

The model is understandable without runtime implementation knowledge.

WS3-G3: C-8a Integrity

Unresolved references have explicit, contract-defined outcomes.

WS3-G4: C-8b Integrity

Participant and join-result eligibility is defined.

WS3-G5: Interpolator Compatibility

Interpolators consume the same binding model.

WS3-G6: Memory Compatibility

Persistent memory remains distinct from execution-local state.

WS3-G7: System Probe

End-to-end runtime proof is specified using existing capabilities wherever possible.

WS3-G8: Language Preservation

Any grammar or parser changes are separately justified.

WS3-G9: Governance and Replay

Identity, authority and deterministic evidence requirements are preserved.

WS3-G10: Preservation

Every proposed protected-surface change has an interim XM8 treatment.

WS3-G11: Implementation Readiness

The design identifies precise permitted surfaces, acceptance tests and stop conditions.

15. Subsequent Implementation Acceptance

After the design is ratified, implementation commissions SHALL require:

Actual Chord-source execution.
Real System Probe subprocess invocation.
Correct typed value carriage.
Explicit unresolved-reference failure.
Participant-qualified result access.
Correct join-selected result consumption.
Governance-preserving bindings.
Deterministic provenance and replay.
Canonical .chord fixtures.
chord-sanity-all passing.
Full unit regression passing.
No unexplained XM8 drift.

No R4 or R5 realisation claim may rely solely on component tests.

16. Completion Determination

Zed SHALL recommend one of:

DESIGN ACCEPTABLE
DESIGN ACCEPTABLE WITH CONDITIONS
RETURN FOR REANALYSIS
BLOCKED

The recommendation SHALL separately address:

WS3-A readiness.
WS3-B readiness.
WS3-C readiness.
WS3-D readiness.
System Probe extension requirements.
Language and parser implications.
Implementation risks.
Required Authority decisions.

No implementation acceptance or workstream closure is implied.

17. Final Authority Direction

The Authority directs Zed to establish the design foundation for WS-3 before modifying runtime behaviour.

The design SHALL favour:

Explicit, understandable value origins.
Predictable scope.
Qualified references.
Readable named bindings.
One resolution contract.
Typed result carriage.
Join-selected result integrity.
Reuse of existing runtime and memory machinery.
System Probe-based operational evidence.
Minimal language evolution.

The intended outcome is:

Chord authors can describe not only what executes, but how information moves between executions, stages, tools, interpolators and memory, with predictable behaviour and clear evidence.

The Executor SHALL return D1–D14 for Authority review and subsequent implementation commissioning.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
Initial authority: DESIGN AND READ-ONLY VALIDATION
C-8a/C-8b: MANDATORY
System Probe: PRIMARY CONFORMANCE INSTRUMENT
System Probe extensions: AUTHORITY-RESERVED
XM8 re-freeze: DEFERRED UNTIL POST-WS-3
WS-5: NOT OPENED

End of Commission.
