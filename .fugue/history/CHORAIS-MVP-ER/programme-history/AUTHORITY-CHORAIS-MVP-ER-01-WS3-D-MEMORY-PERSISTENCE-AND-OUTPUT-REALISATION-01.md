AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Authority Implementation Commission
Governed Memory, Persistent Value Retrieval, Absence Semantics and Canonical Composition Output

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS3-D, Memory, Persistence and Composition Output
Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
Predecessors: WS3-A, WS3-B and WS3-C
Classification: Bounded implementation, architectural validation and conformance commission
Status: DRAFT FOR AUTHORITY ISSUE
Implementation authority: Conditional upon opening-gate and design-boundary acceptance

1. Purpose

The Authority commissions WS3-D to complete the principal data-flow capabilities required for the Chorais MVP.

The workstream SHALL establish:

Governed memory references.
Persistent storage and retrieval.
Cross-execution memory continuity.
Runtime consumption of default and exists.
Typed memory values and transformation compatibility.
A canonical composition-output contract.
Explicit output of Chord-resolved values.
CLI presentation of declared composition outputs.
Programmatic access to the same underlying output.
Governance, provenance and replay evidence.
Primary objective

A Chord composition SHALL be able to retrieve, transform, persist and explicitly return values through the canonical runtime, with predictable scope, governance and user-visible behaviour.

The workstream SHALL not introduce a competing memory, binding or output execution architecture.

2. Workstream Structure

WS3-D SHALL comprise five coordinated implementation areas.

Area	Responsibility	Priority
WS3-D1	Memory architecture and governance	Essential
WS3-D2	memory. reference resolution	Essential
WS3-D3	Persistence and cross-execution retrieval	Essential
WS3-D4	default and exists absence semantics	Essential
WS3-D5	Canonical composition output and CLI presentation	Essential

All five areas contribute to WS3-D acceptance.

3. Mandatory Opening Gate

Before behavioural implementation, Zed SHALL conduct a focused architecture and authority assessment.

3.1 Memory inventory

Inspect the existing Chorais memory estate.

Identify:

Memory provider contracts.
Storage backends.
Memory admission.
Read and write governance.
Persistence lifecycle.
Scope and ownership.
Existing Chord memory declarations.
Existing runtime consumers.
Existing CLI memory functionality.

Distinguish execution memory from Lattice knowledge and understanding.

3.2 Output inventory

Inspect existing Chord and Chorais output mechanisms.

Determine whether the system already provides:

A composition result object.
Stage result publication.
A canonical output declaration.
An intrinsic output tool.
CLI result presentation.
Programmatic result access.
Structured result serialisation.

Existing functionality SHALL be consumed before any new output mechanism is proposed.

3.3 Authority review

The opening assessment SHALL identify:

Existing contracts sufficient for implementation.
Required implementation changes.
Protected and frozen surfaces.
Any new architectural decision.
Any proposed language changes.
System Probe sufficiency.
Governance implications.
Interim XM8 obligations.
Opening deliverable

WS3-D-OPENING-ARCHITECTURE-AND-SCOPE-RECORD-01.md

Gate WS3-D0

No behavioural implementation may begin until the opening record establishes that the proposed implementation is within existing authority.

If a new output contract or language construct is required, Zed SHALL return the proposed decision for Authority approval.

4. Binding Architectural Principles
D-1: One Binding Model

WS3-D SHALL consume the existing five-root reference model:

inputs.
stages.
joins.
memory.
error.

No second reference resolver is authorised.

D-2: Memory Is Not Output

Writing a value to memory SHALL NOT automatically publish it as a composition output.

D-3: Output Is Not Persistence

Returning a value from a composition SHALL NOT automatically store it.

D-4: Governance Before Consumption

Memory values must pass the applicable governance checks before being returned to an interpolator, tool or composition-output consumer.

D-5: Type Preservation

Values SHALL retain their accepted types unless an explicit transformation changes them.

D-6: No Silent Absence

Missing, unavailable, refused and null values SHALL remain distinguishable.

D-7: Canonical Output

Composition output SHALL be represented as a canonical runtime result, independently of CLI formatting.

D-8: Existing Architecture First

