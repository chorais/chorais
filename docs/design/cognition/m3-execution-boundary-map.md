# Batch M / M.3.2 — Execution Boundary Map (WS B Ownership + WS E NATOS Boundary)

| Field | Value |
|-------|-------|
| Tranche | HITL-3 / Batch M |
| Phase | M.3.2 — Hybrid Lineage Feasibility & Execution-Boundary Validation |
| Executor | Zed (GC) |
| Authority | Calum (figurativelycthulhu, tech lead) |
| Status | EVIDENCE COMPLETE — READ-ONLY — **M-S7 PAUSE** |
| Mutations performed | **None** |
| Date | 2026-09-29 |
| Companion deliverables | `m3-hybrid-lineage-feasibility.md`, `m3-arbitration-capability-analysis.md`, `m3-cognition-cli-alignment.md`, `m3-cognitive-topology-report.md` |

**Purpose.** Consolidated from two evidence parts: **Part I** maps execution-boundary ownership for {Chord, Chorais, Cognition, Memory, Tools, Governance, NATOS} — owner, consumers, and who *actually executes* each responsibility today; **Part II** classifies "NATOS = transport" and "Cognition = payload" as supported / contradicted / unknown with no intent inference. Evidence only; no verdicts (ADR-M3 decides).

**Evidence provenance.** Anchors marked ◆ were directly re-verified during M.3.2; others inherit verification from the M.3.0–M.3.1a verified facts bank and are marked per part.

**Citation caution (from WS E).** Some M.3.0-era documents cite `cognition/natos_envelope.py` and similar paths (e.g. `m3-materialisation-analysis.md:121-124`); no such files exist — NATOS lives only under `chorais/chorais/natos/`. Runtime module paths: `scena_executor.py` and related modules live under `chorais/chorais/runtime/`, not `chorais/chorais/execution/` as some earlier facts-bank entries stated.

---

# Part I — WS B: Execution Boundary Ownership

## I.1 Ownership Matrix

Legend — Execution authority: **Chorais** = production runtime executes today; **Cognition** = cognition engine executes today (isolated surfaces only); **Chord** = language/lowering side; **None (unwired)** = implemented or contracted but no live execution path.

