# Task 5: Execution Graph Normalization

Date: 2026-03-27
Status: In Progress
Owner: AST->IR pipeline workstream

## Purpose
Task 5 converts resolved Effective IR into a deterministic, execution-ready graph model.
This phase is where semantic correctness becomes operational correctness for execution.

## Inputs
- Effective IR builder output (`chord/ir/effective_builder.py`)
- Effective IR types (`chord/ir/types.py`)
- Task 4 tracking artifact (`conversation_history/2026-03-27-task-4-effective-ir.md`)
- EBNF grammar (`spec/chord.ebnf`)

## Outputs
- Deterministically ordered execution graph
- Cycle-safe dependency model
- Normalized event/error routing model
- Node readiness guarantees for execution start
- Graph-level validation outcomes for execution preconditions

## Task 5 Scope (Normalizer Must)
- Produce deterministic node execution ordering
- Detect and report dependency cycles
- Build explicit dependency analysis artifacts
- Normalize event and error routing into execution-ready edges
- Validate graph-level execution constraints beyond structural checks
- Guarantee node readiness preconditions before execution

## Task 5 Non-Scope (Handled Later)
- Runtime scheduling policy implementation details
- Engine-side side effects, retries, and distributed coordination
- Observability/export concerns beyond required execution metadata

## Working Model
Normalizer should consume validated EffectiveAssemblyIR and produce deterministic
execution graph output with explicit conflict/errors where execution is unsafe.

## Candidate Normalization Domains
1. Deterministic topological ordering
2. Cycle detection and conflict reporting
3. Dependency graph extraction and transitive closure checks
4. Event route normalization into execution triggers
5. Error route normalization and fallback precedence
6. Node readiness validation (inputs/providers/models/memory)
7. Graph-level admissibility checks (entry/terminal reachability)
8. Execution artifact output contract

## Suggested Task Order - DO NOT AMEND
- Task 5.1 - Execution normalizer skeleton + entrypoints
- Task 5.2 - Deterministic ordering algorithm
- Task 5.3 - Cycle detection + typed errors
- Task 5.4 - Dependency analysis model
- Task 5.5 - Event/error routing normalization
- Task 5.6 - Node readiness validation pass
- Task 5.7 - Graph-level execution admissibility checks
- Task 5.8 - End-to-end execution graph fixtures

## Actual WIP Ticket Log
- [x] Task 5.1 - Execution normalizer skeleton + entrypoints
- [x] Task 5.2 - Validate graph node existence
- [x] Task 5.3 - Build graph adjacency structures
- [x] Task 5.4 - Detect cycles
- [x] Task 5.5 - Compute deterministic execution order
- [x] Task 5.6 - Normalize event routes
- [x] Task 5.7 - Normalize error routes
- [x] Task 5.8 - Validate graph connectivity
- [x] Task 5.9 - Produce NormalizedGraph output
- [x] Task 5.10 - Integrate GraphNormalizer into Effective IR Builder
- [x] Task 5.11 - Node readiness validation pass
- [x] Task 5.12 - End-to-end execution graph fixtures


## Execution Output Contract (Draft)
Normalized execution artifact should include:
- stable ordered node list
- normalized edge/routing structures
- node readiness annotations
- explicit cycle/dependency diagnostics when invalid
- deterministic output for identical Effective IR input

## Implementation Notes
- Keep Task 5 independent from parser and builder concerns.
- Treat Task 4 Effective IR as immutable input.
- Prefer deterministic pure transforms with test-first coverage.
- Record each ticket completion in the append log below.

## Session Append Log
- 2026-03-27: Task 5 tracker created.
  - Established purpose, scope, candidate domains, and initial ticket backlog.
- 2026-03-27: Task 5.1 completed.
  - Added `NormalizedGraph` to `chord/ir/types.py` with normalized graph output fields.
  - Created `chord/ir/normalizer.py` with `GraphNormalizer` skeleton and `normalize()` entrypoint.
  - Added `tests/unit/test_ir_normalizer.py` covering constructor behavior and adjacency/reverse-adjacency output.
  - Validation: `python -m unittest -q tests.unit.test_ir_normalizer` and full IR regression suite passed.
- 2026-03-27: Task 5.2 completed.
  - Added graph node existence validation in `GraphNormalizer.normalize()` for edge and route references.
  - Added typed errors: `UnknownGraphNodeError`, `UnknownEventRouteTargetError`, `UnknownErrorRouteTargetError`.
  - Enforced `error_route.source` rule: must be `any` or a known node.
  - Extended normalizer unit coverage for all failure paths plus allowed `any` source behavior.
  - Validation: `python -m unittest -q tests.unit.test_ir_normalizer` and full IR regression suite passed.
- 2026-03-27: Task 5.3 completed.
  - Added `GraphNormalizer.build_adjacency()` returning `(adjacency, reverse_adjacency)`.
  - Enforced adjacency construction from graph edges only (event/error routes excluded).
  - Guaranteed inclusion of all nodes in both maps, including isolated nodes.
  - Kept directional semantics (`source -> target`) with reverse map (`target <- source`).
  - Validation: `python -m unittest -q tests.unit.test_ir_normalizer` and full IR regression suite passed.
