# Batch M / M.3 — Cognitive Materialisation Analysis

| Field | Value |
|-------|-------|
| Tranche | HITL-3 / Batch M |
| Phase | M.3.0 — Architectural Reframing Investigation |
| Executor | Zed (GC) |
| Authority | Calum (figurativelycthulhu, tech lead) |
| Status | ANALYSIS COMPLETE — READ-ONLY — **M-S7 PAUSE** |
| Mutations performed | **None** (analysis phase; mutation gate CLOSED) |
| Date | 2026-09-29 |
| Directive | M.3 Architectural Reframing: *"Do not begin with runtime attachment. Begin with cognitive materialisation."* |
| Method | 4 parallel read-only evidence tracks (materialisation, transport, behaviour, historical) + live-tree anchor verification |
| Companion deliverables | `m3-state-of-the-union.md`, `m3-ownership-map.md`, `m3-runtime-attachment-map.md`, `m3-provider-authority-analysis.md`, `m3-capability-gap-register.md`, `m3-mutation-proposals.md` (§12) |

---

## 0. Executive Answer

The reframed hypothesis is **"Chord defines. Cognition materialises. Chorais executes."** The evidence supports it in two of three clauses — and exposes a contradiction in the third that requires a tech-lead ruling (§10).

1. **"Chord defines" — TRUE and implemented.** Persona and cluster cognition are real authored surfaces (`PersonaIR.cognition`, `chord/ir/types.py:476`; `ClusterIR`) that flow losslessly through uses-merge lowering into `PersonaEffectiveIR` / `ClusterEffectiveIR`.
2. **"Cognition materialises" — TRUE in code, but materialisation terminates early.** The materialisation pipeline is real and live: Chord IR → dict projection → `materialize_persona_ir` / `materialize_cluster_ir` (`cognition/registry/chord_adapter.py:191-196`) → `PersonaModel` / `ClusterModel` (`cognition/engine/contracts.py:19-30`, `:37-48`) → orchestrator → **persona prompt dicts** (`cognition/prompt_builder/persona.py:59-100`). It produces **prompts, not runtime artefacts**. No envelope is built at any hop; the materialised artefacts are never consumed by the chorais runtime (zero live attachment paths — `m3-state-of-the-union.md:18-19`).
3. **"Chorais executes" — TRUE de facto, but never recorded.** The runtime lineage (`PersonaExecutor`, Branch-0 task-10, 2026-03-29) predates the Cognition Engine blueprint by ~3 months and never consumed it. The recorded blueprint (CCE docs) assigns persona execution to the **engine**, not the runtime. **No recorded decision ever chose between "engine executes" and "chorais executes."** Adopting the reframe ratifies an unrecorded de facto architecture — a superseding decision the tech lead must make explicitly (§10).

**Bottom line:** materialisation exists and works as far as prompt construction; attachment to execution was never completed; and the reframe is a retroactive ratification of the de facto architecture, not a rediscovery of a recorded one.

---

## 1. Method

Four parallel read-only evidence tracks, all claims anchored file:line against the live tree (2026-09-29):

| Track | Scope | Key sources |
|-------|-------|-------------|
| T1 — Materialisation | Chord IR → cognition models → orchestrator → prompts | `chord/ir/types.py`, `cognition/registry/chord_adapter.py`, `cognition/persona/model.py`, `cognition/engine/contracts.py`, `cognition/engine/orchestrator.py`, `cognition/prompt_builder/` |
| T2 — Transport | NATOS, ECE, deterministic trace, CLI surfaces | `cognition/natos_envelope*.py`, `cognition/e2e_envelope/`, `cognition/trace/engine.py`, `cognition/cli/`, `chorais/cli/cognition_commands.py`, `chorais/cli/cognition_integration.py`, `pyproject.toml` |
| T3 — Behaviour | Hooks, signals, events, merge points, provider invocation | `cognition/hooks/runtime.py`, `chorais/execution/hook_manager.py`, `chorais/execution/signal_manager.py`, `cognition/prompt_builder/`, `cognition/provider/render.py`, `cognition/io/validator.py`, `cognition/consensus/engine.py` |
| T4 — Historical | Blueprint, runtime lineage, deferral records | `docs/design/chorais/cognition-engine-*.md`, `docs/personas/` trilogy, `docs/audits/rc-reconciliation/ARCHITECTURAL_TRUTHS.md`, `conversation_history` (CIET / CEIT lineage) |

