# Restored from Fugue Archive

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

Source: archive/fugue_docs/audits/2026-04-10-runtime-system-audit.md

# Runtime System Audit

Date: 2026-04-10
Context: End-to-end runtime readiness audit for a simple single-provider question/answer flow

## Audit Target

Assess how close the repository is to supporting this intent end to end:

- accept a user question such as "Why is the sky blue?"
- send it to a single Ollama-backed model
- choose the model from user input or persona configuration
- write the answer into a memory area conceptually named `sky_answer`
- return the answer to the user through the supported runtime entry path

The example Chord snippet discussed in session is treated as intent only, not as a grammar or syntax validation target.

## Executive Verdict

The repository is not yet at a working end-to-end state for the target flow through the official public runtime path.

The codebase does contain substantial runtime infrastructure:

- deterministic plan building
- stage execution primitives
- provider and memory adapter layers
- registry and discovery infrastructure
- a richer older execution path for persona-style execution

However, those pieces are not yet unified behind the supported CLI/bootstrap path. The public `chord run` entry point currently executes a deterministic bootstrap pipeline with placeholder stage behavior rather than a real provider-backed, memory-writing runtime.

In practical terms: this is closer to "component-complete in several subsystems, but integration-incomplete" than to "almost ready for production end-to-end runs."

## Readiness Judgment For The Target Scenario

### What exists already

- A public CLI exists in `chord/cli.py`.
- A source-to-runtime bootstrap path exists in `chord/bootstrap/run_chord.py`.
- Real lower-level runtime components exist under `chorais/runtime/`, including:
  - `ExecutablePlanBuilder`
  - `DefaultRuntimeLoop`
  - `DefaultStageExecutor`
  - `DefaultToolInvoker`
  - `DefaultProviderAdapter`
  - `DefaultMemoryAdapter`
- A richer execution path still exists in the older execution engine/persona executor stack.
- Registry and plugin discovery infrastructure exists under `chorais/execution/`.
- Deterministic harnesses and mock-backed full-pipeline tests exist.

### What does not exist yet in the supported path

- The public CLI does not yet drive real provider invocation end to end.
- The public CLI does not yet prove real memory writeback end to end.
- The chorus-level executor remains unfinished.
- No concrete Ollama backend was found in the audited provider surface.
- The supported path does not yet expose a clear named-memory-slot abstraction equivalent to `sky_answer`.

### Bottom line for the concrete scenario

For the exact workflow "ask Ollama, optionally select model from user/persona, store answer as `sky_answer`, return answer", the current answer is:

- not supported through the official `chord run` path today
- partially supportable with lower-level runtime components plus additional integration work
- missing at least one concrete production provider backend and the runtime glue to bind it into the public execution path

## Key Findings

### 1. The public CLI exists, but it is not yet the real end-to-end runtime

`chord/cli.py` exposes `chord run`, but `run_chord_file(...)` routes into `chord/bootstrap/run_chord.py`.

That bootstrap layer builds canonical scena and an executable plan, but the actual execution surface is still intentionally minimal:

- `_BootstrapStageExecutor` records deterministic stage-local outputs
- `_BootstrapTransitionRouter` performs simple transition routing
- there is no evidence in this path of real provider dispatch, concrete tool execution, or concrete memory writeback

This is the single most important audit conclusion because it means the officially exposed runtime path is still primarily a deterministic bootstrap harness rather than the fully wired runtime system implied by the lower-level modules.

### 2. Real runtime primitives exist below the CLI path

The repository is not empty or purely aspirational. The following runtime pieces are real and materially useful:

- `chorais/runtime/stage_executor.py` contains stage execution logic for prompt, tool, decision, composite, and terminal stages
- `chorais/runtime/runtime_loop.py` contains a real runtime loop
- `chorais/runtime/tool_invoker.py` contains real provider/tool invocation governance logic
- `chorais/runtime/provider_adapter.py` and `chorais/runtime/memory_adapter.py` define usable adapter layers
- `chorais/runtime/executable_plan.py` contains deterministic executable-plan construction

This means the repository has meaningful execution substrate already. The main issue is not total absence of runtime code. The issue is integration and supported entry-path alignment.

### 3. The chorus-level executor is still unfinished

`chorais/runtime/chorus_executor.py` still raises `NotImplementedError`.

That matters because it confirms there is still a missing orchestration layer between the newer planning/runtime pieces and a complete top-level execution story for Chorus programs.

### 4. There is an older richer execution path, but it is not the same as the supported bootstrap path

`chorais/runtime/persona_executor.py` and `chorais/runtime/execution_engine.py` contain more realistic execution behavior than the public bootstrap path.

Important capabilities present there include:

- provider resolution from context override, expansion config, or persona field
- model resolution from override, expansion config, or persona field
- provider invocation
- memory writeback

This older path is evidence that several required semantics already exist somewhere in the runtime. It is not evidence that the public CLI is already wired to use them.

### 5. No concrete Ollama backend was found in the audited provider surface

The provider surface inspected under `chorais/providers/` exposes protocol, registry, models, and a mock provider implementation. No concrete Ollama adapter/backend surfaced in the audited files.

This is a direct blocker for the target scenario as stated. Even if the runtime glue were finished, the audit found no obvious production provider implementation for Ollama in the current repo surface.

### 6. Memory capability exists, but the user-facing named-slot story is not yet clear

Memory support is more substantial than provider support in terms of interfaces and scaffolding:

- canonical memory backend protocol exists
- memory adapter and registry layers exist
- in-memory backend support exists in the runtime adapter layer
- older persona execution path includes writeback behavior

But the end-to-end story for a user-visible named memory area like `sky_answer` is still unclear in the official runtime path.

