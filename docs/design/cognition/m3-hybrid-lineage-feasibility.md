# Batch M / M.3.2 — Hybrid Lineage Feasibility (Adversarial Stress Test)

| Field | Value |
|-------|-------|
| Tranche | HITL-3 / Batch M |
| Phase | M.3.2 — Hybrid Lineage Feasibility & Execution-Boundary Validation |
| Executor | Zed (GC) |
| Authority | Calum (figurativelycthulhu, tech lead) |
| Status | EVIDENCE COMPLETE — READ-ONLY — **M-S7 PAUSE** |
| Mutations performed | **None** |
| Date | 2026-09-29 |
| Companion deliverables | `m3-arbitration-capability-analysis.md`, `m3-execution-boundary-map.md`, `m3-cognition-cli-alignment.md`, `m3-cognitive-topology-report.md` |

**Purpose.** Stress-test the Hybrid Lineage (HL) hypothesis adversarially — assume HL is wrong and try to break it — and validate or contradict each step of the M.3.2 execution-flow hypothesis with repository evidence. This document issues **no verdict** on the lineage question; ADR-M3 is the tech lead's decision. Evidence only, under M-S7.

**HL working model under test (hypothesis, not a decision):**
*Chord defines. Chord lowers. Chorais orchestrates. Specialised engines execute. Cognition materialises and executes cognitive actors. Memory manages execution memory. Tools execute external actions. Arbiters are specialised cognitive actors. Chorais persists state and coordinates execution flow.*

**Key interpretive rule (binding):** Chorais owns workflow execution; Cognition owns cognitive execution. A provider call occurring inside Cognition does not transfer execution ownership to Cognition.

**Evidence provenance.** Anchors marked ◆ were directly re-verified during M.3.2. All other anchors inherit verification from the M.3.0–M.3.1a verified facts bank (see companion deliverables). UNKNOWN items are registered in §7.

---

## 1. Method

Adversarial review of HL:

1. Each HL clause was attacked individually (§2) — the objective was to find ownership, execution, orchestration, cognition and runtime contradictions, not to confirm the clause.
2. The M.3.2 execution-flow hypothesis was validated step by step (§3).
3. Ten directed investigation points (A1–A10, §4) probed the load-bearing claims.
4. All contradictions were classified **fatal / major / minor / resolved** (§5).
5. §6 records the strongest evidence FOR and AGAINST HL, as required by the directive.

---

## 2. HL Clause-by-Clause Stress Test