Historical negatives recorded: the reframe vocabulary ("cognitive actor", "cognitive processing unit", "Chord defines", "cognition materialises") has **zero hits** repo-wide — it is new vocabulary, not a recovered original vision statement. No `model:` / `provider:` / `tools:` field exists in any authored cognition asset (provider/model selection was never part of the authored contract).

---

## 2. The Materialisation Pipeline As Implemented

```mermaid
flowchart TD
    A["Chord source (.chord)<br/>persona / cluster cognition blocks"] --> B["Parser (Chord.g4) → AST"]
    B --> C["IRBuilder → PersonaIR / ClusterIR<br/>chord/ir/types.py"]
    C --> D["EffectiveIR lowering<br/>PersonaEffectiveIR / ClusterEffectiveIR"]
    D --> E["value_ir_to_primitive<br/>(dict projection)"]
    E --> F["cognition/registry/chord_adapter.py<br/>materialize_persona_ir :191<br/>materialize_cluster_ir :195"]
    F --> G["PersonaModel<br/>engine/contracts.py:19-30"]
    F --> H["ClusterModel<br/>engine/contracts.py:37-48"]
    G --> I["CognitionOrchestrator<br/>engine/orchestrator.py"]
    H --> I
    I --> J["PersonaPromptBuilder.build<br/>prompt_builder/persona.py:59-100"]
    J --> K["persona prompt dict<br/>(the merge point)"]
    K --> L["CLI demo path ONLY<br/>cli/main.py:141 client.generate"]
    K --> M["print() diagnostics<br/>cli/main.py:161-172"]
```

**Pipeline facts (verified):**

- The pipeline is live end-to-end **from authored chord source to prompt dicts** — but terminates there.
- **No NATOS envelope is built at any hop** on the live path (§6 / Q3).
- **The engine never invokes an LLM.** `CognitionOrchestrator._execute_personas` (`cognition/engine/orchestrator.py:174-243`) fabricates `output_payload` and hardcodes `confidence=0.5`, `dissent=False` (`:221-231`). The only `client.generate(...)` call site in cognition is the CLI demo path (`cognition/cli/main.py:141`); the only other provider touchpoint is `simulation/persona_scoring.py:43`.
- **Zero consumption from the chorais runtime.** All six inbound imports into `cognition/` are transitively dead; `PersonaModel` / `ClusterDefinition` / `PersonaDefinition` have **0 hits** anywhere under `chorais/` (m3-state-of-the-union.md:18-19).

---

## 3. Q1 — What artefact is produced when a Persona definition is materialised?

**Answer: `PersonaModel`** (`cognition/engine/contracts.py:19-30`) — a frozen dataclass; **not** any IR type and **not** a `PersonaDefinition`.

### Materialisation chain (verified)

| Step | Surface | Anchor |
|------|---------|--------|
| 1 | `materialize_persona_ir(persona_ir)` | `cognition/registry/chord_adapter.py:191-192` |
| 2 | `_persona_model_payload_from_ir(persona_ir)` (raw-IR path) | `chord_adapter.py:115-125` |
| 3 | `PersonaDefinition.load_from_dict(payload)` → **returns `PersonaModel`** | `cognition/persona/model.py:27-66` |
| 4 | Resolution coercion `_coerce_runtime_model` → `materialize_persona_ir` | `cognition/registry/resolve.py:277-286` |
| alt | Effective-IR path `_persona_model_payload(effective)` via `compile_chord_file` | `chord_adapter.py:40-76`, `:148-176` |

### `PersonaModel` shape

Required: `persona_id`, `version`, `cognition: Mapping`, `config: Mapping`. Optional: `weights`, `behaviour_config`, `hooks_config`, `memory_spec`, `governance_spec`, `metadata`. **No `tools` field.** Validation is structural only (required keys / types; raises `SchemaViolation`, `cognition/engine/exceptions.py:25-28`); semantics beyond that are unvalidated.

