# Batch M / M.3.2 — Surviving Cognition Topology: Single-Agent Execution vs Multi-Actor Cognition

| Field | Value |
|-------|-------|
| Tranche | HITL-3 / Batch M |
| Phase | M.3.2 — Hybrid Lineage Feasibility & Execution-Boundary Validation (WS F) |
| Executor | Zed (GC) |
| Authority | Calum (figurativelycthulhu, tech lead) |
| Status | EVIDENCE COMPLETE — READ-ONLY — M-S7 PAUSE |
| Mutations performed | None |
| Date | 2026-09-29 |
| Companion deliverables | `m3-hybrid-lineage-feasibility.md`, `m3-arbitration-capability-analysis.md`, `m3-execution-boundary-map.md`, `m3-cognition-cli-alignment.md`, `m3-cognitive-topology-report.md` (this file = WS F) |

**Purpose.** Evaluate, from repository evidence only, whether the surviving architecture (post-M.3.0–M.3.1a evidence base) trends toward **single-agent execution** or **multi-actor cognition**, and whether the surviving cognition machinery is better interpreted as **prompt generation** or **cognitive actor execution**. This is evidence for ADR-M3, not a verdict. No recommendation is made on the lineage question.

**Path convention.** Runtime package is nested (`chorais/chorais/…`); chord language `chord/`; cognition engine `cognition/`; stdlib `standard_library/`.

---

## F1. Single-persona execution paths

### F1.1 Runtime: PersonaExecutor executes exactly one persona per call

`PersonaExecutor.execute(persona_ir, input_data, context) -> PersonaResult` — the signature takes a single `PersonaIR | PersonaEffectiveIR` (`chorais/chorais/runtime/persona_executor.py:108-113`). Lifecycle runs pre-safety → provider request → memory injection → post-safety → X.9 gate → provider invoke (lifecycle `:114-161`; own prompt builder `_to_provider_request` `:451-468`; memory injection `:503-528`; X.9 gate `:328-352`, called `:335`).

PersonaExecutor is instantiated in exactly two places:

- `ExecutionEngine.__post_init__` — `chorais/chorais/runtime/execution_engine.py:73-74`.
- `ScenaExecutor.__init__` — `chorais/chorais/runtime/scena_executor.py:154-158` (which also builds `ClusterExecutor(self._persona_executor)`).

### F1.2 Runtime: scena/assembly persona nodes are synthesized single agents

`ScenaExecutor._execute_node` for `target_kind == "persona"` constructs a **fresh** `PersonaIR(name=target_ref, version="1.0.0", cognition={}, config={}, profile="major")` and calls `self._persona_executor.execute(...)` (`chorais/chorais/runtime/scena_executor.py:733-745`). Allowed node kinds include `persona`, `cluster`, `provider`, `provider-direct`, `tool`, `memory*` (`:128-138`). Cluster nodes likewise construct a bare `ClusterIR(name, version, cognition={}, config={})` and dispatch to `ClusterExecutor` (`:746-756`).

AssemblyExecutor does the same: `_build_persona_ir` synthesizes `PersonaIR(..., cognition={}, ...)` (`chorais/chorais/runtime/assembly_executor.py:456-462`, `cognition={}` at `:459`) and `_build_cluster_ir` synthesizes `ClusterIR(..., cognition={}, ...)` (`:475-481`, `cognition={}` at `:478`).

### F1.3 Runtime: the only multi-actor construct degenerates to parallel single-agents + pick-one

`ClusterExecutor` "orchestrates multi-persona cluster execution with default broadcast routing" (`chorais/chorais/runtime/cluster_executor.py:38-39`). Execution shape:

1. `_route_personas` resolves persona refs — from context bindings, else from the cluster's `personas` field via the registry (`:117-158`). Resolved personas are re-synthesized as `PersonaIR(..., cognition={}, ...)` (`:150-156`) — authored persona cognition is dropped at this seam too.
2. Broadcast log `cluster.routing.broadcast count=N` (`:60`); personas execute **sequentially in sorted key order** (`:65-66`), each a full independent single-agent run through PersonaExecutor (`:70`).
3. `_arbitrate` = **first non-empty output in sorted-key order**, strategy string `"first_success"` (`:83-90`, `:233-244`). No weights, no consensus, no score comparison — arbitration metadata records selected/attempted/successful/failed personas only (`:84-90`).

**Topological reading:** the live multi-actor surface is *N independent single-agent executions followed by selection of one output*. There is no inter-actor communication, shared deliberation, or joint state inside a cluster execution — each persona sees the same `input_data`.

### F1.4 `chorais run` persona chord