| # | HL clause | Verdict | Evidence (anchors) | Attack notes |
|---|-----------|---------|--------------------|--------------|
| H1 | Chord defines | **Supported** | AF-1 authoritative IR `chord/ir/types.py`; grammar `chord/grammar/Chord.g4:1163-1172`; stdlib authored in chord (`standard_library/clusters/arbiter/1.0.0/arbiter.chord:1-3,:149-152`) | No contradiction found. Language surface genuinely owns definitions (personas, clusters, weights, dynamic_rules, io_schema). |
| H2 | Chord lowers | **Partially supported** | `chord/effective_builder.py` (EffectiveIR, AF-2); ◆ `chorais/chorais/runtime/hydration.py:900-958` (EffectiveIR → Runtime surfaces); ◆ `chorais/chord/pipeline_v2/assembly_lowering.py:85-95` (`AssemblyLoweringBundle` — but pipeline_v2 is shadow/broken/non-authoritative, AF-7) | Lowering exists but is split: authoritative lowering lives in effective_builder + runtime hydration; the "Assembly → lowered bundle" stage exists only in the shadow pipeline_v2. HL is accurate only if "Chord lowers" is read broadly. |
| H3 | Chorais orchestrates | **Supported** | ◆ `chorais/chorais/execution/engine.py:29-39` ("Execution engines are responsible for orchestrating the deterministic execution of an assembly graph"); ◆ `chorais/chorais/execution/evaluators/pipeline.py:32-40,:54-60` (six-phase canonical evaluator order); ◆ `chorais/chorais/runtime/admissibility.py:147-157` (RuntimeGovernanceEnvelope, X.5.8.0/§X.5.8.2); loops and executors (facts bank: `runtime_loop.py:156-166`, `runtime_loop_v2.py:101-111`, `scena_executor.py:142-158`, `assembly_executor.py:92-97` ◆ path) | Strongest clause. Orchestration, governance, admissibility and flow control are all runtime-owned and implemented. |
| H4 | Specialised engines execute | **Supported** | ◆ `execution/engine.py:29-39` (ExecutionEngine ABC consuming `AssemblyEffectiveIR`, producing `ExecutionResult`); ◆ `execution/sync_engine.py:70-74` (SyncExecutionEngine.run); ProviderInvocationEngine (`scena_invocation.py:53-63`), MemoryInvocationEngine (`:550-560`), DefaultRuntimeLoop, RuntimeLoopV2, ScenaExecutor, ClusterExecutor, AssemblyExecutor (facts bank) | Real engine families exist for provider invocation, memory invocation, scena/cluster/assembly execution. Caveat: no cognition engine participates in any of them (see H5). |
| H5 | Cognition materialises and executes cognitive actors | **Partially supported — split verdict** | Materialisation half supported: `cognition/registry/resolve.py:277-286` → `cognition/registry/chord_adapter.py:40-76,:115-128`; prompt builder `cognition/prompt_builder/persona.py:59-100`. Execution half contradicted: ◆ `cognition/engine/orchestrator.py:200-204,:230-237` (Stage 5 fabricates payloads — confidence 0.5, score None, dissent False; no LLM in engine loop); provider call sites ONLY `cognition/cli/main.py:141` + `cognition/simulation/persona_scoring.py:43` | "Cognition materialises" matches reality; "and executes" does not — the engine loop computes no model output. WS F (companion) reached the same split: materialisation supported, engine-executes contradicted. |
| H6 | Memory manages execution memory | **Partially supported** | Runtime memory real: ◆ `chorais/chorais/memory/registry.py:41-51` (MemoryRegistry), `chorais/chorais/execution/memory/runtime.py:89-99,:169,:226` (MemoryRuntime retrieve/write), ◆ `chorais/chorais/memory/backends/in_memory.py:15-25` + sqlite/faiss backends, ◆ `chorais/chorais/memory/adapter.py:121-127` (persona namespaces). Cognition memory dead: `cognition/memory/manager.py:119-147` (writes nothing), MESC unwired (`cognition/memory/memory_runtime_integration.py:51-234`) | Memory ownership is Chorais-side, consistent with HL — but the clause is ambiguous about which "memory". Cognition's own memory substrate is inert. |
| H7 | Tools execute external actions | **Partially supported — implemented but unwired** | ◆ Tool family implemented and exported: `chorais/chorais/runtime/__init__.py:45-58,:232-240,:350-356` (ToolInvocationRequest/Result/Status, IntrinsicToolExecutor, ProviderBackedToolExecutor, ToolInvokerProtocol, ToolGovernanceEnforcerProtocol); ◆ `chorais/chorais/runtime/intrinsic_tools.py:69-79,:635-646`; ◆ `chorais/chorais/runtime/mcp/client.py:12-16,:40-44,:64-68` (MCPClientV1.invoke_tool); ◆ `chorais/chorais/runtime/mcp/provider.py:31-35,:63-73` (MCPToolProviderV1.invoke_tool); ◆ `chorais/chorais/runtime/determinism_contract.py:181-186,:222-229` (tool_invocation_counter in deterministic state). Liveness contradicted: ◆ zero construction sites of `IntrinsicToolExecutor(` / `ProviderBackedToolExecutor(` / `ToolInvoker(` anywhere in `chorais/chorais/**`; ◆ zero tool references in `chorais/chorais/runtime/persona_executor.py` | The runtime owns a complete, governance-aware, determinism-accounted tool execution family — but no production path instantiates it. The cognition-side tool contracts (CTC 1.0 `docs/design/cognition/cognitive-tooluse-contract.md:1-23`; ELEC Gate 4 `docs/design/cognition/execution-layer-enforcement-contract.md:100-104`) describe tool use cognition does not perform. Three tool concepts, zero live paths. |
| H8 | Arbiters are specialised cognitive actors | **Partially supported** | Authored level supported: `standard_library/clusters/arbiter/1.0.0/arbiter.chord:1-3` (adjudicative), `:149-152` (authority_model modes), `:207-255` (io_schema persona_output_list→adjudication); schema is capability-shaped (companion WS C analysis). Execution level contradicted: runtime arbitration is first-success selection (`cluster_executor.py:233-244`); cognition arbiter is enforcement-only and its persona-output path is never called (`cognition/governance/arbiter.py:18-129,:28-51`) | The authored model treats arbiters as actors; no executor executes them as such. See `m3-arbitration-capability-analysis.md` for the full C1–C6 evidence. |
| H9 | Chorais persists state and coordinates execution flow | **Supported** | ◆ Memory writes run-scoped: `chorais/chorais/runtime/scena_executor.py:823-885` (memory_engine.write_from_node / read_for_node keyed by run_id); ◆ replay sealing final evaluator phase (`evaluators/pipeline.py:32-40,:54-60`); ◆ lineage metadata on envelope (`chorais/chorais/runtime/envelope.py:115-120`); ◆ RuntimeAuditRecord with execution_id (`chorais/chorais/runtime/admissibility.py:290-300`); RuntimeLoopV2 SEALED terminal state (`runtime_loop_v2.py:27` ◆) | No contradiction found. Persistence, sealing, lineage and flow advancement are all Chorais-owned. |