### Findings

1. **`PersonaDefinition` is vestigial** (`cognition/persona/model.py:14-24`): a never-instantiated factory wrapper carrying a stale `NotImplementedError`-era docstring (`:18-21`). It is a naming shell around `load_from_dict`, which returns `PersonaModel`.
2. **Entry-point-dependent fidelity.** The raw-IR path (`_persona_model_payload_from_ir`) does **not** populate `behaviour_config` / `hooks_config` / `governance_spec`; the effective-IR path (`_persona_model_payload`, via `compile_chord_file`) does. Two materialisation fidelities exist depending on which entry point is used.
3. **Latent crash in the hub persona path.** `PersonaRegistry` stores plain dicts (`{name, version}`, `chorais/cli/runtime_cli.py:157-161`), but `_coerce_runtime_model` → `materialize_persona_ir` performs attribute access — an `AttributeError` if hub personas ever flow into cognition resolution.
4. **Stub twin.** `cognition/engine/__init__.py:23-29` re-exports a 4-field `PersonaModel` stub diverging from the 10-field contract (`contracts.py:19-30`).

---

## 4. Q2 — What artefact is produced when a Cluster definition is materialised?

**Answer: `ClusterModel`** (`cognition/engine/contracts.py:37-48`), via `materialize_cluster_ir` (`cognition/registry/chord_adapter.py:195-196`) → `_cluster_model_payload_from_ir` (`:131-141`).

### Materialisation fidelity defects (verified)

1. **`persona_ids` is always `[]` at materialisation** (`chord_adapter.py:141`). Binding to personas happens only later, outside materialisation, in the CLI (`cognition/cli/main.py:114-127` rebuilds the model to inject `persona_ids`). Materialised clusters are therefore membership-less until a caller repairs them.
2. **Authored weights are inert.** The payload hardcodes `weights={"base": 1.0}` (`chord_adapter.py:142` and `:79-89` effective variant). Authored dynamic weights (e.g. `arbiter.chord:44-73` `dynamic_rules`) land as cognition *primitives* and are discarded; `WeightCompositionEngine` reads only `model.weights` (`cognition/weights/engine.py:74`, `:120-147`) and substitutes generic biases. The authored weight composition is never exercised.
3. **Authored IO schema is inert.** Authored `io_schema` / `io_multiplicity` are no-ops under `IOValidator` (`cognition/io/validator.py:128-178` silent path; gates at `:36-92`, `:94-113`).
4. **Fixed memory spec; no hooks/governance on the IR path** — `memory_spec` is hardcoded; the raw-IR path carries no hooks/governance spec.

---

## 5. Q3 — Is NATOS already the intended transport hierarchy for cognition artefacts?

**Answer: NO — the intent is declared, never executed.**

### Declared but unfilled NATOS cognition slots

| Slot | Anchor | Status |
|------|--------|--------|
| `REGISTRY_PERSONA` | `cognition/natos_envelope.py:52`; converter `envelope_converters.py:215-237` | Tests only; no production caller |
| `LANGUAGE_EFFECTIVE_IR_DUMP` | `natos_envelope.py:48`, `:189` | Declared, no caller |
| v2 `effective_ir` fragment | `cognition/natos_envelope_v2.py:158-164` | Declared, unused |
| Abyss TRACE kind | `cognition/abyss.py:45`; `hydrate_cognition_trace` `cli_hydration.py:198-213` | Declared |

### Live transport reality

- The live cognition path uses **bare dicts and `print()`** (`cognition/cli/main.py:161-172`); no envelope at any hop.
- **Two parallel unintegrated cognition transport inventions exist:**
  1. **ECE 1.0** (`cognition/e2e_envelope/`) — its own id/hash/status grammar; contract chain CIC→CRC→CEC→CMC→CTC-R→PEC required at `ece_builder.py:219-226`. Zero production code ever builds one; runtime references only `ece_status` strings in failure classifiers. Zero "natos" hits — a parallel invention alongside NATOS.
  2. **The deterministic Trace** (`cognition/trace/engine.py`) — hash-chained, live during orchestrator stages (`orchestrator.py:129-295`), with no NATOS representation.