`chorais/chorais/cli/main.py:1042`: `result = run_chord_file(args.path, encoding=args.encoding)` — the fallback path for `chorais run` when not in replay/golden mode (`:1016-1040`; replay path via `chorais.cli.runtime_cli.build_runtime_cli_output` `:1020-1040`). `run_chord_file` is the public bootstrap entry (`chord/bootstrap/run_chord.py:751-761`, docstring `:1-11`: "source → canonical scena → runtime context → executable plan → runtime loop"). So an authored persona chord executed via `chorais run` reaches the runtime loop and executes through PersonaExecutor with synthesized/derived cognition — single-agent.

### F1.5 Cognition CLI: multi-persona resolution collapses to one LLM call

`cognition/cli/main.py:100-171` (`run` command):

- Imports the **real** facade, not the stub: `from cognition.engine.runtime import CognitionEngineRuntime` (`:9`) — the stub `CognitionEngineRuntime` at `cognition/engine/__init__.py:455-513` is shadowed by the explicit module-path import.
- Defaults: two personas `analyst@1.0`, `core/researcher@1.0`; cluster default `arbiter@1.0` (`:40-48`).
- Resolves persona models and cluster model; if the cluster has no `persona_ids`, overrides them with the resolved personas (`:110-128`).
- Calls `runtime.execute(cluster_model, persona_models, context)` — the engine's cluster path (`:131`).
- Then reads `result.output_payload["selected_persona_id"]`, builds **that one persona's** prompt (`_build_persona_prompt`, `:139`), and makes **one** `client.generate(persona_prompt)` call (`:140-141`).

**Topological reading:** even the cognition CLI's live path is single-provider-call: a multi-persona cluster is resolved, the engine selects one persona, and exactly one persona's prompt is sent to one provider. The N-persona resolution is used only for engine-internal scoring/selection, not for parallel multi-actor generation.

## F2. Multi-actor constructs in language + stdlib

### F2.1 Language surface: IR type inventory

`chord/ir/types.py` (authoritative IR, AF-1) defines **no dedicated multi-actor classes**. Multi-actor semantics ride inside `cognition`/`config` value dicts:

- `PersonaIR` — seven canonical persona surfaces: cognition, config, overrides, imports, inheritance, visibility, capabilities (comment `:476-486`); fields `name/version/cognition/config/profile` (`:487+`). No weights/consensus/epistemic fields at type level.
- `ClusterIR` — `name/version/cognition/config/profile/profile_refs/identity/governance/compatibility/inheritance` (`:502-512`). No typed weights/consensus/epistemic fields.
- `AssemblyIR` + `GraphIR`/`NodeIR` — orchestration graph of nodes (`:310-330`, `:447-457`); `UseIR` refs personas/clusters/assemblies by name@version (`:264-268`) — the multi-actor composition primitive is *referencing N named agents*, not a typed ensemble type.
- `WithBlockIR` — "aggregate with-blocks that scope invocations to specific personas", `target` persona name or `"_all"` (`:721-725`) — a language-level multi-actor addressing surface.
- `HookIR`/`SignalIR` (`:298-306`) — typed surfaces for hooks and signals.

### F2.2 Language surface: validator enumerates the cognitive/multi-actor vocabulary

`IRValidator._MINOR_DISALLOWED_PERSONA_FIELDS` / `_MINOR_DISALLOWED_CLUSTER_FIELDS` (`chorais/chord/ir/validator.py:174-196`, `:197-219`) enumerate exactly the multi-actor field vocabulary the language knows: `reasoning_modality, cognitive_priorities, weighting_preferences, temperament, signature_hierarchy, composability, weights, inheritance_rules, governance_boundaries, interaction_rights, epistemic_operations, consensus_behaviour, aggregation_modes, quantitative_capabilities, transformation_rules, authority_model, behaviour_modes, metadata_requirements, metadata_propagation, io_schema, io_multiplicity`. These are **disallowed for minor profiles only** — i.e. legal for major profiles (`_MINOR_ALLOWED_PROFILES = {"minor", "major"}` `:173`).

`dynamic_rules` appears in **no** `chord/` Python (grep over `chorais/chord/**/*.py`: zero matches) — the arbiter's `weights.dynamic_rules` block (`arbiter.chord:48-72`) has zero language-level or runtime consumers, consistent with D-M3-03.

### F2.3 Stdlib inventory: 5 clusters, 16 versioned personas, 6 loose persona stubs

`standard_library/clusters/` — exactly **5 clusters**: `arbiter`, `divergent_explorer`, `mediator`, `outcome_reviewer`, `synthesiser` (directory listing). `standard_library/personas/` — **16 versioned personas** in `1.0.0/` directories: adversarial/{adversarial_critic, chaos_monkey, devils_advocate, red_team_operator} (4), core/{analyst, creative, ethicist, researcher, safety_officer, strategist} (6), specialists/{critic, engineer, historian, librarian, linguist, optimiser} (6); plus **6 loose `.chord.txt` stubs** at the personas root (`arbiter.chord.txt`, `creative.chord.txt`, `devils_advocate.chord.txt`, `divergent_explorer.chord.txt`, `ethicist.chord.txt`, `outcome_reviewer.chord.txt`) and a stray `core/analyst/1.0.0/analyst.chord.txt` duplicate.

