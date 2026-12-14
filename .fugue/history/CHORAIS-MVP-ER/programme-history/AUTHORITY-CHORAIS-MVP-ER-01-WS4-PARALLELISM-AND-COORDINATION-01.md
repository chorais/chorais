# AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01

**Recorded verbatim from Authority issue, including all addenda in issued order.**

---

AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
Authority Commission
Bounded Parallel Execution, Join Semantics and Coordination Realisation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-4 Scheduling, Parallelism and Coordination
Classification: Implementation, realisation and conformance commission
Status: Draft for issue
Date: 13 December 2026

1. Purpose

The Authority commissions WS-4 following successful closure of WS-1.

WS-1 established faithful Chord-to-Chorais execution and demonstrated R5 end-user-realised plugin execution through the canonical runtime.

WS-4 shall establish whether Chorais can coordinate multiple independent operations according to declared execution semantics.

The purpose is not distributed execution.

The purpose is not persona cognition.

The purpose is not cluster deliberation.

The purpose is:

To establish bounded, deterministic and governable coordination of multiple executable operations.

2. Scope

WS-4 SHALL address:

Scheduling semantics
Sequential execution.
Independent parallel execution.
Deterministic task fan-out.
Deterministic task join.
Completion criteria.

Coordination semantics
ALL joins.
ANY joins.
NAMED joins.
QUORUM joins.

Runtime behaviour
Context isolation.
Execution identity preservation.
Timeout handling.
Cancellation handling.
Partial failures.
Failure propagation.
Coordination evidence.

Chord semantic consumption
Parallel declarations.
Coordination declarations.
Scheduling qualifiers.
Runtime materialisation.
Runtime consumption.

3. Explicit Non-Goals

WS-4 SHALL NOT implement:

Persona cognition.
Cluster cognition.
Consensus mechanisms.
Delegated cognitive orchestration.
Inter-persona communication.
Distributed execution.
Mesh propagation.
Federation.
MCP transport.
Lattice integration.
Frontend work.

These belong to later workstreams.

4. Primary Conformance Instrument

The System Probe plugin remains the canonical proving fixture.

The workstream SHALL use:

delayed_echo(identifier, delay_seconds)

as the primary scheduling and coordination instrument.

The Authority determines that runtime coordination SHALL be proven through observable execution behaviour before cognitive execution is added.

5. Runtime Semantics to Realise

WS4-A: Sequential Execution

The existing sequential model shall be validated and preserved.

Acceptance:

Order is deterministic.
Results are attributable.
Existing behaviour remains unchanged.

WS4-B: Parallel Fan-Out

Multiple independent invocations execute concurrently.

Example:

Identifier	Delay
A	6s
B	2s
C	4s

Acceptance:

Execution overlaps in time.
Context remains isolated.
Invocation identities remain distinct.
Results remain attributable.
Deterministic join ordering is preserved.

WS4-C: ALL Join

Completion requires successful completion of all required participants.

Acceptance:

Stage completes after the final participant.
Failed participants are visible.
Aggregation remains deterministic.

WS4-D: ANY Join

Completion requires the first successful participant.

Acceptance:

Completion occurs on first success.
Remaining work follows the declared cancellation or continuation policy.
Result selection is explicit and attributable.

WS4-E: NAMED Join

Completion requires specific named participants.

Example:

B is required.
A and C may continue independently.

Acceptance:

Declared dependencies honoured.
Missing required participant prevents completion.

WS4-F: QUORUM Join

Completion requires N successful participants.

Example:

Any 2 of A, B, C.

Acceptance:

Quorum counted deterministically.
Failure conditions explicit.
Impossible quorum detected.

6. Timeout and Cancellation

WS-4 shall determine and realise the minimum viable timeout model.

The Executor shall investigate:

Execution timeout

Whether an invocation may terminate independently.

Stage timeout

Whether a stage may terminate while constituent work continues.

Cancellation

Whether unused work can be stopped.

Deferred cancellation

Whether unfinished work may continue while excluded from aggregation.

The Executor shall recommend the smallest coherent model.

No distributed scheduler is authorised.

7. Context Isolation

The assessment identified mutable context concerns during concurrent execution planning.

WS-4 SHALL demonstrate:

No execution-state corruption.
No identity collisions.
No result overwrites.
No trace corruption.
No governance leakage between participants.

Isolation must be demonstrated before concurrency can be accepted.

8. Acceptance Test Matrix

P4-01

Sequential A→B→C.

Expected:

Deterministic ordering.
Existing behaviour unchanged.

P4-02

