# Batch M / M.3.0 — Cognition Runtime Attachment Map

- **Phase:** M.3.0-C (Runtime Attachment) + M.3.0-E (Runtime Orchestration Investigation) + governance constraint extraction — read-only analysis; no mutations
- **Tranche:** HITL-3 / Batch M · **Tech lead:** Calum (figurativelycthulhu) · **Executor:** Zed (GC)
- **Date:** 2026-09-28
- **Status:** COMPLETE — input to M-S7 pause review · HEAD `63593db` (M.1/M.2.1 work uncommitted in working tree)
- **Standing rules:** M-S8 · M-S9 · M-S10 · C-Q1 · C-Q6
- **Companion documents:** `m3-state-of-the-union.md` · `m3-ownership-map.md` · `m3-provider-authority-analysis.md` · `m3-capability-gap-register.md` · `m3-mutation-proposals.md`
- **Anchors re-verified:** `chorais/execution/hub.py:190` RuntimeRegistryHub ✓ · `chorais/runtime/envelope.py:80` ExecutionEnvelope ✓ · `chorais/runtime/hydration.py:411` RuntimeScena ✓

---

## M.3.0-C Runtime Attachment Map

### (a) Inbound import edges INTO `cognition/` (excluding `cognition/` itself)

Repo-wide grep `(from|import) cognition` over `chorais/ chord/ ensemble/ sutarti/ scripts/ presence/ ecosystem/ examples/ governance/ standard_library/` found **6 import statements in 3 host files, all non-test**. Every host module is itself unwired. `tests/` contributes 154 files importing `cognition/` — all test-only except the one exercising `execution_integration`.

| File:Line | Imported symbol | Tier | Host status | Live/test-only |
|---|---|---|---|---|
| `chorais/cli/cognition_commands.py:17` | `cognition.execution_integration.get_cognition_registry` | chorais CLI | host module never imported by `chorais/cli/main.py` or anything else | **dead-host** |
| `chorais/cli/cognition_commands.py:95` | `cognition.execution_integration.CognitionSemanticPipeline` (fn-local) | chorais CLI | same | **dead-host** |
| `chorais/cli/cognition_commands.py:143` | `cognition.execution_integration.CognitionSemanticPipeline` (fn-local) | chorais CLI | same | **dead-host** |
| `chorais/cli/cognition_integration.py:36` | `cognition.engine.runtime.CognitionEngineRuntime` (lazy) | chorais CLI | `register_cognition_subcommand` has zero callers repo-wide | **dead-host** |
| `chorais/cli/cognition_integration.py:50` | `import cognition.engine` (lazy, imported-then-unused) | chorais CLI | same | **dead-host** |
| `chord/cli_helpers/persona_resolver.py:15` | `cognition.registry.resolve.{parse_reference, InvalidReferenceError, ArtifactNotFoundError, _version_candidates, _persona_key_candidates}` | chord helper | `resolve_persona_cli_argument` has **zero callers** repo-wide | **dead-host** |
| `tests/phase8b9_integration_tests.py:23` | `cognition.execution_integration.*` | test | — | test-only |

**Net: zero transitively-live inbound edges.** `scripts/` contains no cognition imports (only regex/grammar strings: `scripts/testing/drift-locator.py:34`, `scripts/generate_chord_g4_from_spec.py:1116`). No dynamic import (`import_module`/`__import__`) reaches cognition from live code.

### (b) Outbound dependencies: cognition → chorais

Dependency direction is **one-way cognition → chorais** (7 edges, 6 files); live code has no reverse edges and no cycles.

| File:Line | Imports chorais… | Status when cognition runs |
|---|---|---|
| `cognition/cli/main.py:18` | `chorais.cli.argparse_utils` (5 helpers) | LIVE, but wrapped in `try/except ImportError` with a local fallback (lines 26–37) — cognition CLI runs without chorais |
| `cognition/cli/resolve.py:10` | `chorais.execution.hub.RuntimeRegistryHub` | TYPE_CHECKING only |
| `cognition/registry/resolve.py:9` | `chorais.core_identity.split_name_and_version` | LIVE (cognition CLI persona/cluster resolution) |
| `cognition/registry/resolve.py:21, 159–174, 294–313` | `RuntimeRegistryHub` (TYPE_CHECKING) + `_resolve_from_runtime_hub` | PARTIALLY IMPLEMENTED: hub lookup code exists and is real (`runtime_hub.get_registry(...)`, resolve.py:174), but the live CLI never passes a hub (`cognition/cli/main.py:110–115` passes `repo_root` only) → latent seam |
| `cognition/registry/chord_adapter.py:9–12` | `chorais.scena.ast.ScenaAST`, `scena.canonicalisation.api.canonicalise`, `scena.expansion.api.expand_scena`, `scena.validation.api.validate_scena` | LIVE — cognition resolves personas/clusters by compiling chord through chorais.scena (the deepest real integration that exists) |
| `cognition/debugger/adapter.py:7` | `chorais.runtime.runtime_classes.RuntimeTraceEvent` | LIVE via cognition debugger CLI (`cognition/debugger/cli.py:10`) |
| `cognition/debugger/bridge.py:7` | `chorais.runtime.runtime_debugger_v1.RuntimeDebuggerSessionV1` | LIVE via cognition debugger CLI |

Cognition has **no imports of `chorais.runtime` execution machinery** (scena_executor, persona_executor, envelope, hydration) and none of `ensemble` (checked both directions: zero).

### (c) Live execution-path walk (CLI → envelope → executor)

Two **disjoint** pipelines exist. Neither references the `cognition/` package.

**Path A — actual scena execution** (`chorais exec-scena`, LSP, sutarti delegation):