| Responsibility | Owner | Consumers | Execution authority (today) | Key anchors |
|----------------|-------|-----------|------------------------------|-------------|
| Workflow execution (scena/assembly/cluster/persona node execution) | **Chorais runtime** | CLI entry points; sutarti bridge | **Chorais** | `chorais/chorais/runtime/scena_executor.py:142-158`; `runtime/assembly_executor.py:92-97` ◆; `runtime/cluster_executor.py:38-49`; `execution/sync_engine.py:70-74` ◆; loops `runtime/runtime_loop.py:156-166`, `runtime/runtime_loop_v2.py:101-111` ◆ |
| Cognitive execution (engine loop, consensus, weights, epistemics) | **Cognition engine** (facade `cognition/engine/runtime.py:36-96`; orchestrator `cognition/engine/orchestrator.py:35`) | cognition CLI (`cognition/cli/main.py:100-171`); simulation tooling | **Cognition — isolated** (reachable only from cognition CLI/simulation; zero production runtime attachment) | ◆ orchestrator Stage 5 fabricates `orchestrator.py:200-204,:230-237`; attachment analysis in `m3-hybrid-lineage-feasibility.md` §4/A3 |
| Provider invocation | **Fragmented — two disjoint surfaces** | Persona/scena execution (runtime chain); cognition CLI + simulation (cognition chain) | **Both, disjointly**: Chorais executes workflow providers; Cognition executes cognitive-actor providers (CLI/simulation only) | Runtime: ◆ `chorais/chorais/runtime/persona_executor.py:328-352` (X.9-gated) → `execution/hub.py:1770-1785` → `runtime/providers/adapter.py:48-55` → `runtime/provider/backend/interface.py:71-81`. Cognition: `cognition/provider/base.py:17-29`, dispatcher `:33-68`; call sites ONLY `cognition/cli/main.py:141`, `cognition/simulation/persona_scoring.py:43` |
| Memory persistence | **Chorais** (runtime memory stack) | PersonaExecutor memory injection; scena memory nodes | **Chorais** | ◆ `chorais/chorais/memory/registry.py:41-51` (MemoryRegistry); `chorais/chorais/execution/memory/runtime.py:89-99,:169,:226` (MemoryRuntime); ◆ backends `chorais/chorais/memory/backends/in_memory.py:15-25` + sqlite/faiss; ◆ persona namespaces `chorais/chorais/memory/adapter.py:121-127`; scena write/read sites ◆ `runtime/scena_executor.py:823-885`. Cognition's own memory writes nothing (`cognition/memory/manager.py:119-147`; MESC unwired `:51-234`) |
| Execution flow (state machine, transitions, termination) | **Chorais** | CLI run/replay | **Chorais** | ◆ `runtime/runtime_loop_v2.py:20-28` (states PREPARED…SEALED/FAILED); DefaultRuntimeLoop `runtime_loop.py:156-166` |
| Arbitration | **Fragmented — four de-facto owners, no single owner** (full analysis: `m3-arbitration-capability-analysis.md`) | ClusterExecutor (runtime selection); X.8 precedence engine (escalation); cognition arbiter (enforcement, unwired); authored clusters (declaration only) | **Chorais** for selection (first-success); **None (unwired)** for cognition enforcement; **Chord** for authored declaration | ◆ `chorais/chorais/runtime/cluster_executor.py:233-244` (first-success); ◆ `chorais/chorais/execution/precedence_engine.py:25-32` (states incl. ESCALATE); `cognition/governance/arbiter.py:18-129,:28-51` (evaluate_persona_output never called); `standard_library/clusters/arbiter/1.0.0/arbiter.chord:149-152,:207-255` |
| Hydration (EffectiveIR → runtime surfaces) | **Chorais** (runtime hydration layer); Chord owns EffectiveIR construction | Envelope hydration; persona hydration | **Chorais** | ◆ `chorais/chorais/runtime/hydration.py:900-958` (`_hydrate_persona`); hydration layer files at `chorais/chorais/runtime/hydration.py`, `chorais/chorais/sdk/hydration.py`, `chorais/chorais/natos/hydration.py` ◆; Chord-side lowering `chord/effective_builder.py` (AF-2); production hydration drops authored persona cognition (MP-6: `chorais/chorais/cli/runtime_cli.py:318-320`, `hydration.py:900-958,:929-941`) |
| Envelope emission | **Fragmented — four families, no single owner** | CLI output; replay; scena execution | **Chorais** (runtime families); **Cognition** emits an untyped pseudo-envelope dict (isolated) | Runtime `ExecutionEnvelope`: ◆ `chorais/chorais/runtime/envelope.py:80-201` (hydrate_new `:385-389`, hydrate_replay `:484-488`); `ScenaExecutionEnvelope`: ◆ `chorais/chorais/scena/execution_envelope.py:813-817` (+ seal `:127-137`); NATOS `NatosEnvelope`: Part II §3 (CLI wrapper zero live callers); cognition pseudo-envelope plain dict: ◆ `cognition/execution_integration.py:247-275` (docstring claims NatosEnvelope wrapping that does not occur `:248`); contract-level name collision: EE-1.0 ◆ `docs/design/cognition/execution-envelope-contract.md:21-22,:57-87` |
| Namespace & persistence scoping | **Fragmented — persona namespaces + run_id, no execution namespace** | Memory backends; cognition CLI context; NATOS payload routing | **Chorais** (memory); **None** for execution-scoped persistence (concept absent) | ◆ `chorais/chorais/memory/adapter.py:121-127` (`persona:{id}:{scope}`); ◆ run_id-keyed memory ops `runtime/scena_executor.py:826-838`; ◆ zero `execution_id` in `chorais/chorais/memory/**` and `chorais/chorais/execution/memory/**`; `execution_id` exists only in audit (◆ `runtime/admissibility.py:290-300`) and cognition/CLI context (◆ `cognition/execution_integration.py:259`); NATOS namespace/abyss_ref: Part II §2, §7 |
| Determinism & replay sealing | **Chorais** | Replay mode; evaluator pipeline | **Chorais** | ◆ evaluator pipeline final phase REPLAY_SEALING (`chorais/chorais/execution/evaluators/pipeline.py:32-40,:54-60`); ◆ `ExecutionEnvelopeSeal` (`chorais/chorais/scena/execution_envelope.py:127-137`, X.8.1.N §7); ◆ determinism hashes on envelope (`runtime/envelope.py:106-113`); ◆ deterministic state incl. tool_invocation_counter (`runtime/determinism_contract.py:181-186,:222-229`); ◆ deterministic hydration layer (`runtime/envelope.py:304-314`). Cognition-side trace is hash-chained but isolated (`cognition/trace/engine.py:74-108`) |

## I.2 Explicit Boundary Answers (B1–B6)

**B1 — Who owns workflow execution?**
**Chorais.** The runtime owns the loops (`runtime_loop.py:156-166`, `runtime_loop_v2.py:101-111` ◆), executors (scena/cluster/assembly) and the deterministic assembly-graph engine family (◆ `execution/engine.py:29-39`, `execution/sync_engine.py:70-74`). No other surface advances a workflow. Supporting governance (evaluator pipeline, RGE admissibility) is likewise Chorais-owned.

**B2 — Who owns cognitive execution?**
**Cognition — but only on isolated surfaces.** The cognition facade/orchestrator (`cognition/engine/runtime.py:36-96`; `cognition/engine/orchestrator.py:35`) is the only cognitive-execution implementation, and it is reachable only from the cognition CLI (`cognition/cli/main.py:100-171`) and simulation tooling. Production Chorais never reaches it (zero attachment; `m3-hybrid-lineage-feasibility.md` §4/A3). Its engine loop does not invoke providers (◆ Stage-5 fabrication), so "cognitive execution" today is deterministic orchestration + materialisation-to-prompts, with real model calls only in tooling.

**B3 — Who owns provider invocation?**
**Fragmented across two disjoint surfaces:** the runtime chain (X.9-gated, ◆ `persona_executor.py:328-352` → hub → adapter → backends) executes workflow providers; the cognition provider stack (`cognition/provider/*`, dispatcher `base.py:33-68`) executes cognitive-actor providers from the CLI and simulation only. Governance is asymmetric: the runtime chain is X.9-enforced; the cognition chain runs under permissive hardcoded rights (`cognition/cli/main.py:47-48,:67-71`). See `m3-hybrid-lineage-feasibility.md` §4/A8.

