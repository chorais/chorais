# Batch M / M.3.1a — Experimental Cognition Substrate Classification (Workstream F)

| Field | Value |
|-------|-------|
| Tranche | HITL-3 / Batch M |
| Phase | M.3.1a — Cognition Lineage Resolution & Architectural Ratification (evidence) |
| Executor | Zed (GC) |
| Authority | Calum (figurativelycthulhu, tech lead) |
| Status | ADJUDICATION EVIDENCE COMPLETE — READ-ONLY — **M-S7 PAUSE** |
| Mutations performed | **None** |
| Date | 2026-09-29 |
| Companion deliverables | `m3-lineage-resolution.md`, `m3-arbitration-lineage.md`, `m3-cognition-cli-reassessment.md`, `m3-superseding-decision-draft.md` |

**Purpose.** Workstream F directive: *do not begin from the assumption that engine stages 2–6 are retirement candidates.* Investigate whether consensus, memory, weights, epistemic_ops, governance, and cluster assembly represent **unfinished cognition execution mechanics** for Persona-Driven AI and Congregational AI. This document classifies every cognition substrate subsystem with evidence. **No verdict is issued** — substrate disposition is reserved for ADR-M3.

---

## 1. Orchestrator Stage Map (F.1)

The live orchestrator is `cognition/engine/orchestrator.py` (`CognitionOrchestrator`, `:35`). Its docstring enumerates **12 stages** (`:39-50`) — *not* 13 (erratum E-M3.1a-1; API doc groups them as "Stage 0 through Stage 6", `cognition-engine-api.md:117-118`; origin of "13-stage" UNKNOWN). The docstring's "MVP rules: No logic is implemented" (`:52-55`) is **stale** — stage bodies execute (erratum E-M3.1a-3).

| Stage | Orchestrator call | Anchor |
|-------|-------------------|--------|
| 1. Validate input payload | `_validate_input` | `orchestrator.py:105` |
| 2. Pre-execution hooks | `_run_pre_hooks` | `:106` |
| 3. Memory initialisation | `_initialise_memory` | `:107` |
| 4. Pre-execution behaviour | `_evaluate_pre_behaviour` | `:108` |
| 5. Persona execution | `_execute_personas` | `:110` — **fabricates outputs**: payload `{persona_id, prompt, input_payload}` (`:200-204`); `confidence=0.5` (`:230`), `dissent=False` (`:231`), `score=None` (`:237`); no LLM call |
| 6. Epistemic operations | `_apply_epistemic_ops` | `:111` |
| 7. Weight composition | `_apply_weights` | `:112` |
| 8. Consensus aggregation | `_aggregate_consensus` | `:113` |
| 9. Metadata propagation | `_propagate_metadata` | `:114` |
| 10. Cluster-level execution | `_execute_cluster` | `:115` |
| 11. Governance evaluation | `_evaluate_governance` (inline, does **not** call the arbiter) | `:116` → `:378-399` |
| 12. Trace finalisation | `_finalise_trace` | `:117` → `:401-417` |

The facade `cognition/engine/runtime.py:36-96` wires ten subsystems (`:55-63`) and applies the arbiter post-orchestration (`:85`). **A second stub `CognitionEngineRuntime` exists at `cognition/engine/__init__.py:455-513`** (design-doc signature incl. `cluster_assembly_engine` typed `DeterministicTraceEngine | None` — wrong type; `execute` raises `NotImplementedError`) — a parallel stub universe; never conflate with the facade (erratum-adjacent note).

---

## 2. Substrate Classification Table (F.2)

Legend: **Live** = executes real logic when invoked; **Live-minimal** = live but shallow/placeholder-carrying; **Unwired** = implemented, not invoked by the orchestrator; classification categories: *canonical* / *experimental* / *parallel substrate* / *retirement candidate* (none are proposed as retirement candidates by this document).

