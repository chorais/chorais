# Batch M / M.3.0 — Cognition Integration State-of-the-Union (M.3 SOTU)

- **Phase:** M.3.0 — Cognition Integration, Runtime Attachment & Capability Ownership (read-only analysis)
- **Tranche:** HITL-3 / Batch M · **Tech lead:** Calum (figurativelycthulhu) · **Executor:** Zed (GC)
- **Date:** 2026-09-28
- **Status:** M.3.0 ANALYSIS COMPLETE — **M-S7 PAUSE** pending tech-lead review of the mutation proposals before any implementation change
- **Standing rules:** M-S8 · M-S9 · **M-S10 (new — extension beats creation)** · C-Q1 · C-Q6 · M-S1 · M-S4 · M-S7
- **Companion documents:** `m3-ownership-map.md` · `m3-runtime-attachment-map.md` · `m3-provider-authority-analysis.md` · `m3-capability-gap-register.md` · `m3-mutation-proposals.md`
- **Foundation inputs (mandatory reference set):** M.0 SOTU `docs/design/cognition/state-of-the-union.md` · M.2.0 deliverables `docs/design/ir/*` · cognition contracts (this directory) · cognition-engine docs · persona taxonomy docs · provider docs · runtime/scena docs · `governance/` contracts · conversation_history CIET search

---

## 0. Executive Answer — "Where does cognition actually live today?"

**The Cognition Engine lives as a self-contained subsystem, not as an integrated one.** Proven state, 2026-09-28:

1. **The engine is real and self-sufficient.** `cognition/engine/` contains a real facade (`engine/runtime.py:36`, 10-subsystem self-wiring), a real 12-stage orchestrator (`engine/orchestrator.py`, 417 LOC) and 10 real subsystem engines — but ALSO a parallel stub universe (`engine/__init__.py`, exactly 34 `NotImplementedError` sites) that shadows the real facade by import path. The engine executes end-to-end with real LLM clients, deterministic trace hashes, and green tests — **but only through its own console script** (`cognition.cli.main:main`), its own env-driven provider dispatcher, and its own resolution path.
2. **Attachment to the chorais runtime: ZERO live paths.** All 6 inbound import statements into `cognition/` (3 host files) are transitively dead — every host module (`chorais/cli/cognition_commands.py`, `chorais/cli/cognition_integration.py`, `chord/cli_helpers/persona_resolver.py`) is itself never imported. `chorais/cli/main.py` has zero cognition references (`chorais cognition` → `invalid choice` empirically). No runtime component consumes cognition semantics; persona/cluster/assembly executors synthesize `cognition={}` at every execution site.
3. **Authored chord cognition is orphaned at execution.** `PersonaIR.cognition` (chord/ir/types.py:476) is authored truth, flows losslessly through uses-merge lowering into `PersonaEffectiveIR` — and then stops: the sole hydration consumer (`hydrate_persona_effective`, chorais/runtime/hydration.py:724-749) is never fed in production (`runtime_cli.py:318-320` omits `persona_effective_ir`), and `RuntimePersona.cognition` reaches the envelope only as a hash input, never as a semantic read.
4. **The deepest real chord↔cognition integration is `cognition/registry/chord_adapter.py`** — it compiles chord files through `chorais.scena` (ast/canonicalisation/expansion/validation) and hands `PersonaModel.cognition` over via the **ratified R-G boundary codec** `value_ir_to_primitive` (chord/ir/types.py:123, `Mapping[str, Any]` primitives only). Reached only from the cognition CLI. `cognition no longer imports chord.pipeline_v2 at all` (R-G re-home side effect).
5. **Provider authority: cognition bypasses ALL registries (verified post-M.2.1).** Cognition selects LLM providers via flag → env `COGNITION_LLM_PROVIDER` → config → `"local"` (`cognition/provider/dispatcher.py:16`); its `LLMClient` ABC parallels the runtime `ProviderBackend` protocol with zero contact; MPDC carries a third provider-named registry. Live chorais provider choice is made by exactly two mechanisms (deterministic `select_provider` + persona bindings), both X.9-gated; all v2/routing/policy docs are aspirational.
6. **`runtime_orchestration/` = 45 modules, 11,347 LOC, 100% DETACHED.** Eight cloned 5-layer cluster templates (ROL/MES/DRE/EMM/ELE/ODE/OVC/OVC2), 1,662 green tests, zero production importers, and — critically — protocol simulators: even if attached, `route_to_subsystem` records dicts, `execute_cycle` increments a counter, OVC hardcodes alignment flags `True`. Ledger/docs claim integrations the code contradicts.
7. **The runtime's own two execution surfaces are disconnected:** Path B (`chorais run` envelope hydration) stops at `ExecutionEnvelope` and never dispatches; Path A (`exec-scena` → `ScenaExecutor`) never constructs or consumes an envelope. "Attaching cognition to the envelope" would today attach to nothing that executes.
8. **Certification lineage (R-2):** cognition has CEIT implementation-lineage evidence (ledger through CEIT-2.6.V2) but **no CIET integration/certification evidence whatsoever** — CIET-2.9/2.10 exercised the chorais runtime, not `cognition/`. The absence of a CIET-series integration tranche for cognition-attached-to-runtime is precisely the gap M.3 attachment work would close.

