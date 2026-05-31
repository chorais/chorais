# Chorais Dry-Run Capability Analysis

Date: 2026-05-30
Scope: End-to-end capability analysis for three target Chord execution scenarios
Author: GitHub Copilot (GPT-5.3-Codex)

## Executive Summary

Current public Chord runtime execution path is structurally complete from parse to runtime loop wiring, but functionally incomplete for real tool/provider/memory execution in bootstrap mode.

Result across scenarios:
- Scenario 1 (pure pipeline, no LLM): FAIL
- Scenario 2 (single provider call): FAIL
- Scenario 3 (multi-step provider plus memory summarization): FAIL

Primary root cause:
- Public runner uses governance-only synthetic stage execution, not the real stage/tool/provider/memory stack.

---

## 1. Full Pipeline Trace (As Implemented Today)

### 1.1 Parse Chord text
- Exists: `parse_chord_text(...)`
- File: `chord/parser/ast.py`

### 1.2 AST to IR lowering
- Exists: scena stage invocation lowering (`tool` and `memory` only)
- File: `chord/ir/builder.py`
- Output: `InvocationIR(kind, target, arguments, source_order)`

### 1.3 Scena expansion
- Exists: public API and engine pass chain
- Files:
  - `chorais/scena/expansion/api.py`
  - `chorais/scena/expansion/engine.py`

### 1.4 Scena canonicalisation
- Exists: public API and canonical pass chain
- Files:
  - `chorais/scena/canonicalisation/api.py`
  - `chorais/scena/canonicalisation/engine.py`

### 1.5 Scena execution envelope
- Exists as separate X.8 execution envelope/governance/replay path
- File: `chorais/scena/execution_envelope.py`
- Note: this is not the path used by `run_chord_source(...)`.

### 1.6 Runtime context construction
- Exists: deterministic context builder
- File: `chorais/runtime/context_builder.py`

### 1.7 Runtime plan construction
- Exists: `ExecutablePlanBuilder`
- File: `chorais/runtime/executable_plan.py`
- Behavior: preserves canonical stage type directly (`stage_kind = stage.type`).

### 1.8 Runtime loop execution
- Exists: `DefaultRuntimeLoop`
- File: `chorais/runtime/runtime_loop.py`

### 1.9 Public Chord runner path
- Exists: `run_chord_source(...)`
- File: `chord/bootstrap/run_chord.py`
- Critical behavior:
  - Uses `_GovernedBootstrapStageExecutor` and `_GovernedBootstrapTransitionRouter`
  - Stage executor emits synthetic success payloads only
  - No real tool/provider/memory invocation

### 1.10 Provider, pipe, memory runtime surfaces
- Exist in runtime modules, but not wired into public bootstrap Chord execution:
  - `chorais/runtime/stage_executor.py`
  - `chorais/runtime/tool_invoker.py`
  - `chorais/runtime/provider_adapter.py`
  - `chorais/runtime/memory_adapter.py`

---

## 2. Exact Surface Inventory: Exists vs Missing

## 2.1 Surfaces that exist today
- Chord parser and AST builder
- IR builder and scena effective IR builder
- Scena validation, expansion, canonicalisation
- Runtime context and executable plan builders
- Runtime loop contract and observability
- Rich stage/tool/provider/memory execution components (runtime modules)
- Pipe registries:
  - compile-time/interpolation (`chord/ir/pipe_registry.py`)
  - runtime registry category (`chorais/pipes/registry.py`)
- Execution envelope, replay, and governance enforcement surfaces

## 2.2 Surfaces that do not exist in the public Chord end-to-end path
- Wiring from `run_chord_source(...)` to real stage execution stack
- Lowering from scena custom invocations to executable runtime stage kinds
- Runtime execution of `stage.config.invocations` in the bootstrap path
- Runtime pipe transformation stage semantics for dynamic values
- Public input parameter threading into stage binding lifecycle
- Public Chord to chorus/persona/cluster execution entrypoint (MVP fence still present for `ChorusExecutor`)

