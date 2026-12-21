# AUTHORITY-CHORAIS-MVP-ER-01-WS7-AD5-PRODUCTION-EXECUTION-ARCHITECTURE-DECISION-SYNTHESIS-COMMISSION-01

Production AssemblyExecutor, Stage Execution, Dormant Graph Engine and Surgical Routing-Policy Convergence

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-7, Governance, Provenance and Execution Evidence
Assessment: AD-5 Production Architecture Decision Synthesis
Classification: Binding, evidence-only architectural investigation
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

## Governing instruments

- AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-DESIGN-ACCEPTANCE-ARCHITECTURAL-DETERMINATIONS-AND-IMPLEMENTATION-ENTRY-DIRECTION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS7-M4-ON_ERROR-TRANSITION-RECONCILIATION-AND-ACCEPTANCE-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS7-AD5-ERROR-ROUTING-ARCHITECTURE-AND-ADAPTER-FEASIBILITY-INVESTIGATION-01
- WS-7 W7-M4 Authority Checkpoint Disposition.
- AD-5 Investigation Authority Determination.
- Applicable WS-3, WS-4, WS-6, governance, EMR, XM8 and standing-pause contracts.

## Predecessor evidence

- AD5-ROUTING-ARCHITECTURE-INVESTIGATION-REPORT-01.md

The previous investigation established that the stage and test-only graph routers cannot be losslessly lowered into one another, and recommended Option A with separate execution adapters.

The subsequent Executor discussion identified an additional production assembly execution pathway that now requires direct examination.

## 1. Purpose

The Authority commissions a bounded architectural decision-synthesis investigation.

The investigation SHALL determine:

- Whether the production AssemblyExecutor is the correct future graph-routing integration target.
- Whether the production stage and assembly execution systems can share a canonical routing-policy contract.
- Whether the existing test-only graph engine offers capabilities that cannot be preserved elsewhere.
- Whether maintaining two production execution domains is architecturally justified.
- Whether a single production execution substrate is viable without weakening governance, determinism or replay.
- Whether the dormant graph engine should be retained, selectively extracted, retired or reconsidered for production.
- Whether the two ExecutionEngine abstractions create avoidable architectural ambiguity.
- Whether Option A remains the preferred architecture after production assembly execution is included.
- Which exact functions, interfaces and data structures would form the smallest safe convergence boundary.
- Which architectural decisions require separate Authority approval.

No implementation, refactoring, migration or retirement is authorised.

## 2. Competing Architectural Hypotheses

Zed SHALL evaluate the following hypotheses without assuming that any is correct.

| Hypothesis | Proposed architecture |
|---|---|
| H-A | One canonical routing-policy contract with production stage and assembly adapters |
| H-B | Stage execution remains the sole canonical routing substrate; assembly routing is expressed through stage contracts |
| H-C | Production assembly/graph execution becomes canonical; stage routing is expressed as a graph projection |
| H-D | Stage and assembly remain independently governed execution systems with explicit compatibility boundaries |
| H-E | A shared routing-policy library is viable, but adapter unification provides insufficient benefit |
| H-F | Existing dormant graph machinery should be retained only as test/reference infrastructure |

Required evaluation

Each hypothesis SHALL be assessed against:

- Semantic completeness.
- Governance integrity.
- Error identity.
- Determinism.
- Routing cardinality.
- Execution identity.
- Replay.
- Production compatibility.
- Implementation complexity.
- Certified-surface impact.
- Maintenance burden.
- Future extensibility.

The Executor SHALL identify evidence that supports and contradicts each hypothesis.

## 3. Production Execution Architecture Inventory

The investigation SHALL examine three execution surfaces.

### 3.1 Production stage execution

Primary surfaces:

- chorais/runtime/stage_executor.py
- chorais/runtime/runtime_loop.py
- chorais/runtime/transition_router.py
- chord/bootstrap/run_chord.py

Required assessment:

- Entry points.
- Stage execution.
- Transition selection.
- Governance admission.
- Error propagation.
- Termination.
- Execution identity.
- Journal integration.
- Replay.
- Parallel coordination.