**Which are multi-actor?**

- **None of the 5 clusters declares a `personas` membership list** (grep `personas|io_multiplicity|inputs:|outputs:` over `standard_library/clusters/**/*.chord`: only `interaction_rights`/`io_multiplicity` hits — no `personas:` field in any cluster file). Every stdlib "cluster" is authored as a **single cognitive actor** whose contract is *consuming multiple persona outputs*:
  - arbiter: "evaluates persona outputs and selects the most coherent, well-supported argument" (`arbiter.chord:1-3`); io_multiplicity inputs "multiple" min 2 max 12, outputs "single" (`:207-218`); io_schema inputs `persona_output_list` → outputs `adjudication` (`:234-255`).
  - divergent_explorer: "expands the solution space … across persona outputs" (`divergent_explorer.chord:1-3`); inputs multiple 2–12, outputs multiple 2–7 (`:203-214`).
  - mediator: "identifies, maps, and softens contradictions between persona outputs" (`mediator.chord:1-3`); inputs multiple 2–12, outputs single (`:204-215`).
  - outcome_reviewer: "assesses persona outputs for quality … producing a pruned and ranked output list" (`outcome_reviewer.chord:1-3`); inputs multiple 2–12, outputs multiple 1–12 (`:204-215`).
  - synthesiser: "integrates multiple persona outputs into a single coherent, unified argument" (`synthesiser.chord:1-3`); inputs multiple 2–12, outputs single (`:205-216`).
- All five clusters declare `can_veto: "never"` in `interaction_rights` (arbiter `:89-95`; the other four at their respective `:91-95`/`:92-96` blocks), and arbiter additionally declares `consensus_behaviour` all-inert (`can_cast_vote: false, can_cast_dissent: false, vote_type: "none"`, `vote_weight_rules {}`, `threshold_rules {}`, `:116-123`) and `aggregation_modes { default: "none", allowed: ["none"] }` (`:125-128`).
- **Personas** carry the same cognitive vocabulary individually (e.g. adversarial_critic declares `composability` `:33-37`, `weights` base `:38-42`, `epistemic_operations` `:75-79`, `consensus_behaviour` `can_cast_vote: false` `:90-94`, io_schema inputs type `persona_output` — singular — `:188-196`). Personas are single-actor constructs with cognitive self-description, not multi-actor.

**Topological reading:** the stdlib's entire multi-actor story is *contracts over persona-output lists*. No stdlib artefact composes multiple live actors into one deliberation; each cluster is one actor with a multi-input input contract. The multi-actor machinery exists only upstream (many personas producing outputs) and downstream (one consuming actor).

### F2.4 Arbiter io_schema (authored adjudication contract)

`arbiter.chord:207-255` (verified full read): inputs `{ type: "persona_output_list", multiplicity: "multiple", required_fields: ["argument"], optional_fields: ["confidence", "source_persona", "quality_score"] }` (`:235-241`); outputs `{ type: "adjudication", multiplicity: "single", fields: { winning_argument, rationale, dissenting_arguments, decision_metadata } }` (`:243-253`). `behaviour_modes.adjudication_mode` triggers on `multi_input ≥ 2` (`:154-175`); `authority_model` default `"adjudication"` modes `["adjudication", "pass_through"]` (`:149-152`); signals `emits: ["adjudication_started", "candidate_evaluated", "decision_finalised"]`, `listens_to: []` (`:178-181`); memory scope `"cluster"`, retention `"ephemeral"`, fields decision_matrix/candidate_scores/adjudication_notes (`:195-204`).

## F3. Per-surface topology table

Three columns distinguish where each surface is REAL: **Language** (what the chord language/IR validates and authors), **Runtime-executed** (chorais/chorais production executors), **Cognition-engine-executed** (cognition/ facade + orchestrator). Classification legend: `multi-actor-only` (meaningless without ≥2 actors), `multi-actor-primary` (designed around multiple actors; survivable degenerate forms), `single-agent-compatible` (fully meaningful for one actor), `prompt-layer-only` (exists only as prompt/decorative text or inert metadata).

