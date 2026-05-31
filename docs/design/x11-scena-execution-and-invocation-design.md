# 1. Current State Summary

## 1.1 Existing Execution Components and Responsibilities

### Persona execution path

Primary modules:
- chorais/runtime/persona_executor.py
- chorais/runtime/provider_runtime.py
- chorais/execution/provider/execution_runtime.py
- chorais/execution/provider/retry_fallback_runtime.py
- chorais/execution/provider/runtime.py
- chorais/memory/runtime.py

Current responsibilities:
- PersonaExecutor orchestrates one persona call lifecycle:
  - runtime/provider+model initialization
  - safety pre-check and post-check
  - memory retrieve and writeback
  - provider request normalization and provider invocation
  - typed runtime errors and context snapshots
- runtime/provider_runtime.py provides deterministic provider selection, X.9 enforcement preflight, normalized request/response shaping, token accounting, and fallback progression.
- execution/provider/* provides an additional provider pipeline abstraction (request construction, retry/backoff, fallback policy, provider error modeling).

Inputs and outputs:
- PersonaExecutor input: PersonaIR or PersonaEffectiveIR, input_data, execution context.
- PersonaExecutor output: PersonaResult with output text, memory_written, safety_violations, provider metadata, logs.
- runtime/provider_runtime invoke_provider input: ExecutionContext + provider name + request dict.
- runtime/provider_runtime output: ProviderResponse (or typed runtime exceptions).

Hub integration:
- PersonaExecutor stores/coerces RuntimeRegistryHub and resolves provider via hub.get_provider.
- runtime/provider_runtime resolves provider registry from ExecutionContext.registry_hub or ProviderContext.registry_hub.
- Memory resolution in persona path uses context.memory_context and then hub.get_memory_backend for string backend names.

Governance/precedence/provenance/security/compatibility enforcement points:
- X.9 gate in persona provider invocation and runtime provider invocation.
- Registry boundary validation hooks in provider and memory backend resolution.
- Compatibility gate shadow diagnostics in persona and memory resolution.
- Safety runtime checks via safety_pre_check and safety_post_check.
- Structured typed errors with context snapshots for audits.

Observations:
- There are two provider-runtime stacks (runtime/provider_runtime.py and execution/provider/*). They overlap but are not yet unified behind one canonical node-level invocation surface.

### Cluster execution path

Primary module:
- chorais/runtime/cluster_executor.py

Current responsibilities:
- ClusterExecutor performs deterministic routing over personas and first-success arbitration.
- Persona references are resolved from cluster IR or metadata persona bindings.
- Delegates each persona execution to PersonaExecutor.

Inputs and outputs:
- Input: ClusterIR or ClusterEffectiveIR, input_data, context.
- Output: ClusterResult with selected output, per-persona results, arbitration metadata, safety violations, logs.

Hub integration:
- Indirect via PersonaExecutor.registry_hub.
- Resolves persona registry entries through hub.personas when cluster declares persona refs.

Governance/security/compatibility:
- Inherits persona-level checks through PersonaExecutor.
- Has own typed routing/arbitration errors.

### Assembly/dataflow execution path

Primary module:
- chorais/runtime/assembly_executor.py

Current responsibilities:
- Executes assembly graph with deterministic topological ordering.
- Resolves node kind (persona/cluster/unknown), delegates to PersonaExecutor/ClusterExecutor.
- Propagates node outputs downstream.

Inputs and outputs:
- Input: AssemblyIR or EffectiveAssemblyIR, input_data, context.
- Output: AssemblyResult with final output, node outputs, graph metadata, safety violations, logs.

Hub integration:
- Through delegated persona/cluster executors.

Observations relevant to X.11:
- A deterministic node graph runner already exists at assembly level.
- This provides a strong pattern for a ScenaExecutor dataflow runner with minimal refactor.

### Runtime entrypoint

Primary module:
- chorais/runtime/execution_engine.py

Current responsibilities:
- Builds execution context via ExecutionContextBuilder.
- Dispatches persona, cluster, or assembly execution.
- Attaches engine metadata and wraps executor errors in typed engine errors.

Hub integration:
- Coerces/holds RuntimeRegistryHub and injects hub into context/provider_context.

### Scena registry and lifecycle

Primary modules:
- chorais/scena/registry.py
- chorais/scena/execution_envelope.py
- chorais/execution/hub.py (scena evaluator methods)
- chorais/execution/discovery.py (scena ingestion/discovery/building)

Current responsibilities:
- ScenaRegistry is canonical registry boundary for scena lifecycle/storage-tier semantics.
- Enforces lifecycle transitions (PENDING, ACTIVE, FAILED, GREEN_END, ARCHIVED, PURGED) and materialization tier logic (HOT/WARM/COLD).
- Supports persistence/retrieval promotion flow.
- RuntimeRegistryHub includes explicit scena evaluator pipeline entrypoints:
  - evaluate_scena_creation
  - evaluate_scena_ingestion_materialization
  - evaluate_scena_persistence_retrieval
  - evaluate_scena_execution_envelope
- Discovery/builder path can discover and ingest scena manifests and plugin scenas, then construct RuntimeRegistryHub.

Governance/precedence/provenance/security/compatibility enforcement:
- Hub evaluator pipeline order is canonical and deterministic.
- Scena execution envelope evaluation exists as governance gate, but not yet coupled to a concrete per-node scena execution engine.

### Memory invocation logic

Primary modules:
- chorais/memory/runtime.py
- chorais/memory/memory_runtime.py
- chorais/memory/registry.py

Current responsibilities:
- memory/runtime.py: persona-hook style retrieve/writeback with rules merged from defaults + persona + expansions; optional backend writes.
- memory/memory_runtime.py: hub-wired memory runtime facade with retrieval/write pipelines.

Inputs and outputs:
- Hook path returns list entries and writes entry dicts.
- MemoryRuntime path supports embed/retrieve/write with typed models/pipelines.

Hub integration:
- Hook path resolves backend through context.registry_hub when backend is named string.
- MemoryRuntime path always resolves through hub memory registry.

Observations:
- Memory invocation is split between hook-style runtime path and pipeline runtime path.
- Provenance enrichment of memory writes is partial and should be formalized for scena node-level execution records.

### Legacy/parallel node executor path

Primary module:
- chorais/execution/node_executor.py

Current responsibilities:
- Per-node backend execution with argument prep, reference interpolation, and pipe call support.

Observations:
- This module references execution/provider registry interfaces and appears older than runtime/assembly + runtime/provider stack.
- Useful implementation ideas (interpolation and pipe parsing), but not yet integrated with RuntimeRegistryHub governance path used by runtime executors.

## 1.2 Existing Scena-Like Execution Paths

Scena-like behavior already exists in pieces:
- lifecycle and materialization (ScenaRegistry)
- execution envelope governance evaluation (RuntimeRegistryHub)
- deterministic graph execution and node propagation (AssemblyExecutor)
- provider invocation/retry/fallback (runtime/provider_runtime.py and execution/provider/*)
- memory retrieval/write runtime hooks and pipeline runtime

What is missing:
- a single ScenaExecutor that composes these pieces as one governed execution flow and emits one coherent trace aligned to runtime_trace_schema.

---

# 2. Copilot Proposed Design

## 2.1 Scena Execution Engine

### Proposed modules/classes

- chorais/runtime/scena_executor.py
  - class ScenaExecutor
  - dataclasses:
    - ScenaExecutionRequest
    - ScenaExecutionResult
    - ScenaNodeResult
- chorais/runtime/scena_graph.py
  - graph normalization and deterministic topological ordering for scena steps
- chorais/runtime/scena_trace.py
  - trace event emission helpers aligned with runtime_trace_schema.json

Minimal-refactor composition strategy:
- Reuse existing runtime executors rather than replacing them:
  - PersonaExecutor
  - ClusterExecutor
  - runtime/provider_runtime.py invocation helpers
  - MemoryRuntime (hub-wired) plus existing memory hook semantics

### Responsibilities

ScenaExecutor responsibilities:
- Resolve scena by run_id from RuntimeRegistryHub.scenas or accept in-memory scena spec.
- Build execution envelope payload and call RuntimeRegistryHub.evaluate_scena_execution_envelope before node execution.
- Build executable DAG for scena nodes/steps.
- Execute nodes deterministically in topological order.
- Per node:
  - resolve execution target (persona/cluster/provider-direct/tool style)
  - invoke ProviderInvocationEngine
  - invoke MemoryInvocationEngine for reads/writes when configured
  - apply pipe transforms to incoming and outgoing data
  - bind node output into scena variable space
  - attach node provenance and diagnostics
- Finalize scena lifecycle metadata updates (ACTIVE -> GREEN_END/FAILED etc, without bypassing registry transition rules).
- Emit schema-aligned runtime trace events.

### Proposed key APIs

ScenaExecutor API:
- execute(request: ScenaExecutionRequest) -> ScenaExecutionResult
- execute_run_id(run_id: str, initial_context: dict) -> ScenaExecutionResult
- execute_spec(scena_spec: dict, initial_context: dict) -> ScenaExecutionResult

ScenaExecutionRequest fields:
- run_id: optional[str]
- scena_spec: optional[dict]
- context: dict (inputs, variables, governance profile hints)
- execution_id: optional[str]
- trace_mode: default canonical

ScenaExecutionResult fields:
- status: success|failed|blocked
- outputs: dict
- node_results: dict[str, ScenaNodeResult]
- trace_events: list[dict]
- governance_diagnostics: list[dict]
- provenance_summary: dict

## 2.2 Provider/Memory Invocation Engine

### Proposed modules/classes

- chorais/runtime/scena_invocation.py
  - class ProviderInvocationEngine
  - class MemoryInvocationEngine
  - class InvocationErrorMapper

### ProviderInvocationEngine responsibilities

- Wrap runtime/provider_runtime select+invoke+fallback path as canonical node invocation API.
- Optionally delegate to execution/provider/ProviderExecutionRuntime for policy-driven retry/fallback when request includes explicit policy model.
- Resolve provider/model precedence order:
  - node override
  - persona/cluster mapping
  - context/provider defaults
- Ensure X.9 + evaluator-governed constraints are represented in diagnostics.

Proposed API:
- invoke_node_provider(context, node_descriptor, resolved_target, prompt_payload) -> ProviderInvocationResult

ProviderInvocationResult fields:
- output_text
- provider_name
- model_name
- retry_attempts
- fallbacks_used
- provider_metadata
- diagnostics

### MemoryInvocationEngine responsibilities

- Provide one node-level API for reads and writes.
- Prefer hub-wired MemoryRuntime for backend resolution and pipeline execution.
- Preserve compatibility with existing memory/runtime.py rule semantics where persona-memory contracts must be honored.
- Attach write provenance fields:
  - scena_run_id
  - node_id
  - persona_or_cluster_id
  - timestamp
  - governance/posture snapshot id

Proposed API:
- read_for_node(context, node_descriptor, query_payload) -> MemoryReadResult
- write_from_node(context, node_descriptor, write_payload) -> MemoryWriteResult

### Error mapping

- InvocationErrorMapper converts runtime exceptions into structured governed errors:
  - governance violations
  - compatibility violations
  - precedence violations
  - security violations
  - provider/memory operational failures
- Each mapped error includes:
  - category
  - code
  - message
  - node_id
  - run_id
  - context snapshot reference

## 2.3 RuntimeRegistryHub integration

ScenaExecutor integration points with hub:
- get_entry/get_scena for scena resolution
- evaluate_scena_execution_envelope preflight
- standard provider/memory/persona/cluster lookup methods during node resolution
- evaluator diagnostics capture into execution result

This keeps governance contracts centralized in hub and avoids duplicated policy enforcement logic.

## 2.4 Trace alignment strategy

Use chorais/runtime/scena_trace.py to emit only schema-valid events, including:
- runtime_start/runtime_end
- stage_start/stage_end for scena/node phases
- tool_invocation_* for provider invocation phases
- memory_operation_* and memory_read/memory_write for memory phases
- policy_violation/error_raised/error_handled

Each trace event includes:
- event_id
- event_kind
- source
- logical_time
- metadata with run_id, node_id, provider/memory ids, and governance outcomes

---

# 3. Design Comparison (Conceptual vs Copilot vs Current Code)

## 3.1 ScenaExecutor

Alignment:
- Conceptual and Copilot both require one orchestrator that resolves scena, executes a node graph, handles provider/memory invocation, enforces lifecycle, and emits trace.
- Current code already has most building blocks (ScenaRegistry lifecycle + AssemblyExecutor graph runner + runtime/provider + memory hooks/runtime).

Differences:
- Current code does not have a unified ScenaExecutor class.
- Current code executes persona/cluster/assembly, but scena execution envelope is evaluated separately from concrete node execution.

Already implemented elsewhere:
- Deterministic DAG execution semantics in AssemblyExecutor.
- Lifecycle and HOT/WARM/COLD logic in ScenaRegistry.
- Scena envelope governance gate in RuntimeRegistryHub.

Missing in current code:
- End-to-end scena run orchestration that stitches these together.

## 3.2 ProviderRuntime

Alignment:
- Conceptual wants provider/model selection, prompt build, sync invoke, fallback handling.
- Copilot design preserves this and uses existing runtime/provider_runtime and execution/provider pipelines.

Differences:
- Current code has two overlapping provider runtime layers.
- Conceptual implies one canonical surface; Copilot proposes explicit node-level wrapper to unify without immediate deep refactor.

Already implemented elsewhere:
- selection and fallback in runtime/provider_runtime.py
- retry/fallback policy in execution/provider/retry_fallback_runtime.py
- typed provider errors in runtime/errors and providers/models

Missing in current code:
- single node-level invocation contract consumed by future ScenaExecutor.

## 3.3 MemoryRuntime

Alignment:
- Conceptual wants governed read/write with provenance.
- Copilot proposes MemoryInvocationEngine over existing MemoryRuntime + compatibility path.

Differences:
- Current code split between memory hooks and pipeline runtime; provenance on writes is not standardized to scena-node semantics.

Already implemented elsewhere:
- retrieval/write pipelines and hub-based backend resolution
- persona memory rules merging and writeback behavior

Missing in current code:
- one canonical node-level memory API and consistent provenance attachment.

## 3.4 Dataflow

Alignment:
- Conceptual requires topological/dataflow execution and variable binding.
- Copilot maps this directly to AssemblyExecutor-like deterministic graph mechanics, adapted for scena nodes.

Differences:
- Current code has assembly DAG execution but not scena-specific graph model and variable namespace binding contract.
- execution/node_executor.py has interpolation/pipe support but is on a different execution surface.

Already implemented elsewhere:
- deterministic ordering, propagation, graph validation in AssemblyExecutor
- interpolation and pipe-call support ideas in execution/node_executor.py

Missing in current code:
- scena-specific graph normalization + variable scope/binding rules that become canonical for X.11.

## 3.5 Provenance

Alignment:
- Conceptual wants node-level and scena-level provenance.
- Copilot design reuses hub metadata/evaluator diagnostics and extends memory/provider node records.

Differences:
- Current code has strong provenance in registry/evaluator layers but weaker unified node execution provenance capture.

Missing in current code:
- explicit node provenance payload schema included in trace/result for every node action.

## 3.6 Diagnostics and governance handling

Alignment:
- Conceptual wants structured errors mapped to governance/compatibility/security.
- Copilot proposes InvocationErrorMapper that wraps existing typed runtime errors and evaluator diagnostics.

Differences:
- Current code has typed errors and evaluator blocked errors but no single scena-level diagnostic aggregation contract.

Missing in current code:
- standardized scena-execution diagnostic bundle across node invocations and policy gates.

---

# 4. Reconciled X.11 Scena Execution & Invocation Design

## ScenaExecutor

### Responsibilities

- Resolve scena by run_id/spec and validate admission/lifecycle envelope through RuntimeRegistryHub evaluator pipeline.
- Execute scena nodes in deterministic topological order.
- Coordinate provider and memory invocation at node level.
- Apply pipe transforms and bind values into scena runtime variable map.
- Update lifecycle state transitions through ScenaRegistry transition APIs.
- Emit canonical trace and aggregate diagnostics.

### Dependencies

- RuntimeRegistryHub (mandatory)
- PersonaExecutor and ClusterExecutor (reuse existing)
- ProviderInvocationEngine (new wrapper)
- MemoryInvocationEngine (new wrapper)
- existing pipe registry/transform utilities
- ScenaRegistry entries and metadata contracts

### Key methods

- _resolve_scena(request) -> resolved_scena_bundle
- _evaluate_execution_envelope(bundle, context) -> evaluator result/trace
- _build_execution_graph(bundle) -> normalized DAG
- _execute_node(node, state) -> ScenaNodeResult
- _apply_pipes(value, pipe_chain, state) -> transformed value
- _bind_output(node, value, state)
- _emit_trace(event_kind, source, metadata)
- _finalize_lifecycle(run_id, status)

## Provider Invocation

### Responsibilities

- Provide canonical node-level provider call flow for ScenaExecutor.
- Resolve provider/model deterministically using node -> persona/cluster -> context precedence.
- Use runtime/provider_runtime.py as primary execution path (for compatibility with current runtime errors/X.9 gate).
- Optionally route to execution/provider runtime policy path when explicit retry/fallback policy object is present.
- Return unified ProviderInvocationResult including diagnostics and fallback/retry metadata.

### Integration with provider_runtime

- select_provider(context, request) for deterministic provider choice.
- invoke_provider(context, provider, request) for governed invocation and token accounting.
- fallback_to_next_provider(context, request) when fallback chain is configured.

Result:
- minimal refactor and preserved existing governance-enforced surfaces.

## Memory Invocation

### Responsibilities

- Provide canonical node-level read/write API.
- Resolve backend through RuntimeRegistryHub memory registry.
- Reuse MemoryRuntime pipeline path for backend conformance and retrieval/write behavior.
- Preserve persona memory rule semantics where node is persona-backed.
- Attach standardized provenance fields to writes.

### Integration with memory registry/runtime

- Primary path: chorais/memory/memory_runtime.py MemoryRuntime(hub).
- Compatibility path: chorais/memory/runtime.py for persona-specific memory rule merge behavior.
- Write provenance fields:
  - run_id
  - node_id
  - persona_or_cluster_id
  - provider_name/model_name when relevant
  - timestamp
  - governance metadata reference

## Dataflow & Pipe Transforms

- Reuse AssemblyExecutor deterministic DAG model as baseline algorithm.
- Introduce scena graph normalization for scena step definitions into nodes and edges.
- Maintain scena state object with variables, node outputs, diagnostics, and trace logical clock.
- Node input wiring order:
  - explicit upstream references
  - scena variables
  - initial input context
- Pipe transforms run:
  - pre-provider on node input payload
  - post-provider on provider output
  - optional post-memory merge transforms
- Persist bound outputs into both node_outputs and scena variable namespace under deterministic conflict rules.

## Provenance & Tracing

### How execution provenance is attached

- Scena-level provenance from metadata_extensions contracts and envelope evaluator trace context.
- Node-level provenance with node id/type, resolved target ids, timestamps, policy decisions, and outcomes.

### How traces align with runtime_trace_schema.json

- Every event satisfies required schema fields and enum constraints.
- logical_time increments monotonically.
- Mapping:
  - node start/end -> stage_execution_start/stage_execution_end
  - provider preflight/call/postflight -> tool_invocation_governance_preflight, tool_invocation_provider_call, tool_invocation_governance_postflight
  - memory lifecycle -> memory_operation_start, memory_adapter_call, memory_operation_end, memory_read/memory_write
  - policy denial -> policy_violation and error_raised

## Error & Governance Handling

- Hard policy blocks (hub evaluator or X.9) set blocked status and halt unless an explicit governed continuation policy exists.
- Runtime failures map to structured scena diagnostics categories:
  - governance
  - precedence
  - security
  - compatibility
  - provider
  - memory
  - dataflow
- Every surfaced error includes run_id, node_id if applicable, canonical code, message, and context snapshot reference.
- Lifecycle-safe failure handling always uses ScenaRegistry transition APIs and avoids direct metadata mutation bypass.

## X.11 Implementation Scope

New modules:
- chorais/runtime/scena_executor.py
- chorais/runtime/scena_invocation.py
- chorais/runtime/scena_trace.py
- chorais/runtime/scena_graph.py

Extensions to existing modules:
- chorais/runtime/execution_engine.py
  - optional execute_scena entrypoint delegating to ScenaExecutor
- chorais/runtime/provider_runtime.py
  - optional helper adapter for node descriptor metadata
- chorais/memory/memory_runtime.py
  - optional helper for write provenance metadata injection

Preserved governance boundaries:
- RuntimeRegistryHub remains authoritative evaluator/policy gate.
- ScenaRegistry remains authoritative lifecycle/materialization boundary.
- Provider and memory adapters remain behind runtime registries.
- No bypass paths around governance/security/precedence/compatibility constraints.

This reconciled design is realistic for X.11: it composes existing executors and policy surfaces, adds targeted orchestration layers, and avoids unnecessary refactors across prior tranches.

## X.11 Alignment Addendum (Reconciled Spec)

### Alignment Delta Summary

This addendum tightens X.11.1 scope and reconciles the prior proposal with the tranche alignment constraints:
- X.11.1 introduces only two new runtime modules: chorais/runtime/scena_executor.py and chorais/runtime/scena_invocation.py.
- Scena graph normalization and trace emission helpers are folded into ScenaExecutor for X.11.1; no scena_graph.py or scena_trace.py yet.
- Scena dataflow reuses AssemblyExecutor DAG mechanics as-is, with only a thin scena normalization layer.
- Memory invocation primary path is MemoryRuntime (hub-wired); legacy memory/runtime.py hook semantics are used only when explicitly declared by persona configuration.
- Provenance and tracing are constrained to a minimal viable subset for X.11.1.
- ScenaExecutor introduces no new governance/security/compatibility policy logic; it only aggregates and surfaces outcomes from existing enforced surfaces.

### Final Reconciled Design (Authoritative for X.11.1)

#### 1) Scope and Module Placement

X.11.1 module set:
- chorais/runtime/scena_executor.py
- chorais/runtime/scena_invocation.py

No new runtime directories are introduced. No new governance surfaces are introduced. Existing sections in this document remain valid as broader trajectory, but X.11.1 implementation is constrained to this narrower module footprint.

Rationale:
- Reduces delivery risk and refactor overhead while activating the real execution lane.
- Preserves tranche sequencing and avoids premature module proliferation.

#### 2) ScenaExecutor Design (Tightened)

ScenaExecutor responsibilities for X.11.1:
- Resolve scena via RuntimeRegistryHub and ScenaRegistry-backed lookups.
- Run RuntimeRegistryHub.evaluate_scena_execution_envelope preflight before node execution.
- Normalize scena steps into a thin execution graph abstraction and then execute using AssemblyExecutor-style deterministic DAG traversal mechanics.
- Reuse PersonaExecutor and ClusterExecutor for target execution.
- Delegate provider and memory node operations to scena_invocation wrappers.
- Aggregate typed runtime errors and evaluator diagnostics into a scena-level result model.
- Emit minimal schema-valid runtime trace events directly from ScenaExecutor.

ScenaExecutor does not:
- redefine governance policy
- redefine lifecycle policy
- bypass hub or registry boundaries
- create alternate enforcement channels

Rationale:
- Keeps X.11.1 implementation strictly compositional over existing runtime authority boundaries.

#### 3) Dataflow and Graph Reuse

Dataflow rule for X.11.1:
- Reuse AssemblyExecutor DAG validation/ordering/propagation mechanics.
- Add only thin scena-specific normalization (step-to-node mapping, explicit references).
- Do not create a new graph engine.

Rationale:
- Existing DAG logic is already deterministic and runtime-proven.
- Thin normalization gives scena semantics without duplicating execution-core behavior.

#### 4) Invocation Engines (scena_invocation.py)

ProviderInvocationEngine:
- wraps chorais/runtime/provider_runtime.py as canonical node-level provider path.
- uses existing select_provider, invoke_provider, and fallback_to_next_provider surfaces.
- surfaces runtime/provider typed errors and metadata, but does not add new policy evaluation.

MemoryInvocationEngine:
- wraps chorais/memory/memory_runtime.py MemoryRuntime as primary path.
- uses hub-wired backend resolution only.
- applies legacy chorais/memory/runtime.py hook semantics exclusively when persona explicitly declares hook-driven memory behavior.

Rationale:
- Aligns exactly to required integration constraints.
- Avoids dual-path ambiguity by making MemoryRuntime the default canonical lane.

#### 5) Minimal Viable Provenance (X.11.1)

Node-level provenance payload for X.11.1 includes only:
- node_id
- target (persona, cluster, or provider)
- started_at / finished_at timestamps
- provider_id and memory_backend_id when used
- outcome (success, failed, blocked)

Full provenance-chain synthesis and deep merge behavior are deferred.

Rationale:
- Delivers operational observability immediately without introducing premature provenance-surface complexity.

#### 6) Minimal Schema-Valid Tracing (X.11.1)

ScenaExecutor emits a minimal subset of runtime_trace_schema-valid events:
- runtime_start
- stage_execution_start / stage_execution_end
- tool_invocation_start / tool_invocation_provider_call / tool_invocation_end (when provider path is used)
- memory_operation_start / memory_adapter_call / memory_operation_end (when memory path is used)
- runtime_end
- error_raised or policy_violation only when surfaced by existing enforcement outcomes

All events remain schema-valid; logical_time remains monotonic.

Rationale:
- Meets trace contract while keeping initial X.11.1 implementation narrow and deterministic.

#### 7) Error and Governance Handling (No New Policy Logic)

ScenaExecutor error/governance posture:
- governance/security/compatibility/precedence blocking decisions come from existing hub evaluators and X.9 provider governance enforcement.
- ScenaExecutor only captures, aggregates, and reports those outcomes.
- no tranche-local policy interpretation layer is added.

Rationale:
- Prevents governance drift and preserves existing authoritative choke points.

### Explicit Deferrals to Later X.11 Sub-Tranches

Deferred from X.11.1:
- separate scena_graph.py extraction
- separate scena_trace.py extraction
- full trace event expansion across all runtime phases
- full provenance chain composition and deep provenance merge (target: X.11.8)
- broader invocation policy unification beyond wrapping runtime/provider_runtime.py and MemoryRuntime

Deferral rationale:
- preserves delivery focus and minimizes refactor blast radius in initial real execution activation.

### Reconciled Outcome

The authoritative X.11.1 shape is a strict, additive orchestration layer under chorais/runtime that composes existing RuntimeRegistryHub, ScenaRegistry, PersonaExecutor, ClusterExecutor, runtime/provider_runtime.py, and MemoryRuntime surfaces without modifying enforcement logic, lifecycle rules, or frozen governance boundaries.

## X.11.3 Policy Expansion Addendum

This addendum formalizes policy-aware invocation for provider and memory nodes while preserving the X.11.1 and X.11.2 boundary model.

### Scope

- Extend only:
  - chorais/runtime/scena_invocation.py
  - chorais/runtime/scena_executor.py
- No new directories or modules.
- No governance, precedence, provenance, security, compatibility, lifecycle, or hub evaluator logic changes.

### Provider Policy Expansion

ProviderInvocationEngine remains the canonical node-level wrapper over runtime/provider_runtime.py and gains non-governance policy hints:

- Retry policy:
  - max_attempts
  - backoff_strategy (constant|linear|exponential)
  - retry_on (provider error code hints)
- Fallback policy:
  - explicit fallback_providers ordered list
  - optional provider_allowlist hint metadata
- Selection policy:
  - preferred_provider
  - preferred_model

Precedence order for provider/model selection remains deterministic:
1. node override
2. persona/cluster resolved target mapping
3. policy hints
4. context defaults

Retry/fallback are orchestration hints only. Governance and X.9 blocks remain authoritative and non-retryable.

### Memory Policy Expansion

MemoryInvocationEngine remains MemoryRuntime-first and gains policy hints:

- Write policy:
  - merge_strategy (overwrite|merge|append)
  - retention_hint (short|medium|long)
  - write_visibility (local|global)
- Read policy:
  - filter
  - limit
  - sort

All backend operations continue through MemoryRuntime. Policy metadata is attached to node provenance and diagnostics. Persona-backed contradictions are surfaced as non-governance policy errors.

### Policy Error Surfaces

Non-governance policy failures are surfaced as:

- ProviderPolicyError
- MemoryPolicyError

These are orchestration-level validation errors and must not be mapped to governance/security/compatibility categories.

### ScenaExecutor Integration Rule

ScenaExecutor remains policy-agnostic:

- pass-through policy objects from normalized node descriptors
- no policy interpretation inside executor
- record policy-driven behavior emitted by invocation engines in node diagnostics

This preserves the authoritative governance boundary while expanding deterministic runtime orchestration semantics.

## X.11.4 Pipe Transform Engine Addendum

This addendum formalizes deterministic pipe execution for scena runtime nodes while preserving all prior X.11 boundaries.

### Scope

- Extend ScenaExecutor with a canonical pipe execution engine.
- Keep ProviderInvocationEngine and MemoryInvocationEngine pipe-agnostic and policy-aware.
- No new runtime modules or directories.

### Canonical Pipe Engine

ScenaExecutor introduces `_execute_pipe_chain(pipe_chain, value, context, node_descriptor)` as the runtime canonical pipe runner.

Required execution semantics:

- Strict declared order execution.
- Output chaining: step $n$ output becomes step $n+1$ input.
- Deterministic argument resolution from:
  - scena variables
  - upstream node outputs
  - literals
- Support for:
  - built-in transforms (string/json/list)
  - provider-backed pipe steps through ProviderInvocationEngine
  - memory-backed pipe steps through MemoryInvocationEngine

### Typed Pipe Errors

Pipe failures are surfaced as typed non-governance runtime errors:

- PipeExecutionError
- PipeArgumentResolutionError
- PipeTypeError

These remain orchestration/runtime errors and are not governance/security/compatibility policy errors.

### Integration Contract

ScenaExecutor integrates pipe chains at node boundaries:

- pre-provider chain on node input
- post-provider chain on provider output
- post-memory chain on memory output

Final transformed value is bound into scena variable namespace via existing deterministic binding semantics.

### Minimal Trace + Provenance

Pipe execution emits schema-valid runtime trace events with metadata markers:

- trace_event: pipe_chain_start
- trace_event: pipe_step
- trace_event: pipe_chain_end

Each event carries node_id, pipe_name, and step_index in metadata; logical_time remains canonical runtime event field.

Minimal node provenance includes:

- pipe_chain
- pipe_sequence
- per-step outcomes
- started_at / finished_at

Full provenance chain composition remains deferred to X.11.8.

## X.11.5 Deterministic Output Binding Addendum

This addendum formalizes canonical output binding semantics for scena runtime execution while preserving X.11 boundaries.

### Scope

- Extend deterministic binding in ScenaExecutor.
- Keep ProviderInvocationEngine and MemoryInvocationEngine binding-ready and policy-aware, without adding policy interpretation.
- No new modules or directories.

### Canonical Binding Contract

ScenaExecutor binding is performed only after node runtime execution and all applicable pipe transforms complete.

Binding sequence:

1. pre-provider pipes (if provider/tool node)
2. provider invocation
3. post-provider pipes
4. memory invocation (if memory node)
5. post-memory pipes
6. deterministic output binding

### Deterministic Naming Rules

- If `output_name` is declared, bind under that name.
- Otherwise bind under `node_id`.
- If multi-output keys are declared, bind under:
  - `output_name.key` or
  - `node_id.key`

### Conflict, Type, and Schema Guards

Binding enforces:

- no silent overwrites
- no implicit shadowing
- no ambiguous output key naming
- JSON-serializable output values
- no null outputs unless explicitly allowed
- optional output-schema type checks when declared

Typed non-governance error surfaces:

- ScenaOutputBindingError
- ScenaOutputTypeError

### Minimal Trace and Provenance

Binding emits schema-valid runtime trace metadata markers:

- trace_event: output_binding_start
- trace_event: output_binding_end

Minimal binding provenance includes:

- node_id
- output_name and output_names
- output_binding_started_at / output_binding_finished_at
- final_value_type

Full provenance-chain expansion remains deferred to X.11.8.