The workstream SHALL reuse existing memory, plugin, runtime and result contracts wherever possible.

5. WS3-D1: Memory Architecture and Governance
5.1 Required behaviour

The Executor SHALL establish how memory operations are:

Declared.
Resolved.
Authorised.
Executed.
Persisted.
Retrieved.
Attributed.
Exposed to subsequent stages.

The implementation SHALL consume the existing memory architecture.

5.2 Governance

Memory access SHALL preserve:

Read admission.
Write admission.
Capability restrictions.
Scope restrictions.
Provenance.
Refusal evidence.
Redaction requirements.
Failure typing.

The existing MVP-GOV1-01 binding-governance requirements remain binding.

Gate WS3-D1

Memory access is operational through existing governed contracts, with no competing admission mechanism.

6. WS3-D2: Memory Reference Resolution

The memory. root SHALL become operational through the accepted WS3-A resolver.

6.1 Required capabilities
Resolve an authorised memory reference.
Retrieve the actual stored value.
Preserve its type.
Apply existing access governance.
Produce provenance.
Fail explicitly when unavailable.
Pass retrieved values into WS3-C transformation chains.
6.2 Reference semantics

The Executor SHALL establish:

How a memory reference identifies its source.
Whether retrieval is by key, query or declared capability.
How scope is determined.
How ambiguity is handled.
Whether a retrieved value is current or historical.
How missing values are represented.

No new memory namespace doctrine is authorised.

Gate WS3-D2

A Chord-authored memory. reference retrieves and consumes the correct governed value.

7. WS3-D3: Persistence and Cross-Execution Retrieval

WS3-D SHALL demonstrate genuine persistence beyond a single runtime execution.

7.1 Required demonstration
Execute a Chord composition.
Produce a value through System Probe.
Store that value through an authorised memory operation.
Terminate the execution.
Start a separate execution.
Retrieve the stored value.
Pass it to another operation.
Verify value identity and provenance.

A second stage within the same runtime execution is insufficient evidence of persistence.

7.2 Persistence integrity

The Executor SHALL verify:

Durable storage.
Reopening the storage backend.
Correct value retrieval.
Type preservation.
Governance.
Failure handling.
No unintended writes during retrieval.
Gate WS3-D3

A value produced in one execution is demonstrably available through authorised retrieval in a subsequent independent execution.

8. WS3-D4: default and exists

This area consumes:

RC-WS3C-1: Deferred Interpolator Vocabulary

The Authority determines that both filters SHALL be realised against an explicit absence model.

8.1 Required value distinctions

The runtime SHALL distinguish:

Condition	Meaning
Present	A value exists and is accessible
Missing	No value exists at the requested reference
Null	A value exists with an explicit null value
Empty	A value exists but contains an empty string or collection
Refused	Governance prohibits access
Failed	Retrieval or resolution failed operationally

These conditions SHALL NOT be silently conflated.

8.2 default

The Executor SHALL establish the accepted fallback contract.

The preferred rule is:

default applies to an eligible missing value, not to a governance refusal or execution failure.

Null and empty-value treatment must be explicitly determined.

8.3 exists

The preferred behaviour is:

Present and authorised: true.
Missing: false.
Refused: explicit refusal.
Operational failure: explicit failure.

The filter must not reveal prohibited information merely by indicating whether a restricted value exists.

8.4 Mandatory safety rule

A governance refusal SHALL NEVER become a successful default value.

Gate WS3-D4

Both filters execute through the existing WS3-C transformation chain with accepted absence semantics, governance and provenance.

9. WS3-D5: Canonical Composition Output
9.1 Purpose

The Authority requires Chord authors to be able to explicitly select values for publication as the result of a composition.

The output capability SHALL consume the existing binding and transformation model.

Required sources
Literal values.
inputs.*.
stages.*.
joins.*.
memory.*.
WS3-C transformed values.
9.2 Output architecture

The Executor SHALL distinguish:

Value resolution: Obtaining the selected value.

Value transformation: Applying declared filters.

Composition output: Publishing the resulting typed value.

Presentation: Rendering the value for a CLI or other consumer.

These responsibilities must remain separate.

9.3 Output design alternatives