**Verdict:** cognition is a proven, isolated architecture; chorais is a proven, cognition-free architecture; the bridge between them exists as 4 dormant seams (§4). M.3 integration is an attachment problem, not a build problem — **M-S10 default (extension beats creation) is empirically the correct posture: every identified need can be met by wiring existing structures.**

---

## 1. M.3.0-A — Cognition SOTU Refresh (M.0 finding → M.3 verified state)

Basis: M.0 §0.1 headline findings re-verified against the live tree (HEAD `63593db`; all M.1/M.2.1 work uncommitted in the working tree). Full evidence tables: §1(a)–(d) below.

### 1(a) M.0 → M.3 verification

| # | M.0 finding | M.3 verified state | Evidence (file:line) |
|---|---|---|---|
| 1 | `cognition/` architecturally orphaned; only 5 import sites, all CLI/helper-tier | **UNCHANGED (count corrected 5→6 statements / 3 host files — all dead-hosts).** Zero importers from `chorais/runtime/`, `ensemble/`, ECOS/persona surfaces | `chorais/cli/cognition_commands.py:17,95,143` · `chorais/cli/cognition_integration.py:36,50` · `chord/cli_helpers/persona_resolver.py:15` |
| 2 | All three cognition CLI routes unwired; no console script | **UNCHANGED for routing; console-script half STALE.** Routes still zero-importers; `main.py` zero cognition refs. **NEW:** `pyproject.toml:30-31` DOES declare `cognition`/`cognition-ui` scripts (added 2026-09-16, pre-M.0 — M.0 premise inaccurate) — but `[tool.setuptools.packages.find]` (`pyproject.toml:34`) omits `cognition*`, so both scripts are **broken at runtime** (`ModuleNotFoundError`) | `cognition_commands.py:176,215,252` · `cognition_integration.py:59,437` · `pyproject.toml:30-36` |
| 3 | `cognition_integration.py` fully mocked | **UNCHANGED (byte-identical behaviour; zero tests)** | `:245-250` placeholder, `:290-299` fake steps, `:328-341` hardcoded registry, `:377-386` fake timestamps, `:414-419` replay always match |
| 4 | Engine exists twice (stub universe beside real facade) | **UNCHANGED.** Exactly 34 NotImplementedError sites persist; M.2 did not reconcile | stub `engine/__init__.py:240-513` (runtime `:455`, execute raises `:498,:505,:513`); real facade `engine/runtime.py:36` |
| 5 | CEIT-1.x pipeline broken mid-chain | **UNCHANGED.** Normalisation still `return {}`; adapter/invocation still delegate to injected callables; no stage reaches a provider | `normalisation/provider_normaliser.py:230-231` · `adapter/provider_adapter.py:95-100` · `invocation/provider_invoker.py:91-99` |
| 6 | Envelope grammar zoo; v1/v2 split; NATOS v2 hardcodes `deterministic: True` | **UNCHANGED** | `cognition_integration.py:21-24` (v1) vs `cognition_commands.py:18-20` (v2); `natos_envelope_v2.py:196` hardcode; RDE uuid4 replay id persists (`crc/replay_envelope.py:45`) |
| 7 | 43 subpackages + execution_integration.py; real 37 / partial 3 / stubbed 1 | **UNCHANGED (same classification re-verified)** | §1(b) table |
| 8 | 14 modules carry stale skeleton docstrings; 5 CCE docs self-report "not yet implemented" | **PERSISTS; count corrected 14 → 15** (`cognition/signals/__init__.py:30` omitted by M.0); CCE doc headers still stale — **6 docs, not 5** (`persona-cluster-runtime-mapping.md:4` is the 6th) | 15-module list in m3-sotu appendix; docs `cognition-engine-{api,folder-structure,integration,mvp-plan}.md:4`, `persona-cognition-engine.md:4`, `persona-cluster-runtime-mapping.md:4` |
| 9 | No test executes `CognitionEngineRuntime.execute` end-to-end | **STALE SINCE BEFORE M.0 (errata-class).** `tests/integration/test_cognition_end_to_end.py:79` (committed 2026-09-16) executes `runtime.execute(...)` end-to-end incl. trace→debugger bridge; `tests/verification/test_{golden,dark,fastlane}_engine.py` exercise the facade with determinism assertions. M.0's coverage map was scoped to `tests/cognition/` and missed these. `tests/cognition/`-scoped arms hold exactly (130 files; e2e self-disclaims; dead routes untested) | `tests/integration/test_cognition_end_to_end.py:79` · `tests/verification/test_golden_engine.py:39-53` |

