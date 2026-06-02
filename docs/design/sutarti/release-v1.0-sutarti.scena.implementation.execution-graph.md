# Release v1.0 sutarti.scena.implementation.execution-graph

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.scena.implementation.execution-graph
Theme: implementation
Semantic Name: scena.implementation.execution-graph
Status: Authoritative Draft (Implementation Complete)
Date: 2026-06-01
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Persona Implementation Bootstrap
- Sutarti Persona Implementation Memory
- Sutarti Scena Implementation Bootstrap
- Sutarti Engine Execution Contract
- Sutarti Engine Telemetry Contract
- Sutarti Engine Governance Contract
- Chorais Engine Architecture Overview

## 1. Scope and Non-Goals

This tranche implements deterministic scena execution graph schema, graph builder, branch resolution, transition engine, flow control, adapter/engine integration, graph telemetry, and focused Golden/Dark/Fastlane validation.

This tranche implements:
- deterministic immutable scena graph schema with canonical graph hash
- graph reachability, ambiguity, and cycle validation rules
- deterministic graph builder from `ScenaContract`
- deterministic branch resolution for flow, decision, persona invoke, and IR invoke nodes
- deterministic transition engine with branch telemetry emission
- deterministic flow controller enforcing topological progression
- scena adapter graph execution integration and envelope mutation
- persona and engine runtime wiring for graph-driven scena execution
- execution graph Golden/Dark/Fastlane test suites

This tranche does not implement:
- nondeterministic branch fallback or random/time-driven transition selection
- parallel graph branch fanout execution semantics
- dynamic graph mutation during execution

## 2. Graph Schema

Implemented in:
- sutarti/scena/graph_schema.py

Behavior:
- defines immutable `ScenaGraphSchema`
- canonicalizes node and edge projections
- computes deterministic `graph_hash`
- validates required start/end nodes
- validates edge source/target membership
- rejects ambiguous transitions for the same `(source, transition)` pair
- rejects unreachable nodes
- rejects cycles when cycles are not allowed
- exposes deterministic source-edge and topological-order helpers

## 3. Graph Builder

Implemented in:
- sutarti/scena/graph_builder.py

Behavior:
- constructs `ScenaExecutionGraph` from `ScenaContract`
- resolves exactly one start node and at least one end node
- converts contract transition maps into canonical edge lists
- caches built graphs by `scena_id`
- emits deterministic `scena graph loaded` telemetry

## 4. Branching and Transition Resolution

Implemented in:
- sutarti/scena/branching.py
- sutarti/scena/transition_engine.py

Behavior:
- decision branches resolve from explicit deterministic `decision_inputs`
- non-decision nodes resolve deterministic single transition keys (`next` or `error`)
- transition targets are validated against the graph node index
- branch resolution emits `scena branching resolved` telemetry with deterministic transition ids

## 5. Flow Control

Implemented in:
- sutarti/scena/flow_control.py

Behavior:
- executes graph nodes from start until deterministic terminal condition
- enforces no repeated node traversal in non-cyclic mode
- enforces topological monotonic progression
- captures deterministic node and transition execution records
- returns deterministic terminal transition id aligned with final node envelope linkage

## 6. Contract and Registry Graph Validation Integration

Integrated in:
- sutarti/scena/contracts.py

Behavior:
- graph reachability and cycle checks now execute during contract load
- graph-shape violations fail closed using `E-SUT-SCENA-GRAPH`
- registry admission rejects invalid graph contracts before execution

## 7. Adapter, Persona, and Engine Integration

Integrated in:
- sutarti/scena/execution_adapter.py
- sutarti/persona/execution_adapter.py
- sutarti/engine/runtime/state.py
- sutarti/engine/runtime/engine.py

Behavior:
- scena execution path builds graph and executes via flow controller
- scena envelope metadata includes deterministic graph execution outcomes
- persona adapter forwards persona/memory context into scena graph execution
- engine runtime stores and wires scena graph builder and transition engine handles
- direct engine route and persona-aware route preserve deterministic scena graph behavior

## 8. Telemetry

Implemented through:
- sutarti/scena/graph_builder.py
- sutarti/scena/transition_engine.py
- sutarti/scena/execution_adapter.py
- sutarti/engine/telemetry/runtime.py

Telemetry events emitted:
- `scena graph loaded`
- `scena graph execution executed`
- `scena branching resolved`
- `scena transition executed`
- `scena execution failed`

## 9. Tests

Implemented tests:
- tests/golden/test_sutarti_scena_execution_graph_golden.py
- tests/unit/test_sutarti_scena_execution_graph_dark.py
- tests/fastlane/test_sutarti_scena_execution_graph_fastlane.py

Regression tests (bootstrap compatibility):
- tests/golden/test_sutarti_scena_bootstrap_golden.py
- tests/unit/test_sutarti_scena_bootstrap_dark.py
- tests/fastlane/test_sutarti_scena_bootstrap_fastlane.py

## 10. Verification

Validation performed:
- `PYTHONPATH=/home/calum/dev/chorais pytest -q tests/golden/test_sutarti_scena_execution_graph_golden.py tests/unit/test_sutarti_scena_execution_graph_dark.py tests/fastlane/test_sutarti_scena_execution_graph_fastlane.py tests/golden/test_sutarti_scena_bootstrap_golden.py tests/unit/test_sutarti_scena_bootstrap_dark.py tests/fastlane/test_sutarti_scena_bootstrap_fastlane.py`
- Result: 25 passed

## 11. Determinism and Safety Notes

- all graph identity and envelope updates are canonical-hash derived
- graph validations are fail-closed at contract load and execution time
- branch routing requires explicit deterministic decision inputs
- bootstrap decision-input error semantics remain preserved for missing-input paths
- no alternative nondeterministic transition fallback path is available