Parallel A,B,C.

Expected:

Concurrent execution.
Correct attribution.

P4-03

ALL join.

Expected:

Complete after A, B and C finish.

P4-04

ANY join.

Expected:

Complete after the first success.

P4-05

NAMED(B).

Expected:

Complete only after B succeeds.

P4-06

QUORUM(2).

Expected:

Complete after any two successful results.

P4-07

Participant timeout.

Expected:

Explicit timeout behaviour.

P4-08

Participant failure.

Expected:

Explicit failure behaviour.

P4-09

Impossible quorum.

Expected:

Explicit failure.

P4-10

Replay.

Expected:

Deterministic join evidence.

P4-11

Refusal during parallel execution.

Expected:

Governance preserved.
Refused operation never executes.

P4-12

Repeated execution.

Expected:

Stable result selection.

9. Deliverables

D1

Runtime Scheduling Assessment.

D2

Parallel Execution Design.

D3

Join Semantics Contract.

D4

Context Isolation Assessment.

D5

Timeout and Cancellation Model.

D6

System Probe Parallelism Evidence.

D7

Acceptance Test Results.

D8

Regression Assessment.

D9

Replay Assessment.

D10

Executive Recommendation.

10. Acceptance Gates

WS4-A

Sequential model preserved.

WS4-B

Parallel execution demonstrated.

WS4-C

ALL, ANY, NAMED and QUORUM implemented or explicitly dispositioned.

WS4-D

Isolation demonstrated.

WS4-E

Governance preserved.

WS4-F

Replay evidence preserved.

WS4-G

Full acceptance-test matrix executed.

11. Closure Recommendation Criteria

The Executor may recommend closure only if:

Parallel execution is operational.
Join semantics are operational.
Timeout behaviour is understood.
Governance survives concurrent execution.
Replay survives concurrent execution.
No standing pause is violated.
No unauthorised runtime architecture is introduced.

12. Final Direction

WS-4's purpose is not to make Chorais "faster".

Its purpose is to establish:

Declarative, governable coordination of independent execution units.

That capability becomes the foundation for:

WS-5 Persona Execution.
WS-6 Cluster Cognition.
Future MCP integrations.
Future multi-provider orchestration.

Once WS-4 is accepted, the next logical commission would be:

WS-5 Persona and Cognitive Execution

because we would then have a proven execution substrate on which the cognitive layer can safely depend.

Authority: figurativelycthulhu
Status: Draft for Issue
Workstream: WS-4 Scheduling, Parallelism and Coordination Realisation

End of Commission.

---

Addendum: WS-4 Language Realisation Principles

WS4-L1: Existing Language First

The Executor SHALL begin from the current Chord language and EffectiveIR representations.

The default assumption is:

Existing parallelism, scheduling and coordination semantics already represented in Chord SHALL be realised through runtime consumption before any grammar extension is considered.

The burden of proof lies with introducing new syntax.

Not with consuming existing syntax.

WS4-L2: Runtime Realisation Before Grammar Evolution

The Executor SHALL demonstrate that existing language structures are insufficient before proposing:

New keywords.
New scheduling syntax.
New join syntax.
New runtime directives.
New coordination primitives.

For every proposed language addition, the Executor must show:

Existing grammar cannot express the required intent.
Existing IR cannot represent the required intent.
Existing materialisation cannot carry the required intent.
Existing runtime cannot consume the required intent.
The proposed addition provides unique user value.

WS4-L3: Chord Preservation

Unless explicitly authorised:

Grammar changes are excluded.
Parser changes are excluded.
AST changes are excluded.
IR redesign is excluded.

WS-4 shall prefer:

Runtime consumption.
Runtime scheduling.
Runtime coordination.
Runtime aggregation.
Runtime diagnostics.

The objective is to prove that the runtime can execute the concurrency model already described by Chord.

Addendum: WS-4 Runtime Boundaries

Authorised Runtime Scope

WS-4 may modify:

Scheduling machinery.
Execution coordinators.
Runtime dispatch.
Execution orchestration.
Join handling.
Timeout handling.
Cancellation handling.
Aggregation coordination.
Execution evidence.

Provided those changes remain within existing authority and freeze controls.

Restricted Runtime Scope

WS-4 SHALL NOT:

Introduce a second execution runtime.
Introduce a second scheduler.
Introduce parallel governance pathways.
Introduce alternate admission pathways.
Introduce alternate provenance pathways.
Introduce alternate replay models.

The existing runtime remains authoritative.

Addendum: WS-4 Conformance Principle

Runtime Shall Serve the Language