**B4 — Who owns memory persistence?**
**Chorais.** `MemoryRegistry` (`chorais/chorais/memory/registry.py:41-51`), `MemoryRuntime` (`chorais/chorais/execution/memory/runtime.py:89-99,:169,:226`) and the backend family (◆ `memory/backends/*`) own persistence, with persona-scoped namespaces (◆ `memory/adapter.py:121-127`) and run_id-keyed scena operations (◆ `scena_executor.py:823-885`). Cognition's memory substrate writes nothing (`cognition/memory/manager.py:119-147`).

**B5 — Who owns execution flow?**
**Chorais.** State machines (RuntimeLoopV2 states ◆ `runtime_loop_v2.py:20-28`), transition routing, evaluator gating order (◆ `evaluators/pipeline.py:32-40,:54-60`), RGE admissibility (◆ `runtime/admissibility.py:147-157`) and replay sealing all sit in the runtime. Cognition emits results into its own isolated pipeline and never advances a workflow.

**B6 — Who owns arbitration?**
**Fragmented — see `m3-arbitration-capability-analysis.md` for the full C1–C6 evidence.** Today: runtime first-success selection executes arbitration-for-selection (◆ `cluster_executor.py:233-244`); the X.8 precedence engine owns adjudication-of-conflicts with an ESCALATE state (◆ `precedence_engine.py:25-32`); the cognition arbiter owns enforcement semantics but its persona-output path is never called (`cognition/governance/arbiter.py:18-129,:28-51`); authored clusters declare adjudicative intent that no executor consumes. Arbitration-as-capability evidence is recorded in the companion analysis; ownership remains unresolved pending ADR-M3.

## I.3 Additional Responsibilities

**Hydration.** Chord lowers authored source to EffectiveIR (`chord/effective_builder.py`, AF-1/AF-2); Chorais hydrates EffectiveIR to runtime surfaces (◆ `runtime/hydration.py:900-958`; hydration layers also at `sdk/hydration.py` and `natos/hydration.py` ◆). The known semantic hazard: production hydration drops authored persona cognition (MP-6), so the authoritative cognition field does not survive into the hydrated runtime surface.

**Envelope emission.** Four implemented families plus one contract-only definition: runtime `ExecutionEnvelope` (scena-run wrapper, deterministic hydration ◆), `ScenaExecutionEnvelope` + `ExecutionEnvelopeSeal` (◆ `scena/execution_envelope.py`), NATOS `NatosEnvelope` (CLI wrapper with zero live callers — Part II §3), cognition plain-dict pseudo-envelope (◆ `execution_integration.py:247-275`), and EE-1.0's contract-level `ExecutionEnvelope` wrapping CRC-1.0 (◆ `execution-envelope-contract.md:57-87`) which collides by name with the runtime class. Emission authority is Chorais-side for runtime families; the cognition surface emits an untyped dict.

**Namespace & persistence scoping.** The hypothesised "execution namespace" does not exist in the persistence layer. Implemented scoping: persona namespaces (◆ `memory/adapter.py:121-127`), run_id-keyed scena memory operations (◆ `scena_executor.py:826-838`), audit-scoped `execution_id` (◆ `admissibility.py:290-300`), and a namespace field on NATOS/cognition CLI surfaces (Part II). Execution-scoped persistence is an absent concept, not a mis-wired one.

**Determinism & replay sealing.** Chorais owns the deterministic substrate end-to-end: canonical evaluator order with REPLAY_SEALING last (◆ `pipeline.py:32-40,:54-60`), envelope determinism hashes (◆ `envelope.py:106-113`), deterministic hydration (◆ `envelope.py:304-314`), replay seals (◆ `execution_envelope.py:127-137`), deterministic state accounting including tool invocations (◆ `determinism_contract.py:181-186,:222-229`). The cognition trace engine is hash-chained but belongs to the isolated cognition surface (`cognition/trace/engine.py:74-108`). (The M.2 x8133 determinism-hygiene fix — wall-clock lifecycle metadata normalised out of identity hashing — remains in force on this substrate.)

## I.4 UNKNOWN Register (WS B)

| ID | Item | Why unknown |
|----|------|-------------|
| U-B1 | Production liveness of the `execution/` engine family vs `runtime/` executors for assembly execution | Both consume `AssemblyEffectiveIR` ◆; production entry path not traced (see feasibility doc U-3) |
| U-B2 | Whether any dynamic factory constructs tool executors (beyond direct-constructor grep) | Direct constructor grep zero in `chorais/chorais/**` ◆; dynamic construction not excluded |
| U-B3 | `sutarti/engine/registry/hub.py` vs `execution/hub.py` cross-wiring | Existence verified ◆; relationship not traced |
| U-B4 | Whether `sdk/hydration.py` participates in the live Chain A hydration path | Existence verified ◆; callers not traced |
| U-B5 | Whether X.8 governance defines a literal "frozen" execution state beyond posture/ceiling semantics and the API freeze manifest | Posture/ceiling + manifest anchors verified ◆; literal freeze state not located |
| U-B6 | Intent behind the asymmetric provider governance (X.9 vs permissive cognition rights) | Evidence recorded; intent excluded by no-intent-inference rule |

---

# Part II — WS E: NATOS Boundary (Evidence Only)

**Purpose (Part II).** Evidence-only classification of the propositions **"NATOS = transport"** and **"Cognition = payload"** as supported / contradicted / unknown. **No intent inference**: classifications rest only on what the code and recorded history show, never on what any party may have meant. Workstream WS E of M.3.2.