Zed SHALL investigate:

Option A: Standard output tool

A canonical tool capability that accepts a resolved value and publishes it as the composition result.

Option B: Declarative output

An existing or proposed Chord output declaration.

Option C: Existing result-contract extension

Reuse an existing stage or composition result contract without introducing a new authoring construct.

The Authority prefers the smallest architecture-conformant approach.

No option is preselected before the opening assessment.

9.4 Output authority gate

If the selected approach requires:

New Chord syntax.
New intrinsic tool vocabulary.
New runtime output authority.
A change to frozen result contracts.
A new CLI execution contract.

Zed SHALL prepare a narrow Authority decision input.

Such changes SHALL NOT be implemented under assumed authority.

10. CLI Output Requirements

The canonical composition output SHALL be independent of terminal presentation.

The CLI SHALL support, or the Executor SHALL propose support for:

Human-readable output

Appropriate for interactive use.

Structured output

Appropriate for scripting and automation.

Structured output SHALL preserve the underlying value type and structure.

Output integrity

The CLI SHALL NOT:

Print internal runtime state by default.
Expose restricted governance metadata.
Convert failed output resolution into success.
Silently stringify structured values where structured output was requested.
Treat log messages as composition results.
Gate WS3-D5

A Chord-authored composition returns the deliberately selected value through the canonical runtime and makes it observable through the accepted CLI pathway.

11. Memory Acceptance Test Matrix
ID	Scenario	Required outcome
MEM-01	Authorised write	Value persisted
MEM-02	Same-execution retrieval	Correct value
MEM-03	Independent-execution retrieval	Durable value recovered
MEM-04	Typed value	Type preserved
MEM-05	Provenance	Source and retrieval attributable
MEM-06	Unauthorised write	Refused
MEM-07	Missing memory	Explicit absence/failure
MEM-08	Replay	Retrieval evidence preserved
MEM-09	Read refusal	Restricted value not disclosed
MEM-10	Memory → interpolator	Correct transformed value
MEM-11	Memory → tool	Actual retrieved value consumed
MEM-12	Reopened backend	Persistence verified
MEM-13	Retrieval without write	No unintended mutation
MEM-14	Conflicting keys/scopes	Existing scope rules honoured
Gate MEM-A

MEM-01..MEM-14 satisfy the accepted memory and governance contracts.

12. Absence and Filter Acceptance Matrix
ID	Scenario	Required outcome
ABS-01	default on missing value	Accepted fallback
ABS-02	default on present value	Original value retained
ABS-03	default on null	Explicit contract behaviour
ABS-04	default on empty	Explicit contract behaviour
ABS-05	default on refused value	Refusal preserved
ABS-06	exists on present value	True
ABS-07	exists on missing value	False
ABS-08	exists on refused value	Refusal preserved
ABS-09	Operational retrieval failure	Not treated as absence
ABS-10	Filter chain	Declared order preserved
ABS-11	Typed fallback	Type contract honoured
ABS-12	Replay	Absence decision attributable
Gate ABS-A

RC-WS3C-1 may be recommended for closure only when all mandatory absence and filter tests pass.

13. Composition Output Acceptance Matrix
ID	Scenario	Required outcome
OUT-01	Literal output	Exact value returned
OUT-02	inputs.*	Resolved input returned
OUT-03	stages.*	Correct stage result
OUT-04	joins.*	Eligible join-selected result
OUT-05	memory.*	Governed retrieved value
OUT-06	Transformed value	Correct transformed result
OUT-07	Structured value	Type and structure preserved
OUT-08	Missing reference	Explicit failure
OUT-09	Restricted reference	Refusal, no disclosure
OUT-10	Failed/late participant	Not exposed as selected result
OUT-11	CLI execution	Output visible to user
OUT-12	Programmatic execution	Same underlying result
OUT-13	Repeat execution	Stable value and provenance
OUT-14	Output without memory write	No persistence side effect
OUT-15	Memory write without output	No implicit publication
OUT-16	Structured CLI mode	Machine-readable result
OUT-17	Human-readable CLI mode	Understandable presentation
OUT-18	Output failure	No false success
Gate OUT-A