| Subsystem | Location | Implementation state | Orchestrator-wired | Runtime equivalent | Classification | Key evidence |
|-----------|----------|----------------------|--------------------|--------------------|----------------|--------------|
| **Consensus** | `cognition/consensus/engine.py` | **Live** — ranks `(-score, dissent, persona_id)` `:78-84`; veto when `dissent_ratio > 0.66` `:90` (nulls `selected_persona_id`, nothing aborts `:91` — informational only); stale docstring `:20-31` | Stage 8 (`orchestrator.py:113`) | **None** for persona-output consensus (runtime has registry-only consensus: `chorais/chorais/execution/distributed_registry_consistency_contract.py:180-190`, resolver `:172-182`) | **Experimental** — MVP persona-only per blueprint (PCE `:214-234`); exercised on fabricated outputs; richer veto anticipated (PCE `:476`) | engine.py `:78-91`; PCE `:214-232`, `:420-423` |
| **Memory (ephemeral)** | `cognition/memory/manager.py` (`EphemeralMemoryManager`) | **Live-minimal** — in-memory scope dict; state fields initialised None/defaults (`:119-144`); **nothing writes state during execution**; alias `:147` | Stage 3 (`orchestrator.py:107`) | **Yes — live and richer**: `chorais/chorais/memory/registry.py:41-51`; `MemoryRuntime` `chorais/chorais/execution/memory/runtime.py:89-99` (retrieve `:169`, write `:226`, scoring `:635`); `MemoryBackendProtocol` `chorais/chorais/runtime/memory_adapter.py:37-51`; scena call sites `scena_executor.py:825-835`, `:871-881` | **Parallel substrate** | manager.py `:119-147`; runtime registry/runtime anchors |
| **MESC auxiliary memory** | `cognition/memory/memory_runtime_integration.py` (`MemoryGateExecutor` `:51-234`, visibility enforcer, extraction scoper, compliance tags; cites ELEC 1.0 / EE-1.0) | **Live logic, NOT wired** (self + tests only) | No | MESC concept exists in ELEC Gate 6 (`docs/design/cognition/execution-layer-enforcement-contract.md:82-128`, status DESIGN `:6`) | **Parallel substrate (unwired)** | memory_runtime_integration.py `:51-234` |
| **Weights** | `cognition/weights/engine.py` (`WeightCompositionEngine`) | **Live** — `_compose_weights` reads only `model.weights` (`:120-147`); applies fixed +0.1 intent/cluster/risk biases (`:137-146`); cluster path `:74` | Stage 7 (`orchestrator.py:112`) | **None** | **Experimental** — fed hardcoded `{"base": 1.0}` from the materialisation adapter (`cognition/registry/chord_adapter.py:49`, `:89`, `:125`, `:142` — authored-weights path bypassed; D-M3-03) | weights/engine.py `:120-147` |
| **Epistemic ops** | `cognition/epistemic_ops/engine.py` | **Live but shallow** — shared uncertainty = 1 − avg confidence (`:94-108`); truth-maintenance reads `payload.get("contradiction")` (`:137`) — orchestrator personas **never** emit `contradiction` | Stage 6 (`orchestrator.py:111`) | **None** | **Experimental** — live skeleton on fabricated inputs | epistemic_ops/engine.py `:94-137` |
| **Governance (arbiter)** | `cognition/governance/arbiter.py` | **Live** (`:18-129`; stale docstring `:22-24`) | **Not orchestrator-wired** — Stage 11 is inline checks (`orchestrator.py:378-399`); arbiter only via facade `engine/runtime.py:85` | **Yes — canonical**: `GovernanceEvaluator` "Canonical governance evaluator (X.8.2.C)" (`chorais/chorais/execution/evaluators/governance.py:94-95`); pipeline order governance→security→precedence→federation→compatibility→replay_sealing (`evaluators/pipeline.py:32-40`) | **Parallel substrate** | arbiter.py; runtime.py `:85`; evaluators |
| **Cluster assembly** | `cognition/cluster/model.py` + `cognition/prompt_builder/cluster.py` (live sort + cluster prompt dict `:24-71`; `propagated_metadata` carried `:68`) | **Partial** — static cluster path canonical *within* cognition; `DynamicClusterAssemblyEngine` declared-not-implemented (**zero** Python matches repo-wide; doc-only "(Future)" `cognition-engine-api.md:323-331`, endpoints `:412-413`, optional param `:139`) | Stage 10 (`orchestrator.py:115`) | Static-cluster equivalents in runtime (`ClusterExecutor`); dynamic assembly none | **Partial / future-facing** — the dynamic engine is an **unstarted future feature, NOT a retirement candidate** | cluster.py `:24-71`; API `:323-331` |
| **Signals (cognition)** | `cognition/signals/__init__.py` (`Signal`, `SignalDispatcher`) | **Validating-only** (`:14-46`; `_last_signal`, no fan-out) | No | **Yes — runtime fully live**: `SignalManager` (`chorais/chorais/execution/signal_manager.py:21-118`); wired via `sync_engine.py:66-72`, `:133-143`, `:203-241`, `:274-299`, `:319-332`, `:394-406` | **Parallel substrate** | signals/__init__.py; signal_manager.py |
| **Hooks (cognition)** | `cognition/hooks/runtime.py` | **Name-collector only** — records hook names (`:151`; live bodies `:48`, `:70`; `:19-168` overall) | Stages 2/5/10 (pre/post hook calls) | **Yes — runtime executes HookIR bodies**: `HookManager` (`chorais/chorais/execution/hook_manager.py:26-51`, `_execute_hook` `:93-120`) wired into `SyncExecutionEngine` | **Parallel substrate** | hooks/runtime.py; hook_manager.py |
| **Trace engine** | `cognition/trace/engine.py` (`DeterministicTraceEngine`) | **Live** — hash-chained sha256 of canonical stream (`:104-106`; per-event `:122-129`; finalize `:74-108`) | Stage 12 (`orchestrator.py:117`) | Runtime replay sealing exists (evaluator pipeline, `evaluators/pipeline.py:32-40`) | **Canonical within cognition** | trace/engine.py |
| **Metadata engine** | `cognition/metadata/engine.py` | **Live despite stale docstring** (`:24-27`); injects execution_id/request_id/persona_count/peer_persona_ids (`:48-63`); does **not** consume authored `metadata_requirements` | Stage 9 (`orchestrator.py:114`) | Assembly-node `metadata_propagation` rules consumed at effective-builder level (`chord/effective_builder.py:1454-1472`) — different layer | **Canonical within cognition** (for its actual scope) | metadata/engine.py |

