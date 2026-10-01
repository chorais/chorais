# Batch M / M.3.1a — Cognition Lineage Resolution (Blueprint vs Runtime)

| Field | Value |
|-------|-------|
| Tranche | HITL-3 / Batch M |
| Phase | M.3.1a — Cognition Lineage Resolution & Architectural Ratification (evidence) |
| Executor | Zed (GC) |
| Authority | Calum (figurativelycthulhu, tech lead) |
| Status | ADJUDICATION EVIDENCE COMPLETE — READ-ONLY — **M-S7 PAUSE** |
| Mutations performed | **None** |
| Date | 2026-09-29 |
| Companion deliverables | `m3-arbitration-lineage.md`, `m3-cognition-cli-reassessment.md`, `m3-experimental-substrate-classification.md`, `m3-superseding-decision-draft.md` |

**Purpose.** Resolve (as evidence, not verdict) the conflict between the recorded Cognition Engine blueprint and the de facto runtime architecture, and provide the evidence base for ADR-M3. Neither lineage is assumed correct; reconstruction begins from architectural intent, implementation history, and survivability — not from code ownership.

- **Recorded Blueprint:** Chord → Cognition Engine → Execution (the engine executes personas/clusters, invokes providers, finalises governance).
- **De Facto Architecture:** Chord → Cognition Materialisation → Chorais Runtime → Execution.

---

## 1. Dating Provenance (read first)

All chronology claims below are bounded by the repository's history model:

- Git history is snapshot-compressed: **38 commits total**; root `76a09be` (2026-05-31, README only); **`01e6b23` "Initial Chorais Beta" (2026-05-31)** absorbs all pre-2026-05-31 work; later commits are sparse (`6940f6f` 2026-08-27 "Sutarti server setup for v1.0" on `execution/hub.py`; `3db5c36` 2026-09-16 bulk-adds `cognition/`; `d4f9a67` 2026-09-22 commits the rc-reconciliation audits).
- Git dates are therefore **first-appearance bounds, not authoring dates**. The authoritative pre-September-2026 chronology is the internally dated `conversation_history/` logs (filename dates + `Date:` headers).
- **Master audit caveat.** `docs/audit/chorais -v1-master-audit.md` (git 2026-09-16; internally undated; month-year headers only, "March 2026 → July 2026" at `:296`) narrates: *"Two parallel lineages emerged: CEIT series — cognition engine architecture; X-series — runtime platform implementation"* (`:337-340`) and claims CEIT-0.x genesis in March 2026 (`:640-657`). No contemporaneous artefact corroborates March–April CEIT work: the earliest `conversation_history` file is 2026-03-27 and nothing mentions cognition-engine work before **2026-06-04**. The master audit is treated as a later-written reconstruction; its two-lineage observation is quoted as evidence that the split was later *recognised*, not that it was then *decided*.

---

## 2. Workstream A — Blueprint Responsibility Map

Sources: `docs/design/chorais/persona-cognition-engine.md` (PCE), `cognition-engine-api.md` (API), `cognition-engine-folder-structure.md` (FS), `cognition-engine-mvp-plan.md` (MVP), `cognition-engine-integration.md` (INT), `docs/cognition-engine-architecture.md` (ARCH), `docs/cognition-engine-runtime.md` (RT-DOC), `docs/design/cognition/*.md` contracts, `docs/design/chorais/persona-cluster-runtime-mapping.md` (MAP).