**Clause-level result: 3 supported, 5 partially supported, 0 fatally contradicted.** Every partial verdict degrades on the *cognition-executes* boundary, not on the Chorais/Chord/Memory/Tools ownership boundaries.

---

## 3. Execution-Flow Hypothesis — Step-by-Step Validation

Directive flow: *Chord Source → Parser → IR → EffectiveIR → Assembly → Chorais Runtime → (envelope) → delegate to Cognition → materialise → apply → prompts → providers → collate → output envelope → Chorais receives → persists into execution namespace → advances flow; repeat until completed/frozen/terminated/errored.*

| Step | Hypothesised step | Verdict | Evidence |
|------|-------------------|---------|----------|
| F1 | Chord Source → Parser → IR | **Supported** | `chord/` parser/IR; AF-1 (`chord/ir/types.py` authoritative) |
| F2 | IR → EffectiveIR | **Supported** | `chord/effective_builder.py`; AF-2 (EffectiveIR derived, load-bearing, non-canonical) |
| F3 | EffectiveIR → Assembly (distinct stage) | **Partially supported** | `AssemblyEffectiveIR` exists and is consumed by executors (◆ `execution/engine.py:29-39`, `execution/sync_engine.py:70-74`, `runtime/assembly_executor.py:92-97`); a distinct Assembly lowering stage exists only in shadow pipeline_v2 (◆ `chord/pipeline_v2/assembly_lowering.py:85-95`, AF-7); Chain A goes ScenaEffectiveIR → Hydration → RuntimeScena → ExecutionEnvelope with **no** assembly stage between EffectiveIR and runtime (AF-3) |
| F4 | Chorais Runtime receives | **Supported** | Loops/executors/engines (facts bank; ◆ engine inventory §4/A7) |
| F5 | Chorais creates an execution envelope {execution id, execution namespace, query, context, memory references, governance metadata, runtime metadata} when a cognition actor is required | **Contradicted (as a cognition-delegation envelope)** | ◆ `chorais/chorais/runtime/envelope.py:80-201`: the runtime `ExecutionEnvelope` is **scena-shaped** — envelope_id, run_id, scena name/version, embedded RuntimeScena, execution_mode new/replay, 7 determinism hashes, lineage, governance posture/requirements/forbids/compatibility, workspace_id/posture/security_level/timestamp/parameters/environment, diagnostics. It contains **no** `query`, **no** context payload, **no** memory references, **no** execution namespace, and **no** cognition fields. It is constructed by `ExecutionEnvelopeHydrationLayer` from `RuntimeScena` (◆ `envelope.py:304-314`, hydrate_new `:385-389`, hydrate_replay `:484-488`) — for scena runs, not for cognition delegation. A **second, unrelated** "ExecutionEnvelope" is defined by contract EE-1.0 (◆ `docs/design/cognition/execution-envelope-contract.md:21-22` "not part of the cognitive output… sits outside the CRC-1.0 envelope"; schema `:57-87` = replay_metadata + execution_context + crc), a cognition-provenance wrapper around CRC-1.0. Two same-named envelope concepts from two contract families, neither matching the hypothesised delegation envelope |
| F6 | Chorais delegates to Cognition | **Contradicted** | Zero production attachment: ◆ cognition imports inside `chorais/chorais/**` exist ONLY in the dead host modules `chorais/chorais/cli/cognition_commands.py:14-19` and `chorais/chorais/cli/cognition_integration.py:35-41,:49-55` (both zero callers per facts bank); core runtime/execution imports nothing from `cognition/`; persona/scena/assembly/cluster paths synthesize `cognition={}` (facts bank: `persona_executor.py:729`, `scena_executor.py:733-745`, `assembly_executor.py:459,:478`, `cluster_executor.py:153`) |
| F7 | Cognition materialises the actor and applies cognition/behaviour/weights/hooks/signals/authority/io schema/metadata rules | **Partially supported** | Materialisation resolves personas/clusters (`cognition/registry/resolve.py:277-286` → `chord_adapter.py:40-76,:115-128`) but discards authored semantics at materialisation: weights hardcoded (`chord_adapter.py:49,:125,:142`), hooks hardcoded (`:54-57`), dynamic_rules zero consumers (facts bank D-M3-03); production hydration drops authored persona cognition (MP-6: `chorais/chorais/cli/runtime_cli.py:318-320`, `hydration.py:900-958,:929-941`) |
| F8 | Cognition generates prompts and invokes provider(s) | **Contradicted (outside tooling)** | Provider call sites ONLY `cognition/cli/main.py:141` + `cognition/simulation/persona_scoring.py:43`; the engine loop invokes no provider (◆ `orchestrator.py:200-204,:230-237`); renderer reads a `query` key the builder never emits → USER section always empty (`cognition/provider/render.py:7-32,:9,:29-30`) |
| F9 | Cognition collates results and emits an output envelope | **Partially supported** | A typed `CognitionExecutionResult` is defined (◆ `cognition/engine/contracts.py:167-177`; duplicated in stub `cognition/engine/__init__.py:92-97`) but the only producing pipeline emits a **plain dict** pseudo-envelope (◆ `cognition/execution_integration.py:247-275`: keys envelope_version, envelope_type `cognition.{cli_source}`, execution_id, namespace, trace_id, runtime_result, metadata with `cognition_version: "8b9"` at `:266`) — whose own docstring says "Wrap in NatosEnvelope" (`:248`) while wrapping nothing. No reserved output kinds exist |
| F10 | Chorais receives results, persists outputs into the execution namespace, advances flow | **Contradicted (as written)** | No delegation exists to receive from (F6). Persistence is **run_id-scoped, not execution-namespace-scoped**: ◆ `chorais/chorais/runtime/scena_executor.py:823-885` (memory read/write nodes keyed by `run_id`); memory namespaces are persona-scoped (◆ `chorais/chorais/memory/adapter.py:121-127` `persona:{id}:{scope}`); ◆ grep found **zero** `execution_id` occurrences in `chorais/chorais/memory/**` and `chorais/chorais/execution/memory/**`; `execution_id` exists only in audit metadata (◆ `chorais/chorais/runtime/admissibility.py:290-300`) and CLI/cognition contexts (◆ `cognition/execution_integration.py:259`) |
| F11 | Repeats until completed / frozen / terminated / errored | **Contradicted (vocabulary)** | ◆ RuntimeLoopV2 states are `PREPARED, PERSONA_GATED, ROUTED, PLANNED, EXECUTING, ACCUMULATING, SEALED, FAILED` (`chorais/chorais/runtime/runtime_loop_v2.py:20-28`) — none of completed/frozen/terminated/errored appear. SEALED ≈ completed and FAILED ≈ errored are the nearest mappings. "Frozen" exists in the repository as **API-surface freezing** (◆ `chorais/chorais/runtime/api_freeze_manifest.json:1-11` frozen_modules/frozen_symbols; `:121-125` frozen_envelope_fields incl. tool_invocation_request) and as governance posture/ceiling semantics (◆ `admissibility.py:43-157`), not as a loop termination state |