A composition output is accepted only when the declared value is actually resolved, authorised and returned through the canonical runtime.

14. System Probe End-to-End Evidence

The existing System Probe SHALL remain the primary conformance instrument.

No new operation is authorised.

SP-D1: Store and Retrieve
Invoke greet.
Persist its output.
Start a new execution.
Retrieve the value.
Return it as composition output.
SP-D2: Join Result to Output
Execute A, B and C using delayed_echo.
Apply quorum_2.
Resolve the eligible selected results.
Publish them as composition output.
SP-D3: Memory to Tool
Retrieve a stored value.
Apply an existing WS3-C filter.
Pass the result to greet.
SP-D4: Governance Refusal
Attempt to retrieve a prohibited value.
Verify refusal.
Verify no restricted value reaches the tool or output.
SP-D5: Missing Memory with Default
Retrieve a missing value.
Apply the accepted default filter.
Publish the fallback value.
SP-D6: Structured Output
Produce a structured value.
Return it through the canonical runtime.
Verify CLI and programmatic representations.
Gate SP-D

All mandatory System Probe scenarios must originate from Chord-authored compositions.

Direct memory-backend or Python-only tests are insufficient.

15. User-Facing Authoring Requirements

Zed SHALL provide complete Chord examples showing:

Saving a value.
Retrieving a value.
Applying a default.
Checking existence.
Returning a stage result.
Returning join-selected results.
Returning a memory value.
Returning a transformed value.

Each example SHALL explain:

What the value represents.
Where it is stored.
How it is referenced.
When it becomes available.
What happens when it is missing.
What happens when access is refused.
What the CLI displays.

The examples SHALL use accepted Chord syntax only.

16. Chord Fixture Corpus

The Executor SHALL create or reuse fixtures under the appropriate runtime fixture hierarchy.

At minimum, cover:

Memory write.
Memory read.
Cross-execution retrieval.
Missing memory.
default.
exists.
Composition output.
Join-result output.
Transformed output.
Governance refusal.

Run:

scripts/chord-sanity-all


The Executor SHALL verify:

All intended fixtures discovered.
Positive fixtures parse and lower.
Negative fixtures fail at the expected layer.
No unexpected successes.
No silent skips.
Existing fixture corpus remains green.
17. Documentation Designator Matrices

WS3-D SHALL update:

docs/examples-matrix.md
docs/walkthrough-matrix.md
docs/tutorials-matrix.md

Required designators include:

Memory persistence.
Cross-execution retrieval.
Missing-value handling.
default and exists.
Composition output.
CLI output.
Structured output.
Join-result publication.
Governance refusal.

All updates SHALL be additive.

The future docs-examples skill remains unimplemented.

ECOS-J remains the future documentation owner.

18. Governance and Security

WS3-D SHALL preserve:

Existing memory admission.
Binding-root governance.
Tool invocation governance.
Provenance and replay.
Reserved-key protection.
Refusal-before-disclosure.
Existing scope restrictions.

The Authority determines:

Memory retrieval, transformation and composition output must not create a route around existing governance.

A value refused at retrieval SHALL remain refused at transformation and output.

No output formatter may restore or reveal a prohibited value.

19. Interim XM8 Preservation

The consolidated XM8 re-freeze remains deferred until WS-3 completion.

The Executor SHALL:

Preserve the existing manifest.
Record original and resulting digests for modified protected surfaces.
Extend the interim ledger.
Run XM8 lockdown at each implementation gate.
Reconcile every failure by exact path and digest.
Stop on unexplained drift.
Preserve all existing attribution chains.

The current interim ledger includes accepted WS3-A/B/C changes and earlier authorised preservation populations.

No manifest modification is authorised.

20. Implementation Boundaries
Permitted after opening approval
Existing memory-consumer wiring.
Existing binding-root integration.
Existing FilterRegistry consumption.
Existing result-contract consumption.
Bounded output presentation integration where already authorised.
Additive tests and fixtures.
Documentation-matrix updates.
Interim XM8 evidence.
Reserved to separate Authority decision
New Chord output syntax.
New intrinsic output tool.
Frozen result-contract modification.
New CLI output contract.
New memory namespace doctrine.
New persistence backend.
New filter syntax.
System Probe extension.
Excluded
Lattice integration.
Persona and cluster execution.
New runtime scheduler.
New binding resolver.
New governance engine.
MCP transport.
General parser redesign.
Unauthorised XM8 re-freeze.
Remote Git push.
21. Stop Conditions