### 3.2 Production assembly execution

Primary surfaces:

- chorais/runtime/execution_engine.py
- chorais/runtime/assembly_executor.py
- Relevant assembly and Scena execution interfaces.

Required assessment:

- Production entry points.
- Assembly-node execution.
- Topological ordering.
- Node dependencies.
- Failure propagation.
- Existing fallback behaviour.
- Governance admission.
- Execution identity.
- Provider Registry integration.
- Evidence and replay.
- Whether error/event routing is absent, partial or implemented through another mechanism.

### 3.3 Dormant graph execution

Primary surfaces:

- chorais/execution/engine.py
- chorais/execution/sync_engine.py
- chorais/execution/error_router.py
- chorais/execution/event_router.py
- chorais/execution/factory.py
- chorais/execution/mock_engine.py
- chorais/execution/registry.py

Required assessment:

- Unique capabilities.
- Test-only reachability.
- Duplicated abstractions.
- Dependency footprint.
- Frozen-contract implications.
- Test infrastructure value.
- Potential retirement impact.
- Whether its routing semantics are relevant to production assembly execution.

## 4. Production Call-Path Verification

Zed SHALL produce an independently verified call-path inventory.

Mandatory questions

- Which production entry points invoke DefaultRuntimeLoop?
- Which invoke AssemblyExecutor?
- Can stage execution invoke assembly execution?
- Can assembly execution invoke stage execution?
- Are the execution contexts shared or distinct?
- Are governance decisions enforced through the same machinery?
- Are accepted outputs journalled through the same interfaces?
- Do both paths use the same provider Registry?
- Do both paths produce compatible error identities?
- Can either path consume the other's execution evidence?

Evidence requirement

Every claimed production path SHALL include:

- Entry-point function.
- Source file.
- Call chain.
- Runtime class.
- Relevant interface.
- Test exercising the path.
- Evidence classification.

A test-only call path SHALL NOT be represented as production integration.

## 5. Surgical Convergence Assessment

This is the principal deliverable.

Zed SHALL identify the smallest exact architectural seam at which shared routing policy could be introduced.

### Required seam candidates

- S-1: Error classification boundary — Can stage and assembly errors be normalised into the accepted canonical taxonomy without losing originating identity?
- S-2: Governance admission boundary — Can one governance decision contract be applied before routing in both execution domains?
- S-3: Routing-policy evaluation — Can a shared policy evaluator determine handler eligibility, matching and precedence without owning execution dispatch?
- S-4: Domain-specific dispatch — Can stage and assembly execution retain their respective dispatch mechanisms?
- S-5: Termination mapping — Can both execution domains produce attributable termination outcomes without changing their existing public result contracts?
- S-6: Evidence and journalling — Can the production assembly path use the accepted evidence architecture without introducing a second journal?
- S-7: Replay — Can recorded assembly routing decisions be reconstructed through existing replay machinery?
- S-8: Identity — Can stage and node identities remain separate while sharing policy decisions?
- S-9: Event routing — Does the dormant EventRouter provide semantics that production assembly execution actually needs?
- S-10: Mock execution — Can the useful mock infrastructure be retained without retaining the entire dormant execution-engine abstraction?

Required result

For every seam, Zed SHALL report:

- Exact file.
- Exact function/class.
- Current input contract.
- Current output contract.
- Proposed minimum change.
- Required adapter or interface.
- Governance implications.
- Replay implications.
- XM8/M7 implications.
- Regression population.
- Risk classification.
- Recommendation.

No speculative seam may be presented as implementation-ready without source-level evidence.

## 6. Shared Routing-Policy Feasibility

The investigation SHALL test whether one policy contract can govern:

- Stage error transitions.
- Assembly-node failures.
- Graph wildcard routing.
- Graph fan-out.
- Governance refusals.
- Handler eligibility.
- Ambiguity.
- Termination.
- Evidence.
- Replay.

Mandatory distinction

Policy evaluation SHALL NOT silently become execution scheduling.