1. `chorais.cli.main:main` — parser at `chorais/cli/main.py:194–200`, dispatch at `main.py:1143` (`args.command == "exec-scena"`).
2. `execute_scena_transport` — `chorais/cli/exec_scena.py:131`; hub built by `build_integration_hub` (`exec_scena.py:66–78`): `ProviderRegistry` with **echo stub** `_IntegrationProviderBackend` (`exec_scena.py:37–46`), empty `MemoryRegistry`, empty `SafetyRegistry`.
3. `execute_scena` — `chorais/runtime/scena_executor.py:2538` → `ScenaExecutor(hub)` (`scena_executor.py:142–158`, injectable `persona_executor`/`cluster_executor`/`provider_engine`/`memory_engine`).
4. `_execute` (`scena_executor.py:174`) → `_execute_node` (`scena_executor.py:701`):
   - **persona node** → synthesized `PersonaIR(..., cognition={})` (`scena_executor.py:736–739`) → `PersonaExecutor.execute` (`chorais/runtime/persona_executor.py:108`) → safety pre-check → `invoke_provider_backend` (`chorais/provider/backend/interface.py:39` protocol; call at `persona_executor.py:396`) → hub providers registry → memory writeback → safety post-check.
   - **cluster node** → `ClusterIR(..., cognition={})` (`scena_executor.py:747–750`) → `ClusterExecutor` (`cluster_executor.py:153` also hardcodes `cognition={}`) → PersonaExecutor.
   - **provider/tool node** → `ProviderInvocationEngine.invoke` (`chorais/runtime/scena_invocation.py:59`) → `invoke_provider` (`chorais/runtime/provider_runtime.py:239`), which requires the hub attached to `ExecutionContext` (`provider_runtime.py:75`).
   - **memory** → `MemoryInvocationEngine` (`scena_invocation.py:550–555`) → `MemoryRuntime(hub)`.
5. Variants: LSP `ScenaLSPHandlers` (`chorais/lsp/scena_handlers.py:14–49`) routes `scena/execute` through the same transport; sutarti builds a full-registries `ExecutionEngine` (`sutarti/engine/runtime/engine.py:983–1007`) and delegates `execute_persona`/`execute_scena` (`engine.py:1554–1557`); `ExecutionEngine` (`chorais/runtime/execution_engine.py:63–74`) wraps the same executors.

**Cognition touch points in Path A: none.** The only `cognition` tokens are the chord-grammar `cognition {}` *config block* — an IR config surface, not the package — synthesized as an **empty dict** at every execution site (`scena_executor.py:739,750`; `cluster_executor.py:153`; `assembly_executor.py:459,478`), and merged from source IR when present via `ExecutionContextBuilder._get_ir_fields` (`chorais/runtime/context.py:678`) and carried as the `RuntimePersonaInstance.cognition` surface (`chorais/runtime/hydration.py:237,286`).

**Path B — envelope hydration pipeline** (`chorais run` in replay/golden mode):

1. `main.py:1006–1032`: `chorais run` with `mode=replay`/`envelope_in`/`golden` → `build_runtime_cli_output` (`chorais/cli/runtime_cli.py:905`) → `run_runtime_pipeline` (`runtime_cli.py:315`).
2. `load_effective_ir` (`runtime_cli.py:180`) → `RuntimeHydrationLayer(...).hydrate(effective_ir, hub)` (`runtime_cli.py:320–321`; layer at `chorais/runtime/hydration.py`, producing `RuntimeScena` at `hydration.py:411`).
3. `ExecutionEnvelopeHydrationLayer.hydrate_new` / `.hydrate_replay` (`chorais/runtime/envelope.py:311/435`, constructing `ExecutionEnvelope` at `envelope.py:387/486`).
4. `RuntimeValidationLayer.validate` + `RuntimeDiagnosticsCollector.collect` (`runtime_cli.py:345–352`) → serialized artifacts dict.
5. Hub here is `build_runtime_hub` (`runtime_cli.py:145–173`): **stub echo backends** for `"openai-gpt4"`/`"google"` (echo `cli:{text}`), empty memory, no-op safety, one persona `Analyst@1.0`.

**Critical structural fact:** Path B **stops at the envelope** — it never dispatches an executor. And the executor (Path A) never constructs or consumes an `ExecutionEnvelope`: `scena_executor.py` imports (lines 1–31) contain no envelope/hydration module. `ExecutionEnvelope(` construction sites repo-wide: `envelope.py:387,486` (self), `runtime_cli.py:248` (replay deserialization), tests only. **The hydrated envelope and the executor are two unconnected surfaces.**

### (d) Attachment-surface classification