### 1(b) Subpackage classification (43 + root file) — re-verified 2026-09-28

| Package | Purpose | Status | Inbound consumers | Outbound deps | Notes |
|---|---|---|---|---|---|
| `adapter` | CEIT-1.6 provider adapter layer | partial | tests only | stdlib | 13 TODO, 6 placeholder; invoke placeholder `:95-100` |
| `analysis` | Cross-contract consistency + placeholder scanning | real | tests only | stdlib | |
| `behaviour` | Behaviour-mode evaluation | real | `engine/runtime.py`; tests | engine contracts | stale skeleton docstring `:26` |
| `cli` | Standalone cognition CLI (`cognition run`) | real | pyproject script; batch-C tests | `chorais.cli.argparse_utils` (guarded fallback), engine, provider | only wired cognition CLI |
| `cluster` | Cluster contract loader | real | tests/smoke; engine internals | engine contracts | stale skeleton `:20` |
| `consensus` | Persona output aggregation | real | `engine/runtime.py`; tests | engine contracts | stale skeleton `:27` |
| `contracts` | CEG 1.0 contract evolution guards | real | tests only | engine exceptions | 832 LOC; not bound to live contract files |
| `crc` | CRC-1.0 assembly / EE wrap | real | tests | stdlib | uuid4 replay id `replay_envelope.py:45` |
| `debugger` | Trace → chorais debugger bridge | real | integration + batch-A tests | `chorais.runtime.runtime_classes`, `chorais.runtime.runtime_debugger_v1` | **live cognition→runtime bridge** |
| `e2e_envelope` | ECE 1.0 end-to-end envelope | real (orphaned) | tests only | self | 1,169 LOC; third envelope grammar |
| `engine` | CCE core engine | partial | dead CLI route; `cognition/cli/main.py`; integration + verification tests | 10 sibling packages | stub universe `__init__.py:240-513` beside real `runtime.py:36` |
| `epistemic_ops` | Epistemic scoring / truth maintenance | real | `engine/runtime.py`; tests | engine contracts | stale skeleton `:26` |
| `fault_injection` | FIM 1.0 fault-injection matrix | real (orphaned) | tests only | self | 1,207 LOC |
| `final_verification` | FVC 1.0 verification/certification | real (orphaned) | tests only | self | |
| `governance` | Governance authority arbiter | real | `engine/runtime.py`; tests | engine contracts | stale skeleton `:24` |
| `hooks` | Hook orchestration runtime | real | `engine/runtime.py`; tests | engine contracts | stale skeleton `:26` |
| `invariants` | SIT 1.0 semantic invariant tests | real (orphaned) | tests only | self + engine exceptions | 1,095 LOC |
| `invocation` | CEIT-1.5 provider invocation | partial | tests only | stdlib | invoke delegates to injected callable `:91-99` |
| `io` | IO constraint validation | real | `engine/runtime.py`; tests | engine contracts | stale skeleton `:32` |
| `memory` | MESC 1.0 memory scoping/compliance | real | `engine/runtime.py`; tests (incl. 4 unit files) | engine contracts | stale skeleton `manager.py:23` |
| `metadata` | Metadata propagation | real (+shadow stub) | `engine/runtime.py`; tests | engine contracts | **shadow naive dict-merge stub persists** (`metadata/__init__.py:3-13`) |
| `normalisation` | CEIT-1.7 response normalisation | **stubbed** | tests only | stdlib | 16 TODO; `return {}` `:231` |
| `persona` | CPC persona model + CEPS 1.0 state | real | `engine/runtime.py`; tests (5 suites) | engine contracts | stale skeleton `model.py:20` |
| `pipeline_invariants` | PWI 1.0 invariants + envelope | real | tests only | self | 2 NotImpl = abstract checkers by design |
| `prompt_builder` | Persona/cluster prompt construction | real | `cognition/cli/main.py:11`; tests | engine contracts | stale skeleton `persona.py:27` |
| `provider` | LLM clients + PEC 1.0 error contract | real | `cognition/cli/main.py:8-10`; tests | self | env-driven dispatcher; no registry contact |
| `provider_certification` | MPDC 1.0 determinism certification | real (orphaned) | tests only | self | own provider profiles; third provider-named registry |
| `query` | QNC 1.0 query normalization | real | tests only | self | 2 "Placeholder" metric fields `query_runtime_integration.py:236,238` |
| `registry` | Persona/cluster resolution + chord IR adapter | real | `chord/cli_helpers/persona_resolver.py:15-21` (dead-host); `cognition/cli/resolve.py`; batch-A test | `chorais.core_identity`, `chorais.scena.*`, `chord.ir.*`, `chord.parser.ast` | **deepest chord integration; R-G boundary re-homed** |
| `renderer` | CEIT-1.1/1.2 CIC → prompt renderers | real | `invocation/provider_invoker.py`; tests | stdlib | |
| `replay` | RDBC 1.0 replay determinism | real (orphaned) | tests only | self | |
| `router` | CEIT-1.4 provider capability router | real | tests only | stdlib | consumes caller-supplied "Provider Registry v2" dict populated by nothing |
| `runtime_orchestration` | ROL/MES/DRE/EMM/ELE/ODE/OVC/OVC2 | real (orphaned) | tests only (1,662 green) | self | 11,347 LOC; see m3-runtime-attachment-map.md §M.3.0-E |
| `signals` | Signal contracts + dispatcher | real (minimal) | internal only | engine exceptions | stale skeleton `:30` (M.0 miss) |
| `simulation` | Cluster simulation & persona scoring | real | integration test; `python -m` entry | engine, stdlib | |
| `stress_tests` | DST 1.0 stress suite | real (orphaned) | tests only | self | |
| `tooling` | CTC-R 1.0 tool result contract | real | tests only | self | own `MemoryItem` schema (dup vs `memory/memory_item_schema.py`) |
| `tools` | Dev tooling: benchmark, dashboard, trace viewer | real | manual CLIs; tests | engine facade, trace | |
| `trace` | Deterministic trace engine | real | `engine/runtime.py`, `debugger/*`; tests | engine contracts | duplicated in `engine/__init__.py` stub |
| `ui` | Persona/cluster/trace TUI viewers | real | pyproject script `cognition-ui`; tests | `chord.cli_helpers.output_system` | |
| `validator` | CEIT-1.3 CRC schema validator | real | `engine/runtime.py` | stdlib | |
| `verification` | Full-suite verification runner | real | subprocess runner | stdlib | runs `tests/verification/` only |
| `weights` | Weight composition | real | `engine/runtime.py`; tests | engine contracts | stale skeleton `:28`; engine-synthetic, no chord counterpart |
| root `execution_integration.py` | 5-stage semantic pipeline + 6 handlers (Phase 8B.9) | real, unwired | dead route `cognition_commands.py`; test-tier `tests/phase8b9_integration_tests.py:23` | self-contained | 514 LOC, 0 stub markers; shares no code with the engine |