### 2.1 Invocation surface of the whole engine

Live invokers: `cognition/cli/main.py` (`:102`, `:131`, `:141` — the sole `client.generate` call site), `cognition/simulation/cli.py` (`:91`), `cognition/tools/benchmark.py` (`:135`), `cognition/tools/debug_personas.py` (`:110`), `cognition/ui/persona_viewer.py` (`:108`). The runtime CLI does **not** invoke the engine: `chorais/chorais/cli/cognition_commands.py` lazy-loads the facade (`:36-37`) but `handle_cognition_run` returns a hardcoded placeholder (`:243-250`). The production runtime never imports `cognition.engine` outside dead CLI files.

---

## 3. Duplication Summary (F.3)

| Domain | Cognition side | Runtime side | Relationship |
|--------|----------------|--------------|--------------|
| Memory | Ephemeral stage-3 manager (writes nothing) | Live `MemoryRegistry`/`MemoryRuntime`/backends | **3 coexisting paths** with unwired MESC integration — parallel substrates |
| Governance | Facade-applied arbiter (never in production) + inline orchestrator checks (different conventions, D-M3-08) | Canonical `GovernanceEvaluator` + evaluator pipeline | **2 paths**, different conventions |
| Consensus | Persona-output consensus (veto informational) | Registry-consistency consensus (`distributed_registry_consistency_contract.py`) | **Different problems**, not duplicates |
| Weights | Cognition-only composition engine | — | Cognition-only; authored rules bypassed (D-M3-03) |
| Hooks / signals | Name-recording / validating-only | Executing (`HookManager`) / emitting (`SignalManager`) | **Parallel substrates**, asymmetric capability |
| `ensemble/` | — | Ecosystem packaging loaders, not AI ensembles; doc invariant "runtime authority never moves to ensemble layer" (`docs/architecture/x11-runtime-wiring-blueprint.md:88`; layering `:96-126`) | Not a cognition duplicate |