| Surface | Location | Status | Evidence |
|---|---|---|---|
| `cognition.execution_integration` "semantic pipeline" | `cognition/execution_integration.py` | **DEAD** (superseded branding wrapper) | Docstring claims integration with trace/profile/replay/determinism/lineage/distributed (lines 1–7); actually a 5-stage dict-shuffler (`normalize→analyze→infer→aggregate→envelope`, lines 59–296) with keyword-string heuristics and hardcoded scores (`determinism_score: 100.0/50.0`, line 234). Imports **nothing from cognition itself** — no PersonaModel, no LLM, no engine. Only callers: dead `chorais/cli/cognition_commands.py` + test-only `tests/phase8b9_integration_tests.py:23` |
| `chorais cognition` subcommand (Phase 8B.10) | `chorais/cli/cognition_commands.py` | **ORPHANED** | `setup_cognition_commands` (line 176) / `setup_cognition_standalone_commands` (line 215) / `execute_cognition_command` (line 252) have zero callers; absent from `chorais/cli/main.py` parser and from `cognition/cli/main.py` |
| `chorais cognition` subcommand (stub facade) | `chorais/cli/cognition_integration.py` | **ORPHANED + STUB** | `register_cognition_subcommand` (line 59) zero callers; `handle_cognition_run` returns hardcoded `"Cognition query execution placeholder"` (lines 245–250); `handle_cognition_inspect` returns hardcoded registry lists (lines 328–341) despite lazy-loading `CognitionEngineRuntime` |
| chord persona resolver → cognition resolver | `chord/cli_helpers/persona_resolver.py:15` | **ORPHANED** | `resolve_persona_cli_argument` (line 24) zero callers repo-wide; docstring promises hub-backed defaults/workspace/plugin lookup but code only searches stdlib (lines 59–100) |
| cognition → `chorais.scena` compile path | `cognition/registry/chord_adapter.py:9–12` | **IMPLEMENTED** (live, but only inside the cognition CLI) | Reached via `cognition/registry/resolve.py:23` → `cognition/cli/main.py:110–115` |
| cognition ↔ hub registry resolution | `cognition/registry/resolve.py:159–174` | **PARTIALLY IMPLEMENTED** | `_resolve_from_runtime_hub` fully coded and test-exercised; live cognition CLI never supplies a hub |
| cognition debugger ↔ runtime debugger | `cognition/debugger/bridge.py:7`, `adapter.py:7` | **IMPLEMENTED** (helper-tier; live via cognition debugger CLI) | `cognition/debugger/cli.py:10` imports bridge |
| Persona-model consumption in runtime | `chorais/runtime/persona_executor.py:108`; injectable at `scena_executor.py:149,155` | **PARTIALLY IMPLEMENTED** | The seam exists and is live, but cognition's `PersonaModel` is never converted to `PersonaIR/PersonaEffectiveIR`; scena execution passes `cognition={}` (`scena_executor.py:739`) |
| LLM dispatch in runtime | `chorais/provider/backend/interface.py:31–53` (`ProviderBackend` protocol); `register_llm_backend` at `chorais/providers/registry.py:131`; dispatch `provider_runtime.py:239` | **IMPLEMENTED** for chorais — but cognition **bypasses it entirely** | Only echo-stub backends registered on live CLI paths (`runtime_cli.py:153`, `exec_scena.py:68`); no real backend in `chorais/provider/backend/` (interface only). Cognition builds its own clients from env vars: `cognition/provider/dispatcher.py:26–66` (openai/azure/gemini/claude/local/ollama/vllm) — zero registry involvement |
| `cognition/runtime_orchestration/` | 46 `.py` files | **ORPHANED** | Zero imports from anywhere in cognition/ or chorais/; only `tests/cognition/runtime_orchestration/*` (self-tests) reference it — see §M.3.0-E |
| ensemble persona/provider registries | `ensemble/personas/`, `ensemble/providers/` (each: `schema/loader/registry/adapters/adapter_interface/bundles`) | **ORPHANED w.r.t. cognition** (parallel, non-overlapping code) | No imports in either direction; `ensemble/cli/main.py` is ecosystem asset tooling (parser prog is `"chord"`, line 33). Semantic overlap with `cognition/persona` + `cognition/provider` is conceptual only — different layers, no shared types |
| `cognition` console script packaging | `pyproject.toml` `[project.scripts]` (`cognition`, `cognition-ui`) vs `[tool.setuptools.packages.find] include` | **PARTIALLY IMPLEMENTED** | Scripts declared but `include = ["chord*", "chorais*", "sutarti*", "ensemble*"]` **omits `cognition*`** — the package is not built/installed; entry points work only in editable/dev mode |

### Registry projections (hub population)

- **Construction-time defaults** (`hub.py:225–238`): `PersonaRegistry()`, `ClusterRegistry()`, `PipeRegistry()`, `PipeChainRegistry()`, `WorkspaceRegistry()`, `ScenaRegistry()` created empty; `providers/memory/safety` must be supplied.
- **Live CLI population — stubs only**: `build_runtime_hub` (`runtime_cli.py:145–173`) and `build_integration_hub` (`exec_scena.py:66–78`) register echo/no-op backends. No real LLM/memory backend is registered anywhere in live paths.
- **Full population**: only sutarti constructs all registries (`sutarti/engine/runtime/engine.py:983–1007`) before delegating to `ExecutionEngine`.
- **Discovery path**: `RuntimeRegistryHubBuilder` (`chorais/execution/discovery.py`, consumed at `chorais/cli/registry_loader.py:182`).
- **Compat projection**: `coerce_runtime_registry_hub` (`chorais/execution/compat/provider_registry_shim.py:279`) normalizes legacy provider-only registries into a hub (self-described deprecated shim, `x8_authoritative_mode`); consumed by `PersonaExecutor` (`persona_executor.py:9`) and `ExecutionEngine` (`execution_engine.py:4`).
- **Cognition-flavored projection: NONE.** `_KNOWN_CATEGORIES` (`hub.py:141–155`) = providers/memory/safety/personas/clusters/pipes/pipe_chains/workspace/ingress/governors/scenas — no cognition category; zero cognition imports in `chorais/execution/` and `chorais/runtime/`. The only cognition-adjacent data is the chord IR `cognition {}` config surface (`hydration.py:237,286`; `context.py:678`; `orchestration_surface_compatibility.py:188,216,3576`) — a config namespace carrying chord-source data, never routed to the `cognition/` package.

### (e) Verdict

**Zero live attachment points exist today.** Every import edge between the runtime and cognition is transitively dead: the three non-test host modules are themselves never imported; `cognition/execution_integration.py` is a branding wrapper whose "pipeline" shares no code with the actual cognition engine; and `cognition/runtime_orchestration/` (46 files) plus the ensemble persona/provider registries are orphans reachable only from their own tests. The engine runs — genuinely, with real LLM clients — but only through its own console script (`cognition = cognition.cli.main:main`), its own provider stack, and its own resolution path; its deepest real connection to chorais is `cognition/registry/chord_adapter.py` compiling chord through `chorais.scena`. Separately, the runtime's two execution surfaces are themselves disconnected: `ExecutionEnvelope` (Path B) is never consumed by `ScenaExecutor` (Path A), so "attach to the envelope" would today attach to nothing that executes.