- **Both cognition CLIs are dead surfaces:** `chorais/cli/cognition_commands.py:276-283` (always emits `LANGUAGE_EXPLAIN`, never builds fragments, zero callers — route never registered, M.0 SOTU §2.4) and `chorais/cli/cognition_integration.py` (v1 stubs, zero callers). The only cognition CLI that runs is `cognition/cli/main.py` — the demo path.
- **Packaging defect:** `pyproject.toml:30-31` declares the `cognition` / `cognition-ui` scripts, but `packages.find` (`:35-36`) omits `cognition*` and `presence*` — the declared entry points cannot resolve.

---

## 6. Q4 — Do hooks, signals, and events have distinct responsibilities, or do they overlap?

**Answer: hooks overlap (two divergent implementations); signals are coherent (one live concept plus a dead stub); events are fragmented across three layers with no shared type. All converge only at the chorais execution layer.**

### Hooks — overlapping concept, divergent implementations

| Implementation | Anchor | Behaviour |
|----------------|--------|-----------|
| `HookOrchestrationRuntime` (cognition) | `cognition/hooks/runtime.py:19-168` | Validates descriptors and collects hook **names** only (`:139-161`, `HookExecutionError :147-148`); **cannot execute hook bodies**. Carries a stale in-file "MVP rules / NotImplementedError" docstring (`:20-30`) that no longer matches its partial implementation. |
| `HookManager` (chorais) | `chorais/execution/hook_manager.py:21-47` | **Executes declarative HookIR bodies live** — wired via `sync_engine.py:22,68`; call sites `:135-141`, `:204-210`, `:227-233`, `:276-295`, `:396-402`. |
| Stub duplicate | `cognition/engine/__init__.py:364-374` | `HookOrchestrationRuntime` stub raising `NotImplementedError`. |

Two "hooks" concepts share a name and none of the semantics: the cognition runtime can only name hooks; the chorais runtime actually runs them. **Node-level hooks/signals are consumed live only by the chorais execution engine; cognition never sees them.**

### Signals — one coherent live concept

Chord `SignalIR` (`chord/ir/types.py:304-306`) → chorais `SignalManager` (`chorais/execution/signal_manager.py:17`, `:100-140`, `:167-176`) → materialised as Events. Plus a dead cognition `SignalBus` stub (`cognition/engine/__init__.py:407-414`) and an unrelated name reuse: `ProviderSignal` (`cognition/providers/models.py:86-112`) is a provider input payload, not a signal in the chord sense.

### Events — three layers, no shared type

| Layer | Anchor | Status |
|-------|--------|--------|
| Cognition deterministic trace events | `cognition/engine/orchestrator.py:129-295` (via `cognition/trace/engine.py`) | Live inside cognition |
| Chorais execution events | `Event` / `EventRouter` (`chorais/execution/event_router.py:31+`), consuming `EventRouteIR` (`chord/ir/types.py:285-289`) | Live in runtime |
| Chorais replay provenance chains | `OperationalEventChain` etc. (`chorais/runtime/replay_contract.py:76-86`) | Live in replay |

---

## 7. Q5 — What entity sits immediately before provider invocation?

**Answer: the persona prompt dict** produced by `PersonaPromptBuilder.build` (`cognition/prompt_builder/persona.py:59-100`).

Keys: `prompt_type`, `system`, `instructions`, `input_payload`, `weights`, `behaviour_state`, `memory_snapshot`, `persona`, `context`, `cognition`.

**Critical caveat:** the engine itself never invokes a provider. `CognitionOrchestrator._execute_personas` (`orchestrator.py:174-243`) fabricates its own results (`confidence=0.5`, `dissent=False`, `:221-231`). The only provider invocation on any cognition path is the CLI demo (`cognition/cli/main.py:141` → `client.generate(persona_prompt)`; rendering via `render_text_prompt`, `cognition/provider/render.py:7-32`; secondary touchpoint `simulation/persona_scoring.py:43`).

**Observed defect (render gap):** the renderer reads `prompt.get("query", "")` (`render.py:9`) and renders it as the USER section (`:25-31`), but the builder **never emits a `query` key** — the USER section renders empty for every persona prompt.