| # | Responsibility | Documented blueprint owner | Stage/section | Anchor(s) | Notes |
|---|----------------|----------------------------|---------------|-----------|-------|
| 1 | Persona Execution | **CCE itself** — Stage 2 inside the engine; exposed via `CognitionEngineRuntime.execute` / `execute_persona_only` | Stage 2; `engine/` | PCE `:8` "CCE is the runtime execution layer"; `:406-418`; API `:117-161`; FS `:27-31` | Stage 2 step 8 (`:415`): "Build prompt and invoke LLM/provider adapter" — prompt build **and provider call** both inside the engine |
| 2 | Cluster Execution | **CCE** — Stage 4; `execute_cluster_only` | Stage 4; `cluster/` | PCE `:425-434` (step 5 `:431` "Build cluster prompt and execute cluster reasoning model"); API `:117-161`; FS `:52-53` | FS: cluster/ "Must not own: persona prompt generation, provider invocation adapters" |
| 3 | Consensus | **CCE Consensus Engine** (subsystem 7) via Stage 3 "Persona Consensus" | Stage 3; subsystem 7 | PCE `:11`, `:214-232`, `:420-423`; FS `:97-105` | MAP assigns signature multipliers, vote weighting/thresholds, cluster vote-disablement to Consensus Engine (MAP `:28`, `:35-36`, `:69-70`, `:96`) |
| 4 | Arbitration | **CCE Governance & Authority Arbiter** (subsystem 6) via Stage 5 arbiter path — authority adjudication, not candidate selection | Stage 5; subsystem 6 | PCE `:195-212`, `:436-439` "Route unresolved conflicts to arbiter path"; FS `:107-115` | Literal "arbitration" as a candidate-selection strategy is absent from the blueprint; candidate selection is Consensus ranking (Stage 3). No "first-success" semantics anywhere in the blueprint |
| 5 | Governance | **CCE subsystem 6** + Stage 5 Governance Finalisation | Stage 5; subsystem 6 | PCE `:15`, `:195-212`, `:436-439`; FS `:107-115`; MAP `:32-33`, `:39` | Explicit exclusion: ELEC scope OUT "X.8+ governance system (governance-level policy)" (`execution-layer-enforcement-contract.md:30-34`) |
| 6 | Memory | **CCE Ephemeral Memory Manager** (subsystem 10); cleanup at Stage 6 | Subsystem 10; Stage 6 | PCE `:14`, `:274-292` ("ephemeral in-memory storage only" `:291`), `:441-444`; FS `:77-85` | MVP scoped to in-memory only |
| 7 | Provider Invocation | **INSIDE cognition (the engine)** — Stage 2 step 8 / Stage 4 step 5; repo-root doc names `cognition/provider/base.py` | Stage 2/4; ELEC Gate 5 | PCE `:415`, `:431`, `:348` (subsystem 13 "LLM provider adapter"); `cognitive-execution-contract.md:42-45` (engine invokes provider, captures latency/tokens/model); `execution-layer-enforcement-contract.md:106-112`, `:297-298`; ARCH `:20`; RT-DOC `:16-21` | Blueprint-internal gaps — see §2.3 |
| 8 | Runtime Coordination | **Sutarti invokes CCE** as reasoning runtime component; `CognitionEngineRuntime` orchestrates Stage 0–6 | Cross-stage | INT `:11-12`; PCE `:18` "CCE consumes model contracts derived from .chord assets and emits execution envelopes", `:448-454`, `:477-487`; FS `:27-31`; MVP `:8-23`, `:37-62` | Sutarti adapters live **outside** `cognition/` (FS `:181-183`); CIET-2.10.4 defines Sutarti as wrapper over the runtime path (`CIET-2.10.4-technical-blueprint.md:18-28`) |

### 2.2 Explicit blueprint exclusions

| Excluded from | Exclusion | Anchor |
|---------------|-----------|--------|
| ELEC contract scope | Provider implementations (provider-specific details); X.8+ governance policy | `execution-layer-enforcement-contract.md:30-34` |
| `cluster/` | Persona prompt generation; provider invocation adapters | `cognition-engine-folder-structure.md:52-53` |
| `prompt_builder/` | Provider SDK invocation | FS `:117-123` |
| `cognition/` | Sutarti integration adapters | FS `:181-183` |

### 2.3 Blueprint-internal gaps around provider invocation

1. The API surface exposes **no provider-adapter class** — `PersonaPromptBuilder` only returns a prompt dict (API `:291-302`).
2. FS forbids `prompt_builder/` and `cluster/` from owning provider invocation **without naming an owner** (implicit: `persona/` `executor.py`, FS `:37-45`).
3. MAP's "authoritative" field map contains **no provider subsystem** (MAP `:3-5`, `:21-43`) and states: "CCE is not yet implemented. This mapping is authoritative for implementation." (MAP `:3-5`).

---

## 3. Workstream B — Runtime Responsibility Map