The Executor SHALL stop and return to the Authority if:

Existing memory contracts cannot support the required behaviour.
A new memory architecture is necessary.
Output requires an unapproved language or runtime contract.
A governance refusal can be converted into a fallback value.
A prohibited value reaches output.
Persistent retrieval cannot be demonstrated across independent executions.
Join-result eligibility is weakened.
Existing WS3-A/B/C behaviour regresses.
System Probe requires modification.
A protected surface requires unapproved changes.
Unexplained XM8 drift appears.
A standing pause prohibits the work.
22. Required Deliverables

D1: Opening Architecture and Scope Assessment.

D2: Memory Governance and Admission Report.

D3: memory. Reference Realisation Report.

D4: Cross-Execution Persistence Evidence.

D5: default/exists Semantic Contract and Tests.

D6: Composition Output Architecture Decision.

D7: Canonical Output Implementation Report.

D8: CLI and Programmatic Output Evidence.

D9: MEM-01..14 Acceptance Matrix.

D10: ABS-01..12 Acceptance Matrix.

D11: OUT-01..18 Acceptance Matrix.

D12: System Probe End-to-End Evidence.

D13: Chord Fixture and Sanity Report.

D14: Documentation Designator Updates.

D15: Governance, Provenance and Replay Report.

D16: Regression and Interim XM8 Ledger.

D17: Residual Concerns and Successor Routing.

D18: Authority Completion Recommendation.

23. Acceptance Gates
Gate	Requirement
WS3-D0	Opening architecture and authority verified
WS3-D1	Memory governance
WS3-D2	memory. references
WS3-D3	Cross-execution persistence
WS3-D4	default/exists
WS3-D5	Canonical composition output
WS3-D6	CLI and programmatic presentation
WS3-D7	System Probe end-to-end evidence
WS3-D8	Provenance, replay and type integrity
WS3-D9	Chord fixture corpus
WS3-D10	Documentation matrices
WS3-D11	Regression and XM8 reconciliation

All gates are mandatory within their accepted implementation scope.

24. Completion Determination

The Executor SHALL recommend one of:

PASS
PASS WITH RESIDUAL CONCERNS
RETURN FOR CORRECTION
BLOCKED

The report SHALL separately identify:

Memory realisation level.
Cross-execution persistence status.
default/exists status.
Composition-output status.
CLI output status.
Programmatic output status.
System Probe evidence.
Governance and replay status.
Chord fixture status.
Documentation-matrix status.
Interim XM8 status.
Remaining Authority decisions.

The Executor SHALL NOT self-certify WS3-D closure.

25. Final Authority Direction

The Authority commissions WS3-D to establish governed memory and standard composition output.

The intended terminal state is:

MEMORY VALUES CAN BE STORED AND RETRIEVED ACROSS EXECUTIONS.

MEMORY REFERENCES USE THE CANONICAL BINDING MODEL.

DEFAULT AND EXISTS HAVE EXPLICIT ABSENCE SEMANTICS.

COMPOSITIONS CAN DELIBERATELY RETURN SELECTED VALUES.

THE CLI CAN PRESENT THOSE VALUES.

STRUCTURED RESULTS REMAIN AVAILABLE PROGRAMMATICALLY.

SYSTEM PROBE DEMONSTRATES REAL END-TO-END BEHAVIOUR.

NO COMPETING MEMORY, BINDING OR OUTPUT ARCHITECTURE IS INTRODUCED.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Classification: BOUNDED IMPLEMENTATION WITH OPENING ARCHITECTURE GATE
Memory: ESSENTIAL
Composition output: ESSENTIAL
CLI presentation: ESSENTIAL
RC-WS3C-1: MANDATORY
System Probe: EXISTING OPERATIONS ONLY
XM8: CONSOLIDATED RE-FREEZE DEFERRED
WS-5: NOT OPENED

End of Commission.

AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