For every realised scheduling feature, the Executor SHALL identify:

Chord declaration

How the user authors it.

EffectiveIR representation

How the compiler preserves it.

Runtime materialisation

How the runtime receives it.

Runtime consumption

How scheduling behaviour changes because of it.

Evidence

How execution proves the behaviour.

The desired posture is:

Stage	Requirement
Chord	Existing semantics preserved
EffectiveIR	Existing semantics preserved
Runtime	New behaviour realised
Evidence	Behaviour observable

The inverse posture is prohibited:

Stage	Anti-pattern
Runtime	New capability invented
Chord	Cannot describe it
EffectiveIR	Cannot represent it
User	Cannot control it

Additional WS-4 Acceptance Gates

WS4-G: Language Fidelity

For every realised coordination feature:

Existing Chord authoring form identified.
Existing EffectiveIR representation identified.
Runtime consumer identified.
Runtime behaviour demonstrated.
Behaviour traceable in execution evidence.

A feature SHALL NOT be accepted merely because the runtime can perform it.

The feature must be reachable through Chord.

WS4-H: No Unnecessary Grammar Expansion

The Executor SHALL provide a language-impact table.

Capability	Existing Chord Representation	New Grammar Required?	Evidence

Acceptance requires:

Existing forms consumed wherever possible.
Any proposed grammar change justified.
Any unavoidable language gap explicitly recorded.

The preferred outcome is:

Zero grammar modifications.

WS4-I: Parallelism Realisation

The Executor SHALL explicitly demonstrate that:

Existing authored parallel constructs materially alter runtime behaviour.
Runtime behaviour is measurably different from sequential execution.
Parallel semantics are observable.
Existing declarations are no longer contractual-only.

This gate is important because the assessment identified parallel constructs as present in Chord but not consumed at runtime.

Additional Deliverable

D11: Chord Scheduling Realisation Matrix

For every scheduling or coordination concept:

Concept	Grammar	IR	Runtime	Status

Sequential	Present	Present	Consumed	Realised
Parallel	Present	Present	Consumed	Realised
ALL Join	Present/Derived	Present	Consumed	Realised
ANY Join	Present/Derived	Present	Consumed	Realised
NAMED Join	Present/Derived	Present	Consumed	Realised
QUORUM Join	Present/Derived	Present	Consumed	Realised
Timeout	Present/Derived	Present	Consumed	Realised
Cancellation	Present/Derived	Present	Consumed	Realised

The matrix SHALL also identify any semantics that remain:

CONTRACT-REALISED.
COMPONENT-REALISED.
RUNTIME-REALISED.

Using the adopted R1–R5 framework.

---

ADDENDUM WS4-A
Chord Parallelism and Coordination Realisation Controls

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
Authority: figurativelycthulhu
Classification: Binding language-fidelity and implementation-control addendum
Status: Proposed for incorporation

1. Purpose

The purpose of WS-4 is:

To realise, consume and execute the scheduling, concurrency and coordination semantics already expressed by Chord wherever such semantics exist.

WS-4 is not a language-design workstream.

WS-4 is not authorised to compensate for missing runtime behaviour through arbitrary runtime invention.

The objective is:

Chord → EffectiveIR → Runtime → Observable Behaviour

with explicit evidence at every stage.

2. Parser and Grammar Change Controls

WS4-PC-1: No Grammar Changes by Default

The Executor SHALL assume that existing scheduling and concurrency semantics already exist in the language until proven otherwise.

The following are excluded unless separately authorised:

Grammar modifications.
Token additions.
Parser modifications.
New scheduling keywords.
New concurrency syntax.
New join syntax.
New timeout syntax.
New aggregation syntax.

The burden of proof lies with proposing grammar changes.

Not with consuming existing grammar.

WS4-PC-2: Parser Preservation

Before any parser modification is proposed, the Executor must demonstrate:

Existing grammar cannot express the required intent.
Existing AST cannot represent the required intent.
Existing EffectiveIR cannot preserve the required intent.
Existing runtime-materialisation pathways cannot carry the required intent.
The proposed grammar addition introduces genuinely new user capability.

A runtime realisation failure does not justify a grammar change.

WS4-PC-3: EffectiveIR Priority

The Executor SHALL begin from the EffectiveIR inventory.

For every scheduling or coordination concept:

Identify the Chord authoring form.
Identify the EffectiveIR representation.
Identify the materialisation path.
Identify the runtime consumer.
Identify the behavioural effect.

Only after the full chain is traced may new language requirements be proposed.

WS4-PC-4: Stop Condition