Sources: `conversation_history/` (Branch-0 / CIET ledgers, date-named and internally dated) + live code. Anchor corrections applied: `_resolve_provider` `:625`, `_resolve_model` `:667`, X.9-gated block `:328-352` (gate call `:335`), `invoke_provider_backend` `:395-396`.

| # | Responsibility | First successful implementation | Current live anchors | Notes |
|---|----------------|--------------------------------|----------------------|-------|
| 1 | Persona Execution | **2026-03-29** — Branch-0 task-10 ticket 10.1 "Completed": `PersonaExecutor.execute(...)` runtime contract + provider abstraction via `ProviderRegistry` (`conversation_history/BRANCH-0_core-runtime/X0-initial-tasks/X.1-x2-ebnf-ir/2026-03-29-branch-0-task-10-execution-semantics-runtime-foundations.md:182-188`; original path `chord/runtime/persona_executor.py` at `:190`) | `chorais/chorais/runtime/persona_executor.py`: `execute()` `:108`; lifecycle pre-safety→memory→invoke→writeback `:114-161`; **executor builds its own prompt** `_to_provider_request` `:451-468`, `_inject_memory_into_prompt` `:503-528`; X.9 gate `:328-352` (`:335`); hub adapter `:379-381`; `invoke_provider_backend` `:395-396`; `_resolve_provider` `:625`; `_resolve_model` `:667`; memory hooks `:233-273`, `:290-304` | Does not consume cognition prompts anywhere |
| 2 | Cluster Execution | **2026-03-29** — ticket 10.2 "Completed": broadcast routing `:232`; "default arbitration semantics as first successful output in deterministic order" `:234`; `:253-255`; session log `:311-313` | `chorais/chorais/runtime/cluster_executor.py`: `ClusterExecutor` `:38-49`; broadcast `:50-60`; `"strategy": "first_success"` metadata `:84-90`; `_arbitrate` `:231-244` | Broadcast fan-out + first-success |
| 3 | Consensus | **Not implemented in runtime.** Explicitly deferred at creation: "Weighted/voting/scoring arbitration remains intentionally deferred to later Task 10+ tickets per baseline scope" (task-10 `:276-278`). No later first-success found | Absent. Selection is `_arbitrate` first-success (`cluster_executor.py:231-244`); no weighted/vote pipeline in `chorais/chorais/runtime/` | CIET-2.10.3 (2026-08-25) later ratified first-success as a runtime contract (`CIET-2.10.3-technical-blueprint.md:43-52`, dated `:15`) |
| 4 | Arbitration (runtime selection) | **2026-03-29** first-success (task-10 `:234`, `:253-255`, `:311-313`); result schema included `arbitration_metadata` and `ClusterArbitrationError` from the start (`:243-248`) | `cluster_executor.py:_arbitrate` `:231-244`; `"strategy": "first_success"` `:84-90`; engine event `engine.arbitration.selected` (`execution_engine.py:162-163`) | Runtime "arbitration" = deterministic first-success selection — a different semantic from the blueprint's authority-arbiter path |
| 5 | Governance (runtime) | First-documented runtime ratification **2026-08-25** — CIET-2.10.3 component table lists "X.9 enforcement" as a runtime contract (`:43-52`); earlier first-success UNKNOWN. X.5.8 runtime governance enforcement recorded 2026-04-10 (`2026-04-10-branch-0-task-x5-8-runtime-governance-session-log.md:1-6,12,31`) | X.9 gate `chorais/chorais/execution/x9_enforcement_runtime.py:36`, consumed `persona_executor.py:335`; hub canonical evaluator pipeline `execution/hub.py:845-852`; `GovernorRegistry` `chorais/governor/registry.py:21-31` | X.9 gates run inside the runtime's provider path, not in cognition |
| 6 | Memory | **2026-03-31** — `MemoryRegistry`, provider invocation runtime, `MemoryRuntime` "Implemented" (`.../X.3-x4-runtime-integration/2026-03-31-branch-0-task-x4-runtime-integration-session-log.md:282-296`, `:415-425`, `:1295-1308`); **2026-04-07** `MemoryAdapter` wired (`.../X.6-x8-runtime-integration/2026-04-07-branch-0-task-x5-4-runtime-execution-platform-session-log.md:199-214`); **2026-05-30** `MemoryInvocationEngine`, "Preserved … MemoryRuntime as canonical memory execution path" (`.../X11-X13_misc/2026-05-30-branch-0-x11-session-log.md:328-338`) | `MemoryRegistry` `chorais/memory/registry.py:41-51`; `MemoryRuntime` hub-wired `chorais/memory/memory_runtime.py:89-99`; `MemoryBackendProtocol` `chorais/chorais/runtime/memory_adapter.py:37-51`; scena call sites `scena_executor.py:825-835`, `:871-881`; persona hooks `persona_executor.py:233-273`, `:290-304` | `memory://` URI grammar exists nowhere in code — only a Batch-M candidate proposal (`conversation_history/HITL-3/Batch-M/session-log.md:828-831`) |
| 7 | Provider Invocation | **2026-03-29** ProviderRegistry + backend adapter + mock stub (task-10 `:184`, `:144-145`); **2026-03-31** provider invocation runtime (X.4 `:415-425`); **2026-04-07** `DefaultProviderAdapter` (X.5.4 `:199-214`); **2026-05-30** `ProviderInvocationEngine` retry/fallback + "`runtime/provider_runtime.py` canonical provider execution path" (X.11 `:284-285`, `:328-338`) | Live chain: `PersonaExecutor._invoke_provider` (`persona_executor.py:379-381`, `:395-396`) → X.9 gate (`x9_enforcement_runtime.py:36`) → `RuntimeRegistryHub.get_provider` (`execution/hub.py:1770-1785`; categories `:143-153`, `:264-274`) → `ProviderAdapter` protocol (`providers/adapter.py:48-55`) → `invoke_provider_backend` (`provider/backend/interface.py:71-81`) → backends (openai/ollama/lmstudio/vllm/mock) | Entirely registry-hub-gated; runtime never imports `cognition/provider` |
| 8 | Runtime Coordination | **2026-04-07** runtime execution platform: `ExecutablePlanBuilder`, `StageExecutor`, `TransitionRouter`, `PredicateEvaluator`, `DefaultRuntimeLoop`, golden tests (X.5.4 `:199-214`, `:241-242`, `:265-273`); **2026-05-30** `ScenaExecutor` + invocation engines (X.11 `:284-285`); **2026-08-25** CIET-2.10.3 "first runtime-level execution of Chorais as a functional system" (`:15`, `:30-38`); **2026-08-27** hub commit | `ExecutionEngine` unified entrypoint `execution_engine.py:49-59`, wires persona/cluster/assembly/scena + `SutartiBridge` `:62-87`; `ScenaExecutor` `scena_executor.py:142-158`; `ProviderInvocationEngine` `scena_invocation.py:53-63`; `MemoryInvocationEngine` `:550-560`; `DefaultRuntimeLoop` `runtime_loop.py:156-166`; `RuntimeLoopV2` `runtime_loop_v2.py:101-111` (states `:21-28`); live CLI path `cli/exec_scena.py:16-20` + `cli/main.py:1141-1152` (`execute_scena_transport`) | `chorais run` default mode evaluates the chord file (`main.py:1042`); replay/golden mode hydrates `RuntimeScena`+`ExecutionEnvelope` with stub backends **without dispatching execution** (`runtime_cli.py:292-360`, stubs `:107-142`) |