**Count summary:** real 37 · partial 3 (`adapter`, `invocation`, `engine`) · stubbed 1 (`normalisation`) · mocked 0 · spec-only 0 — identical to M.0.

### 1(c) Cognition CLI routing status (current)

- `setup_cognition_commands` / `setup_cognition_standalone_commands` / `execute_cognition_command` (`chorais/cli/cognition_commands.py:176,215,252`) and `register_cognition_subcommand` / `handle_cognition_command` (`chorais/cli/cognition_integration.py:59,437`): **zero importers repo-wide**; `chorais/cli/main.py`: 0 cognition references; empirical `chorais cognition run foo` → `invalid choice: 'cognition'`.
- Dead-route handlers still reference `args.envelope_version` / `args.namespace` / `args.execution_id` their subparsers never add → latent AttributeError if ever wired (`cognition_commands.py:58-60,99-101,147-149,277-278`).
- NATOS versions: `cognition_commands.py` = **v2** (`:18-20`, `:276-280`); `cognition_integration.py` = **v1** (`:21-24`; OUTPUT_JSON `:264`, LANGUAGE_EXPLAIN `:303`, REGISTRY_INSPECTION `:353`, LANGUAGE_TRACE `:390`, RUNTIME_REPLAY `:423`). Split persists.
- **Console scripts exist but are broken:** `pyproject.toml:30-31` declares `cognition` / `cognition-ui`; `pyproject.toml:34` packages.find `include` omits `cognition*` → `.venv/bin/cognition --help` → `ModuleNotFoundError: No module named 'cognition'`. Works only via `python -m cognition.cli` from repo root (verified). UNKNOWN whether the packaging omission is intentional.