---

## 3. Scenario-by-Scenario Capability Verdict

## Scenario 1 - Pure Pipeline, No LLM

Target:
- take parameter (user name)
- lowercase via pipe
- pass transformed value into second tool
- return "Hello, <lowercase name>"
- no LLM provider usage

Verdict: FAIL

Why it fails now:
- Public runner does not execute tools at all
- No runtime stage path that interprets custom invocation chain in bootstrap
- Pipe functionality currently concentrated in interpolation/effective IR transforms, not an explicit runtime pipe stage flow for this scenario

Missing components:
1. Custom invocation execution bridge
- Should exist: `chorais/runtime/stage_executor.py`
- Related existing logic: `stage.config.invocations` in plan payload and tool/memory executors in runtime
- Minimal implementation:
  - Add custom stage execution branch that iterates ordered `invocations`
  - Dispatch `tool` and `memory` operations through existing adapters/invokers

2. Runtime pipe transform operation for dynamic values
- Should exist: `chorais/runtime/stage_executor.py` or a dedicated runtime transform adapter
- Related existing logic: `chord/ir/pipe_registry.py` (`lower`, `upper`, etc.)
- Minimal implementation:
  - Add binding source or invocation mode for pipe chain transform
  - Apply pipe chain to bound runtime values before downstream tool call

3. Bootstrap public runner wiring to real runtime stack
- Should exist: `chord/bootstrap/run_chord.py`
- Related existing logic: `DefaultStageExecutor`, `DefaultToolInvoker`, `DefaultProviderAdapter`, `DefaultMemoryAdapter`
- Minimal implementation:
  - Replace synthetic `_GovernedBootstrapStageExecutor` path with real stack composition
  - Keep governance pre/post checks around real operation calls

4. Input parameter threading
- Should exist: `chord/bootstrap/run_chord.py`
- Related existing logic: binding reads from `initial_payload` in stage executor
- Minimal implementation:
  - Add `input_payload` parameter to `run_chord_source` and `run_chord_file`
  - Thread payload into `PersonaRuntimeContext.initial_payload`

## Scenario 2 - Single Provider Call

Target:
- call provider with prompt "Why is the sky blue?"
- return provider result to client

Verdict: FAIL

Why it fails now:
- Public runner never invokes provider stack
- Scena invocation lowering does not produce prompt-stage schema expected by runtime prompt execution branch

Missing components:
1. Invocation to prompt/tool-stage lowering
- Should exist: `chorais/runtime/executable_plan.py` and/or canonicalisation pass layer
- Related existing logic: runtime prompt execution branch in `DefaultStageExecutor`
- Minimal implementation:
  - Map tool/provider scena invocation metadata into runtime prompt stage config:
    - `model_provider_id`
    - `model_id`
    - `prompt_template`
    - `input_bindings`

2. Provider backend binding from scena metadata
- Should exist: `chord/bootstrap/run_chord.py` runtime stack assembly
- Related existing logic: provider registry material in `RuntimeContext`, provider adapter protocol
- Minimal implementation:
  - Hydrate workspace provider adapter using runtime context provider declarations
  - Ensure provider discovery and invocation route resolve deterministically

3. Result return contract from execution outputs
- Should exist: `chord/bootstrap/run_chord.py`
- Related existing logic: accumulated outputs in `RuntimeResult`
- Minimal implementation:
  - Standardize terminal output extraction for client return payload

## Scenario 3 - Multi-Step Provider + Memory

Target:
- provider call about modern government
- store result in memory slot
- second provider call with memory reference
- summarize to one paragraph

Verdict: FAIL

Why it fails now:
- Public path has no real provider execution
- Public path has no invocation-level memory writes/reads
- No runtime dataflow contract connecting provider outputs to memory and back

Missing components:
1. Memory invocation execution path
- Should exist: `chorais/runtime/stage_executor.py`
- Related existing logic: `DefaultMemoryAdapter` supports read/write/search/delete
- Minimal implementation:
  - Execute memory invocations from custom stage config
  - Emit memory deltas and bindable outputs