---

## 4. Directed Investigation Points (A1–A10)

### A1 — "Chord lowers" and the Assembly stage
- `AssemblyEffectiveIR` is a real, heavily consumed artifact: ◆ imported from `chord.ir.types` by `execution/engine.py`, `execution/sync_engine.py`, `execution/error_router.py:14-18`, `execution/event_router.py:19-23`, `execution/hook_manager.py:20-24`, `execution/signal_manager.py:17-21`, and `runtime/assembly_executor.py:7-17`.
- A distinct "Assembly lowering" stage exists only in shadow pipeline_v2 (◆ `chord/pipeline_v2/assembly_lowering.py:85-95`, `AssemblyLoweringBundle` with `PersonaResolutionRecord` — the M.2.1 R-B rename, AF-7 shadow).
- Authoritative lowering = effective_builder (Chord side) + runtime hydration (◆ `runtime/hydration.py:900-958`). **Verdict: partially supported** (H2/F3).

### A2 — Runtime ExecutionEnvelope reality (◆)
- Implemented class: `chorais/chorais/runtime/envelope.py:80-201` — scena-run wrapper, new/replay modes, determinism hashes, lineage, governance metadata. Field-by-field vs the hypothesised delegation envelope: execution id ✓ (envelope_id/run_id), governance metadata ✓ (posture/requirements/forbids/compatibility), runtime metadata ✓ (determinism hashes); execution namespace ✗, query ✗, context ✗, memory references ✗.
- Deterministic hydration layer: ◆ `envelope.py:304-314` ("Deterministic hydration pipeline: RuntimeScena → ExecutionEnvelope"), `hydrate_new` `:385-389`, `hydrate_replay` `:484-488` (lineage metadata reused, not regenerated).
- Second seal type: ◆ `chorais/chorais/scena/execution_envelope.py:127-137` (`ExecutionEnvelopeSeal`, X.8.1.N §7: run_id, envelope_hash, execution_context_hash, bound_asset_hashes, sealed_at) and a third family `ScenaExecutionEnvelope` (◆ `build_scena_execution_envelope` `:813-817`).
- Contract collision: EE-1.0 (`docs/design/cognition/execution-envelope-contract.md`, Status "Final (Locked)" `:6`) defines a *different* ExecutionEnvelope (replay_metadata + execution_context + crc) that wraps CRC-1.0 and explicitly "is not part of the cognitive output" (`:21-22`). **Two unrelated envelope concepts share one name across contract families; neither matches the hypothesised delegation envelope.** A fourth envelope family (NATOS `NatosEnvelope`) and a fifth pseudo-envelope (cognition plain dict) are documented in the companion `m3-execution-boundary-map.md`.