| Surface | Language capability (anchors) | Runtime-executed reality (anchors) | Cognition-engine-executed reality (anchors) | Classification |
|---------|------------------------------|-----------------------------------|--------------------------------------------|----------------|
| **personas** | Single-actor construct; 7 canonical surfaces (`chord/ir/types.py:476-486`); cognitive self-description authored (weights/epistemic/consensus fields legal for major profiles, `validator.py:174-196`) | **Executed as single agents**: `PersonaExecutor.execute` one persona per call (`persona_executor.py:108-113`); scena/assembly nodes synthesize bare PersonaIR `cognition={}` (`scena_executor.py:733-745`; `assembly_executor.py:456-462`) | Stage 5 fabricates result: `output_payload = {persona_id, prompt, input_payload}`, confidence 0.5, dissent False, score None (`orchestrator.py:200-204`, `:230-237`) — persona "execution" is prompt construction | **single-agent-compatible** (language single-actor; both executors treat persona = one agent; engine never generates for it) |
| **clusters** | Membership refs via `personas` field / `UseIR` (`cluster_executor.py:126-158` consumption side; `types.py:264-268`); stdlib clusters are single actors with multi-input contracts (F2.3) | **Broadcast of N independent single-agents + first-success pick**: sorted sequential execution (`cluster_executor.py:65-66`), each persona a full PersonaExecutor run (`:70`), `_arbitrate` = first non-empty (`:233-244`, strategy `"first_success"` `:85`) | `execute_cluster_only` score-ranks candidates (`runtime.py:125-155`, sort `:134-141`) — but candidates are fabricated (score None→0.0), so ranking is deterministic-tie noise | **multi-actor-primary** in language intent; runtime reality = N parallel single-agents + selection (no interaction); engine reality = selection over synthetic results |
| **consensus** | `consensus_behaviour` field validated (`validator.py:186`, `:209`); stdlib arbiter declares it all-inert (`arbiter.chord:116-123`: vote none, dissent none, veto never) | **Absent**: no consensus consumer in runtime; cluster arbitration is first-success (`cluster_executor.py:233-244`) | `ConsensusEngine` ranks by score/dissent/id, veto at dissent_ratio > 0.66 sets selected None (`consensus/engine.py:78-91`) — informational only, and scores are fabricated | **multi-actor-only** in intent; **no executor implements it** (engine's version operates on synthetic scores; runtime ignores it) |
| **weights** | `weights` blocks authored incl. `dynamic_rules` (`arbiter.chord:40-73`); legal for major profiles (`validator.py:181`) | **Absent**: no weights consumer in runtime cluster/persona execution | `WeightCompositionEngine._compose_weights` reads model-provided `raw_weights` + fixed ±0.1 biases for user_intent/cluster_type/risk_level (`weights/engine.py:120-147`); authored weights discarded at materialisation (D-M3-03: `chord_adapter.py:49`, `:125`, `:142` hardcode) | **prompt-layer-only** (engine composes numbers that feed prompts/metadata; authored semantics never reach any executor) |
| **epistemics** | `epistemic_operations` authored (`arbiter.chord:97-114`; adversarial personas `:75-79` etc.); legal for major profiles (`validator.py:185`) | **Absent**: no epistemic consumer in runtime | `propagate_uncertainty` = `1 − avg(confidence)` (`epistemic_ops/engine.py:94-108`) — all fabricated confidences are 0.5, so output is a constant; truth maintenance reads `payload["contradiction"]` which no engine code emits (`:137`) | **prompt-layer-only / inert** (engine metadata decoration over fabricated results; language-authored semantics unexecuted) |
| **hooks** | `HookIR` typed (`types.py:298-300`); hooks blocks authored (`arbiter.chord:183-193`) | **Real**: PersonaExecutor carries `_safety_hook` / `_memory_hook` (`persona_executor.py:100-101`); X.9 gate executed (`:328-352`, called `:335`) | Name-collector only: `executed.append(hook_name)` — hooks execute by NAME, no bodies (`hooks/runtime.py:140-151`) | **single-agent-compatible**; runtime executes real hooks; engine side is prompt-layer-only |
| **signals** | `SignalIR` typed (`types.py:304-306`); signals blocks authored (`arbiter.chord:178-181`, `listens_to: []`) | **Absent as pub/sub** (no signal bus in runtime execution paths) | Validating-only dispatcher: type-checks and stores `_last_signal`; no listeners, no routing (`signals/__init__.py:24-46`) | **prompt-layer-only** (declared vocabulary; no executor routes signals) |
| **memory** | `memory` blocks authored (scope/retention/fields, `arbiter.chord:195-204`) | **Real**: MemoryRuntime retrieve/write/scoring (`execution/memory/runtime.py:89-99`, retrieve `:169`, write `:226`, scoring `:635`); MemoryBackendProtocol (`runtime/memory_adapter.py:37-51`); scena call sites (`scena_executor.py:825-835`, `:871-881`) | Ephemeral snapshot builder: allocates state fields as None/default, retention "ephemeral", writes to nothing (`memory/manager.py:119-147`) | **single-agent-compatible**; runtime reality is a live memory subsystem; engine reality is inert scaffolding |
| **arbiters** | Full authored adjudication semantics: io_schema persona_output_list→adjudication (`arbiter.chord:207-255`), adjudication_mode multi_input≥2 (`:154-176`), authority_model adjudication (`:149-152`) | **First-success selection, not adjudication** (`cluster_executor.py:233-244`); no arbiter persona is invoked in any runtime path | `GovernanceAuthorityArbiter` = policy filter (execution_allowed check `:75-80`, forbidden_fields `:82-96`, redaction + required rights `:98-129`) — filters payloads, never selects among candidates; `evaluate_persona_output` implemented but never called (grep: only facade calls `evaluate_final_output`, `engine/runtime.py:85`, `:148`) | **multi-actor-primary** in language; **no executor implements authored adjudication** (runtime picks first; engine filters; four ranking conventions coexist, D-M3-09) |
| **governance** | `governance_boundaries` / `interaction_rights` / `authority_model` authored (`arbiter.chord:82-95`, `:149-152`); legal for major profiles (`validator.py:183`, `:190`) | **Real and primary**: GovernanceEvaluator X.8.2.C (`execution/evaluators/governance.py:94-95`); pipeline (`evaluators/pipeline.py:32-40`); GovernorRegistry (`governor/registry.py:21-31`); precedence engine (`execution/precedence_engine.py:25-32`) | Thin policy filter only (see arbiters row; `governance/arbiter.py:98-129`) | **single-agent-compatible / runtime-executed** (governance is real in the runtime; the engine's version is a payload filter) |

**Table-level reading:** of the 10 surfaces, only **memory**, **hooks**, **governance** (and personas-as-single-agents) are executed for real in the runtime. The cognition engine executes none of the multi-actor semantics for real — its consensus/weights/epistemic/signals machinery operates exclusively over fabricated Stage-5 payloads. Every surface that requires ≥2 interacting actors (consensus, adjudication-by-weights, epistemic comparison) exists in the language and is inert in every executor.

## F4. What each interpretation explains and fails to explain

### F4.1 Interpretation A — "single-agent execution" (one agent executes at a time; multi-actor is orchestration over independent single agents)

**Explains:**

- PersonaExecutor executes exactly one persona per call (`persona_executor.py:108-113`); the only two construction sites (`execution_engine.py:73-74`, `scena_executor.py:154-158`).
- The only live multi-actor construct is a broadcast of independent single-agent runs + first-success pick — no inter-actor interaction, each persona sees the same input (`cluster_executor.py:54-70`, `:233-244`).
- Scena/assembly persona nodes are synthesized single agents with `cognition={}` (`scena_executor.py:733-745`; `assembly_executor.py:456-462`); resolved cluster members are re-synthesized `cognition={}` too (`cluster_executor.py:150-156`).
- Stdlib "clusters" are single actors with multi-input contracts (F2.3: 5/5 declare multi-input io, none declares a personas list; all `can_veto: "never"`; arbiter consensus all-inert `arbiter.chord:116-128`).
- Cognition CLI: multi-persona resolution collapses to one selected persona and one LLM call (`cognition/cli/main.py:131-141`).
- Zero runtime attachment to cognition (facts bank: `persona_executor.py:729` reads IR cognition field only; `scena_executor.py:736-745` synthesizes cognition={}).
- Governance, memory, hooks are real and are all single-agent-scoped runtime subsystems (F3 table).

**Fails to explain:**

- Why the language surface carries and validates an extensive multi-actor vocabulary (21 cognitive/multi-actor fields, `validator.py:174-219`) and why the flagship authored artefact is an arbiter consuming `persona_output_list` with multi_input≥2 triggers (`arbiter.chord:154-176`, `:234-255`).
- Why the cognition engine ships consensus/weights/epistemic/metadata subsystems and cluster-ranked selection (`engine/runtime.py:54-63`, `:125-155`) if single-agent is the target topology.
- Why the cognition CLI defaults to **two** personas + an arbiter cluster (`cognition/cli/main.py:40-48`).
- Why simulation models dissent ratios and flags over scored candidate sets (`cluster_simulator.py:25-33`).

### F4.2 Interpretation B — "multi-actor cognition" (a genuine multi-actor cognitive system)

**Explains:**

- The authored language vocabulary and stdlib arbiter semantics (F2.2, F2.4).
- The engine's subsystem set and 12-stage orchestrator (`engine/runtime.py:54-63`; `orchestrator.py:35-50` docstring, calls `:105-117`).
- The cognition CLI's multi-persona + arbiter default (`cognition/cli/main.py:40-48`, `:110-128`).
- Simulation's ranked-candidate/dissent modelling (`cluster_simulator.py:14-56`) and persona scoring over provider outputs (`persona_scoring.py:34-57`).
- The verification runner exercising cluster execution twice for hash equality (`verification/runner.py:76-86`).

**Fails to explain:**

- Stage 5 fabricates persona results — output IS `{persona_id, prompt, input_payload}`, confidence hardcoded 0.5, dissent False, score None, **no LLM anywhere in the engine loop** (`orchestrator.py:200-204`, `:230-237`).
- Consensus ranks fabricated scores; veto is informational (`consensus/engine.py:78-91` — with all-fabricated equal confidences, ranking degenerates to persona_id order).
- Epistemic truth-maintenance reads `contradiction`, a key no engine code emits (`epistemic_ops/engine.py:137`; fabricated payloads `orchestrator.py:200-204` cannot carry it).
- Hooks execute by name only (`hooks/runtime.py:140-151`); signals validate-and-store with no listeners (`signals/__init__.py:33-46`); memory writes nothing (`memory/manager.py:119-147`).
- Zero production attachment: the live runtime never routes through the engine (facts bank, zero-import verification M.3.1).
- The authored multi-actor semantics are self-limiting: every stdlib actor declares `can_veto: "never"`, arbiter consensus all-inert, aggregation "none" (F2.3).

### F4.3 Interpretation C — "prompt generation" (cognition machinery = prompt materialisation + decoration)

**Explains:**

- Materialisation terminates at prompts (`registry/resolve.py:277-286` → `chord_adapter.py` Path A `:40-76` / Path B `:115-128`; D-M3-03 hardcodes).
- The engine's persona "output" is literally a prompt (`orchestrator.py:200-204`); `execute_persona_only` wraps a single persona in a pseudo-cluster and returns a synthetic result (`engine/runtime.py:98-123`).
- The prompt builder embeds cognition+config inside the persona block (`prompt_builder/persona.py:75-80`) and effective_weights/behaviour_state/memory_snapshot as decoration (`:72-74`, `:90-98`) — 10 keys, none of them the user query (`:59-100`).
- All provider clients render the prompt dict via `render_text_prompt` (`provider/render.py:7-32`); the renderer reads a `query` key the builder never emits (`:9` vs `persona.py:59-100`) → the USER section is always empty; the user query reaches the model only inside the SYSTEM JSON (`context.input_payload`, `persona.py:84`).
- The cognition UI's cluster view is a model listing + **dry-run prompt preview** (`cognition/ui/cluster_viewer.py:101-110`, `:142-144`).

**Fails to explain:**

- The selection/ranking machinery (`execute_cluster_only` score-ranked selection `engine/runtime.py:125-155`; consensus veto ratio `consensus/engine.py:78-91`; simulation dissent policy `cluster_simulator.py:14-33`) is decision logic, not prompt text.
- Enforcement semantics: `GovernanceViolation` / `AuthorityViolation` raised on rights/forbidden-fields (`governance/arbiter.py:75-96`, `:126-128`) — execution gate behaviour, not prompt content.
- The trace hash-chain and determinism verification (`trace/engine.py:74-108`; `verification/runner.py:76-86`) imply an execution pipeline with replay semantics, not a one-shot prompt generator.
- The CLI performs a real provider call and post-processes output (truncation detection, `cognition/cli/main.py:140-161`).

### F4.4 Interpretation D — "cognitive actor execution" (cognition = a runtime that executes cognitive actors)

**Explains:**

- The recorded blueprint's self-description — "CCE is the runtime execution layer" (`docs/design/chorais/persona-cognition-engine.md:8`); orchestrator stage structure; contract types (`PersonaModel`/`ClusterModel`/`ExecutionContext` used throughout cognition/).

**Fails to explain (decisively):**

- Engine "execution" of a persona = prompt construction + fabricated result, no provider invocation in the loop (`orchestrator.py:200-204`, `:230-237`).
- Production never attaches: zero runtime imports; live persona execution lives entirely in `chorais/chorais/runtime` (facts bank). The engine executes cognitive actors **nowhere** except simulation's `score_persona` (`persona_scoring.py:34-57`), which is tooling, not the engine.
- Every substrate the blueprint assigns to execution (consensus, epistemic, memory, hooks, signals) is inert or decorative when driven by the engine (F4.2).

## F5. Simulation / verification / UI topology evidence

### F5.1 Simulation: the only place personas generate for real — via providers, outside the engine

- `cognition/simulation/cluster_simulator.py:9-57` — `simulate_cluster_decision` is pure selection arithmetic over **supplied** `persona_scores`: sorted by `(-score, len(flags), persona_id)` (`:14-21`); `selection_policy: "highest_score_lowest_flag_count"` (`:32-33`); `consensus_winner` = `ranked[0]` (`:23`, `:47-48`); dissent_ratio counts low-score/flagged candidates (`:25-27`). This is the fourth ranking convention (D-M3-09). It simulates the *decision*, not the actors.
- `cognition/simulation/persona_scoring.py:34-57` — `score_persona` **does** generate for real: builds a persona prompt via the same `PersonaPromptBuilder` (`:25-31`), calls `provider.generate(prompt)` (`:43`), then evaluates the raw output into `{score, flags, evaluation_metadata}` (`:49-56`). This is the second of only two provider-call sites in cognition/ (with `cognition/cli/main.py:141`). **Multi-actor generation exists in the repository only here — in simulation tooling, one provider call per persona, scored individually.**

### F5.2 Verification: determinism over the engine, not actor semantics

`cognition/verification/runner.py:76-86` — `_collect_trace_hashes` constructs **two identical** `CognitionEngineRuntime` instances, builds the same models twice, executes both, and compares trace hashes (`:84-86`). Verification validates deterministic replay of the engine pipeline — it exercises no provider, no inter-actor interaction, and no runtime. Suites are pytest collections `tests/verification/test_golden_*.py`, `test_dark_*`, `test_fastlane_*` (`:89-95`).

### F5.3 Cognition UI: renders models and dry-run prompts, not live topology

`cognition/ui/` (files: `cli.py`, `cluster_viewer.py`, `persona_viewer.py`, `trace_timeline.py`, `tui.py`). `cluster_viewer.render_cluster_view` renders cluster_id/version/persona_count, config tree, persona_ids tree, weights tree, metadata, and a **"Cluster Prompt Preview (dry-run)"** via `ClusterPromptBuilder` (`cognition/ui/cluster_viewer.py:113-146`, dry-run `:101-110`, `:142-144`). The UI adapter hardcodes `cognition: {"mode": "ui"}` and `weights: {"base": 1.0}` (`:56-59`) — the same hardcode-at-materialisation pattern as D-M3-03. Documented as terminal visualisation with a "Visual inspection dry run" default query (`docs/cli/cognition-ui/index.md:1-33`, examples `:39-59`). No arbiter flow, consensus view, or live execution view exists.

### F5.4 presence/ webui: zero cognition topology; "cluster" means distributed mesh

Grep for `cognition|Cognition` over `presence/**`: **zero matches**. The webui's only "cluster" concept is a **distributed runtime mesh**: `ClusterPresenceData {mesh_id, cluster_size, nodes}` (`presence/src/lib/api/presence.ts:13-19`, `getClusterPresence` `:64-74`) and `ClusterLiveClient` streaming `node_joined / node_left / node_failed / partition_detected / topology_changed` events (`presence/src/lib/live/cluster_ws.ts:1-8`, `:28-32`, `:136-143`). No persona, arbiter, or cognitive-actor surface exists in the webui.

**Terminology hazard (for ADR-M3):** "cluster" names three unrelated things in this repository — (1) chord-language cluster (persona-group cognition block), (2) runtime `ClusterIR` broadcast group, (3) presence/mesh distributed node cluster. Only (1) and (2) are cognitive topology; (3) is infrastructure topology.

## F6. Which interpretation explains more with fewer exceptions

**Evidence summary (verdict INPUT for ADR-M3; not a ruling).**

Counting the evidence gathered in F1–F5:

| Interpretation | Explains (count) | Requires exceptions / special pleading | Decisive counter-evidence |
|----------------|------------------|----------------------------------------|---------------------------|
| A — single-agent execution | 7 clusters of evidence (F4.1) — every live production path | 5 (the language's multi-actor vocabulary and the engine's multi-actor subsystems remain unexplained-by-intent) | none contradicting live behaviour; counter-evidence is *authored intent*, not executed behaviour |
| B — multi-actor cognition | 5 (F4.2) — language, engine structure, tooling | 7 (F4.2 fail list) — every engine subsystem inert or operating on fabricated data; zero production attachment | Stage-5 fabrication (`orchestrator.py:200-204`, `:230-237`) |
| C — prompt generation | 6 (F4.3) — materialisation, engine output shape, prompt builder, renderer, UI | 4 (selection logic, enforcement exceptions, trace/determinism, real CLI provider call) | none contradicting the engine-as-materialiser reading; the counter-evidence is adjacent machinery, not the prompt path itself |
| D — cognitive actor execution | 1 (blueprint self-description) | 3 decisive (fabrication; zero attachment; inert substrates) | `orchestrator.py:200-204`; zero-import runtime; F4.2 fail list |

Joint reading across the two axes of this workstream:

1. **Single-agent vs multi-actor:** every *executed* path in the repository is single-agent at the provider boundary — one persona, one provider request (runtime: `persona_executor.py:108-113` + `cluster_executor.py:65-70` independent broadcasts; cognition CLI: one selected persona, one call `cognition/cli/main.py:139-141`). Multi-actor appears as (a) *authored language intent* (validator vocabulary, arbiter contracts), (b) *orchestration over independent single agents* (broadcast+pick), or (c) *selection arithmetic over candidate sets* (engine/consensus/simulation). No executed path implements inter-actor interaction: no shared deliberation state, no real votes (all stdlib veto "never"), no signals routed, no engine-internal LLM. The engine's multi-actor subsystems consume fabricated data — they model multi-actor cognition without performing it.
2. **Prompt generation vs cognitive actor execution:** the surviving cognition machinery is materially a prompt materialisation and selection layer. Its persona "output" is a prompt (`orchestrator.py:200-204`); its materialisation pipeline terminates at prompts (D-M3-03); its UI previews prompts (`cluster_viewer.py:142-144`); its single live provider call sends one persona's prompt (`cognition/cli/main.py:139-141`). Genuine actor execution — provider invocation, memory injection, safety gates, governance enforcement — lives in the `chorais/chorais` runtime (F3 table). The exception set for the prompt-generation reading (selection/enforcement/trace machinery) is smaller and more coherent than the exception set for the actor-execution reading.
3. **Residual tension for ADR-M3:** the language and stdlib author a multi-actor cognition system that no executor performs; the runtime executes single-agent cognition the language barely models beyond `personas` membership lists; the engine models multi-actor cognition without executing it. HL's clause "Chorais orchestrates / specialised engines execute / cognition materialises and executes cognitive actors" is *supported* for the materialisation half and *contradicted* for the engine-executes half by `orchestrator.py:200-204` — unless "executes cognitive actors" is read as "materialises and selects cognitive actors", which is exactly the interpretive choice ADR-M3 must make. This report records the evidence for both readings without ranking them.

## UNKNOWN register

| # | Unknown | Why it matters | What would resolve it |
|---|---------|----------------|------------------------|
| U-F-1 | Whether any deployed/user-facing path invokes `cognition.cli` or `cognition-ui` in production (pyproject entry exists but packages.find omits `cognition*` — MP-5; verified facts bank `pyproject.toml:30-34` not re-read this session) | Determines whether the engine's only provider-call path is reachable in production | Tech lead's deployment inventory; M.3.2 CLI-alignment deliverable (`m3-cognition-cli-alignment.md`) |
| U-F-2 | Whether `score_persona`/`score_personas_batch` are invoked by any committed entrypoint (verified the functions, not their callers) | If simulation scoring is unreachable, multi-actor generation has zero executed instances anywhere | Caller grep across `tests/` + CLI wiring — out of read-only scope for this pass (no test runs permitted) |
| U-F-3 | Whether the loose `standard_library/personas/*.chord.txt` stubs are loadable by the stdlib loader (only `.chord` dirs observed loading via registry paths) | Affects the stdlib inventory count (16 vs 22 personas) | Read `chord/stdlib/loader.py` glob/extensions handling |
| U-F-4 | Whether runtime event routes (`EventRouteIR`, `error_routes`) implement a real pub/sub that could carry authored `signals` | Signals classified prompt-layer-only based on cognition-side evidence; runtime signal/event dispatch not exhaustively traced this session | Trace `EventRouteIR` consumers in `chorais/chorais/runtime/` and `execution/` |
| U-F-5 | Whether `cluster_ir.name/version` cluster nodes (scena `:746-756`, assembly `:475-481`) resolve stdlib cluster definitions (including their `personas` fields) upstream of ClusterExecutor, or whether `personas` must come from context bindings | Determines whether authored stdlib clusters can ever broadcast >1 persona in the runtime; the bare ClusterIR carries no persona refs, so `_extract_persona_refs` finds none unless hydration fills `personas` into fields | Read the hydration/lowering path that builds scena node payloads (`hydration.py` persona/cluster handling) |
| U-F-6 | Whether the renderer's empty USER section (`render.py:9` vs `persona.py:59-100`) is a recognised defect or accepted design (query travels in SYSTEM JSON) | Affects whether "prompt generation" is complete-or-broken; no intent inference made per briefing | Tech lead ruling or conversation_history search for renderer-gap discussion |
| U-F-7 | Presence webui backend: whether any server component (outside `presence/src`) exposes cognition/cluster cognitive topology | Webui client code shows mesh-only, but server-side route inventory not enumerated | Enumerate presence server routes + sutarti server endpoints |

---

## Source note

All anchors in this report were verified by direct file reads during this session (2026-09-29) except where explicitly attributed to the M.3.0–M.3.1a facts bank (facts-bank attributions: D-M3-03, D-M3-09, MP-5, MP-6, AF-1/AF-6, zero-runtime-attachment set, materialisation chain `resolve.py:277-286` → `chord_adapter.py`). Spot-verification performed this session on facts-bank anchors: `cluster_executor.py` (full read), `scena_executor.py` persona/cluster nodes, `assembly_executor.py:456-481`, `engine/runtime.py:36-160`, `consensus/engine.py:70-95`, `weights/engine.py:115-147`, `epistemic_ops/engine.py:90-140`, `hooks/runtime.py:140-160`, `signals/__init__.py:1-49`, `memory/manager.py:115-147`, `governance/arbiter.py:1-129`, `evaluators/governance.py:85-100`, `arbiter.chord:1-255`, `validator.py:160-262`.