A shared policy may determine eligible routing actions.

The domain adapter remains responsible for executing those actions.

Required assessment

Zed SHALL determine whether the shared policy can be:

- A pure function.
- An immutable configuration object.
- A versioned policy contract.
- An existing runtime service.
- An additive internal interface.

The preferred implementation shape SHALL be selected on evidence, not assumed.

## 7. Single-Engine Versus Multiple-Engine Assessment

The investigation SHALL explicitly answer:

Would Chorais become simpler, safer and more maintainable by consolidating its production stage and assembly execution systems into one physical engine?

Required analysis

Compare:

### Single-engine architecture

Potential advantages:

- Fewer runtime abstractions.
- Shared execution identity.
- Shared governance.
- Shared journal.
- Reduced duplication.

Potential risks:

- Loss of stage-specific semantics.
- Loss of assembly topological execution.
- Larger frozen-contract changes.
- More complex scheduling.
- Replay incompatibility.
- Increased regression blast radius.

### Multiple-engine architecture

Potential advantages:

- Domain-specific execution.
- Bounded adapters.
- Existing production compatibility.
- Independent dispatch semantics.

Potential risks:

- Policy drift.
- Duplicate error handling.
- Duplicate governance logic.
- Inconsistent evidence.

Required conclusion

Zed SHALL determine whether physical engine consolidation is:

- Necessary.
- Beneficial but optional.
- Unnecessary.
- Harmful under current contracts.

## 8. Dormant ExecutionEngine Disposition

Zed SHALL assess four options.

| Option | Treatment |
|---|---|
| E1 | Retain unchanged as a non-production reference |
| E2 | Retain only useful mock and routing assets |
| E3 | Archive the dormant engine |
| E4 | Rehabilitate it as a production execution engine |

Required evidence

- All imports and construction sites.
- Test dependencies.
- Unique behaviour.
- Duplicate abstractions.
- Frozen public contracts.
- XM8 membership.
- Historical fixture dependencies.
- Potential migration destination.

Mandatory question

Can the dormant engine be removed without losing unique, accepted capabilities or invalidating historical evidence?

A recommendation to retire SHALL include an exact replacement or preservation plan for every unique capability.

No retirement is authorised by this commission.

## 9. ExecutionEngine Naming Collision

The investigation SHALL explicitly assess:

- chorais/runtime/execution_engine.py::ExecutionEngine
- chorais/execution/engine.py::ExecutionEngine

Required determination

- Are both publicly imported?
- Are both part of frozen contracts?
- Could either be renamed safely?
- Would an alias preserve compatibility?
- Would module-level qualification be sufficient?
- Is documentation clarification preferable to source renaming?

No rename is authorised.

## 10. Parallel, Mesh and Fabric Implications

The previous AD-5 investigation established that parallel execution does not currently require a third routing adapter.

Zed SHALL verify that conclusion against the production assembly path.

### Parallel

Assess whether:

- Stage parallel joins remain sufficient.
- Assembly execution introduces distinct concurrent-failure semantics.
- A shared routing policy can preserve deterministic aggregation.

### Mesh and Fabric

Assess whether future distributed execution changes:

- Routing-policy semantics.
- Transport evidence.
- Execution identity.
- Failure detection.
- Recovery ownership.

Boundary

No Mesh/Fabric adapter implementation is authorised.

Runtime Resilience remains the separately governed successor.

## 11. Evidence and Test Requirements

The investigation SHALL use existing executable tests where possible.

### Mandatory evidence classes

- Static source inspection.
- Production call-path tracing.
- Existing stage integration tests.
- Existing assembly integration tests.
- Dormant graph-engine tests.
- Governance conformance tests.
- EMR journal/replay tests.
- Identity and error-classification tests.

### Test-confidence classification

Every result SHALL be labelled:

- PRODUCTION-PATH INTEGRATION
- PRODUCTION-COMPONENT
- TEST-ONLY DOMAIN
- STATIC CONTRACT
- ARCHITECTURAL INFERENCE

Important acceptance rule