2. Invocation dataflow contract
- Should exist: `chord/ir/types.py` and lowering/build stages
- Related existing logic: current `InvocationIR` has no explicit output binding key
- Minimal implementation:
  - Extend invocation schema with output binding alias/key
  - Enable references from later invocations/stages to prior outputs and memory keys

3. Multi-step orchestration in bootstrap path
- Should exist: `chord/bootstrap/run_chord.py`
- Related existing logic: `tests/runtime_validation/harness.py` already composes full runtime stack
- Minimal implementation:
  - Port harness-like composition into public runner (governed variant)

---

## 4. Required Missing Areas by Category

1. IR constructs
- Missing explicit invocation output binding and transform semantics

2. Scena constructs
- Missing canonical lowering to executable stage kinds from custom invocation blocks

3. Runtime executor surfaces
- Present in code, missing in public runner wiring

4. Provider invocation surfaces
- Present in runtime modules, missing in bootstrap execution path wiring

5. Pipe invocation surfaces
- Compile-time/interpolation is present; runtime dynamic transform chain for scenario semantics is missing

6. Memory surfaces
- Adapter exists; invocation-level execution bridge missing in public path

7. Registry entries
- Scena-derived provider/tool/memory registries exist in context; operational binding into public run path incomplete

8. Governance metadata
- Structural governance present, but not governing real operation calls in bootstrap because those calls do not currently execute

9. Persona integration
- Persona executor exists, not entered via public Chord bootstrap path

10. Cluster integration
- Cluster executor exists, not entered via public Chord bootstrap path

---

## 5. Minimum Feature Set to Run All Three Scenarios End-to-End

1. Wire public `run_chord_source(...)` to real runtime execution stack.
2. Implement custom invocation execution bridge in stage executor.
3. Add runtime dynamic pipe transform capability.
4. Add input payload threading to public runner and binding model.
5. Map invocation metadata into prompt/tool executable stage configs.
6. Wire provider registry declarations to callable provider backends.
7. Execute memory read/write/search/delete as first-class invocation operations.
8. Add invocation output binding contract for multi-step dataflow.

---

## 6. Implementation Blueprint (Actionable)

This section is the implementation blueprint requested for tranche planning.

### Blueprint Principles
- Keep deterministic contracts intact.
- Minimize changes to governance/replay surfaces while enabling real execution.
- Prefer additive behavior over breaking existing golden fixtures where possible.
- Introduce a feature-flagged transition if needed to preserve existing bootstrap goldens during migration.

### Blueprint Workstreams

1. Public Runtime Wiring Workstream
- Files:
  - `chord/bootstrap/run_chord.py`
- Deliverables:
  - Replace synthetic governed stage executor with real stack composition:
    - `DefaultProviderAdapter`
    - `DefaultToolInvoker`
    - `DefaultMemoryAdapter`
    - `DefaultPredicateEvaluator`
    - `DefaultStageExecutor`
    - `DefaultTransitionRouter`
  - Retain governance gate checks around real operation execution.

2. Stage Invocation Execution Workstream
- Files:
  - `chorais/runtime/stage_executor.py`
- Deliverables:
  - Add branch for custom stage invocation processing:
    - ordered dispatch of invocation list
    - tool invocation path
    - memory invocation path
  - Merge invocation outputs into deterministic stage outputs.

3. Invocation Dataflow Contract Workstream
- Files:
  - `chord/ir/types.py`
  - `chord/ir/builder.py`
  - `chord/ir/effective_builder.py`
  - `chorais/scena/ast.py`
  - `chorais/runtime/executable_plan.py`
- Deliverables:
  - Extend invocation schema with output binding alias/key.
  - Support references to previous invocation outputs and memory values.

4. Runtime Pipe Transform Workstream
- Files:
  - `chorais/runtime/stage_executor.py`
  - optionally new: `chorais/runtime/pipe_transform.py`
- Deliverables:
  - Introduce explicit runtime pipe chain application for dynamic values.
  - Reuse deterministic `PipeRegistry` behavior.