**Minimal existing seams where cognition could attach without new structures** (all already parameterized):

1. **Provider backend registration** — cognition's LLM clients (`cognition/provider/*.py`) wrapped in the `ProviderBackend` protocol (`chorais/provider/backend/interface.py:31`) and registered via `ProviderRegistry.register_llm_backend` (`chorais/providers/registry.py:131`) before hub construction (hub immutable after construction, `hub.py:196`). Highest-leverage seam: persona and provider/tool nodes both dispatch through it.
2. **Executor constructor injection** — `ScenaExecutor(registry_hub, persona_executor=…, provider_engine=…, memory_engine=…)` (`scena_executor.py:147–158`) and `ExecutionEngine` (`execution_engine.py:63–74`) already accept substitutes; a cognition-adapted `PersonaExecutor` drops in with no runtime changes.
3. **The persona execution boundary** — `PersonaExecutor.execute(persona_ir, input_data, context)` (`persona_executor.py:108`) is the natural chord-IR ⇄ PersonaModel translation point; the chord IR `cognition {}` surface (`context.py:678`, `hydration.py:286`) is already plumbed into contexts but passed as `{}` by every live execution site (`scena_executor.py:739,750`) — the data path needs its source connected rather than a new channel.
4. **The dormant hub-aware resolver** — `cognition/registry/resolve.py:159–174` already accepts a `RuntimeRegistryHub`; having the cognition CLI pass one (`cognition/cli/main.py:110–115` currently passes `repo_root` only) would unify persona/cluster resolution over the hub's `personas`/`clusters` registries with zero new code.

---

## M.3.0-E Runtime Orchestration Investigation

**Headline:** `cognition/runtime_orchestration/` = 45 modules (+`__init__.py`), 11,347 LOC, 8 prefix clusters, zero production importers repo-wide, 1:1 test coverage (45 test files, 1,662 tests, **all pass in 1.82s** — verified 2026-09-28). Every module classifies **DETACHED**; ledger/session logs claim integrations that do not exist in code.

### (a) Inventory — 8 clusters, all DETACHED

Importer notation — **in-pkg**: files inside the package importing the module; **ext**: `chorais/`, `chord/`, other `cognition/*`, `scripts/`, `examples/`, `ecosystem/` (all: **none**, verified exhaustively); **tests**: `tests/cognition/runtime_orchestration/test_<module>.py` (collected count).

**Cluster 1: ROL 1.0 — Runtime Orchestration Layer** (ledger `CEIT-2.6.0`, `ledger.json:1029`) — 1,421 LOC, 170 tests

| Module | Purpose | LOC | Importers (in-pkg / ext / tests) | Status | Evidence |
|---|---|---|---|---|---|
| `rol_execution_context.py` | 10-state ExecutionContext model (ece/persona/safety/memory/tool/provider/invariant/replay/fault/stress) | 209 | 4 (`rol_orchestrator.py:10`, `dre_routing_context.py:8`, `mes_scheduler.py:11`, `mes_runtime_integration.py:11`) / none / 26 | DETACHED | Only cross-cluster shared type; consumed by MES+DRE |
| `rol_execution_graph.py` | 14-node deterministic execution graph of CEIT-2.5.x subsystems | 250 | 2 (`rol_orchestrator.py:9`, `rol_runtime_integration.py:8`) / none / 29 | DETACHED | `:9-24` names the 14 subsystems (CIC…MPDC) |
| `rol_scheduler.py` | 5-stage pipeline schedule (ENTRY→VERIFICATION→EXECUTION→VALIDATION→EXIT) | 217 | 2 / none / 27 | DETACHED | Stage list is data; no stage callbacks |
| `rol_orchestrator.py` | Top orchestrator: graph+schedule+context init, stage execution | 214 | 1 (`rol_runtime_integration.py:10`) / none / 27 | DETACHED | `route_to_subsystem` `:104-128` only records `{"executed": True}` dicts; never invokes a subsystem |
| `rol_failure_handler.py` | 7-gate failure handler (mirrors FVC 1.0 gates) | 239 | 1 / none / 30 | DETACHED | Gate names duplicate `cognition/final_verification/fvc_failure_classifier.py:10-15` |
| `rol_runtime_integration.py` | Cluster entrypoint: EE-1.0 log types + pipeline entry/execution/exit verification | 292 | **0** / none / 31 | DETACHED (entrypoint, never entered) | 4× `datetime.utcnow()` deprecation `:26,51,76,99`; no external caller |

**Cluster 2: MES 1.0 — Multi-Stage Execution Scheduler** (`CEIT-2.6.1`) — 1,352 LOC, 180 tests

| Module | Purpose | LOC | Importers | Status | Evidence |
|---|---|---|---|---|---|
| `mes_stage_model.py` | 5-stage execution model (entry/pre_verification/execution/validation/exit) | 262 | 2 / none / 40 | DETACHED | |
| `mes_schedule_graph.py` | 5×14 schedule graph (stage × subsystem) | 263 | 1 (`mes_scheduler.py:10`) / none / 33 | DETACHED | |
| `mes_scheduler.py` | Multi-stage scheduler over stage model + schedule graph | 257 | 1 (`mes_runtime_integration.py:9`) / none / 37 | DETACHED | Imports ROL's `ExecutionContext` (cross-cluster) |
| `mes_failure_handler.py` | 7 MES failure gates | 283 | 1 / none / 39 | DETACHED | |
| `mes_runtime_integration.py` | Cluster entrypoint: log types + `MESRuntime` pipeline hooks, audit trail, report | 287 | **0** / none / 31 | DETACHED (entrypoint, never entered) | `:13-14` `if TYPE_CHECKING: pass` — vestigial |

