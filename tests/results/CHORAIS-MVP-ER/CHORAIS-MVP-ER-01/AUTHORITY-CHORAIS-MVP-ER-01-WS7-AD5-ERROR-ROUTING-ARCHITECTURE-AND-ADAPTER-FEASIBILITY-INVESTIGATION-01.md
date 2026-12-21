The AD-5 findings justify a short architectural investigation before W7-M5. The central question is whether Chorais needs one canonical error-routing policy with domain-specific adapters, or whether stage and graph routing can be unified more directly.

The investigation should test both directions of unification. It should also establish where execution-domain selection actually occurs and whether parallel, Mesh and Fabric execution require distinct adapters or can reuse existing ones.

AUTHORITY-CHORAIS-MVP-ER-01-WS7-AD5-ERROR-ROUTING-ARCHITECTURE-AND-ADAPTER-FEASIBILITY-INVESTIGATION-01
Stage, Graph, Parallel and Distributed Error-Routing Architecture

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-7, Governance, Provenance and Execution Evidence
Classification: Binding, evidence-only architectural investigation
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-DESIGN-ACCEPTANCE-ARCHITECTURAL-DETERMINATIONS-AND-IMPLEMENTATION-ENTRY-DIRECTION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS7-M4-ON_ERROR-TRANSITION-RECONCILIATION-AND-ACCEPTANCE-COMMISSION-01
WS-7 W7-M4 Authority Checkpoint Disposition.
Applicable WS-4 coordination, WS-6 execution, governance, EMR, XM8 and standing-pause contracts.
Predecessor evidence

WS7-M4-IMPLEMENTATION-REPORT-01.md, including AD5-C01..C20 and the C. NOT LOSSLESS architectural verdict.

1. Purpose

The Authority commissions a bounded investigation to determine the preferred long-term error-routing architecture.

Zed SHALL assess:

One canonical routing-policy contract with separate stage and graph execution adapters.
Whether parallel execution requires a third adapter.
Whether future Mesh and Fabric execution require distributed-specific adapters.
Where the decision to use stage versus graph routing is currently made.
Whether that decision is architectural, authored, compiler-selected or runtime-selected.
Whether graph routing can be lowered into stage routing.
Whether stage routing can instead be represented through graph routing.
Whether a shared intermediate routing representation is preferable.
Governance, provenance, replay and compatibility implications.
The smallest viable architectural convergence strategy.

No routing implementation or migration is authorised.

2. Architectural Options

Zed SHALL compare four approaches.

Option	Architecture
A	One canonical routing-policy contract with stage and graph adapters
B	Stage routing as the canonical implementation, graph routing lowered into stages
C	Graph routing as the canonical implementation, stage routing expressed through graphs
D	Shared routing IR with domain-specific execution adapters

The assessment SHALL distinguish:

Policy selection.
Error matching.
Governance admission.
Routing decisions.
Execution dispatch.
Termination.
Evidence and replay.

One policy contract does not necessarily require one physical execution engine.

3. Execution-Domain Selection

Zed SHALL trace where Chorais currently chooses between stage and graph routing.

Required investigation

Identify:

Authored Chord or Scena construct.
Parser and AST representation.
IR and Effective IR representation.
Lowering decision.
Runtime entry point.
Executor or factory selection.
Routing-engine construction.
Execution-context ownership.
Governance enforcement.
Trace and journal destination.
Mandatory questions
Is the routing domain selected statically or dynamically?
Can one authored execution invoke both domains?
Can a graph node contain a Scena stage?
Can a stage invoke a graph?
Are the engines mutually exclusive?
Is graph routing reachable through production entry points or only factories/tests?
Does execution-domain selection depend on a feature flag, construct type or executor class?
Could routing-domain selection be made explicit in IR without changing authored syntax?
Required output

An evidence-backed execution-domain selection map, with exact source paths and functions.

No inferred call path may be represented as an observed production path.

4. Reverse Unification: Stage Routing Through Graph Routing

This is a mandatory investigation, not merely an alternative to be mentioned.

Zed SHALL determine whether the graph router can represent stage semantics through restrictions or adapters.

Required evaluation

Can graph routing preserve:

Exactly one selected stage transition.
Authored-order precedence.
Explicit priority.
Duplicate-route rejection.
Same-priority ambiguity rejection.
Governance refusal precedence.
Typed stage identity.
Existing NextStep termination.
Existing ErrorTerminationRecord evidence.
Deterministic replay.
Critical questions
Can graph fan-out be constrained to one target for stage execution?
Can wildcard matching be restricted without changing graph semantics?
Can graph fail_fast=false continuation be prohibited for stage routes?
Can graph route ordering be made deterministic?
Can the graph router return a stage-compatible result without inventing identity mappings?
Would the required changes effectively recreate DefaultTransitionRouter inside the graph engine?