Implementation SHALL stop if a proposed runtime capability cannot be mapped to:

Existing Chord syntax.
Existing AST structures.
Existing EffectiveIR structures.

The Executor SHALL return an Authority decision input rather than inventing runtime-only semantics.

3. Chord-to-Runtime Traceability Requirement

The Executor SHALL construct a complete scheduling traceability matrix.

This matrix becomes a mandatory deliverable.

D11: Chord Scheduling and Coordination Realisation Matrix

For every scheduling or concurrency construct:

Construct	Grammar	AST	EffectiveIR	Runtime Consumer	Runtime Behaviour	Evidence	Status

Required statuses:

DESIGN-REALISED.
CONTRACT-REALISED.
COMPONENT-REALISED.
RUNTIME-REALISED.
END-USER-REALISED.
DEFERRED.
REJECTED-LOUD.

Every row must contain source references and execution evidence.

4. Mandatory Primitive Inventory

The Executor SHALL locate and assess every scheduling primitive currently represented within the language and runtime.

The inventory shall include, at minimum:

Sequential execution
Parallel execution
Fan-out
Fan-in
Aggregation
Timeout
Completion mode
Retry
Backoff
Failure handling
Cancellation
Partial completion
Dependency ordering
Stage coordination
Scheduling qualifiers
Runtime coordination metadata

The Executor SHALL identify any additional primitives present in current grammar, AST or EffectiveIR structures.

No primitive may be ignored because it is currently non-functional.

5. Primitive Realisation Tests

Every identified primitive must be classified.

For each primitive the Executor must establish:

A. Language Presence

Can it be authored?

B. Structural Preservation

Does it survive to EffectiveIR?

C. Runtime Materialisation

Does the runtime receive it?

D. Runtime Consumption

Does it actually change runtime behaviour?

E. Observable Execution

Can the effect be demonstrated?

F. Replay Evidence

Can the effect be reconstructed?

A primitive may not be classified as realised solely because it survives parsing.

6. System Probe Extension Rules

The Authority accepts System Probe as the canonical WS-4 proving instrument.

However:

WS4-SP-1

System Probe must remain minimal.

Its purpose is proving orchestration behaviour.

Not modelling business workflows.

WS4-SP-2

If the Executor determines that additional operations are required to demonstrate a scheduling primitive, the Executor SHALL:

Document the primitive.
Document the gap.
Explain why existing operations are insufficient.
Define the proposed operation.
Define acceptance tests.
Define provenance requirements.
Define governance implications.

Then stop and return to the Authority.

No additional System Probe operation may be implemented without explicit approval.

WS4-SP-3

The existing operations remain the authoritative baseline:

system_name
greet
read_fixture
delayed_echo

The Executor must attempt to realise all declared scheduling semantics using these operations before proposing extensions.

7. WS-4 Acceptance Gates (Additional)

WS4-H: Language Fidelity

Acceptance requires:

Every realised runtime capability maps to an authored Chord construct.
Every realised runtime capability maps to EffectiveIR.
Runtime behaviour demonstrably originates from authored language semantics.
No runtime-only scheduling concept is introduced.

WS4-I: Primitive Coverage

Acceptance requires:

Every known scheduling primitive has a status.
Every deferred primitive has a rationale.
Every rejected primitive produces an explicit diagnostic.
No scheduling primitive silently disappears.

WS4-J: Runtime Consumption

Acceptance requires evidence that the runtime actually consumes the scheduling primitive.

Carriage alone is insufficient.

WS4-K: End-to-End Traceability

Acceptance requires:

Chord source.
EffectiveIR representation.
Runtime evidence.
Execution evidence.

All linked together.

A primitive may not be accepted without the complete chain.

WS4-L: System Probe Sufficiency

Acceptance requires either:

Outcome A

All required primitives demonstrated using the existing four System Probe operations.

or

Outcome B

Authority-approved extension operations, each separately justified and accepted.

No unapproved probe expansion is permitted.

8. Final Direction

The Authority's preferred WS-4 outcome is:

Realise existing Chord scheduling semantics through runtime implementation while leaving the grammar, parser and authoring model unchanged.

Grammar modifications are considered a failure of optimisation, not a success criterion.

The strongest WS-4 result is:

Existing Chord constructs remain unchanged.
Existing EffectiveIR remains unchanged.
Runtime support becomes real.
System Probe demonstrates the behaviour.
End-user evidence proves the behaviour.

Any proposal that requires significant grammar evolution must return for explicit Authority review before implementation.

End of Addendum WS4-A.