**Cluster 3: DRE 1.0 — Deterministic Routing Engine** (`CEIT-2.6.2`, `ledger.json:1150`) — 1,681 LOC, 201 tests

| Module | Purpose | LOC | Importers | Status | Evidence |
|---|---|---|---|---|---|
| `dre_routing_graph.py` | 14-node routing graph, 9 dimensions | 229 | 1 (`dre_router.py:8`) / none / 29 | DETACHED | |
| `dre_routing_context.py` | Routing context, 9 state dimensions | 311 | 3 (`dre_router.py:9`, `dre_routing_rules.py:8`, `dre_runtime_integration.py:10`) / none / 39 | DETACHED | Imports ROL's `ExecutionContext` (`:8`) |
| `dre_routing_rules.py` | 9 routing rule sets | 301 | 1 (`dre_router.py:10`) / none / 31 | DETACHED | |
| `dre_router.py` | Deterministic routing decision engine | 265 | 1 (`dre_runtime_integration.py:8`) / none / 32 | DETACHED | Rules target *named* subsystems ("ceps", "crc", "cmc" `:88-105`) — decisions are recorded objects; targets never invoked |
| `dre_failure_handler.py` | 7 DRE failure gates | 276 | 1 / none / 44 | DETACHED | |
| `dre_runtime_integration.py` | Cluster entrypoint: EE-1.0 logging + ROL/MES integration wrappers | 299 | **0** / none / 26 | DETACHED (entrypoint, never entered) | "ROL/MES integration" = log records, no calls |

**Cluster 4: EMM 1.0 — Execution Mode Manager** (`CEIT-2.6.3`) — 1,474 LOC, 216 tests

| Module | Purpose | LOC | Importers | Status | Evidence |
|---|---|---|---|---|---|
| `emm_mode_model.py` | 6 execution modes (normal/stress/fault_injection/certification/replay_determinism/provider_certification) | 274 | 3 + 1 lazy / none / 39 | DETACHED | |
| `emm_mode_selector.py` | Mode selection + conflict resolution | 249 | 1 / none / 42 | DETACHED | |
| `emm_mode_enforcer.py` | "Applies modes to orchestration layers" (ROL/MES/DRE) | 300 | 1 (`emm_runtime_integration.py:11`) / none / 42 | DETACHED | Enforcement = boolean flags on its own `ROLEnforcement`/`MESEnforcement`/`DREEnforcement` dataclasses (`:124,163`); no import or call of ROL/MES/DRE engines |
| `emm_failure_handler.py` | EMM failure types/handling | 248 | 1 / none / 32 | DETACHED | |
| `emm_runtime_integration.py` | Cluster entrypoint (largest file): mode registry, transitions, EE-1.0 logs | 403 | **0** / none / 61 | DETACHED (entrypoint, never entered) | Session log claims "full integration to OVC 1.0, FVC 1.0, and ECE 1.0" (`2026-07-14-CEIT-2.6.3-session-log.md:11`) — code contradicts |

**Cluster 5: ELE 1.0 — Execution Layer Enforcement** (ELEC 1.0 contract) — 1,435 LOC, 220 tests

| Module | Purpose | LOC | Importers | Status | Evidence |
|---|---|---|---|---|---|
| `ele_loop_model.py` | Loop/cycle dataclasses (phases, routing/scheduler/determinism/failure states) | 216 | 4 / none / 38 | DETACHED | |
| `ele_loop_state.py` | State propagation across cycles | 179 | 1 (`ele_loop_engine.py:13`) / none / 33 | DETACHED | |
| `ele_drift_detector.py` | Drift across routing/scheduling/determinism/envelope | 241 | 1 / none / 38 | DETACHED | Third drift surface (vs `cognition/replay/`, `cognition/stress_tests/dst_drift_analyzer.py`) |
| `ele_loop_engine.py` | Full loop lifecycle management | 247 | 1 / none / 45 | DETACHED | `execute_cycle` `:68-90` creates a `CycleState` and does `loop.cycle_index += 1` (`:88`) — no work per cycle |
| `ele_failure_handler.py` | ELE failure classification | 246 | 1 / none / 28 | DETACHED | |
| `ele_runtime_integration.py` | Cluster entrypoint: EE-1.0 logging + pipeline integration | 306 | **0** / none / 38 | DETACHED (entrypoint, never entered) | |

**Cluster 6: ODE 1.0 — Determinism Engine** (CEDC 1.0 charter) — 1,446 LOC, 235 tests

| Module | Purpose | LOC | Importers | Status | Evidence |
|---|---|---|---|---|---|
| `ode_determinism_model.py` | Determinism score/envelope/invariant dataclasses | 131 | 1 / none / 39 | DETACHED | |
| `ode_drift_quantifier.py` | Quantify drift (routing/scheduling/…) | 238 | 1 (`ode_determinism_engine.py:11`) / none / 38 | DETACHED | Overlap noted in SOTU `state-of-the-union.md:343,348` |
| `ode_invariant_engine.py` | Evaluate determinism invariants | 229 | 1 (`ode_determinism_engine.py:14`) / none / 40 | DETACHED | |
| `ode_determinism_engine.py` | Multi-cycle determinism scoring + certification | 295 | 1 (`ode_runtime_integration.py:8`) / none / 51 | DETACHED | |
| `ode_failure_handler.py` | Determinism failure gates | 252 | 1 / none / 30 | DETACHED | |
| `ode_runtime_integration.py` | Cluster entrypoint: EE-1.0 logging + pipeline integration | 301 | **0** / none / 37 | DETACHED (entrypoint, never entered) | |