---

## 4. Documentation Grounding (F.4)

The directive asked whether these subsystems represent unfinished mechanics for **Persona-Driven AI and Congregational AI**. Grounding:

| Query | Result |
|-------|--------|
| `'congreg'` (case-insensitive), repo-wide | **ZERO matches** — no "Congregational AI" framing exists anywhere (negative evidence) |
| `'Persona-Driven'` | Only a lowercase single hit: `docs/examples/chord-example-persona-compatibility.md:11` — no doctrine doc |
| `'ensemble'` in docs | Publishing/ecosystem layer only (see §3) |
| "unfinished cognition execution mechanics" vocabulary | **Absent** from all docs |

Strongest substantively-relevant statements (none use the framing vocabulary):

- PCE `:3-5`: "CCE is not yet implemented… authoritative implementation blueprint" — **stale** vs live stage bodies.
- PCE `:214-234`: consensus MVP scoped "persona-only"; PCE `:476`: "Governance veto can terminate output finalization before envelope emission" (anticipated, not implemented).
- `cognition-engine-api.md:117-118`, `:139`, `:323-331`: Stage 0–6 API; dynamic cluster assembly "(Future)".
- ELEC 1.0 status DESIGN, "8 runtime gates" (`execution-layer-enforcement-contract.md:1-19`, `:82-128`).

**Evidence supports** characterising the substrate as: *live-but-shallow implementations executing fabricated inputs, with runtime-scale equivalents outside cognition for memory/governance/hooks/signals.* Whether that constitutes "unfinished cognition execution mechanics" in the directive's sense — i.e. mechanics awaiting Persona-Driven/Congregational doctrine — is **UNKNOWN**: the doctrine vocabulary does not exist in the repository.

---

## 5. Caveats

1. **Fabricated-input dependency.** Every "live" classification above (consensus, epistemic, weights, governance, cluster) is live **on fabricated 0.5-confidence inputs** — the engine loop contains no provider call (`orchestrator.py:176-243`); the only provider call sites are the CLI and simulation (`cognition/cli/main.py:141`, `cognition/simulation/persona_scoring.py:43`). "Live" here therefore means *logically live, behaviourally unexercised against real cognition.*
2. **Two-runtime split inside cognition.** Stub universe (`engine/__init__.py:328-338`, `:345-352`, `:407-414`, `:455-513`) vs real facade (`engine/runtime.py:36-96`) — "wired" claims are only meaningful against the facade.
3. **Stale docstrings are unreliable** (≥14 modules; erratum E-M3.1a-3) — implementation state was read from code.
4. **Dating limits.** Git squash at 2026-05-31 (`01e6b23`); `cognition/` first appears in git 2026-09-16 (`3db5c36`) already containing the live orchestrator — first-appearance bounds only.

---

## 6. Classification Summary + Explicit Non-Verdict

| Classification | Subsystems |
|----------------|------------|
| Canonical within cognition | trace engine, metadata engine (for its actual scope) |
| Experimental | consensus, weights, epistemic ops |
| Parallel substrate | memory (ephemeral), MESC (unwired), governance (arbiter), hooks, signals |
| Partial / future-facing | cluster assembly (static canonical-in-cognition; dynamic unstarted) |
| Retirement candidates | **none proposed by this document** |

The Workstream F question — are these *unfinished cognition execution mechanics* rather than abandoned architecture — is an **architectural-intent question reserved for ADR-M3**. The evidence shows all six named subsystems are implemented and partially exercised, with runtime-scale equivalents existing outside cognition for memory/governance/hooks/signals; nothing here is dead code in the mechanical sense. See `m3-superseding-decision-draft.md` §3/§5.

**M-S7 PAUSE** in force. No mutations performed or authorised.