- 2026-03-27: Task 5.4 completed.
  - Added `GraphNormalizer.detect_cycles(adjacency)` returning full cycle paths.
  - Implemented directed cycle detection to enumerate all cycles (not only first hit).
  - Added typed `GraphCycleError` carrying all detected cycle paths.
  - Enforced cycle safety in `normalize()` by raising `GraphCycleError` when cycles exist.
  - Validation: `python -m unittest -q tests.unit.test_ir_normalizer` and full IR regression suite passed.
- 2026-03-27: Task 5.5 completed.
  - Added `GraphNormalizer.compute_execution_order(adjacency)` using Kahn's algorithm.
  - Implemented lexicographic tie-breaking via min-heap to ensure deterministic order.
  - Guaranteed all nodes appear exactly once in output order.
  - Raised `GraphCycleError` when topological ordering is impossible.
  - Updated `normalize()` to emit execution order in `NormalizedGraph.nodes`.
  - Validation: `python -m unittest -q tests.unit.test_ir_normalizer` and full IR regression suite passed.
- 2026-03-27: Task 5.6 completed.
  - Added `GraphNormalizer.normalize_event_routes()` for canonical event-route normalization.
  - Added event name validation + canonicalization to lowercase identifier/dotted-identifier form.
  - Added route target validation against known node ids.
  - Deduplicated identical canonical routes and sorted deterministically by `(event, target)`.
  - Added `InvalidEventRouteNameError` for invalid/empty event names.
  - Updated `normalize()` to emit normalized event routes.
  - Validation: `python -m unittest -q tests.unit.test_ir_normalizer` and full IR regression suite passed.
- 2026-03-27: Task 5.7 completed.
  - Added `GraphNormalizer.normalize_error_routes()` for canonical error-route normalization.
  - Added source validation (`any` or known node id) and target validation (known node id).
  - Deduplicated identical routes and sorted deterministically by `(source, target)`.
  - Updated `normalize()` to emit normalized error routes.
  - Validation: `python -m unittest -q tests.unit.test_ir_normalizer` and full IR regression suite passed.
- 2026-03-27: Task 5.8 completed.
  - Added `GraphNormalizer.validate_graph_connectivity(...)` for execution-graph admissibility checks.
  - Added `DegenerateGraphError` for empty/no-root invalid graph shapes.
  - Added `IsolatedGraphNodeError` for nodes with neither incoming nor outgoing edges.
  - Added `UnreachableGraphNodeError` for nodes not reachable from graph roots.
  - Enforced connectivity validation in `normalize()` after order/routing normalization.
  - Validation: `python -m unittest -q tests.unit.test_ir_normalizer` and full IR regression suite passed.
- 2026-03-27: Task 5.9 completed.
  - Aligned `normalize()` flow to explicitly compose output in canonical sequence:
    adjacency/reverse -> cycle check -> execution order -> normalized event routes -> normalized error routes -> `NormalizedGraph`.
  - Preserved deterministic execution ordering and normalized route outputs in final artifact.
  - Added end-to-end unit coverage verifying combined final `NormalizedGraph` content.
  - Validation: `python -m unittest -q tests.unit.test_ir_normalizer` and full IR regression suite passed.
- 2026-03-27: Task 5.10 completed.
  - Integrated `GraphNormalizer` into `EffectiveIRBuilder.build_effective_assembly(...)`.
  - Builder now constructs `EffectiveAssemblyIR`, then replaces `effective.graph` with normalized output from `GraphNormalizer(effective).normalize(...)`.
  - Added transitional typing support so `EffectiveAssemblyIR.graph` accepts `GraphIR | NormalizedGraph`.
  - Updated EffectiveIRBuilder unit and E2E tests to assert normalized graph output shape.
  - Validation: focused EffectiveIRBuilder/normalizer suites and full IR regression suite passed.
- 2026-03-27: Task 5.11 completed.
  - Added `GraphNormalizer.validate_node_readiness()` for node execution preconditions.
  - Readiness pass validates `args/providers/models/memory` blocks are dict-like with non-empty string keys and `ValueIR` values.
  - Added typed `NodeReadinessError` carrying per-node readiness failures.
  - Enforced readiness validation during `normalize()`.
  - Validation: `python -m unittest -q tests.unit.test_ir_normalizer tests.unit.test_ir_normalizer_e2e` and full IR regression suite passed.
- 2026-03-27: Task 5.12 completed.
  - Added dedicated normalizer fixture module `tests/unit/normalized_graph_fixtures.py`.
  - Added `tests/unit/test_ir_normalizer_e2e.py` with happy-path normalized graph assertions.
  - Added E2E failure-path assertion for surfaced `NodeReadinessError`.
  - Validation: `python -m unittest -q tests.unit.test_ir_normalizer tests.unit.test_ir_normalizer_e2e` and full IR regression suite passed.