5. Provider Prompt Mapping Workstream
- Files:
  - `chorais/runtime/executable_plan.py`
  - potentially canonicalisation stage passes
- Deliverables:
  - Translate scena invocation metadata to prompt/tool stage config expected by runtime prompt execution.
  - Ensure provider/model binding coherence with provider registry declarations.

6. Public Input Binding Workstream
- Files:
  - `chord/bootstrap/run_chord.py`
- Deliverables:
  - Add `input_payload` support to `run_chord_source` and `run_chord_file`.
  - Thread payload to runtime context/bindings.

7. Golden/Test Modernization Workstream
- Files:
  - `tests/golden/*/runtime_result.json`
  - new scenario tests
- Deliverables:
  - Update goldens to reflect non-zero tool/memory/provider invocations where expected.
  - Add dedicated scenario acceptance tests for all 3 target scenarios.

---

## 7. High-Level Roadmap (Tranche Plan)

### Tranche T0 - Safety Rail and Compatibility Baseline
- Objective: prepare migration path without breaking determinism contracts.
- Tasks:
  - add feature flag for real execution path in bootstrap
  - preserve legacy synthetic mode for temporary regression stability
- Exit criteria:
  - full existing tests still pass in legacy mode

### Tranche T1 - Real Runtime Wiring in Bootstrap
- Objective: route `run_chord_source` through real stage executor stack.
- Tasks:
  - compose runtime stack in bootstrap runner
  - keep governance checks active
- Exit criteria:
  - invocation fixtures show actual tool invocation counts
  - deterministic rerun remains stable

### Tranche T2 - Custom Invocation Execution
- Objective: execute scena custom stage invocations end-to-end.
- Tasks:
  - implement custom invocation dispatcher in stage executor
  - integrate memory operation dispatch
- Exit criteria:
  - tool and memory invocations execute in-order and are trace-visible

### Tranche T3 - Dataflow and Runtime Pipe Transforms
- Objective: support chaining outputs and transforms for Scenario 1 and 3 semantics.
- Tasks:
  - invocation output binding keys
  - runtime pipe transform operation
- Exit criteria:
  - lowercase transform plus second-tool consumption works in one run

### Tranche T4 - Provider Prompt Mapping and Single-Provider Path
- Objective: make Scenario 2 pass cleanly.
- Tasks:
  - map invocation metadata to prompt-stage config
  - ensure provider/model binding from scena metadata to adapter call
- Exit criteria:
  - deterministic provider call scenario passes with output returned to client

### Tranche T5 - Multi-Step Provider plus Memory Summarization
- Objective: make Scenario 3 pass.
- Tasks:
  - provider output to memory slot write
  - memory reference consumption in second provider call
- Exit criteria:
  - two-step summarize flow passes end-to-end with deterministic outputs and traces

### Tranche T6 - Hardening and Contract Freeze
- Objective: stabilize behavior, governance, and replay compatibility.
- Tasks:
  - update goldens
  - add replay/determinism/contract coverage for new execution surfaces
  - remove temporary feature flag if safe
- Exit criteria:
  - full suite stable and contract artifacts updated

---

## 8. Recommended Implementation Order (Shortest Path to Value)

1. T1 + T2 together (unlock real execution quickly)
2. T3 (pipe and dataflow)
3. T4 (single provider scenario)
4. T5 (provider-memory-provider scenario)
5. T6 (stabilize and freeze)

---

## 9. Operational Notes for Next Tranches

- Preserve deterministic ordering in all new maps/lists/events.
- Ensure all new outputs are canonicalized through existing canonical dict helpers.
- Guard governance checks against bypass in new execution branches.
- Avoid introducing hidden fallback behavior for provider/memory operations.

---

## 10. Closing Statement

This artifact now contains:
- full dry-run analysis findings against the three required scenarios
- exact missing surfaces and minimal remediation requirements
- actionable implementation blueprint
- high-level tranche roadmap for delivery planning