### 1(d) New drift / changes since M.0

1. **`cognition/registry/chord_adapter.py` — the only cognition-side code change since M.0** (uncommitted, R-G lineage): imports `value_ir_to_primitive` from `chord/ir/types.py` (types.py:123) instead of pipeline_v2's private helper; carries the ratified boundary-contract docstring (`chord_adapter.py:30-37`). Side effect: **cognition no longer imports `chord.pipeline_v2` at all**; chord dependency set now `chord.ir.builder`, `chord.ir.effective_builder`, `chord.ir.types`, `chord.parser.ast`, `chord.stdlib.loader`.
2. **Console scripts** `cognition` / `cognition-ui` declared (`pyproject.toml:30-31`) with the packaging caveat above.
3. **No cognition files added/removed/renamed since M.0** (single modified file only). M.1 (grammar) touched zero cognition files.
4. **M.0 errata (documentation-truthing class):** finding 9's repo-wide "no e2e" claim was already false at M.0 time; finding 8 count is 15 not 14; "get_cognition_registry consumed only by unwired CLI" misses test-tier consumer `tests/phase8b9_integration_tests.py:23-24`; M.0's "no cognition console script" premise inaccurate (scripts exist, broken); "5 CCE docs" is actually 6.
5. **Batch-M provider rationalisation landed on the chorais/chord side; cognition untouched:** `ProviderRegistryRecordV1` (`chorais/runtime/provider_binding_v1.py:29`); `ProviderRegistryEntry = ProviderRegistryRecordV1` alias (`provider_backed_tools.py:47-51`); R1 deprecation recorded in code (`chorais/execution/registry.py:129-130`); dead `ExecutablePlanBuilder.provider_registry` field deleted; `chord/ir/types.py` now contains zero `ProviderRegistry` classes.
6. **M.2.1 rename verification:** `PersonaResolutionRecord` (`chord/pipeline_v2/assembly_lowering.py:32`), `AssemblyLoweringBundle` (`:85`), `AssemblyEffectiveIR` (`chord/ir/types.py:569`); `AsBlockIR`/`PipeCallIR` — 0 hits repo-wide. No cognition module references any of these names.