### A3 — "Chorais delegates to Cognition" (◆)
- Zero attachment confirmed: the only cognition imports under `chorais/chorais/**` are in `cli/cognition_commands.py:14-19` and `cli/cognition_integration.py:35-41,:49-55` — both modules have zero production callers (facts bank). Note ◆: `cognition_commands.py` also imports `chorais.natos.natos_envelope_v2` (`:16-19`) — even the dead bridge imagined NATOS-wrapped cognition output.
- No delegation-like seam exists in the live runtime: no dispatcher hop, no registry projection, no reserved envelope kind routes work to cognition. The X.9-gated provider path (`persona_executor.py:328-352` ◆) terminates at `RuntimeRegistryHub.get_provider` (`execution/hub.py:1770-1785`) → `ProviderAdapter` (`runtime/providers/adapter.py:48-55`) → `invoke_provider_backend` (`runtime/provider/backend/interface.py:71-81`) with no cognition participation.
- **Classification: gap (missing-but-not-contradicted-in-principle), not structural contradiction.** Nothing in the runtime's shape *prevents* delegation; nothing *implements* it. Whether the gap is planned attachment or abandoned architecture is an intent question outside M.3.2's evidentiary scope (UNKNOWN U-1).

### A4 — "Cognition emits output envelope" (◆)
- Typed `CognitionExecutionResult` exists (`cognition/engine/contracts.py:167-177`, frozen dataclass: output_payload, output_type, metadata, trace_hash, trace; stub duplicate `cognition/engine/__init__.py:92-97`) — but is not what the producing pipeline returns.
- The only producing pipeline emits a plain dict (◆ `execution_integration.py:247-275`) with a "Wrap in NatosEnvelope" docstring over a non-NATOS dict (`:248`), `envelope_type: "cognition.{cli_source}"`, `cognition_version: "8b9"` (`:266`).
- No reserved output kinds exist anywhere. **Verdict: partially supported; the "output envelope" is aspirational surface, not implemented type.**

### A5 — "Persists outputs into execution namespace" (◆)
- No execution-scoped namespace exists in the memory layer: zero `execution_id` in `chorais/chorais/memory/**` and `chorais/chorais/execution/memory/**` (namespace-only hits).
- Scena memory operations are keyed by `run_id` with persona-scoped namespaces (◆ `scena_executor.py:823-885`; `memory/adapter.py:121-127`; backends `memory/backends/in_memory.py:15-25`, sqlite `:107-123`, faiss `:19-54` — namespace+key model).
- `execution_id` appears in runtime audit metadata (◆ `admissibility.py:290-300`) and in the cognition CLI context (◆ `execution_integration.py:259`), not in persistence scoping. The NATOS `namespace` field appears in the cognition pseudo-envelope (◆ `execution_integration.py:260`) and in NATOS payload routing (`natos_envelope.py:188`; `payload_routing.py:15-43` — see companion wsE analysis).
- **Verdict: contradicted as written; nearest implemented analogue = run_id + persona namespace.**