**Cluster 7: OVC 1.0 — Orchestration Verification & Certification** (`CEIT-2.6.3.V1`) — 1,501 LOC, 179 tests

| Module | Purpose | LOC | Importers | Status | Evidence |
|---|---|---|---|---|---|
| `ovc_matrix.py` | ROL × MES × DRE alignment matrix | 283 | 1 (`ovc_verification_engine.py:8`) / none / 27 | DETACHED | |
| `ovc_verification_engine.py` | "Verification" of ROL+MES+DRE orchestration | 283 | 2 / none / 52 | DETACHED | `run_verification_replay_loop` `:120` **hardcodes** `rol_aligned = True …` `:131-136` — verifies nothing; 1,000 synthetic cycles |
| `ovc_failure_classifier.py` | Orchestration failure types/severity | 281 | 1 / none / 34 | DETACHED | |
| `ovc_certification_bundle.py` | Report/artifact generation | 283 | 1 / none / 27 | DETACHED | |
| `ovc_runtime_integration.py` | Cluster entrypoint (2nd-largest file) | 371 | **0** / none / 39 | DETACHED (entrypoint, never entered) | |

**Cluster 8: OVC 2.0 — Verification & Certification Phase 2** (`CEIT-2.6.V2`, `ledger.json:1594`) — 1,036 LOC, 261 tests

| Module | Purpose | LOC | Importers | Status | Evidence |
|---|---|---|---|---|---|
| `ovc2_matrix.py` | 252-cell matrix (3 layers × 6 modes × 14 subsystems) | 139 | 1 (`ovc2_verification_engine.py:7`) / none / 34 | DETACHED | |
| `ovc2_verification_engine.py` | 2,000-cycle replay verification | 180 | 1 / none / 45 | DETACHED | Same synthetic-cycle pattern as OVC 1.0 |
| `ovc2_failure_classifier.py` | 7 OVC2 failure types | 195 | 1 / none / 45 | DETACHED | |
| `ovc2_regression_detector.py` | Retroactive OVC1-guarantee regression detection | 180 | 1 / none / 37 | DETACHED | |
| `ovc2_certification_bundle.py` | OVC2 report/artifacts | 162 | **0** / none / 44 | DETACHED (sub-orphaned) | Orphaned even within its own cluster — no in-package importer; test-only |
| `ovc2_runtime_integration.py` | Cluster entrypoint | 180 | **0** / none / 56 | DETACHED (entrypoint, never entered) | |

**`__init__.py`** (1 LOC): docstring only — **no exports**, so no module is reachable via the package namespace.

**Classification summary:** 45/45 modules DETACHED (8 clusters: ROL, MES, DRE, EMM, ELE, ODE, OVC, OVC2); 1 module sub-orphaned within its cluster (`ovc2_certification_bundle.py`); 8 cluster entrypoints built-but-never-entered; **0 LIVE, 0 DEAD, 0 FUTURE-FACING** (ledger intent is *claimed-integrated*, i.e. stale — not future-facing).

### (b) Internal architecture — what it would orchestrate IF attached