---

## 2. Mandatory Reference-Set Classification

Full per-doc verdicts with evidence: §2(a) below; governance constraint extraction in `m3-runtime-attachment-map.md` §"Governance Constraints"; CIET lineage in §3.

### 2(a) Doc classification

| Doc | Verdict | Evidence |
|---|---|---|
| `docs/design/cognition/cognitive-persona-contract.md` | IMPLEMENTED-ALIGNED | `PersonaModel` (`cognition/engine/contracts.py:20-34`); 16 versioned persona chord files in `standard_library/personas/` |
| `cognitive-semantic-contract.md` (CEIT-2.1) | PARTIALLY-ALIGNED | Layer/invariant table consistent with runtime (`trace_hash` `cognition/cli/main.py:170`); substrate CEIT-1 broken mid-chain (M.0 #5) |
| `cognitive-execution-contract.md` (CEC 1.0) | IMPLEMENTED-ALIGNED | Required steps 1-8 map onto orchestrator stage chain (`engine/orchestrator.py:127-417`) |
| `cognitive-tooluse-contract.md` (CTC 1.0) | PARTIALLY-ALIGNED | `tools_used` carried end-to-end; no deterministic tool-invocation-plan execution wired into orchestrator |
| `cognitive-memory-contract.md` (CMC 1.0) | PARTIALLY-ALIGNED | Item structure + extraction scoping implemented (`memory/memory_extraction_scoping.py:110-153`); doc's "confidence ≥ 0.6 default threshold" absent from code |
| `cognitive-replay-contract.md` (CRC-R 1.0) | IMPLEMENTED-ALIGNED | `cognition/replay/*` all exist; determinism replay tested (`tests/unit/test_ciet_2_9_6_cognition_engine_x2906.py:210-216`) |
| `execution-envelope-contract.md` (EE-1.0) | PARTIALLY-ALIGNED | Envelope code exists but coexists with ECE-1.0/RDE-1.0/PWIV-1.0 (envelope zoo) — aligned as design, not sole authority |
| `execution-layer-enforcement-contract.md` (ELEC 1.0) | PARTIALLY-ALIGNED | Self-declares `Status: DESIGN` (`:9`); gate-level codes implemented (QNC); formal Gate 1-8 framework not implemented as such |
| `persona-behavioural-invariants.md` (CEIT-2.2) | PARTIALLY-ALIGNED | Intent/risk triggers wired (`behaviour/engine.py:68-79`, `runtime.py:56`); doc's `confidence_bias` field + post-run evolution not found |
| `runtime-enforcement-flow-failure-modes.md` (CEIT-2.5) | PARTIALLY-ALIGNED | Gate flow largely realized by orchestrator stages + QNC codes; exact 8-gate diagram not traceable 1:1 |
| `docs/cognition-engine-architecture.md` | IMPLEMENTED-ALIGNED | Every cited path exists (`engine/orchestrator.py`, `engine/runtime.py`, `prompt_builder/*`, `trace/*`, `provider/base.py`, `tools/*`) |
| `docs/cognition-engine-runtime.md` | IMPLEMENTED-ALIGNED | `python -m cognition.cli --help` verified; outputs match `cognition/cli/main.py:163-170` |
| `docs/design/chorais/cognition-engine-integration.md` | PARTIALLY-ALIGNED | CCE exists but all three claimed integration surfaces unwired (`run_cognition` only test-local; sutarti `cognition={}` field; chord mentions are grammar keywords). Stale header `:3-4` |
| `docs/design/chorais/cognition-engine-api.md` | IMPLEMENTED-ALIGNED (stale header) | Dataclasses match `contracts.py` field-for-field; `:3-4` "not yet implemented" is false |
| `persona-cluster-runtime-mapping.md` | IMPLEMENTED-ALIGNED (1 gap, stale header) | All mapped subsystems exist as `cognition/` subpackages; Dynamic Cluster Assembly Engine still future. 6th stale header |
| `persona-cognition-engine.md` | IMPLEMENTED-ALIGNED (stale header) | Its architecture summary is the implemented blueprint (261-test ledger tranche); `:3-4` false |
| `cognition-engine-folder-structure.md` | IMPLEMENTED-ALIGNED (stale header) | Canonical root layout matches live tree |
| `cognition-engine-mvp-plan.md` | IMPLEMENTED-ALIGNED (stale header) | MVP scope items 1-15 implemented; deferred list still deferred |
| `docs/personas/persona-field-taxonomy.md` | IMPLEMENTED-ALIGNED | All 16 persona chord files exist; block structure matches assets |
| `cluster-field-taxonomy.md` | IMPLEMENTED-ALIGNED | 5 cluster chord files exist incl. `arbiter.chord` |
| `cognition-requirements-specification.md` | PARTIALLY-ALIGNED | R1 field list matches runtime surfaces; full R1-Rn verification not performed (depth UNKNOWN) |
| `missing-runtime-subsystems.md` | PARTIALLY-ALIGNED / partially SUPERSEDED | 2 of its "missing" subsystems now exist (Weight Composition Engine `runtime.py:58`; Intent/Risk Binding in behaviour/weights); Dynamic Cluster Assembly Engine still missing |
| `proposed-runtime-behaviour-model.md` | IMPLEMENTED-ALIGNED | Its Stage 0-6 pipeline IS the implemented orchestrator stage chain |

**Correction-status (R-3 deferral):** no doc corrections have happened — all stale headers remain, untouched since commit `3db5c36` (2026-09-16). Documentation truthing remains open for M.5 (per Batch M charter M.5) with the M.0/M.3 errata above as input.

### 2(b) Doc-vs-reality — provider docs

| Doc | Verdict | Evidence |
|---|---|---|
| `docs/design/provider-integration/provider-registry-v2.md` | **Stale** (aspirational v2) | No v2 registry object exists; live authority is merged R1 `ProviderRegistry` in hub. Self-marked `status: Design Only` |
| `provider-routing-schema.md` | **Stale** | Claims centralized routing authority; contradicted — nodes/stages select directly; `RoutingV2` test-only |
| `provider-policy-contract.md` | **Stale / aspirational** | No `ProviderSelectionPolicy` object or registry; policy exists only as node hints + test-only persona gate |
| `provider-federation-contract.md` | **Aspirational** | No federation runtime; `federation_contract` is only a required metadata key at registration |
| `provider-health-metadata.md` | **Aspirational** | `select_provider` consumes priority/fallbacks only; no health fields consumed in any live path |
| `provider-pack-v1-design.md` | **Partially aligned** | Implemented: `register_llm_backend`/`register_embeddings_backend`/`select_backend` + canonical backend ids + golden test. Not implemented: frozen free-function API, provider-llm/embeddings node kinds, 5-class typed error surface, static fallback chains |
| `docs/design/provider-integration/PROVIDER_INTEGRATION_ANALYSIS.md` | **Implemented-aligned** | Accurate survey; self-marks cognition router/invoker as stubs and PEC as empty — matches code exactly |

*(Path note: provider-integration docs live at `docs/design/provider-integration/` — the directive's `docs/provider-integration/` path does not exist.)*

---

## 3. CIET Lineage Summary (R-2 classification applied)

**Ruling (governs usage):** R-2 — CEIT = implementation lineage; CIET = integration/certification lineage; history preserved, prospective standardisation (`docs/glossary.md:9-33`).

| Series | Location | Certifies / records | Status |
|---|---|---|---|
| CIET-2.9 (2.9.1-2.9.21) | `conversation_history/CIET-2.9_cognition-engine-integration-tests/` | System-test flight evidence: persona→cognition→scena→runtime pipeline validation, multi-persona orchestration, memory/multi-turn, distributed cognition, determinism validation, freeze violation detection | COMPLETE; live test surface `tests/unit/test_ciet_2_9_{1..20}_*.py` (20 files) |
| CIET-2.10 (2.10.0-2.10.7) | `conversation_history/CIET-2.10/` | Freeze/lock evidence: Persona/Scena/Runtime engine locks (22 canonical hashes), provider layer lock, distributed registry consistency, presence/observability | 2.10.7 ACCEPTED (ZERO_DRIFT); reconciliation gaps fed 2.10.2+ |
| CIET-2.10.CLEAN | same | Simulation removal & retest — real Sutarti subprocess/HTTP/port execution | ✅ ACCEPTED 2026-08-26 |
| CIET-2.10.ALIGN | same | Cross-session reconciliation & sufficiency audit (40+ criteria) | ✅ COMPLETE — "PRODUCTION READY" verdict |
| CEIT (counterpart) | `docs/design/cognition/ledger.json`, `docs/CEIT-2.8.*-IMPLEMENTATION-REPORT.md`, `docs/audits/CEIT/` | Implementation tranches CEIT-1.x → CEIT-2.6.V2 | Complete through CEIT-2.6.V2 (261 tests, 100%) |

**Critical SOTU caution (codified at `docs/glossary.md:29-31`):** the CIET-2.9/2.10 evidence exercises the **chorais runtime**, not the `cognition/` package. Cognition has implementation-lineage certification (CEIT ledger) but **no CIET integration/certification evidence whatsoever** — no CIET tranche has ever exercised `cognition/` attached to the chorais runtime. That absence is precisely the gap M.3 runtime attachment work would close; any future certification series for it should be named CIET per R-2. Batch H's standing requirement ("All CIET-era Chord files must parse/lower correctly") remains satisfied by the grammar work.

UNKNOWN: the literal expansion of "CIET" is documented nowhere (marked UNKNOWN in glossary `:32-33`).

---

## 4. Integration Seams — Minimal Existing Attach Points (no new structures required)

Four dormant, already-parameterized seams exist (evidence: `m3-runtime-attachment-map.md` §(e)):

1. **Provider backend registration** — wrap cognition's LLM clients (`cognition/provider/*.py`) in the `ProviderBackend` protocol (`chorais/provider/backend/interface.py:31`) and register via `ProviderRegistry.register_llm_backend` (`chorais/providers/registry.py:131`) before hub construction. Highest-leverage seam: persona AND provider/tool nodes both dispatch through it.
2. **Executor constructor injection** — `ScenaExecutor(registry_hub, persona_executor=…, provider_engine=…, memory_engine=…)` (`chorais/runtime/scena_executor.py:147-158`) already accepts substitutes; a cognition-adapted PersonaExecutor drops in with no runtime changes.
3. **The persona execution boundary** — `PersonaExecutor.execute(persona_ir, input_data, context)` (`persona_executor.py:108`) is the natural chord-IR ⇄ PersonaModel translation point; the chord `cognition {}` surface is already plumbed into contexts (`context.py:678`, `hydration.py:286`) but passed as `{}` by every live execution site (`scena_executor.py:739,750`) — the data path needs its source connected, not a new channel.
4. **The dormant hub-aware resolver** — `cognition/registry/resolve.py:159-174` already accepts a `RuntimeRegistryHub`; the cognition CLI currently passes `repo_root` only (`cognition/cli/main.py:110-115`).

---

## 5. Unknowns Register

- Whether `pyproject.toml:34` packages.find omission of `cognition*` is intentional (scripts checkout-only today).
- Pass/fail state of `tests/integration/test_cognition_end_to_end.py` + `tests/verification/*_engine.py` today — not executed by M.3.0 (read-only); latest recorded green run predates uncommitted M.2.1 edits (M.2 C-Q7 rerun 2026-09-28 is the latest green full-suite record).
- CEIT-2.8.x code locations (carried unresolved from M.0).
- Whether `cognition/verification/runner.py` runs in any CI (carried from M.0).
- Full per-node-type provenance of `node_descriptor.provider` (provider-authority analysis scope note).
- `overrides["_conflicts"]` downstream-consumer audit (ownership map item (d)-10).

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead) — M-S7 review requested on `m3-mutation-proposals.md`