A test-only graph-engine PASS SHALL NOT be counted as production assembly-routing acceptance.

## 12. Mandatory Decision-Synthesis Gates

AD5-SYN01..SYN24

| Gate | Required evidence |
|---|---|
| SYN01 | Production stage execution inventoried |
| SYN02 | Production assembly execution inventoried |
| SYN03 | Dormant graph execution inventoried |
| SYN04 | Production call paths verified |
| SYN05 | Stage/assembly invocation relationship established |
| SYN06 | Governance contracts compared |
| SYN07 | Error taxonomy and propagation compared |
| SYN08 | Execution identity contracts compared |
| SYN09 | Journal and replay contracts compared |
| SYN10 | Stage routing semantics preserved |
| SYN11 | Assembly failure semantics established |
| SYN12 | Dormant graph unique capabilities identified |
| SYN13 | Shared routing-policy feasibility assessed |
| SYN14 | S-1..S-10 surgical seams evidenced |
| SYN15 | Single-engine feasibility assessed |
| SYN16 | Multiple-engine feasibility assessed |
| SYN17 | Dormant-engine retention options compared |
| SYN18 | ExecutionEngine naming collision assessed |
| SYN19 | Parallel adapter conclusion revalidated |
| SYN20 | Mesh/Fabric implications assessed |
| SYN21 | Certified-surface and XM8 impact assessed |
| SYN22 | Standing-pause and FCQR implications assessed |
| SYN23 | Architectural hypotheses H-A..H-F adjudicated |
| SYN24 | Preferred architecture and exact Authority decisions returned |

AD5-SYN01..SYN24 SHALL be individually evidenced.

A gate may PASS by demonstrating that a hypothesis is not viable.

## 13. Required Deliverables

- AD5-SYN-D01: Three-Domain Execution Inventory.
- AD5-SYN-D02: Production Entry-Point and Call-Path Map.
- AD5-SYN-D03: Governance and Error-Identity Comparison.
- AD5-SYN-D04: Execution Identity, Journal and Replay Comparison.
- AD5-SYN-D05: Surgical Convergence Seam Register S-1..S-10.
- AD5-SYN-D06: Shared Routing-Policy Feasibility.
- AD5-SYN-D07: Single-Engine Versus Multiple-Engine Assessment.
- AD5-SYN-D08: Dormant ExecutionEngine Retention/Retirement Assessment.
- AD5-SYN-D09: ExecutionEngine Naming-Collision Assessment.
- AD5-SYN-D10: Parallel, Mesh and Fabric Assessment.
- AD5-SYN-D11: Certified-Surface, Pause and Regression Impact.
- AD5-SYN-D12: Architectural Hypothesis Comparison.
- AD5-SYN-D13: Authority Decision Register.
- AD5-SYN-D14: Final Decision-Synthesis Recommendation.

## 14. Decision-Synthesis Standard

Zed SHALL return one of:

### A. CONFIRM OPTION A

The production stage and assembly systems can share a canonical policy through bounded adapters.

### B. MODIFY OPTION A

The shared-policy approach is viable, but its adapter boundaries or execution ownership require revision.

### C. REJECT OPTION A

Evidence demonstrates that a different architecture is materially safer or more maintainable.

### D. INSUFFICIENT EVIDENCE

A consequential architectural choice cannot yet be supported.

Required recommendation

The final return SHALL include:

- Preferred architecture.
- Evidence supporting it.
- Evidence against it.
- Exact convergence seams.
- Minimal implementation sequence.
- Certified-surface changes.
- Regression and replay obligations.
- Dormant-engine disposition.
- Decisions reserved for Authority.
- Whether convergence should occur before or after WS-7 closure.

The recommendation SHALL be falsifiable through specified executable tests.

## 15. Preservation and Restrictions

XM8 baseline

Manifest SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

The existing fourteen attributed WS-7 discrepancies remain recorded.

### Authorised

- Read-only repository inspection.
- Static call-path analysis.
- Existing test execution.
- Architecture and compatibility analysis.
- Additive evidence production.
- Additive governance recording.