**Note (re-run).** This part is a re-run of WS E after a prior attempt errored. Work performed from scratch; no prior WS E output was assumed. Every anchor was read in the current tree during this session unless marked as carried from the M.3.0–M.3.1a verified-facts bank.

## §1 Scope & Method

- Corpus: `chorais/chorais/natos/`, `chorais/chorais/cli/`, `chorais/chorais/execution/`, `chorais/chorais/runtime/`, `chorais/chorais/sdk/`, `cognition/`, plus Batch-F history materials (`conversation_history/HITL/BATCH-F/`, `docs/HITL-3-batch-reports/`, `docs/phases/`).
- Method: repo-wide greps for construction/consumption sites (`NatosEnvelope(`, `NatosEnvelopeV2(`, `EnvelopeConverters.`, `get_cli_output()|initialize_cli_output()`, `add_global_versioning_flags`, `NatosEnvelopeKind.`), then full reads of every cited file. Classification restricted to supported / contradicted / unknown.

## §2 NATOS Module Map

NATOS exists **only** at `chorais/chorais/natos/` (18 files). Core surfaces:

- `natos/__init__.py:1-16` — self-description: "Consistent schema across CLI, Web, WebSocket, Persona, Scena, IR, Registry" (:13).
- `natos_envelope.py` — v1 schema. `NatosEnvelopeKind` :24-33 (RUNTIME, LANGUAGE, REGISTRY, MEMORY, CALL, MESSAGE, OUTPUT, ABYSS); `NatosEnvelopeType` taxonomy :36-99, incl. `LANGUAGE_EFFECTIVE_IR_DUMP` :48, `REGISTRY_PERSONA` :52, `MEMORY_EPHEMERAL`/`MEMORY_PERSISTENT` :58-59, `ABYSS_REF` :98; `abyss_ref` field :188.
- `natos_envelope_v2.py` — v2 schema. Dataclass fields :137-180; `fragment_versions` default registry :162-168; `_build_metadata` hardcodes `"deterministic": True` :196 (within :191-200); factory `get_natos_envelope_v2` :375-386 (the **only** `NatosEnvelopeV2(` construction site in production code — census grep, this session).
- `envelope_converters.py` — `EnvelopeConverters` classmethods, deterministic `_compute_trace_hash` :25-29 and `_compute_envelope_id` :31-37; 24 converter methods (§3).
- `envelope_converters_abyss.py` — `AbyssAwareConverters(EnvelopeConverters)` :19-29 with `_maybe_route_to_abyss` :43-71 (imports `PayloadRouter`, `ContentRef`, `AbyssStoreMock` :11-16).
- `abyss.py` — `AbyssObjectKind` :36-49 (BINARY…TRACE :45, EXECUTION_LOG :46, MEMORY_SNAPSHOT :47, LARGE_PAYLOAD :48, DIAGRAM :49); `ParsedAbyssRef` :52-60 (grammar `abyss://<namespace>/<folder path>/<type>/<object name>@v<version>`); v1 `AbyssRef` :82-102 (`abyss://<execution_id>/<object_id>`).
- `payload_routing.py` — `ContentRef` :15-43 (v1 ref format :21); `PayloadRouter` :46-144 with per-envelope-type `THRESHOLDS` :56-70; `split_payload` returns a **placeholder** ref and admits "In real implementation, this would call Abyss.put()" :137-144.
- `cli_hydration.py` — `CLIHydrationService` :52-62 wrapping `VirtualAbyss` :16-21 for "Trace hydration (chorais trace, cognition trace) / Lineage / Determinism / Diagram / IR / Cluster / Presence" :1-13 ("Phase 5B: Distributed Abyss Mesh Operationalization" :12). **Zero consumers found** — repo grep for `CLIHydrationService` matches only its own definition (this session).
- `versioning_enforcement.py` — Phase-8B enforcement module: `VersionEnforcementMode` :28-32 (RELAXED/STRICT/MIGRATION), `VersionConstraint` :35-55, `VersionEnforcer` :58+.
- SDK/CLI integration: `chorais/chorais/sdk/hydration.py:76-88` (`hydrate_from_dict` reconstructs `NatosEnvelope` from dict — one of only two raw `NatosEnvelope(` constructions in production); `chorais/chorais/sdk/versioning.py:37-46` (`_get_envelope_kind` infers kind from type string) and `:69-73` (`_create_envelope_base` — the other construction site); `chorais/chorais/cli/cli_output_wrapper.py` — imports the NatosEnvelope family :24-30, `output_success`→`EnvelopeConverters.output_json` :94-98, `output_error`→`runtime_error` :124-128, `output_text` :140-150, singleton `initialize_cli_output` :365-375 / `get_cli_output` :383-392.

## §3 E1 — NatosEnvelopeKind Construction/Consumption Table

Production construction census (greps this session): raw `NatosEnvelope(` appears in production code **only** at `sdk/hydration.py:78-88` (reconstruction from dict) and `sdk/versioning.py:69-73` (`_create_envelope_base`). All other production-envelope construction flows through `EnvelopeConverters.*` — whose **only** production callers are the three `CLIOutputWrapper` methods (`cli_output_wrapper.py:94-98`, `:124-128`, `:140-150` — census grep found no other `EnvelopeConverters.` callers in `chorais/chorais/**`). The wrapper itself has **zero live callers**: `get_cli_output()`/`initialize_cli_output()` are called nowhere outside `cli_output_wrapper.py` (census grep), and the one wrapper instantiation on the live `chorais` path (`cli/main.py:999`) is never used afterwards (single-match grep).