---

## 8. Q6 — Where do cognitive context, query, memory, metadata, rights, hooks, signals, and IO constraints merge?

**Answer: `PersonaPromptBuilder.build`** (`cognition/prompt_builder/persona.py:59-100`), invoked at `orchestrator.py:192-198` — the only true merge point. It merges context, query (via `input_payload`), weights, behaviour state, memory snapshot, and the persona definition, plus governance **labels** (`profile_id` / `policy_version` strings only, `:64`, `:94-97` — the rights mapping is **not** merged).

### What does NOT merge into the executed artefact

| Concern | Disposition | Anchor |
|---------|-------------|--------|
| Rights | Not merged; governance acts as pre/post **gates**, with **two enforcement points of different conventions**: inline governance in the orchestrator + `GovernanceAuthorityArbiter` | `orchestrator.py:378-399`; `cognition/governance/arbiter.py:18-129` applied at `cognition/engine/runtime.py:85` |
| Hooks / signals | Not merged; they are pre/post **gates** in the chorais execution layer only | `hook_manager.py:21-47`; `signal_manager.py:17+` |
| IO constraints | Not merged; `IOValidator` gates | `io/validator.py:36-92`, `:94-113` |
| Intent / risk | Binding absent from the orchestrator (stub only); callers hardcode `user_intent="analysis"`, `risk_level="medium"` | `engine/__init__.py:291-293`; `cli/main.py:60-70` |
| Second merge point | `ClusterPromptBuilder.build` (`cluster.py:40-69`) exists but is **never dispatched to providers** (called at `orchestrator.py:333`) | — |

### Merge-adjacent incoherences

- **Veto is informational only:** `dissent_ratio > 0.66` hardcode (`cognition/consensus/engine.py:90`); triggering it does not abort execution.
- **Two disconnected ranking surfaces:** `runtime.execute_cluster_only` re-implements ranking inline (`cognition/engine/runtime.py:134-141`); the simulator uses a different threshold (`simulation/cluster_simulator.py:33`, `dissent_threshold=0.5`).
- **`determinism_seed` is write-only in cognition** — zero readers repo-wide; the sole reader is `chorais/runtime/runtime_loop_v2.py:552-560`. Cognition determinism intent is recorded but never enacted inside cognition.

---

## 9. Q7 — Is the implementation drift (a) incomplete attachment, (b) abandoned architecture, or (c) intentional separation?

**Answer: (c) intentional separation at package level + (a) incomplete attachment at execution level. NOT (b) abandonment.**

| Evidence | Anchor | Supports |
|----------|--------|----------|
| Folder-structure doc mandates a top-level `cognition/` package root "not under `chorais/`" | `docs/design/chorais/cognition-engine-folder-structure.md:8-9` | (c) separation is designed |
| Adapter topology and integration contracts treat cognition as an external component invoked by Sutarti/Chord | `cognition-engine-integration.md:8-13` | (c) |
| Nearest abandonment record is a **release-scope deferral**: "Cognition interface is frozen but implementation is deferred"; "NOT part of the MVP release" | `docs/audits/rc-reconciliation/ARCHITECTURAL_TRUTHS.md:168`, `:174`, `:177` (2026-09-17) | not (b) |
| Execution-level wiring was never completed: zero live attachment paths; every host module of cognition is itself dead | `m3-state-of-the-union.md:18-19` | (a) |
| Note: the rc-reconciliation audit itself is now stale — it records the orchestrator as NotImplementedError-era stubs, but a live 13-stage orchestrator now exists. The deferral record predates the current implementation; drift continued after it. | `ARCHITECTURAL_TRUTHS.md:162-165` vs `cognition/engine/orchestrator.py` | (a) after (c) |

---

## 10. CONTRADICTION FLAG — The Reframe Reverses the Recorded Blueprint (tech-lead ruling required)

Per the standing "pause and ask on contradictions" instruction, this is the headline finding of the reframing investigation and is presented as a **required decision**, not resolved unilaterally by the executor.

### The contradiction

The reframe hypothesis — *"Chord defines. Cognition materialises. Chorais executes."* — **reverses the recorded blueprint**:

| Blueprint statement | Anchor |
|---------------------|--------|
| "The Chorais Cognition Engine (CCE) is the runtime execution layer that converts declarative cognition contracts ... into deterministic, governable reasoning behavior." | `docs/design/chorais/persona-cognition-engine.md:8` |
| Stage 2 of the CCE pipeline is **Persona Execution inside the engine**; Stage 3 is Persona Consensus | `persona-cognition-engine.md:406-407`, `:565-566` |
| `CognitionEngineRuntime` — "Primary orchestrator implementing Stage 0 through Stage 6", with `execute_persona_only` / `execute_cluster_only` entry points | `docs/design/chorais/cognition-engine-api.md:117-161` |
| "Sutarti execution engine invokes CCE as reasoning runtime component"; "Chord pipelines invoke CCE as persona-aware or ensemble-aware stage" | `cognition-engine-integration.md:11-12` |

Against that, the **runtime lineage** predates the blueprint by ~3 months and never consumed it: `PersonaExecutor` (Branch-0 task-10, 2026-03-29; first-success arbitration at `conversation_history` refs `:182`, `:231-234`). CIET-2.10 locked the runtime path with zero cognition mentions. The `docs/personas/` trilogy asks the **runtime** to build the very subsystems the blueprint assigned to the engine (`docs/personas/proposed-runtime-behaviour-model.md:58-62`; `docs/personas/cognition-requirements-specification.md:108-117`; `docs/personas/missing-runtime-subsystems.md:31`, `:39`) — and the two doc sets never reference each other. This mutual invisibility is the origin of the drift.

**Honest characterisation:** no recorded decision ever chose between "engine executes" and "chorais executes". What exists today is an unrecorded de facto architecture (runtime executes; cognition materialises prompts and never attaches). The reframe, if adopted, ratifies the de facto architecture as intentional.

**That is a legitimate strategic choice — but it is a decision to be made, not a decision that was made.** It must be recorded as a **SUPERSEDING DECISION**, with ADR as the natural vehicle (consistent with the R-2 lineage rule: CEIT/CIET history is preserved, prospectively standardised).

### Corollaries requiring rulings if the reframe is adopted

1. **Arbitration lineage.** Arbitration exists in BOTH lineages: runtime first-success arbitration (PersonaExecutor lineage), the CCE `GovernanceAuthorityArbiter` (`cognition/governance/arbiter.py:18-129`), and the authored arbiter cluster (`arbiter.chord:44-73`) — which currently materialises into inert cognition primitives (§4). "Chorais executes" implies the runtime arbitration lineage becomes canonical — but nothing states this. Ruling required.
2. **Engine Stage 2–6 disposition.** Under the reframe the engine shrinks to materialisation-only. That leaves the orchestrator Stages 2–6 (consensus, epistemic ops, cluster assembly, …) plus the cognition CLI as a parallel substrate — either quarantined (MP-8-style: declared parallel substrate, frozen pending design) or earmarked as retirement candidates. Ruling required. (MP-1…MP-10 in `m3-mutation-proposals.md` remain pending and will be re-based on these rulings; they are not re-litigated here.)

---

## 11. Defects Register (discovered en route — classification only, no fixes proposed)