### Prohibited

- Product-source modification.
- New routing adapter.
- Routing-engine migration.
- AssemblyExecutor refactoring.
- Dormant-engine retirement.
- ExecutionEngine renaming.
- Chord grammar/IR modification.
- Governance modification.
- Retry or recovery implementation.
- Registry modification.
- XM8 re-freeze.
- Standing-pause exception.
- FCQR mutation.
- Remote push.
- Historical rewriting.
- New .fugue/work/ population.

## 16. Stop Conditions

Zed SHALL stop if:

- The XM8 baseline cannot be verified.
- An unexplained protected-surface discrepancy appears.
- A production call path cannot be distinguished from a test-only path.
- A required assessment would necessitate behavioural modification.
- A frozen public contract must be changed to complete the investigation.
- Historical evidence would require rewriting.
- A standing pause prohibits the assessment.

An architectural finding that contradicts Option A is not a stop condition.

It SHALL be recorded and assessed.

## 17. Recording and Authority Return

Zed SHALL:

- Record this commission verbatim.
- Verify the starting baseline.
- Complete AD5-SYN01..SYN24.
- Produce AD5-SYN-D01..D14.
- Identify all ten surgical convergence seams.
- Compare H-A..H-F.
- Evaluate the dormant-engine options E1..E4.
- Classify production and test evidence honestly.
- Return the exact Authority decisions required.
- Append the investigation milestone to the session log.
- Update Working State additively.
- Preserve XM8.
- Make no remote push.
- STOP before architectural ratification or W7-M5 implementation.

No silent progression is authorised.

## 18. Final Authority Determinations

- D-1: AD-5 Production Execution Architecture Decision Synthesis is COMMISSIONED.
- D-2: Option A SHALL be tested as a hypothesis, not assumed.
- D-3: Production AssemblyExecutor SHALL be included in the assessment.
- D-4: Production stage and assembly execution SHALL be compared directly.
- D-5: Dormant graph-engine value and retirement options SHALL be assessed.
- D-6: S-1..S-10 surgical convergence seams are mandatory.
- D-7: H-A..H-F architectural hypotheses are mandatory.
- D-8: E1..E4 dormant-engine dispositions are mandatory.
- D-9: Production-path evidence SHALL be distinguished from test-only evidence.
- D-10: AD5-SYN01..SYN24 and AD5-SYN-D01..D14 are mandatory.
- D-11: No implementation, refactoring, migration or retirement is authorised.
- D-12: W7-M5 remains held pending the synthesis return and Authority adjudication.
- D-13: All thirteen standing pauses remain binding.
- D-14: XM8 remains locked at 405 members.
- D-15: No remote push or publication authority is granted.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: COMMISSION AD-5 PRODUCTION EXECUTION ARCHITECTURE DECISION SYNTHESIS AND SURGICAL CONVERGENCE ASSESSMENT

- Production stage execution: ASSESS
- Production assembly execution: ASSESS
- Dormant graph engine: ASSESS
- Option A: HYPOTHESIS, NOT PREDETERMINED
- Surgical convergence seams: TEN MANDATORY
- Behavioural implementation: NOT AUTHORISED
- W7-M5: HELD
- XM8: 405 MEMBERS, LOCKED
- Remote push: NOT AUTHORISED

End of Authority Decision-Synthesis Commission.

AUTHORITY-CHORAIS-MVP-ER-01-WS7-AD5-PRODUCTION-EXECUTION-ARCHITECTURE-DECISION-SYNTHESIS-COMMISSION-01

## Drafting rationale

This commission strengthens the earlier AD-5 investigation by examining the execution architecture Chorais actually uses in production, rather than treating the test-only SyncExecutionEngine as the natural graph integration target.

It requires you to identify exact surgical convergence points, assess whether a shared policy is genuinely worthwhile, and quantify the cost of retaining or retiring duplicated execution infrastructure.

Most importantly, it permits the evidence to confirm, modify or reject Option A before the Authority commits to a potentially expensive architectural refactor.