| Kind | Converter(s) (constructed by) | Reachable production consumer | Live-path status |
|---|---|---|---|
| RUNTIME | `runtime_success` `envelope_converters.py:48-58`; `runtime_error` :75-85; `runtime_replay` :108-118 | `CLIOutputWrapper.output_success`/`output_error` :94-98/:124-128 (uncalled) | **Not constructed on any live path.** `chorais run` emits a plain dict instead (`cli/main.py:1045-1054`), despite the "Phase 8B.6: Create NatosEnvelope output" comment :1045 |
| LANGUAGE | `language_explain` :139-149; `language_ir_dump` :166-176; `language_effective_ir_dump` :188-198 | none (wrapper calls only output_json/runtime_error/output_text) | Converter code live; no live caller |
| REGISTRY | `registry_persona` :214-224; `registry_provider` :238-248 | none | Converter code live; no live caller |
| MEMORY | **No converters exist** (types declared `natos_envelope.py:58-59`; no `memory_*` method in `envelope_converters.py` — method census this session) | — | Batch-F audit rows claimed compliance (`HITL-3-BATCH-F-AUDIT-REPORT.md:66-67`); not backed by any converter |
| CALL | `call_provider` :1011-1021; `call_tool` :1035-1045 | none | Converter code live; no live caller |
| MESSAGE | `message_event` :927-937; `message_websocket` :983-993 | none | Converter code live; no live caller |
| OUTPUT | `output_json` :266-276; `output_text` :289-299; `output_profiling` :316-326; `output_governance` :380-390; `output_presence` :445-455; `output_workspace` :501-511; `output_cluster` :557-567; `output_determinism_check` :619-629; `output_lineage` :685-695; `output_test_results` :744-754; `output_diagram` :814-824; `output_runtime_status` :864-874 | only `output_json`/`output_text` via wrapper (uncalled); the rest none | Abyss-aware variants (`AbyssAwareConverters`, `envelope_converters_abyss.py:19+`) consumed **by tests only** (`tests/unit/test_converters_abyss_x55.py:11-15` — only importer found) |
| ABYSS | No direct converter; ABYSS surfaces via `abyss_ref` field (`natos_envelope.py:188`), `ContentRef` (`payload_routing.py:15-43`), `ABYSS_REF` type :98 | `abyss_commands.py` handlers read `abyss://` refs (§7) | Ref **rewriting/scanning** live (§7); ref **production** via Abyss-aware converters test-only |

v2: `NatosEnvelopeV2(` constructions — only the factory `get_natos_envelope_v2` (`natos_envelope_v2.py:380-386`, census grep). Consumers of the v2 layer: `cli/unified_executor.py:19-21` (`CLIExecutor._create_envelope` — unwired per M.0 audit, `docs/design/cognition/state-of-the-union.md` §2.3/2.4), `cli/abyss_commands.py:12-17` (command handlers **are** registered live — `cli/main.py:499-504`), `cli/governance_commands.py:17-19`, and dead `cli/cognition_commands.py:18-20` (zero callers, verified-facts bank). SDK hydrate path also accepts v1 dicts (`sdk/hydration.py:76-88`).

## §4 E2 — Is Any Runtime ExecutionEnvelope NatosEnvelope-Wrapped?

**Contradicted as-built.** No live path wraps the runtime `ExecutionEnvelope` in a `NatosEnvelope`:

- `chorais run` **new mode** (`cli/main.py:1042-1054`): `run_chord_file` → `to_canonical_dict(result)` :1042-1043, then `envelope_output` is built as a **plain dict** with keys `envelope_version`, `envelope_type` (set to `NatosEnvelopeType.RUNTIME_SUCCESS.value` :1048 — the *string value*, not an envelope), `execution_id`, `namespace`, `trace_id`, `runtime_result`, `source_file` :1046-1054 — under the comment "Phase 8B.6: Create NatosEnvelope output with versioning" :1045. A dict with envelope-flavoured keys is not a NatosEnvelope.
- `chorais run` **replay mode** (`cli/main.py:1019-1040`): `build_runtime_cli_output` (`cli/runtime_cli.py:901-936`, read this session) returns `dict[str, Any]` :912 containing `envelope.to_canonical_dict()` :921-922 plus diagnostics/drift/replay-contract keys — plain dicts throughout; persisted via `EnvelopeIO.save_envelope` :1039, and `envelope_io.py` is plain-dict JSON save/load (full read, prior session — no NatosEnvelope anywhere in the file).
- **Wrapper wiring is dead**: `CLIOutputWrapper` imported `cli/main.py:996` and instantiated `:999` (`CLIVersioningIntegration.create_output_wrapper`) but never used (single-match grep for `output_wrapper`); the singleton accessors have zero callers (§3).
- Corroboration from recorded history: the H.3.4 CLI handoff explicitly lists "NatosEnvelope wrapping at language layer" under "❌ NOT Creating" (`docs/HITL-3-batch-reports/HITL-3-H.3.4-CLI-HANDOFF.md:139-144`, specific line :142), and Batch M's grounding register records "engine CLI emits no NATOS envelope (plain prints)" (`conversation_history/HITL-3/Batch-M/session-log.md:265-275`).

## §5 E3 — Does Cognition Produce or Consume Any NatosEnvelope?

**No — contradicted as-built (verified this session by grep over `cognition/**/*.py`: zero natos imports).**