If reverse lowering requires duplicating the stage router's governance and selection logic, Zed SHALL identify that as architectural duplication rather than successful unification.

5. Parallel Execution Adapter Assessment

The Authority requires an explicit determination on whether parallel execution needs its own routing adapter.

Required investigation

Assess:

WS-4 parallel coordination.
Parallel member execution.
Fan-out and fan-in.
Per-branch errors.
Partial success.
Cancellation.
Timeout.
Governance refusal.
Join barriers.
Deterministic error ordering.
Collective non-convergence.
Replay attribution.
Central question

Does parallel execution require different error-routing policy semantics, or only a different execution-dispatch mechanism?

Preferred hypothesis

Parallel execution should reuse the canonical routing-policy contract.

A distinct adapter should be introduced only if parallel execution requires additional observable semantics that cannot be expressed safely through the stage or graph adapter.

Examples might include:

Multiple simultaneous failures.
Branch-local routing.
Aggregated failure disposition.
Join-barrier termination.
Cancellation propagation.

No third adapter SHALL be recommended merely because execution is parallel.

6. Future Mesh and Fabric Assessment

Mesh and Fabric execution SHALL be assessed separately from current local execution.

Required dimensions
Remote execution identity.
Node and worker failure.
Network partition.
Transport timeout.
Partial distributed completion.
Message duplication.
Idempotency.
Governance admission across boundaries.
Distributed causal ordering.
Evidence reconciliation.
Replay versus recovery.
Rebinding and replacement execution.
Required determination

Zed SHALL classify whether future Mesh/Fabric execution needs:

No additional adapter.
An extension to an existing adapter.
A transport/evidence wrapper.
A distinct distributed routing adapter.
A deferred decision pending Runtime Resilience.
Authority preference

Do not introduce a distributed adapter unless a distinct routing-policy requirement is demonstrated.

Distributed failure detection and recovery are not automatically new error-routing semantics.

The assessment SHALL avoid conflating:

Routing an accepted error.
Detecting a remote failure.
Retrying an operation.
Rebinding an execution.
Recovering distributed state.

Those responsibilities may belong to different subsystems.

7. Canonical Policy Contract Assessment

Zed SHALL propose the minimum shared routing contract.

It SHALL consider:

Dimension	Required question
Error identity	Which canonical and original codes are matched?
Governance	When is routing prohibited?
Scope	Stage, node, branch or distributed execution?
Matching	Exact, wildcard or typed predicate?
Priority	How are competing routes ordered?
Cardinality	One target or multiple targets?
Continuation	What happens when no route matches?
Termination	Which accepted termination contract applies?
Identity	How are source and destination identities represented?
Evidence	Which decision and provenance records are mandatory?
Replay	How is the recorded choice reconstructed?
Compatibility	Which existing behaviours must remain unchanged?

The design SHALL distinguish common invariants from adapter-specific behaviour.

8. Mandatory Investigation Gates
AD5-INV01..INV20
Gate	Required evidence
INV01	Stage-routing architecture inventoried
INV02	Graph-routing architecture inventoried
INV03	Actual execution-domain selection point identified
INV04	Production versus factory/test reachability distinguished
INV05	Graph-to-stage lowering feasibility assessed
INV06	Stage-to-graph lowering feasibility assessed
INV07	Shared routing-policy feasibility assessed
INV08	Shared routing-IR feasibility assessed
INV09	Governance equivalence assessed
INV10	Error-matching equivalence assessed
INV11	Priority and ambiguity equivalence assessed
INV12	Fan-out and cardinality assessed
INV13	fail_fast and continuation assessed
INV14	Stage/node identity mapping assessed
INV15	Trace, journal and replay compatibility assessed
INV16	Parallel-execution adapter necessity determined
INV17	Mesh adapter necessity assessed
INV18	Fabric adapter necessity assessed
INV19	Certified surfaces, pauses and migration risks assessed
INV20	Preferred architecture and Authority decision returned

AD5-INV01..INV20 SHALL be individually evidenced.

A gate may PASS by demonstrating that an approach is not viable.

A PASS does not imply implementation feasibility.

9. Required Deliverables

AD5-D01: Current Stage and Graph Routing Inventory.

AD5-D02: Execution-Domain Selection and Call-Path Map.

AD5-D03: Graph-to-Stage Feasibility Assessment.

AD5-D04: Stage-to-Graph Feasibility Assessment.

AD5-D05: Shared Policy and Shared IR Comparison.

AD5-D06: Parallel Execution Adapter Assessment.

AD5-D07: Mesh and Fabric Adapter Assessment.

AD5-D08: Governance, Identity and Replay Compatibility.

AD5-D09: Certified-Surface and Standing-Pause Schedule.