---

## 4. Workstream C — Divergence Analysis

### 4.1 Timeline

| Date | Event | Evidence anchor | Classification |
|------|-------|-----------------|----------------|
| 2026-03-27 | Earliest `conversation_history` file; earliest `cognition` mention = IR **field** sense, not an engine | `.../X.1-x2-ebnf-ir/2026-03-27-ebnf-to-ir-audit.md:55-66` | — (baseline) |
| 2026-03-29 | **Runtime persona execution live** — `PersonaExecutor.execute(...)` contract, full lifecycle, hooks, cluster arbitration | task-10 log `:3`, `:182-185`, `:233-234`, `:435-436` | — (de facto lineage origin) |
| 2026-04-10 | Runtime governance enforcement live (X.5.8 admissibility/ceilings) | `2026-04-10-branch-0-task-x5-8-runtime-governance-session-log.md:1-6,12,31` | — (baseline) |
| 2026-05-31 | Git "Initial Chorais Beta" adds runtime personas, hook manager, governance defaults — **no `cognition/`** | git `01e6b23`,`053f10e`,`c4e091e` | — (baseline; git bound) |
| 2026-05-31 | Release doc assigns persona enforcement semantics to the **runtime** | `docs/personas/release-v1.0-path-b-runtime-implementer.md:4,22` | — (baseline-consistent declaration) |
| 2026-06-04 | **Earliest dated cognition implementation evidence** (provider/registry work; cognition CLI exists) — also the first `conversation_history` mention of cognition implementation work | `conversation_history/cognition.provider.ollama_vllm.jsonl:1-2`; `docs/audit/2026-06-04-chorais-registry-stdlib-deep-audit.md:96-109,138,179` | parallel |
| 2026-07-13 | CEIT-1.x "Cognition Engine Implementation" 9/14 tranches complete; CEIT-2.1–2.4 contracts locked | `docs/audit/CIET1.x-2.4-alignment-report.md:1-10,21-41,43-63`; `docs/governance/CIET1.x-2.4-ledger.json` | parallel |
| 2026-07-14 | **Earliest dated doc assigning persona & cluster execution to the engine** — "Cognition Engine — Persona & Cluster Execution (✅ 80% Complete)" | `docs/audit/github-copilot-delivery-progress.md:4` (date), `:322-330` | parallel |
| 2026-08-20 | CIET-2.9 system test flight passes 181 tests incl. "correct cognition engine binding" | `CIET-2.9.1-persona-cognition-runtime-pipeline.md:1-5,28`; `CIET-2.9-SUMMARY.md:4,24-29`; `CIET-2.9.13-documentation-completeness.md:6` (2026-08-20 13:35 UTC) | experimental |
| 2026-08-21/25 | CIET-2.10 engine locks; reconciliation lists `PersonaExecutor` + ECE as locked components | `CIET-2.10-reconciliation-suggestions.md:3,16`; `CIET-2.10.1.10-technical-blueprint.md:7`; `CIET-2.10.3-session-log.md:4` | parallel |
| 2026-08-27 | CCE architecture diagram committed (predates the blueprint doc set) | git `6940f6f`: `docs/design/chorais/diagrams/persona-cognition-engine.mmd` | parallel |
| 2026-09-16 | `cognition/` package bulk-added to git; orchestrator committed **already live** (417 lines, live stage bodies; 1 NotImplementedError hit = docstring text `:54`) | git `3db5c36`; `cognition/engine/orchestrator.py:39-56,104-117,127-417` | parallel |
| 2026-09-16 | **Blueprint set declares contradictory ownership**: "CCE is not yet implemented in runtime code" (`:4`) **and** "CCE is the runtime execution layer" (`:8`); Stage 2 = Persona Execution inside the engine; Sutarti invokes CCE | `persona-cognition-engine.md:3-8,406-407,562-568`; `cognition-engine-api.md:117-118`; `cognition-engine-integration.md:3-5,11-12`; `cognition-engine-folder-structure.md:4`; `cognition-engine-mvp-plan.md:4` | unfinished |
| 2026-09-17 | RC-reconciliation audit suite: "entirely stubbed (NotImplementedError)… NOT part of MVP release… frozen but deferred" — contradicted by same-week git (`3db5c36`) and CIET-2.9's 181 passing tests | `docs/audits/rc-reconciliation/ARCHITECTURAL_TRUTHS.md:159-177`; `COMPARISON_MATRIX.md:3-4,21,62,77`; suite dates `INDEX.md:3-5`, `EXECUTIVE_SUMMARY.md:3-5` | unfinished |
| 2026-09-22 | Audit suite git-committed | git `d4f9a67` | — (record) |
| 2026-09-25 | Batch-M inventory independently documents the dual reality (two `CognitionEngineRuntime`, two `PersonaModel`, stale "not yet implemented" in all 5 specs) | `HITL-3/Batch-M/m0-drafts/A-cognition-inventory.md:3,26,133,265` | — (record) |
| 2026-09-29 (current) | **Zero attachment confirmed**: runtime imports nothing from `cognition/`; only IR-field reads and empty `cognition={}` literals | `chorais/runtime/persona_executor.py:729`; `chorais/runtime/scena_persona_builder.py:199`; `chorais/runtime/assembly_executor.py:459,478`; `chorais/runtime/cluster_executor.py:153` | unfinished |