| ID | Defect | Anchor | Class |
|----|--------|--------|-------|
| D-M3-01 | Renderer reads a `query` key the builder never emits → USER section renders empty | `provider/render.py:9` vs `prompt_builder/persona.py:59-100` | Correctness (real path) |
| D-M3-02 | Engine never invokes an LLM; orchestrator fabricates results (`confidence=0.5`, `dissent=False`) | `orchestrator.py:174-243`, `:221-231` | Correctness / demo-path only |
| D-M3-03 | Authored cluster weights inert (hardcoded `{"base": 1.0}`); dynamic_rules land as primitives and are discarded | `chord_adapter.py:142`; `weights/engine.py:74,120-147` | Materialisation fidelity |
| D-M3-04 | Authored IO schema inert under IOValidator | `io/validator.py:128-178` | Materialisation fidelity |
| D-M3-05 | `persona_ids` always `[]` at materialisation; bound only at CLI | `chord_adapter.py:141`; `cli/main.py:114-127` | Materialisation fidelity |
| D-M3-06 | `determinism_seed` write-only in cognition | `cli/main.py`; sole reader `runtime_loop_v2.py:552-560` | Determinism intent gap |
| D-M3-07 | Veto informational only — never aborts | `consensus/engine.py:90` | Governance semantics |
| D-M3-08 | Dual governance enforcement points, different conventions | `orchestrator.py:378-399` vs `governance/arbiter.py:18-129` @ `engine/runtime.py:85` | Ownership ambiguity |
| D-M3-09 | Dual ranking surfaces, disconnected | `engine/runtime.py:134-141` vs `cluster_simulator.py:33` | Duplication |
| D-M3-10 | Hub persona path latent `AttributeError` (dicts vs attribute access) | `resolve.py:277-286` vs `runtime_cli.py:157-161` | Latent |
| D-M3-11 | `PersonaModel` stub twin (4-field) diverges from contract (10-field) | `engine/__init__.py:23-29` vs `contracts.py:19-30` | Shadow surface |
| D-M3-12 | `PersonaDefinition` vestigial wrapper | `persona/model.py:14-24` | Dead surface |
| D-M3-13 | Both cognition CLIs dead (`cognition` route never registered; integration CLI v1 stubs) | `chorais/cli/cognition_commands.py:276-283`; `chorais/cli/cognition_integration.py` | Dead surface |
| D-M3-14 | Packaging omits `cognition*` / `presence*`; declared scripts cannot resolve | `pyproject.toml:30-31` vs `:35-36` | Packaging |
| D-M3-15 | ECE 1.0 envelope never built by any production code | `cognition/e2e_envelope/`; contracts required at `ece_builder.py:219-226` | Dead surface |
| D-M3-16 | Hook name-collector docstring claims NotImplementedError-era MVP state it has outgrown | `hooks/runtime.py:20-30` vs `:139-161` | Documentation truthing (M.2-style) |

---

## 12. Companion Deliverable Cross-References

| Deliverable | Relationship to this document |
|-------------|-------------------------------|
| `m3-state-of-the-union.md` | Verified-state reconciliation (M.0 assumptions → M.3 reality); source of the zero-attachment finding cited in §2 |
| `m3-ownership-map.md` | Per-field ownership; the dual `persona_cognition`/`fields` ambiguity and later-decl-wins collation (M-S9 tension) remain outstanding |
| `m3-runtime-attachment-map.md` | Live/dead classification of attachment surfaces; identifies `PersonaExecutor.execute` (`chorais/runtime/persona_executor.py:108`) as the natural chord-IR ⇄ PersonaModel boundary under the reframe |
| `m3-provider-authority-analysis.md` | Provider selection authority: `PersonaExecutor._resolve_provider` (`persona_executor.py:623`) is the runtime authority; cognition's dispatcher is an ungated bypass (`provider/dispatcher.py:20-30`) |
| `m3-capability-gap-register.md` | Gap taxonomy; §11 defects feed its Ownership/Attachment/Contract/Integration gap classes |
| `m3-mutation-proposals.md` | MP-1…MP-10 pending; superseded in priority by the reframing; to be re-based on the §10 rulings |

---

## 13. M-S7 Pause

- **Mutations performed in M.3.0 to date: none.** Mutation gate remains **CLOSED**.
- **Pause requested under M-S7** pending tech-lead rulings on:
  1. **§10 contradiction / superseding decision** — adopt "Chord defines. Cognition materialises. Chorais executes." as a recorded superseding decision (ADR vehicle)?
  2. **Corollary (i)** — canonical arbitration lineage (runtime first-success vs CCE GovernanceAuthorityArbiter vs authored arbiter cluster).
  3. **Corollary (ii)** — disposition of engine orchestrator Stages 2–6 + cognition CLI under a materialisation-only engine (quarantine vs retirement candidates).
  4. Re-baselined mutation proposals (MP-1…MP-10) after rulings 1–3.

*Prepared by Zed (GC) — read-only analysis; no grammar, IR, runtime, cognition, or contract surfaces were modified.*