- `cognition/cli/main.py` declares `--envelope-version` (via the shared helper import :17-25 applied :178; fallback copy :29-30) but never reads the value and never constructs any envelope — output is plain `key=value` prints :163-170 (full read this session).
- `cognition/execution_integration.py:93-101` accepts an `envelope_version` initialiser parameter; `CognitionSemanticPipeline.envelope` :247-275 carries a docstring "Wrap in NatosEnvelope" but builds a **plain dict** with `"cognition_version": "8b9"` :266 (verified-facts bank + prior session read) — a pseudo-envelope.
- The only chorais-side module that would have carried cognition results in NATOS is `chorais/chorais/cli/cognition_commands.py` (imports v2 :18-20; `execute_cognition_command` :252-298) — **dead code**, zero callers (verified-facts bank; M.0 route registry `m0-drafts/A-cognition-inventory.md:141-149`: "NO — never imported").
- Recorded history planned exactly this wrapping and it never landed: Batch-F D-24 assigns `handle_cognition_run` → `output.json` (`HITL-3-BATCH-F-D24-CLI-INTEGRATION.md:188`); D-26 Phase E plans "Cognition: Implement 5 handlers" (`HITL-3-BATCH-F-D26-COMPLIANCE-ROADMAP.md:50-55`); D-14 maps "All new cognition commands → specific envelope types" (`HITL-3-BATCH-F-SESSION-LOG.md:69`). The wrapper those plans depend on is unwired (§3).

## §6 E4 — v2 Fragment Registry Usage

`natos_envelope_v2.py:162-168` (read this session): default `fragment_versions = {"scena": 2, "ir": 2, "effective_ir": 2, "runtime": 2, "governance": 1}` — `"effective_ir": 2` at :165. Other v2 facts: fields :137-180 (`llm_providers` :155-156, `abyss_refs` :170-171, `runtime_result` :176-177, `source_file` :179-180); `_build_metadata` hardcodes `"deterministic": True` :196; factory `get_natos_envelope_v2` :375-386 stamps `trace_id=f"{execution_id}-trace"` :381-382.

Status: the fragment registry exists as a dataclass default; since v2 construction occurs only through the factory, which is consumed only by the unwired `unified_executor` path (plus abyss/governance command modules whose construction bodies were not read — §11 U-E1), **no live verified producer stamps `fragment_versions`**. The v2 schema is defined, enforced by helper modules (`natos/versioning_enforcement.py:1-20`; `execution/versioning.py:14-23`; `distributed/versioning.py:15-18`; `sdk/versioning.py:15-27`; `cli/versioning_integration.py:97-101`), and flag-selectable (§8) — but as-built it is largely dormant on live output paths.

## §7 E5 — Abyss Usage Today

Schema (read this session): `AbyssObjectKind` :36-49 incl. TRACE :45, LARGE_PAYLOAD :48, DIAGRAM :49; `ParsedAbyssRef` :52-60 (`abyss://<namespace>/<folder>/<type>/<name>@vN`); v1 `AbyssRef` :82-102 (`abyss://<execution_id>/<object_id>`); envelope `abyss_ref` field `natos_envelope.py:188`.