### 4.2 Answers to the four divergence questions

1. **Earliest evidence of divergence (fork point): 2026-07-14** — the earliest dated engine-assignment claim (`github-copilot-delivery-progress.md:4`, `:322-330`) postdates live runtime persona execution (2026-03-29, task-10 `:182-183`) by ~3.5 months. UNKNOWN whether engine-assignment claims existed earlier off-repo or in undated docs; the master audit's March-2026 CEIT-genesis narrative is uncorroborated (§1).
2. **First duplication event: evidential 2026-07-14** (the delivery audit describes the cognition orchestrator performing persona/cluster execution with hooks and governance — the same responsibilities the runtime had performed since 2026-03-29/04-10). First **git-visible** twin-code pairs: **2026-09-16** — governance (runtime 2026-04-10 / git 2026-05-31 vs `cognition/governance/arbiter.py`), hooks (`execution/hook_manager.py` git 2026-05-31 vs `cognition/hooks/runtime.py`), ranking (cluster arbitration 2026-03-29 vs `cognition/consensus/engine.py:38`), plus the intra-cognition twins (`PersonaModel` `engine/__init__.py:23-29` vs `contracts.py:19-30`; `CognitionEngineRuntime` `engine/__init__.py:455` stub vs `engine/runtime.py:36` facade) added in the same commit.
3. **First parallel implementation: window opened by 2026-06-04** (runtime personas ~10 weeks live) — `cognition.provider.ollama_vllm.jsonl:1-2`; continued through CEIT-1.x (2026-07-13), CIET-2.9 (2026-08-20), CIET-2.10 locks (2026-08-21/25). Git first appearance of `cognition/`: 2026-09-16, ~11 weeks after the earliest implementation evidence.
4. **First contradictory ownership declaration: 2026-09-16** — the blueprint set, committed the same day as the live orchestrator, asserts both "CCE is not yet implemented in runtime code" (`persona-cognition-engine.md:4`) and "CCE is the runtime execution layer" with Stage 2 Persona Execution inside the engine (`:8`, `:406-407`, `:565-566`) — contradicted by same-day git and by runtime execution records since 2026-03-29. Second instance 2026-09-17 (`ARCHITECTURAL_TRUTHS.md:159-177`, "entirely stubbed… NOT part of MVP"). Nothing earlier asserts ownership contradictorily; the 2026-07-14 "80% complete" claim is a duplication declaration, not a contradiction (no exclusivity asserted; cognition's off-git existence then UNKNOWN).

### 4.3 Classification legend

`superseded` = replaced by a later decision/implementation · `parallel` = coexisting with the other lineage · `unfinished` = started, never completed/attached · `experimental` = exercised in test flights only · `abandoned` = ceased without successor. No value judgments applied.

---

## 5. Reconciliation Observations (facts only)

1. **Provider invocation placement diverges.** Blueprint: LLM invocation inside cognition (PCE `:415`, `:431`; CEC `:42-45`; ELEC Gate 5 `:297-298`; ARCH `:20` names `cognition/provider/base.py`). Runtime: its own X.9-gated provider chain inside `PersonaExecutor` (`:328-352`, `:395-396`) — first successful 2026-03-29, predating the ELEC contract (ELEC dated 2026-07-13 DESIGN, `:3-6`).
2. **Cognition materialises prompts but never invokes a provider.** `_execute_personas` emits fabricated results (`orchestrator.py:177-243`, payload `:200-204`, confidence `0.5` `:230`); the builder states "This builder does NOT integrate with any LLM provider" (`prompt_builder/persona.py:18-33`); same for clusters (`orchestrator.py:322-376`).
3. **Cognition is attached to nothing.** Only importers are the dead host CLIs (`cli/cognition_commands.py:17,95,143`; `cli/cognition_integration.py:36,50`); the runtime never imports cognition; `ScenaExecutor._execute_node` synthesizes `PersonaIR(..., cognition={}, config={})` (`scena_executor.py:736-745`).
4. **Two parallel, unconnected provider stacks.** `cognition/provider/` is its own LLM stack (`base.py:17-29` `LLMClient` ABC; `dispatcher.py:33-68` env-driven; openai/azure/claude/gemini/vllm/ollama/local) bypassing all chorais registries, reachable only from the cognition CLI (`cli/main.py:8-14`, `_build_client` `:51-56`).
5. **Runtime "arbitration" ≠ blueprint "arbitration".** Runtime = deterministic first-success selection (`cluster_executor.py:233-244`), ratified as a runtime contract by CIET-2.10.3 (2026-08-25). Blueprint-side owner = Governance & Authority Arbiter (authority adjudication, Stage 5). See `m3-arbitration-lineage.md`.
6. **Consensus asymmetry.** Blueprint assigns consensus to cognition (PCE `:214-232`, `:420-423`). Cognition's `ConsensusEngine.aggregate` is implemented (`consensus/engine.py:89-107`; veto threshold 0.66 `:90`) despite a skeleton-claiming docstring (`:20-31`); never exercised by the runtime, which deferred weighted/voting arbitration at inception (task-10 `:276-278`).
7. **Memory: both sides built, only the runtime's is live.** Cognition `EphemeralMemoryManager` has real allocate/clear logic (`memory/manager.py:14-29`, stale skeleton docstring); runtime `MemoryRegistry`/`MemoryRuntime`/`MemoryInvocationEngine` live (row 6). Three coexisting memory paths including the unwired MESC integration (`memory_runtime_integration.py`).
8. **Docstring drift in `cognition/`.** ≥14 modules carry stale "no logic / NotImplementedError" docstrings over live bodies (`docs/design/cognition/state-of-the-union.md:392-402`). Docstrings are unreliable for implementation state.
9. **Responsibilities neither side implements (as blueprint-specified):** a Stage 0–6 engine executing real LLM calls attached to the runtime; persona-level weighted consensus live anywhere; `memory://` URI-addressed memory surfaces; `GovernanceAuthorityArbiter.evaluate_persona_output` (defined, never called — `governance/arbiter.py:28-51`).
10. **No component invokes CCE as reasoning runtime component** (`cognition-engine-integration.md:11-12` remains unfilled); CIET-2.10.4 defines Sutarti as a wrapper over the runtime path (`CIET-2.10.4-technical-blueprint.md:18-28`), and the live execution path is `ExecutionEngine`/`ScenaExecutor`.

---

## 6. Errata Against Earlier M.3 Records (for the designated documentation-truthing pass)

| ID | Erratum | Correction |
|----|---------|------------|
| E-M3.1a-1 | Orchestrator stage count cited as "13-stage" (m3-materialisation-analysis.md; session log §15.2) | **12 stages** (`orchestrator.py:40-50` docstring list; `:104-117` calls; `benchmark.py:83-97` wraps the same 12). "Stage 0 through Stage 6" is the API doc's grouping (`cognition-engine-api.md:117-118`) |
| E-M3.1a-2 | NATOS anchors cited as `cognition/natos_envelope.py` etc. | NATOS lives in the **runtime package**: `chorais/chorais/natos/natos_envelope.py`, `natos_envelope_v2.py`, `abyss.py`, `envelope_converters.py`, `payload_routing.py`. Cognition never imports natos |
| E-M3.1a-3 | Stale "skeleton" docstrings risk misreading implementation state | Live bodies exist under stale docstrings in ≥14 cognition modules (orchestrator, consensus, memory, metadata, io validator, hooks, governance arbiter). Read code, not docstrings |
| E-M3.1a-4 | `cognition/signals/` described as effectively empty | Contains `Signal` + `SignalDispatcher` (validating-only, `_last_signal`, no fan-out) — `cognition/signals/__init__.py:14-46` |

---

## 7. Companion Cross-References & M-S7

- Ownership per responsibility: `m3-ownership-map.md` (M.3.0) · arbitration detail: `m3-arbitration-lineage.md` · substrate state: `m3-experimental-substrate-classification.md` · CLI role: `m3-cognition-cli-reassessment.md` · decision space: `m3-superseding-decision-draft.md`.
- **M-S7 PAUSE.** No mutations performed. ADR-M3 ratification is requested from the tech lead; the decision space is prepared in `m3-superseding-decision-draft.md`.

*Prepared by Zed (GC) — read-only evidence; no grammar, IR, runtime, cognition, or contract surfaces modified.*