The current memory system appears to be designed around generic entries, retrieval, embeddings, and writeback rather than a simple first-class "named slot" abstraction exposed by the CLI/bootstrap pipeline.

### 7. Registry and plugin infrastructure exists, but runtime usage remains incomplete

`chorais/execution/hub.py` and `chorais/execution/discovery.py` show that the repository has done real work on unified runtime registries and plugin discovery.

That said, existence of registry and discovery code is not the same thing as proving that:

- concrete production providers are registered
- concrete memory backends are registered for normal runs
- the supported CLI path actually resolves and invokes them end to end

The audit conclusion is that registry infrastructure is present, but operational integration is still incomplete.

## Gap Analysis

### Gap 1. Supported entry path and real execution path are not unified

Current state:
- `chord run` goes through deterministic bootstrap execution

Needed state:
- `chord run` or an equivalent supported public command must route into the real runtime loop, provider adapter, tool invoker, memory adapter, and completion/final-output handling

Impact:
- without this, the repo cannot honestly claim supported end-to-end runtime execution for real provider-backed workloads

### Gap 2. No concrete production provider backend for Ollama was identified

Current state:
- provider abstractions and mock provider exist

Needed state:
- a concrete Ollama backend/adapter implementing the provider runtime protocol, model selection semantics, capability reporting, and error handling

Impact:
- blocks the specific target scenario immediately

### Gap 3. Chorus-level execution remains incomplete

Current state:
- `ChorusExecutor` is unfinished

Needed state:
- a fully implemented top-level executor that bridges canonicalized/runtime-planned Chorus execution to the real runtime subsystem

Impact:
- orchestration remains fragmented across bootstrap path, runtime loop, and older execution engine path

### Gap 4. Memory write semantics are not yet presented as a simple user-facing contract

Current state:
- generic memory writeback exists in lower layers

Needed state:
- explicit runtime semantics for named outputs or named memory destinations, including how a program says "write this answer to `sky_answer`"

Impact:
- even if provider invocation worked, the desired memory behavior is still underspecified at the supported entry layer

### Gap 5. Test harnesses are stronger than the public runtime story

Current state:
- deterministic harness and golden tests validate mocked or scaffolded flows well

Needed state:
- at least one supported integration suite that exercises the same public entry path users are expected to run, with concrete providers or high-fidelity stubs wired exactly the same way as production

Impact:
- confidence may be overstated if harness coverage is mistaken for public runtime readiness

## Concerns

### Concern 1. Architecture split may slow future integration

The runtime appears split across:

- the newer deterministic bootstrap/runtime-loop path
- the older richer execution-engine/persona-executor path

This split creates risk of duplicated semantics, partial drift, and uncertainty about which layer is authoritative.

### Concern 2. Governance maturity currently exceeds execution integration maturity

The governance surface is relatively advanced. That is valuable, but it also creates a mismatch: policy, security, and registry rules are now more complete than the public execution path that is supposed to enforce them in real runs.

### Concern 3. CLI completeness may be easy to overestimate

Because `chord run` exists and deterministic runtime tests exist, it would be easy for maintainers or future contributors to assume the system already performs real end-to-end inference. The audit indicates that assumption would be wrong.

### Concern 4. Memory UX and program semantics need sharper definition

The repo has memory infrastructure, but the user-level programming model for memory destinations, memory retrieval scope, and final-output binding still appears less mature than the internal runtime scaffolding.

## Suggested Ticket Sequence

### Priority 1: unify the supported execution path

Deliver a supported public command path that invokes the real runtime execution stack instead of the bootstrap placeholder executor.

Exit criteria:

- a user-facing command performs real provider-backed execution
- final output is returned from that runtime path
- traces and runtime events reflect actual execution, not bootstrap placeholders

### Priority 2: implement one concrete provider backend end to end

Target Ollama specifically since it matches the stated scenario.

Exit criteria:

- provider backend registered through the runtime registry path
- model selection can come from runtime override and persona configuration
- success and failure behavior covered by deterministic integration tests

### Priority 3: define and implement explicit memory output semantics

Introduce a supported contract for writing outputs to named memory destinations.

Exit criteria:

- clear language/runtime mapping for named memory writes
- a concrete run can write answer text to something equivalent to `sky_answer`
- readback semantics are test-covered

### Priority 4: finish top-level Chorus execution integration

Remove or replace the current `ChorusExecutor` placeholder and make one execution path authoritative.

Exit criteria:

- one clearly supported top-level executor
- no ambiguity about whether bootstrap or legacy execution is authoritative

### Priority 5: add a real public-entry integration suite

Add tests that call the same public entry path users are expected to use.

Exit criteria:

- public command integration test for single-turn provider execution
- public command integration test for provider+memory writeback
- failure-path coverage for provider unavailable, memory unavailable, and policy block

## Practical Readiness Assessment

If the target is a real demo where a user asks "Why is the sky blue?" and gets an Ollama answer stored as `sky_answer`, the repository is still several integration steps away.

The shortest accurate summary is:

- runtime foundations: substantial
- governance and registry foundations: substantial
- deterministic test harnesses: substantial
- supported public end-to-end execution: not complete
- concrete Ollama support: not identified
- named memory output semantics: not yet clearly exposed

## Final Assessment

The repository is not far from having the necessary building blocks, but it is still meaningfully far from a supported end-to-end runtime for the concrete scenario the audit targeted.

The remaining work is mostly integration work, authority-path cleanup, and one concrete provider implementation rather than invention of entirely new runtime concepts. That is good news. But until the supported CLI path, concrete provider backend, and explicit memory-write semantics are wired together, the system should be described as runtime-capable in parts rather than end-to-end operational.