AD5-D10: Architectural Options and Migration Risk Matrix.

AD5-D11: Preferred Architecture Recommendation.

AD5-D12: Authority Decision Register and Implementation Preconditions.

10. Decision Criteria

Each option SHALL be evaluated against:

Semantic completeness.
Governance integrity.
Determinism.
Error identity preservation.
Execution cardinality.
Replay compatibility.
Legacy compatibility.
Implementation complexity.
Certified-surface impact.
Future extensibility.
Migration risk.
Operational maintainability.

Zed SHALL distinguish:

VIABLE
VIABLE WITH CONDITIONS
NOT VIABLE
INSUFFICIENT EVIDENCE

The final recommendation SHALL identify whether the preferred architecture requires:

One router with adapters.
Multiple routers sharing policy.
Shared routing IR.
Separate domain implementations with a convergence contract.

11. Preservation and Restrictions
Starting XM8

SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

The accepted W7-M4 interim ledger records fourteen attributed XM8 discrepancies.

Zed SHALL independently verify the current baseline and ledger before assessment.

Authorised
Read-only repository inspection.
Static call-path analysis.
Existing test execution.
Contract comparison.
Architectural proposals.
Additive evidence and governance recording.
Prohibited
Routing-engine modification.
Graph-to-stage or stage-to-graph migration.
New adapter implementation.
Chord grammar or IR modification.
Governance modification.
Retry or recovery implementation.
Registry modification.
XM8 re-freeze.
Standing-pause exceptions.
FCQR mutation.
Remote push.
Historical rewriting.

No new .fugue/work/ population is authorised.

12. Stop Conditions

Zed SHALL stop if:

The accepted baseline cannot be verified.
An unexplained XM8 discrepancy appears.
A production routing path cannot be distinguished from a test-only path.
The investigation would require behavioural modification.
Governance equivalence cannot be established without an excluded change.
A frozen contract would require modification during assessment.
Historical evidence would require rewriting.

An architectural finding that an option is incompatible is not itself a stop condition.

It SHALL be recorded and assessed.

13. Recording and Authority Return

Zed SHALL:

Record this commission verbatim.
Verify the starting baseline.
Complete AD5-INV01..INV20.
Produce AD5-D01..D12.
Compare all four architectural options.
Identify the actual execution-domain selection points.
Assess both lowering directions.
Determine parallel-adapter necessity.
Assess Mesh/Fabric implications.
Identify certified-surface and pause dependencies.
Return one recommended architecture.
Append the investigation milestone to the session log.
Update Working State additively.
Preserve the XM8 manifest.
STOP before implementation or W7-M5 progression.

No silent progression is authorised.

14. Final Authority Determinations

D-1: AD-5 architectural convergence investigation is COMMISSIONED.

D-2: Stage and graph adapter feasibility SHALL be assessed.

D-3: Parallel adapter necessity SHALL be explicitly determined.

D-4: Mesh and Fabric adapter necessity SHALL be assessed separately.

D-5: The current stage-versus-graph selection point SHALL be identified.

D-6: Both graph-to-stage and stage-to-graph lowering SHALL be assessed.

D-7: Shared policy and shared IR options SHALL be compared.

D-8: Governance, determinism, provenance and replay are mandatory criteria.

D-9: No routing migration or adapter implementation is authorised.

D-10: W7-M5 behavioural commencement remains held pending the investigation return.

D-11: All thirteen standing pauses remain binding.

D-12: XM8 remains locked at 405 members.

D-13: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: COMMISSION AD-5 ERROR-ROUTING ARCHITECTURE AND ADAPTER FEASIBILITY INVESTIGATION

Stage/graph adapters: ASSESS
Parallel adapter: DETERMINE NECESSITY
Mesh/Fabric adapters: ASSESS, NO IMPLEMENTATION
Graph-to-stage lowering: ASSESS
Stage-to-graph lowering: ASSESS
Shared routing policy/IR: ASSESS
W7-M5: HELD PENDING RETURN
XM8: 405 MEMBERS, LOCKED
Remote push: NOT AUTHORISED

End of Authority Investigation Commission.

AUTHORITY-CHORAIS-MVP-ER-01-WS7-AD5-ERROR-ROUTING-ARCHITECTURE-AND-ADAPTER-FEASIBILITY-INVESTIGATION-01

## Drafting rationale

This investigation deliberately tests the possibility that graph routing could be the more expressive canonical execution representation, rather than assuming stage routing must remain the foundation.

It also asks whether parallel and future distributed execution genuinely require new routing adapters or merely different dispatch and evidence mechanisms.

The objective is to make AD-5 a deliberate architectural choice based on actual execution semantics and call paths, rather than allowing the current two-router implementation to become permanent through inertia.