- **Uniform 5-layer template per cluster**: `*_model` (dataclasses/enums) → `*_graph`/`*_context`/`*_rules` (structure) → engine (`orchestrator`/`scheduler`/`router`/`selector`/`enforcer`/`verification_engine`/`determinism_engine`) → `*_failure_handler` (7 gates) → `*_runtime_integration` (EE-1.0 log-entry factories + `execute_pipeline_entry_verification` / `execute_pipeline` / `classify_failures` / `execute_pipeline_exit_verification` wrappers — e.g. `rol_runtime_integration.py:165,187,215,242`). The template is cloned across all 8 clusters (and mirrors `cognition/final_verification/` FVC 1.0's identical 5-module shape).
- **Intended target of orchestration**: the 14 CEIT-2.5.x *cognition contract* subsystems — CIC, CRC, CEC, CMC, CTC_R, PEC, QNC, RDBC, CEPS, CEG, PWI, DST, FIM, MPDC (`rol_execution_graph.py:9-24`) — executed via the 5-stage pipeline with EMM mode overlays and OVC/OVC2 certification over 1,000/2,000-cycle synthetic replay loops. DRE routes to subsystems *by name*; MES schedules 5 stages × 14 subsystems.
- **Not targeted**: scena execution, provider invocation, chord IR, or any chorais/ surface — the package has **zero imports** of `chorais/*`, `chord/*`, or any other `cognition/*` subpackage (exhaustively verified 2026-09-28).
- **Critical caveat**: even if attached, nothing real would execute. The engines are protocol simulators — `ROLOrchestrator.route_to_subsystem` records dicts (`rol_orchestrator.py:104-128`), `ELELoopEngine.execute_cycle` increments a counter (`ele_loop_engine.py:88`), `EMMEnforcer` flips flags on its own dataclasses (`emm_mode_enforcer.py:130-181`), `OVCVerificationEngine` hardcodes all alignment flags `True` (`ovc_verification_engine.py:131-136`). There are no subsystem callables to wire in — attach would require building real executor adapters first.

### (c) Redundancy verdict vs `chorais/chorais/` live execution

The repo carries **three parallel orchestration lineages**:

1. **LIVE — core runtime (Branch 0 / X.4.8-X.5.5 lineage)**: `chorais/execution/orchestrator/runtime.py` (1,471 LOC, "Scena orchestrator stage execution engine (X.4.8.1)") + `stage_coordinator.py` (502), `finalization_runtime.py`, `error_handler.py`, `clock.py` — 3,113 LOC total — plus canonical models in `chorais/orchestrator/models.py` (X.4.8.0). It **actually executes**: drives `ProviderRuntime`, `MemoryRuntime`, `SafetyRuntime`, `GovernorOrchestrationRuntime`, `IngressRuntime` over scena stage graphs with replay-divergence checks (`chorais/execution/orchestrator/runtime.py:9-40`).
2. **PARTIAL — cognition engine-side**: `cognition/engine/orchestrator.py` (417 LOC, over real `BehaviourEngine`); recorded in `docs/design/ir/semantic-ownership-map.md:248` as AMBIGUOUS ("engine does not attach to the chorais runtime today").
3. **DETACHED — this package**: `cognition/runtime_orchestration/` (11,347 LOC).

**Verdict: parallel reimplementation, redundant at the orchestration-semantics level, complementary at zero places in code.** `runtime_orchestration/` models a 5-stage/14-subsystem execution order that the live runtime implements differently (scena stage graphs + stage coordinator). Concrete overlaps: ROL 7-gate failure gates ≡ FVC 1.0 gate names (`fvc_failure_classifier.py:10-15`, stated by design in `ledger.json:979`); ODE drift ≡ `cognition/replay/` drift detectors ≡ `stress_tests/dst_drift_analyzer.py` (three drift surfaces); OVC vs OVC2 = two verification stacks *inside the package* (OVC2 supersets OVC1 retroactively per `ledger.json:1594`); plus FVC 1.0 = a fourth verification stack outside it (recorded as "Two verification stacks" at `state-of-the-union.md:404`).

### (d) Facts register (classify-only; no design proposals)

1. **Zero production attach path, verified five ways**: (i) repo-wide grep of `runtime_orchestration` in `.py` — only the package itself + its tests; (ii) alternate import spellings — none; (iii) non-`.py` string sweep (scripts/examples/ecosystem/sutarti/ensemble/…) — only test-result JSONs, archive session logs, `.pytest_cache` nodeids, git internals; (iv) package `__init__.py` exports nothing; (v) no dynamic `importlib`/string-path reference. Already recorded as **Orphaned** in `docs/design/ir/canonicality-matrix.md:352` and `semantic-ownership-map.md:248`, and M.0 draft `A-cognition-inventory.md:48`.
2. **Design docs claim integration that the code contradicts** — the docs are stale, not the code: `ledger.json:972-973` (CEIT-2.6.0) claims "Full integration with CEIT-2.5.14 (FVC 1.0) verification layer"; `ledger.json:1150` (DRE 1.0) claims "Complete ROL/MES integration"; `2026-07-14-CEIT-2.6.3-session-log.md:11` claims EMM↔OVC/FVC/ECE integration. In reality: `cognition/final_verification/` never imports this package; cross-cluster "integration" exists only as flag/record bookkeeping inside the package. The `*_runtime_integration` entry/exit hooks were built for attachment but nothing has ever called them.
3. **Test liveness — live, green, but inconsistently tracked**: 1,662 tests collected + **all pass** (1.82s, verified 2026-09-28). Included in `make test` (`Makefile:149`, `pytest tests/`). **Not** in CI (`.github/workflows/replay-goldens-matrix.yml:37` runs only `tests/replay_golden/`); **not** in `cognition/verification/runner.py` full-stack suite (`:120-124` runs `tests/verification/` only); **not** in the latest tracked manifest `tests/results/latest/test-all-output.json` (suite list: unit/mvp/fastlane/integration/verification/examples/golden); the CEIT-2.9.23 report contains **no** `runtime_orchestration` file. However the older `testsuite-k4.json` manifest ran all 45 files, all PASSED (e.g. `:3310-3494`), and past local runs are proven by `.pytest_cache` nodeids and the CEIT-2.6.x session logs.
4. **M.0/M.2 measurement drift**: M.0/M.2 recorded "44 modules, ~8.7k lines" (`A-cognition-inventory.md:48`, `state-of-the-union.md:345`); current tree measures **45 modules + `__init__`, 11,347 LOC** (9,419 non-blank). Delta consistent with `ovc2_*` (1,036) + `ovc_runtime_integration.py` (371) being undercounted earlier. Also M.0's "self + `cognition.engine.exceptions` in some" import claim is **stale/wrong**: zero cross-cognition imports exist today.
5. **Provenance**: entire directory + tests added in a single commit `3db5c36` (2026-09-16, "Pre RC work"; 46 files, 11,347 insertions) — repo history is squashed (38 commits), so git dates ≠ authoring dates; the CEIT-2.6.x session logs date authoring to 2026-07-14. Per-cluster test totals match the ledger exactly (ROL 170, EMM 216, OVC2 261), confirming the tranche→file mapping.
6. **Naming-collision hazard**: the phrase "runtime orchestration" also names unrelated core-runtime artifacts (`tests/unit/test_memory_runtime_orchestration_x435.py`, `tests/unit/test_provider_runtime_orchestration_x465.py`) and `chorais/execution/orchestrator/`. Any M.3 attachment work must disambiguate these from `cognition/runtime_orchestration/`.
7. **UNKNOWN items**: original authoring intent of the single-commit batch (git history squashed — unverifiable); whether any *future* plan intends attachment (no forward-looking design doc found — the ledger tranches are marked complete, not planned).

---

## Governance Constraints for Cognition Execution

Constraint list binding any future cognition attachment — cognition execution **cannot violate** established runtime contracts (directive requirement). Refs verified 2026-09-28.

**Determinism requirements**
1. **G-D1** — Equivalent semantic inputs must normalize to equivalent canonical outputs; normalization must be deterministic, idempotent, loss-accountable, and must not infer authoritative meaning from deprecated fields (`governance/canonicalization/authoritative_canonicalization_charter.md:39-44`).
2. **G-D2** — Deterministic output expectations D1-D6: same input state → same canonical output; deterministic merge, evaluator-envelope and federation propagation; idempotent canonicalization replay; auditable evidence (`authoritative_canonicalization_charter.md:98-105`).
3. **G-D3** — Runtime determinism RD1-RD6: identical runtime input → identical output; deterministic propagation and replay; idempotent canonicalization replay; conformance evidence auditable and attributable (`governance/runtime/canonical_runtime_continuity_contract.md:122-129`).
4. **G-D4** — Behavioral determinism BM-I11/BM-I12/BM-I13: equivalent behavior → equivalent outputs; deprecated and compatibility metadata cannot influence behavior (`governance/canonicalization/behavioral_matrix_contract.md:116-118`); determinism/replay/golden hashes must be stable, reproducible, canonical (`:147-160`).
5. **G-D5** — Replay determinism RP-I11/RP-I12/RP-I13: equivalent replay inputs → equivalent outputs; ordering and normalization invariance (`governance/canonicalization/replay_contract_integration.md:139-141`); replay determinism hash is X.9 conformance evidence (`:274-279`).

**Canonicalization rules**
6. **G-C1** — Canonical form is the unique authoritative representation; payloads are canonical only when all required fields are present, normalized, ordered; surface-independent across scena, IR, registry, evaluator envelope, federation, runtime (`authoritative_canonicalization_charter.md:15-19`).
7. **G-C2** — Field posture: non-canonical and deprecated metadata must not influence authoritative arbitration; dependency on them is a charter violation (`authoritative_canonicalization_charter.md:22-29`, `:118-122`; mirrored `canonical_runtime_continuity_contract.md:49-53`).
8. **G-C3** — Ordering invariants O1-O4: identical ordered representations for equivalent payloads; unaffected by non-canonical field presence; idempotent under repeated canonicalization (`authoritative_canonicalization_charter.md:72-83`); runtime variants RT-O1-RT-O5 (`canonical_runtime_continuity_contract.md:93-99`).
9. **G-C4** — Metadata invariants I1-I8: identity continuity, posture continuity, deterministic equivalence, deprecated isolation, compatibility containment, cross-surface parity, diagnostic continuity, federation continuity (`authoritative_canonicalization_charter.md:85-97`); runtime variants RT-I1-RT-I10 (`canonical_runtime_continuity_contract.md:107-120`).
10. **G-C5** — Cross-surface parity matrix, including `registry → runtime` and `scena/IR/registry composite → runtime composite` end-to-end equivalence (`authoritative_canonicalization_charter.md:107-116`; runtime version `canonical_runtime_continuity_contract.md:131-140`).
11. **G-C6** — The charter is governance policy; downstream work must not reinterpret semantics; new canonicalization semantics require Governance Conductor amendment (`authoritative_canonicalization_charter.md:10-13`, `:124-128`). **Cognition execution attaching to the runtime substrate inherits this — no private canonicalization semantics.**

**Replay identity rules**
12. **G-R1** — Replay is a first-class canonical surface, not a debugging tool; it replaces all legacy replay/shadow/discovery mechanisms (`replay_contract_integration.md:9-16`).
13. **G-R2** — Replay canonicalization must NOT: infer meaning from deprecated/compatibility metadata, mutate canonical meaning, or introduce new semantics (`replay_contract_integration.md:93-98`).
14. **G-R3** — Replay normalization and replay ordering must be *identical to* the Behavioral Matrix's (`replay_contract_integration.md:111`, `:123`).
15. **G-R4** — Invariants RP-I1-RP-I16: identity, posture, governance, lineage, resolution, arbitration, trust, routing, diagnostics, runtime continuity, determinism, ordering, normalization, equivalence-class preservation, deprecated isolation, compatibility containment (`replay_contract_integration.md:125-144`).
16. **G-R5** — Replay must re-execute the Behavioral Matrix and validate behavioral equivalence — "Replay is the deterministic mirror of the Behavioral Matrix" (`replay_contract_integration.md:192-203`); continuity matrix `runtime → replay → golden` (`:245-256`).

**Behavioral-matrix implications**
17. **G-B1** — The Behavioral Matrix is the single canonical behavioral evaluation engine for the entire runtime substrate and "replaces all legacy shadow mode or discovery mode behavioral runners" (`behavioral_matrix_contract.md:9-16`). Cognition execution may not introduce a parallel behavioral evaluation mechanism.
18. **G-B2** — Matrix evaluates 10 behavior domains (identity, posture, governance, lineage, resolution, arbitration, trust, routing, diagnostics, runtime continuity) over all canonical payload inputs including replay/golden (`behavioral_matrix_contract.md:31-58`); execution boundaries include `runtime → replay → golden` (`:175-186`).
19. **G-B3** — All behavioral failures require Governance Conductor escalation (`behavioral_matrix_contract.md:209-219`); same for replay failures (`replay_contract_integration.md:258-272`).
20. **G-B4** — Compatibility metadata retirement boundaries: compatibility metadata cannot be promoted into authoritative runtime semantics; transitional fields must be deprecated before retirement (`canonical_runtime_continuity_contract.md:142-147`). Direct implication for the cognition envelope zoo (EE-1.0/ECE-1.0/RDE-1.0/PWIV-1.0): any cognition wrapper treated as compatibility metadata stays non-authoritative until ratified.

**Key tension for M.3:** cognition's own determinism artifacts (`trace_hash`, `CognitionExecutionResult`, EE-1.0-style envelopes) are *not yet* expressed in the governance canonical runtime form (identity/posture/continuity families, `canonical_runtime_continuity_contract.md:34-40`). The attachment work must define how cognition execution state maps into these canonical families without violating G-C2/G-B1.

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead) — M-S7 review requested on `m3-mutation-proposals.md`