### A6 — Termination semantics (◆)
- RuntimeLoopV2: PREPARED → PERSONA_GATED → ROUTED → PLANNED → EXECUTING → ACCUMULATING → SEALED / FAILED (`runtime_loop_v2.py:20-28`).
- X.8/X.9 governance enters via the evaluator pipeline (governance → security → precedence → federation → compatibility → replay_sealing, ◆ `evaluators/pipeline.py:32-40,:54-60`) and via RGE admissibility at scena entry (◆ `admissibility.py:147-157`), with precedence result states dominant/fallback/suppressed/ambiguous/**escalate** (◆ `execution/precedence_engine.py:25-32`).
- "Frozen" in the runtime corpus denotes API-surface freezing (◆ `api_freeze_manifest.json:1-11,:121-125`), not a runtime state.
- **Verdict: vocabulary contradicted; structure (terminal states + governance gates) supports the *intent* of the step.**

### A7 — "Specialised engines execute" inventory (◆)
Implemented, specialised execution machinery in Chorais:
- `ExecutionEngine` ABC + `SyncExecutionEngine` (assembly-graph execution; ◆ `execution/engine.py:29-39`, `execution/sync_engine.py:70-74`) with error routing (◆ `error_router.py:59-66`), event routing (◆ `event_router.py:57-61`), hook execution (◆ `hook_manager.py:53-59`), signal emission (◆ `signal_manager.py:54-60`, builtin signals on_start/on_complete/on_error `:17-21`).
- `ProviderInvocationEngine` (`scena_invocation.py:53-63`) and `MemoryInvocationEngine` (`:550-560`).
- `DefaultRuntimeLoop` (`runtime_loop.py:156-166`) and `RuntimeLoopV2` (◆ states above; wiring `:101-111`).
- Executors: `ScenaExecutor` (`scena_executor.py:142-158`; cluster nodes `:747-756`), `ClusterExecutor` (broadcast + first-success `:38-49,:233-244`), `AssemblyExecutor` (◆ `assembly_executor.py:92-97`, accepts `AssemblyIR | AssemblyEffectiveIR`).
- Evaluator pipeline (six canonical phases, ◆ `evaluators/pipeline.py:32-40,:54-60`) and RGE admissibility engine (◆ `admissibility.py`).
- Distributed layer maintains its own registry hub (◆ `sutarti/engine/registry/hub.py` exists; relationship to `execution/hub.py` not traced — U-2).
- **No cognition engine participates in any of the above** (A3). Verdict: supported for Chorais-side engines.

### A8 — Dual provider invocation surfaces
- Runtime chain (workflow execution): X.9-gated at every persona provider call (◆ `persona_executor.py:328-352` — `run_x9_gate_with_session_log(call_site="persona", category="providers", ...)`, raises `PersonaProviderError` when blocked), then hub → adapter → backend (facts bank).
- Cognition chain (cognitive execution): provider stack `cognition/provider/base.py:17-29`, dispatcher `:33-68`, backends openai/azure/claude/gemini/vllm/ollama/local — invoked only from `cognition/cli/main.py:141` and `cognition/simulation/persona_scoring.py:43`, with permissive hardcoded governance rights (facts bank; `cognition/cli/main.py:47-48,:67-71`).
- **HL accommodates both** — workflow providers and cognitive-actor providers are exactly the separation HL asserts. The genuine finding is *asymmetric governance*: the runtime chain is X.9-enforced, the cognition chain is not (permissive rights). Classified minor (C-6 in §5) — a governance inconsistency, not an ownership contradiction.

### A9 — Tools ownership
- Contract layer: CTC 1.0 defines cognition-side tool invocation structure `{name, arguments, result_summary}` with traces in `CRC.metadata.tools_used` (◆ `docs/design/cognition/cognitive-tooluse-contract.md:4-23`); ELEC Gate 4 (Tool Gate: CTC + CTC-R + CEIT-2.4) blocks unsafe invocation (◆ `execution-layer-enforcement-contract.md:100-104`); Gates 1–8 define the cognition execution pipeline (◆ `:80-128`).
- Implementation layer: a complete runtime tool family exists (◆ H7 anchors: intrinsic tools, provider-backed tools, MCP client/provider, ToolInvokerProtocol, ToolGovernanceEnforcerProtocol, determinism accounting via `tool_invocation_counter`).
- Liveness layer: zero production construction of any tool executor (◆ grep: `IntrinsicToolExecutor(` / `ProviderBackedToolExecutor(` / `ToolInvoker(` — zero call sites in `chorais/chorais/**`); zero tool references in the live persona path (◆ `persona_executor.py`).
- **Verdict: three tool concepts (runtime family, cognition CTC contract, ELEC gate), zero live execution paths.** Ownership is runtime-shaped but unrealised. Major finding (C-7).

### A10 — Ownership conflicts per clause
Consolidated in the contradiction register (§5). No fatal conflicts found; five major, three minor, one resolved-class observation.

---

## 5. Contradiction Register

| ID | HL clause / flow step | Finding | Class | Anchors |
|----|----------------------|---------|-------|---------|
| C-1 | "Chorais delegates to Cognition" (F6) | No delegation seam exists in production: zero cognition imports outside dead CLI host modules; persona/scena/assembly/cluster paths carry `cognition={}` | **Major** | ◆ `cli/cognition_commands.py:14-19`, `cli/cognition_integration.py:35-41,:49-55`; facts bank zero-attachment anchors |
| C-2 | Envelope creation (F5) | Runtime `ExecutionEnvelope` is scena-shaped (no query/context/memory/namespace); hypothesised delegation envelope does not exist; EE-1.0 defines a conflicting second `ExecutionEnvelope` wrapping CRC-1.0; `ScenaExecutionEnvelope`, NATOS `NatosEnvelope`, and the cognition plain-dict pseudo-envelope make five envelope concepts across four families | **Major** | ◆ `runtime/envelope.py:80-201`; ◆ `docs/design/cognition/execution-envelope-contract.md:21-22,:57-87`; ◆ `scena/execution_envelope.py:127-137,:813-817`; ◆ `cognition/execution_integration.py:247-275` |
| C-3 | "Cognition … executes cognitive actors" (H5/F8) | Engine loop invokes no provider; Stage 5 fabricates payloads (confidence 0.5, score None); materialisation terminates at prompts; renderer USER section always empty | **Major** | ◆ `orchestrator.py:200-204,:230-237`; `cognition/cli/main.py:141`; `cognition/simulation/persona_scoring.py:43`; `cognition/provider/render.py:7-32,:9,:29-30` |
| C-4 | Authored semantics survive materialisation (F7) | Weights/hooks hardcoded at materialisation; dynamic_rules have zero consumers; production hydration drops authored persona cognition (MP-6) | **Major** | `chord_adapter.py:49,:54-57,:125,:142`; `hydration.py:900-958,:929-941`; facts bank D-M3-03 |
| C-5 | "Tools execute external actions" (H7/A9) | Complete runtime tool family implemented + determinism-accounted but never constructed in production; cognition contracts (CTC/ELEC Gate 4) describe tool use cognition does not perform | **Major** | ◆ `runtime/__init__.py:45-58,:232-240,:350-356`; ◆ `intrinsic_tools.py:69-79,:635-646`; ◆ `mcp/client.py:12-16`; ◆ `mcp/provider.py:31-35,:63-73`; ◆ `determinism_contract.py:181-186,:222-229`; ◆ `cognitive-tooluse-contract.md:4-23`; ◆ `execution-layer-enforcement-contract.md:100-104` |
| C-6 | Dual provider invocation (A8) | Both surfaces expected under HL, but governance is asymmetric: runtime chain X.9-enforced, cognition chain permissive hardcoded rights | **Minor** | ◆ `persona_executor.py:328-352`; `cognition/cli/main.py:141,:47-48,:67-71` |
| C-7 | "Execution namespace" persistence (F10/A5) | No execution-scoped namespace in the memory layer; persistence is run_id + persona-namespace scoped; execution_id exists only in audit and CLI contexts | **Minor** | ◆ `scena_executor.py:823-885`; ◆ `memory/adapter.py:121-127`; ◆ `admissibility.py:290-300`; ◆ `execution_integration.py:259` |
| C-8 | Termination vocabulary (F11/A6) | Hypothesised completed/frozen/terminated/errored do not exist as runtime states; nearest: SEALED/FAILED; "frozen" = API-surface freeze manifest; governance freeze = posture/ceiling semantics | **Minor** | ◆ `runtime_loop_v2.py:20-28`; ◆ `api_freeze_manifest.json:1-11,:121-125`; ◆ `admissibility.py:43-157` |
| C-9 | Assembly stage (A1/F3) | Distinct Assembly lowering stage exists only in shadow pipeline_v2; authoritative chains (AF-3) contain no assembly stage between EffectiveIR and runtime | **Resolved** (reclassified as an AF-7/AF-3 structural fact, not an HL contradiction) | ◆ `chord/pipeline_v2/assembly_lowering.py:85-95`; AF-3 |
| C-10 | Chain A / Chain B never rejoin (AF-3) | HL does not address the dual scena chains; not a contradiction of HL's ownership claims — recorded as an existing structural concern HL must coexist with | **Minor** (structural note) | AF-3 (`docs/design/ir/state-of-the-union.md`) |

**No fatal contradiction was found.** The major contradictions (C-1…C-5) all sit on the cognition boundary — delegation, envelope shape, cognitive execution, authored-semantics survival, tools — which is precisely where M.3.0/M.3.1 already located the architecture's open questions. The Chorais/Chord/Memory ownership clauses survived adversarial attack intact.

---

## 6. Required Final Section — Strongest Evidence FOR and AGAINST HL

### 1. Strongest evidence FOR HL

1. **Layered ownership matches the implementation.** Chord defines (grammar `chord/grammar/Chord.g4:1163-1172`, authoritative IR `chord/ir/types.py` AF-1, stdlib authored personas/clusters); Chorais orchestrates and executes workflows (loops, executors, evaluator pipeline, RGE); Memory is runtime-owned with real backends; the tool family is runtime-shaped. Each layer has verifiable code (§2 H1–H9).
2. **Specialised engines genuinely exist and execute** — `ExecutionEngine`/`SyncExecutionEngine` consuming `AssemblyEffectiveIR` (◆ `engine.py:29-39`, `sync_engine.py:70-74`), `ProviderInvocationEngine`, `MemoryInvocationEngine`, two runtime loops, three executors, a six-phase evaluator pipeline (§4/A7).
3. **"Cognition materialises" is real**: persona/cluster resolution → chord_adapter → prompt builder is a functioning materialisation pipeline (`cognition/registry/resolve.py:277-286` → `chord_adapter.py:40-76,:115-128` → `prompt_builder/persona.py:59-100`) — the materialisation half of the cognition clause is supported even though the execution half is not.
4. **Dual provider invocation surfaces are *expected* under HL**, not anomalous: workflow providers (X.9-gated runtime chain) vs cognitive-actor providers (cognition provider stack) is exactly the workflow/cognitive separation HL asserts (§4/A8).
5. **Runtime tool machinery exists with governance and determinism integration** — `ToolGovernanceEnforcerProtocol`, frozen tool envelope fields in the API freeze manifest (◆ `api_freeze_manifest.json:121-125`), and `tool_invocation_counter` inside the deterministic state contract (◆ `determinism_contract.py:181-186`) show tools were designed *into* the runtime's deterministic core, giving "Tools execute external actions" a real home rather than a documentation fiction.
6. **Governance, persistence, sealing and flow advancement are all Chorais-owned** — evaluator pipeline order, replay sealing, lineage envelopes, run-scoped memory writes, RGE audit records (§2 H9) — matching "Chorais persists state and coordinates execution flow" with no contradiction found.

### 2. Strongest evidence AGAINST HL

1. **The delegation step does not exist.** Production Chorais never invokes Cognition: zero cognition imports outside two dead CLI host modules, and every live persona/cluster/scena/assembly path synthesizes `cognition={}` (C-1). HL's central mechanism — Chorais creating an envelope and handing it to Cognition — has no implementation and no seam awaiting one.
2. **The hypothesised delegation envelope does not exist, and the name is already taken twice.** The runtime `ExecutionEnvelope` is scena-shaped with no query/context/memory/namespace fields (◆ `envelope.py:80-201`); EE-1.0 separately defines a cognition-provenance `ExecutionEnvelope` wrapping CRC-1.0 that is explicitly "not part of the cognitive output" (◆ `execution-envelope-contract.md:21-22,:57-87`). Five envelope concepts across four families (C-2) mean HL's envelope vocabulary cannot be adopted without disambiguation.
3. **Cognition does not execute cognitive actors.** The engine loop fabricates Stage-5 payloads (confidence 0.5, score None, no LLM), provider calls exist only in the CLI and simulation tooling, and the prompt renderer's USER section is always empty (C-3). The surviving engine is a deterministic stub loop, not a cognitive executor — WS F independently reached the same split verdict.
4. **Authored cognitive semantics do not survive to any execution path.** Weights and hooks are hardcoded at materialisation, `dynamic_rules` has zero consumers, and production hydration drops authored persona cognition (C-4, MP-6). The language's multi-actor cognitive declarations are inert in every executor (companion `m3-cognitive-topology-report.md`: every surface requiring ≥2 interacting actors is inert).
5. **Tools are implemented but unwired.** Zero production construction of any tool executor and zero tool references in the live persona path (C-5) — "Tools execute external actions" currently describes machinery, not behaviour.
6. **The flow hypothesis's persistence and termination vocabulary do not exist** — no execution namespace (run_id + persona namespaces instead, C-7) and no completed/frozen/terminated/errored states (C-8). HL as narrated in the directive describes a runtime vocabulary the runtime does not use.

---

## 7. UNKNOWN Register

| ID | Item | Why unknown |
|----|------|-------------|
| U-1 | Whether the missing Chorais→Cognition delegation is *planned attachment* vs *abandoned architecture* | Intent question — outside M.3.2's no-intent-inference scope; ADR-M3 decides |
| U-2 | Relationship between `chorais/chorais/execution/hub.py` (RuntimeRegistryHub) and `sutarti/engine/registry/hub.py` (distributed layer) | Existence verified ◆; cross-wiring not traced |
| U-3 | Liveness of `SyncExecutionEngine`/`execution/` engine family relative to `runtime/` executors (which assembly path is production) | Consumers verified ◆; production entry path not fully traced |
| U-4 | Whether any factory/registry constructs `IntrinsicToolExecutor`/`ProviderBackedToolExecutor`/`ToolInvoker` dynamically (liveness beyond direct-constructor grep) | Direct constructor grep returned zero call sites in `chorais/chorais/**`; dynamic construction not excluded |
| U-5 | Whether the hypothesised "frozen" termination state corresponds to any X.8 governance freeze semantics beyond posture/ceiling machinery and the API freeze manifest | Posture/ceiling and manifest anchors verified ◆; a literal governance freeze state was not located in evaluators |
| U-6 | Production reachability of `CognitionExecutionResult` | Defined in contracts + stub; producing pipeline emits a plain dict instead (◆); no production consumer of the typed result located |
| U-7 | Path correction propagaton | WS C flagged that `scena_executor.py` (and related runtime modules) live under `chorais/chorais/runtime/`, not `chorais/chorais/execution/` as some M.3.0-era facts-bank entries stated; corrections applied in this document; older companion docs may still carry the stale paths |

---

*Prepared by Zed (GC) — M.3.2 evidence phase. Read-only; no mutations performed; mutation gate remains CLOSED under M-S7 pending ADR-M3.*