Live `abyss://` consumers (prior session greps + this session's addition):

| Consumer | Anchor |
|---|---|
| `chorais abyss get <ref>` command (registered in `_build_parser`; ref argument) | `cli/abyss_commands.py:83-96`; `cli/main.py:499-504`, `:543-546` |
| CLI abyss-ref rewriting | `cli/versioning.py:186-196` |
| Execution-layer ref parse/build | `execution/versioning.py:170-174` |
| Determinism audit (fake refs in fixtures) | `governance/determinism_audit.py:165-168` |
| Drift detection scanning | `governance/drift.py:349-378` |
| Governance integration regex scan | `governance/integration.py:398-408` |
| SLO checks | `governance/slo.py:446-451` |
| Colourisers highlighting refs | `cli/argparse_utils.py:379-386`, `:432-441`; `cli/envelope_formatter.py:298-307`, `:358-368` |
| SDK resolver | `sdk/abyss_resolver.py:13-17` |
| Virtual Abyss hydration service | `natos/cli_hydration.py:16-21` (service itself unwired — zero consumers, §2) |

Non-live / scaffold parts: `PayloadRouter.split_payload` returns a placeholder ref (`payload_routing.py:137-144`); `AbyssAwareConverters` + `PayloadRouter` + `AbyssStoreMock` are consumed by tests only (`tests/unit/test_converters_abyss_x55.py:11-15`); `CLIHydrationService` has zero consumers.

**Supported reading (evidence only):** Abyss today is a **reference grammar + CLI tooling + governance scanning surface** — refs are declared, colourised, rewritten, scanned, and resolvable via a `chorais abyss get` command — while the deep storage/routing pipeline (converters that actually put/get payloads through an Abyss store) is test-only scaffolding.

## §8 E6 — `--envelope-version` Flag Surfaces

- **Shared helper** `cli/argparse_utils.py:28+` (`add_global_versioning_flags`; flags `--envelope-version` choices [1,2] default 1, `--namespace`, `--output-format`, `--no-color`; validation `parse_args_with_standard_behavior` :146-152; context builder :240-267, which synthesises `execution_id` via `uuid4`).
- **Callers of the shared helper** (repo census, this session): `chord/cli.py:85-89` (fallback copy :36-46), `sutarti/cli/main.py:58-68` (fallback :23-33), `ensemble/cli/main.py:49-53` (fallback :26-32), and `cognition/cli/main.py:178` (fallback :26-36). The **main `chorais` CLI does not use it** — it declares its own `--envelope-version` at `cli/main.py:112-119` (default 1, choices [1,2]).
- **Consumers of the parsed value**: `cli/versioning_integration.py:97-101` (`create_output_wrapper`), `execution/versioning.py:14-23` (`enforce_envelope_version` + abyss parse/build), `distributed/versioning.py:15-18` (negotiate), `sdk/versioning.py:15-27`, enforcement module `natos/versioning_enforcement.py:1-20, :28-60`.
- **Effect on live output**: on the `chorais run` path the value surfaces only as metadata keys in the plain-dict `envelope_output` (`cli/main.py:1047-1051`); no NatosEnvelope is constructed at any version. On the cognition CLI the flag is declared but its value is never read (§5) — decorative alignment.
- The flag surface is thus a **cross-CLI convention** (chord, sutarti, ensemble, cognition via helper; chorais via its own declaration) whose only as-built effect is dict metadata and versioning-helper plumbing.

## §9 E7 — HITL-3 Batch F: What Was Actually Decided/Built Regarding NATOS

Batch F is recorded as **"NatosEnvelope Specification & Implementation"** under the HITL-3 initiative "Deterministic Communication Format" (`HITL-3-BATCH-F-AUDIT-REPORT.md:1-6`, dated 2026-09-08). Deliverable trail (all read this session; folder `conversation_history/HITL/BATCH-F/`):

**Phase 1 (D-1..D-8)** — the NATOS foundation, all listed as complete (`AUDIT-REPORT.md:21-28`): D-1 schema `natos_envelope.py`, D-2 Abyss base `abyss.py`, D-3 `abyss_file.py`, D-4 execution identity, D-5 hydrate/realise semantics, D-6 converter refactor `envelope_converters.py`, D-7 the system-wide output audit itself, D-8 session-log update. The audit claims 47 commands audited, 27 NatosEnvelope-compliant, and marks individual commands "Ready" — e.g. `chorais run` → `runtime.success` "Converted via EnvelopeConverters.runtime_success()" (`AUDIT-REPORT.md:14-18`, `:54-73` :56-57). **This audit-time claim is contradicted by the as-built live path today (§4)** — the "Ready" rows describe intended conversions, and the converters were built, but the command wiring was not landed (§3).

**Phase 2 — "CLI Integration & NatosEnvelope Wrapping"** (`HITL-3-BATCH-F-SESSION-LOG.md:1-5`, Status COMPLETE, 2026-09-08): extends "the NatosEnvelope system (created in Phase 1) to all four CLI surfaces (Chorais, Sutarti, Chord, Cognition)" :11. Key deliverables: D-14/D-15 CLI surface enumeration and classification, 38 commands / 13 envelope types (`:23-75`, incl. "All new cognition commands → specific envelope types" :69; large-output commands flagged for Abyss refs :71-75); **D-16 "NatosEnvelope Integration Layer"** = `chorais/cli/cli_output_wrapper.py`, "All outputs wrapped in NatosEnvelope structure" :79-116 (:112), per-CLI output-format defaults "Chorais=text, Sutarti=text, Chord=text, Cognition=json" :99; D-17 `CHORAIS_OUTPUT_FORMAT` precedence CLI > env > default :120-130.

**Phase 3 (D-21..D-27)** — assessment and extension design: D-22 envelope extensions `message_event` for streaming (`HITL-3-BATCH-F-D22-ENVELOPE-EXTENSIONS.md:748-766`) and `output_diagram` with `abyss_ref` + `AbyssObjectKind.DIAGRAM` (:820-841); D-24 the CLI handler→converter integration plan — 16 handlers mapped to envelope types (`HITL-3-BATCH-F-D24-CLI-INTEGRATION.md:170-191`, incl. `handle_cognition_run` → `output.json` :188) with the canonical wrapper pattern (`get_cli_output()` / `print_success` / `print_error` :193-197); D-26 the compliance roadmap — 7 phases A-G, "Phase E: Command Handler Integration … Cognition: Implement 5 handlers" (`HITL-3-BATCH-F-D26-COMPLIANCE-ROADMAP.md:15-74`, :50-55); D-25 format integration; D-27 session-log update. Phase-4 summary records the same handler pattern (`conversation_history/HITL/HITL3_BATCH_F_PHASE4_SUMMARY.md:205-232`) and PHASE2-README the wrapper usage example (`HITL-3-BATCH-F-PHASE2-README.md:94-115`).

**Later phases** — Phase 8 "Envelope Taxonomy Evolution" (2026-09-09, "READY FOR BATCH G"): envelope versioning, 5-state deprecation lifecycle, design-review workflow (`HITL-3-BATCH-F-PHASE8-COMPLETION-REPORT.md:1-30`); Phase 8B.10: unified CLI executor with "NatosEnvelopeV2 wrapping", abyss commands, envelope formatter with colourisation (`HITL-3-BATCH-F-PHASE-8B10-SESSION-ENTRY.md:33-60`), delivering `natos_envelope_v2.py`, `envelope_formatter.py`, `unified_executor.py`, `abyss_commands.py`, `governance_commands.py`, `cognition_commands.py` (:288-296).

**As-built reconciliation (evidence):** Batch F built the NATOS *schema, converters, wrapper, versioning, abyss schema, and command modules* — all present in the tree today. What did **not** survive into live paths: the wrapper singleton has zero callers (§3); the `chorais` handlers were never converted to the D-24 pattern (live path emits plain dicts, §4); the abyss-aware converters and payload router are test-only (§7); the hydration service is unwired (§2); `unified_executor` remains unwired (M.0 audit); `cognition_commands.py` is dead code (§5). The H.3.4 CLI handoff (a later batch) then explicitly listed "NatosEnvelope wrapping at language layer" as **not created** (`docs/HITL-3-batch-reports/HITL-3-H.3.4-CLI-HANDOFF.md:139-144`) — the wrapping decision was *deferred*, not rescinded, as far as the record shows.

## §10 Classification — "NATOS = transport" / "Cognition = payload"

Per the no-intent rule, each proposition is split into what the code shows and what the record planned. Nothing below infers purpose beyond recorded text.

| Proposition | Status | Evidence |
|---|---|---|
| **NATOS = transport** (as interchange/notation schema at output boundaries) | **Supported** | NATOS self-describes as a "Consistent schema across CLI, Web, WebSocket, Persona, Scena, IR, Registry" (`natos/__init__.py:13`); the audit calls it "the unified deterministic I/O notation system" (`AUDIT-REPORT.md:12`); `message.websocket`/`message.mesh` kinds exist for event streams (`natos_envelope.py` types; converters `message_event`/`message_websocket` :927-993); Batch F's whole framing is output-format unification, not carriage. |
| **NATOS = transport** (as the carriage medium itself — WebSocket/HTTP/mesh plumbing) | **Contradicted** | The `natos/` modules contain no transport code: no sockets, no HTTP, no mesh plumbing — carriage lives in the webui/presence and distributed layers. NATOS envelopes are (where used at all) serialized to stdout/files by CLI layers (`cli_output_wrapper.py`; `envelope_formatter.py`). |
| **NATOS wrapping on live runtime output paths** | **Contradicted** | Live `chorais run` emits plain dicts on both new and replay modes (`cli/main.py:1045-1054`; `cli/runtime_cli.py:912-936`; `cli/envelope_io.py` dict-only); wrapper unwired (§3/§4); H.3.4 deferral recorded (:142). |
| **Cognition = payload** (cognition results carried as NatosEnvelope payloads) | **Contradicted as-built** | Cognition imports nothing from natos (census grep); its CLI prints plain key=value lines (`cognition/cli/main.py:163-170`); `CognitionSemanticPipeline.envelope` is a plain dict (`cognition/execution_integration.py:247-275`, `"cognition_version": "8b9"` :266); the would-be carrier `cli/cognition_commands.py` is dead code; the Batch-F wrapper it would ride on is unwired (§3). |
| **Cognition = payload** (as a recorded plan) | **Supported as planned-but-unbuilt** | Batch-F D-24 maps `handle_cognition_run` → `output.json` (`D24:188`); D-26 plans "Cognition: Implement 5 handlers" (`D26:50-55`); D-14 maps all new cognition commands to envelope types (`SESSION-LOG:69`); per-CLI default format for Cognition=json (`SESSION-LOG:99`). Whether cognition was *meant* to be NATOS-payload-only remains an intent question — out of scope here (§11 U-E6). |
| **Cognition consumes NatosEnvelope** (hydrate/realise of cognition traces from Abyss) | **Unknown (leaning contradicted)** | `cli_hydration.py:4` lists "cognition trace" among hydration targets, but `CLIHydrationService` has zero consumers (§2); no cognition code reads any envelope (§5). |

**Net evidence position (not a verdict):** as-built, NATOS is a defined-but-mostly-dormant boundary notation layer — schema, converters, versioning and abyss reference tooling exist and are tested, while live output paths carry plain dicts and the wrapper/plugin points are unwired. Cognition sits entirely outside NATOS today, on both the produce and consume sides.

## §11 UNKNOWN Register (WS E)

| # | Unknown |
|---|---------|
| U-E1 | Whether `abyss_commands.py` / `governance_commands.py` construct v2 envelopes at runtime via `get_natos_envelope_v2` (imports verified :12-17 / :17-19; command bodies not read this session). |
| U-E2 | Web/WebSocket/mesh NATOS compliance beyond CLI: the audit claims 9/9 API endpoints and 7/7 WS handlers compliant (`AUDIT-REPORT.md:79-107`); `presence/` webui and distributed surfaces were not censused for `EnvelopeConverters`/wrapper usage this session. |
| U-E3 | Liveness of `sdk/envelopes.py` ProfilingOutput etc. (imports NatosEnvelope/NatosEnvelopeType :19-23 per prior session) — not re-verified. |
| U-E4 | Whether MEMORY converters ever existed in any revision (none in current `envelope_converters.py` despite declared types :58-59 and audit rows :66-67); squash blocks history. |
| U-E5 | Whether `unified_executor.py`'s CLIExecutor was ever wired to a caller after M.0 recorded none (import census this session confirms imports only). |
| U-E6 | All intent-level questions (was NATOS meant as transport? was cognition meant to be payload-only?) — explicitly out of scope for WS E per the no-intent rule; the recorded plans in §9 are the nearest admissible evidence. |
| U-E7 | Whether any live producer stamps v2 `fragment_versions` (registry default verified :162-168; construction only through the factory :380-386; no live verified caller). |

---

**M-S7 PAUSE** in force. No mutations performed or authorised. No recommendation on the lineage question is made in this document; all classifications above are evidence summaries for ADR-M3.