# Batch M — Phase M.0.A — Cognition Engine State-of-the-Union (Evidence Draft A)

**Date:** 2026-09-25 · **Scope:** `cognition/` package (43 subpackages + `execution_integration.py`), CEIT/CIET doc corpus, CLI wiring, top-layer integration, duplication risks, test coverage.
**Method:** read-only inspection of code bodies, docstrings, doc intros, ledger data. No tests executed. All citations are `chorais/<path>:<line>`. `UNKNOWN` marks what could not be verified.

**Naming note (finding):** the prompt says "44 subpackages"; the package root `chorais/cognition/` contains **43 subpackages** plus `chorais/cognition/execution_integration.py`. Count discrepancy treated as a finding, not an error.

---

## 1. Template E — Cognition Subpackage Classification

Status vocabulary: **real** = implemented logic exercised by tests/runtime; **partial** = some real logic + placeholder/stub paths; **stubbed** = declared/actual no-logic; **spec-only** = contract text only; **mocked-stubbed** = hardcoded fake results.

| # | Subpackage | Purpose | Current functionality (code truth) | Status | Dependencies (imports) | Drift / duplication risk |
|---|---|---|---|---|---|---|
| 1 | `adapter` | CEIT-1.6 provider adapter layer | Validation + deterministic error plumbing; actual provider invoke is a placeholder requiring an injected callable `adapter` from registry config | **partial** | stdlib only | Duplicates invocation concerns with `invocation/` and real HTTP clients in `provider/`; `chorais/cognition/adapter/provider_adapter.py:95-100` "Invoke adapter (placeholder logic)" |
| 2 | `analysis` | Cross-contract consistency + placeholder scanning | Real static analyzers: `validate_contract_consistency` (`chorais/cognition/analysis/contract_consistency_checker.py:8`), `scan_codebase_for_placeholders` (`chorais/cognition/analysis/placeholder_gap_detector.py:8`) | **real** | stdlib | Self-referential: the placeholder detector scans the repo that itself contains the stubs it would flag |
| 3 | `behaviour` | Behaviour-mode evaluation for personas | Real pre/post execution behaviour evaluation, returns state dicts | **real** | `cognition.engine.contracts`, `cognition.engine.exceptions` | Stale skeleton docstring claims "All method bodies must raise NotImplementedError()" while bodies are real (`chorais/cognition/behaviour/engine.py:26` vs `:30-120`) |
| 4 | `cli` | Standalone cognition CLI (`cognition run`) | Real argparse CLI: builds `CognitionEngineRuntime`, resolves persona/cluster refs, executes, calls LLM client, truncation warn (`chorais/cognition/cli/main.py:100-171`) | **real** | `cognition.engine.*`, `cognition.provider.*`, `cognition.cli.resolve`, `chorais.cli.argparse_utils` (try/except fallback `:17-37`) | Command name `cognition run` collides semantically with unwired `chorais/cli/cognition_commands.py` "cognition run <file>" (different semantics, same name) |
| 5 | `cluster` | Cluster contract loader | Real `ClusterDefinition.load_from_dict` (`chorais/cognition/cluster/model.py:27-59`) | **real** | `cognition.engine.contracts` | Stale skeleton docstring `:20`; `PersonaModel/ClusterModel` also defined in `engine/__init__.py:23-39` and `engine/contracts.py:20-52` — three model sources |
| 6 | `consensus` | Persona output aggregation | Real weighted ranking, veto at dissent>0.66, rationale block (`chorais/cognition/consensus/engine.py:31-100`) | **real** | `cognition.engine.contracts/exceptions` | Stale skeleton docstring `:27`; `ConsensusEngine` also stubbed in `engine/__init__.py:345` |
| 7 | `contracts` | CEG 1.0 Contract Evolution Guards | Real versioning, diff, compatibility, evolution guard, runtime integration with EE-1.0 logs (5 modules, all bodies implemented) | **real** | `cognition.engine.exceptions` | CEIT-2.5.8 scoped; operates on contract JSON, nothing wires it to live contract files — orphaned enforcement |
| 8 | `crc` | CRC-1.0 assembly / wrapping / EE wrap | Real deterministic assembly (`chorais/cognition/crc/crc_assembler.py:13`), real envelope wrap w/ sha256 trace hash (`chorais/cognition/crc/execution_wrapper.py:23-40`), EE-1.0 wrap generates `uuid4` replay ids (`chorais/cognition/crc/replay_envelope.py:17-40`) | **real** | stdlib | EE wrapper's uuid4 replay-id is non-deterministic vs CEDC determinism charter; pipeline 1.1→1.9 never invoked end-to-end by runtime |
| 9 | `debugger` | Cognition trace → chorais debugger bridge | Real event conversion, `RuntimeDebuggerSessionV1` load (`chorais/cognition/debugger/bridge.py:48`), full debug CLI (`chorais/cognition/debugger/cli.py:121`) | **real** | `chorais.runtime.runtime_debugger_v1`, `chorais.runtime.runtime_classes`, `cognition.trace.model` | Only live bridge from cognition into chorais runtime objects besides registry |
| 10 | `e2e_envelope` | ECE 1.0 End-to-End Cognition Envelope | Real builder/serializer/validator/schema/runtime-integration (`chorais/cognition/e2e_envelope/ece_builder.py:11`, `ece_runtime_integration.py:122`) | **real (orphaned)** | self-contained (`cognition.e2e_envelope.*` only) | Not imported by any chorais/chord runtime module (repo-wide grep); third envelope grammar (ECE vs EE vs NATOS) |
| 11 | `engine` | CCE core engine | **Dual reality:** `engine/__init__.py` is a self-declared stub contract — "The implementations are stubs – methods simply raise NotImplementedError" (`chorais/cognition/engine/__init__.py:7-8`), 34 raise sites L240-513; while `engine/contracts.py` (models), `engine/exceptions.py:14-165` (full hierarchy), `engine/runtime.py:36-163` (facade) and `engine/orchestrator.py:35-417` (12-stage wiring, real bodies despite stale stub docstring `:52-54`) are implemented | **partial** (spec core + real facade over real subsystems) | `cognition.behaviour/consensus/cluster/epistemic_ops/governance/hooks/io/memory/metadata/persona/trace/weights` | Biggest fragmentation: two `CognitionEngineRuntime` (`engine/__init__.py:455` stub vs `engine/runtime.py:36` real), two `PersonaModel` (`engine/__init__.py:23` vs `engine/contracts.py:20`), duplicated subsystem classes |
| 12 | `epistemic_ops` | Epistemic scoring / truth maintenance | Real scoring, uncertainty propagation, truth maintenance (`chorais/cognition/epistemic_ops/engine.py:30,72,112`) | **real** | `cognition.engine.contracts/exceptions` | Stale skeleton docstring `:26` |
| 13 | `fault_injection` | FIM 1.0 fault-injection matrix | Real 8 fault vectors, engine, matrix, classifier, EE-1.0 runtime integration (5 modules) | **real** | self + `chorais` none | Deep-cognition subsystem; no wiring from chorais runtime |
| 14 | `final_verification` | FVC 1.0 final verification/certification | Real 14×14 verification matrix, engine, bundle, EE-1.0 runtime (`chorais/cognition/final_verification/fvc_verification_engine.py:53`, `fvc_runtime_integration.py:147`) | **real** | self | Same orphan pattern |
| 15 | `governance` | Governance authority arbiter | Real rights enforcement + policy application (`chorais/cognition/governance/arbiter.py:28,53,75-129`) | **real** | `cognition.engine.contracts/exceptions` | Stale skeleton docstring `:24`; overlaps chorais governance CLI/`governance/` top-level domain |
| 16 | `hooks` | Hook orchestration runtime | Real stage-hook runner (`before_reasoning`, `after`, `before_cluster`, `after`) (`chorais/cognition/hooks/runtime.py:30-161`) | **real** | `cognition.engine.contracts/exceptions` | Stale skeleton docstring `:26` |
| 17 | `invariants` | SIT 1.0 semantic invariant tests | Real base classes + 7 domain invariant families + EE-1.0 runtime integration (9 modules) | **real** | self + `cognition.engine.exceptions` | Orphaned from chorais runtime |
| 18 | `invocation` | CEIT-1.5 provider invocation | Real payload construction + validation; actual invoke delegates to injected `adapter` callable — placeholder ("In a real implementation, this would be the actual provider logic") | **partial** | stdlib | Overlaps `adapter/` and `provider/`; `chorais/cognition/invocation/provider_invoker.py:91-99` |
| 19 | `io` | IO constraint validation | Real schema/multiplicity/type validation (`chorais/cognition/io/validator.py:36-193`) | **real** | `cognition.engine.contracts` | Stale skeleton docstring `:32` |
| 20 | `memory` | MESC 1.0 memory scoping/compliance/visibility | Real: extended item schema, extraction scoping, visibility enforcer, compliance tags (GDPR/CCPA/HIPAA), runtime integration + real `EphemeralMemoryManager` scope allocation | **real** | `cognition.engine.*` | `EphemeralMemoryManager` also stubbed in `engine/__init__.py:392`; tooling has its own `MemoryItem` (`chorais/cognition/tooling/tool_result_memory.py:21`) vs `memory_item_schema.py:62` — two memory item schemas |
| 21 | `metadata` | Metadata propagation | Real propagation/aggregation (`chorais/cognition/metadata/engine.py:30,65`); **shadow naive stub** in `chorais/cognition/metadata/__init__.py:4-13` (dict-merge, imported instead by anyone doing `from cognition.metadata import MetadataPropagationEngine`) | **real** (+shadow stub) | `cognition.engine.contracts` | __init__ shadow silently overrides richer engine on naive import — unification target |
| 22 | `normalisation` | CEIT-1.7 provider response normalisation | Skeleton only: docstring admits "skeleton contains only TODO markers; no logic is implemented yet" (`chorais/cognition/normalisation/provider_normaliser.py:24`), TODOs `:188-230`, returns `{}` `:231` | **stubbed** | stdlib | Blocks the CEIT-1.x pipeline (1.5→1.7→1.8) from ever producing real CRC; tests exist (`test_provider_normaliser.py`) — presumably test the stub |
| 23 | `persona` | CPC persona model + CEPS 1.0 cross-envelope state | Real loader (`model.py:27`) + 5 CEPS modules: state manager/mutation/snapshot/conflict/audit — atomic mutations, rollback, conflict detection, audit trails | **real** | `cognition.engine.contracts` | Stale skeleton docstring in `model.py:20`; chorais runtime has its own persona engine (PersonaBundleLoader/PersonaExecutor per CIET-2.10 locks) — parallel persona state systems |
| 24 | `pipeline_invariants` | PWI 1.0 pipeline-wide invariants + PWIV 1.0 violation envelope | Real engine/graph/runtime; abstract checker methods raise by design (`chorais/cognition/pipeline_invariants/pipeline_invariant_engine.py:82,86`), default checker real `:89` | **real** | self | Orphaned from runtime |
| 25 | `prompt_builder` | Persona/cluster prompt construction | Real canonical prompt builders (`chorais/cognition/prompt_builder/persona.py:31-100`, `cluster.py:22-80`) | **real** | `cognition.engine.contracts` | `PersonaPromptBuilder` also stubbed in `engine/__init__.py:417` |
| 26 | `provider` | LLM clients + PEC 1.0 error contract | Real stdlib-HTTP clients for openai/azure/gemini/claude/ollama/vllm (e.g. `chorais/cognition/provider/openai.py:20-40`) + real PEC error envelope/classifier/mapping/retry/drift modules; `local.py` is an intentional offline echo stub default (`chorais/cognition/provider/local.py:17-19`, `COGNITION_LOCAL_OFFLINE` default 1) | **real** (local = designed offline stub) | `cognition.provider.base/render` | Provider clients exist in cognition while chorais runtime has separate provider layer — two provider stacks |
| 27 | `provider_certification` | MPDC 1.0 multi-provider determinism certification | Real replay loops, drift analysis, 4×4 matrix, profiles, EE-1.0 runtime (5 modules) | **real** | self | Orphaned |
| 28 | `query` | QNC 1.0 query normalization | Real normalizer (NFC, null-byte rejection), SHA-256 hashing, parameter constraints, validator, EE-1.0 runtime (5 modules) | **real** | self | Two "Placeholder" metric fields in runtime integration (`chorais/cognition/query/query_runtime_integration.py:236,238`) |
| 29 | `registry` | Persona/cluster reference resolution + chord IR adapter | Real reference parsing, stdlib/hub/path resolution (`chorais/cognition/registry/resolve.py:44-317`), real chord IR compilation (`chord_adapter.py:136-183`) | **real** | `chord.stdlib.loader`, `chord.ir.*`, `chord.pipeline_v2.lowering`, `chord.parser.ast`, `chorais.scena.*`, `chorais.core_identity` | Imports private helpers consumed by `chord/cli_helpers/persona_resolver.py:15-20` — fragile private-API coupling |
| 30 | `renderer` | CEIT-1.1/1.2 CIC → provider prompt renderers | Real deterministic JSON/text rendering (despite "scaffolding" docstrings) (`chorais/cognition/renderer/json_renderer.py:10-71`, `text_renderer.py:10-60`) | **real** | stdlib | Consumes CIC 1.0 dict that no runtime path produces |
| 31 | `replay` | RDBC 1.0 replay determinism boundaries | Real classifier, drift detectors (latency/token/safety/memory/tool), RDE envelope, validator, EE-1.0 runtime (5 modules) | **real** | self | Overlaps `stress_tests/dst_drift_analyzer.py` and `runtime_orchestration/ode_drift_quantifier.py` drift semantics |
| 32 | `router` | CEIT-1.4 provider capability router | Real deterministic filtering + ranking (cost/latency/name) — TODO docstring stale (`chorais/cognition/router/provider_router.py:28-51` TODOs vs `:52-145` implementation) | **real** | stdlib | Operates on "Provider Registry v2" dict that nothing populates in runtime |
| 33 | `runtime_orchestration` | ROL/MES/DRE/EMM/OVC/OVC2/ODE/ELE 1.0 runtime orchestration | 44 real modules (~8.7k lines): schedulers, routing graphs/rules, mode models/enforcers, verification engines, failure handlers, EE-1.0 logging (`chorais/cognition/runtime_orchestration/rol_orchestrator.py:214` lines etc.) | **real** | self + `cognition.engine.exceptions` in some | Largest subsystem; zero imports from chorais/chord → fully orphaned; OVC vs OVC2 parallel verification stacks |
| 34 | `signals` | Signal contracts + dispatcher | Real but minimal: `SignalDispatcher.dispatch` validates and stores last signal only (`chorais/cognition/signals/__init__.py:36-47`); `SignalBus` stub separate in `engine/__init__.py:407` | **real (minimal)** | `cognition.engine.exceptions` | Two signal surfaces (`SignalDispatcher` vs `SignalBus`) |
| 35 | `simulation` | Cluster simulation & persona scoring | Real CLI (`chorais/cognition/simulation/cli.py:89`), simulator, evaluator, metrics, batch scoring | **real** | `cognition.engine.*`, stdlib | Shares `_build_context`/`_adapt_persona` boilerplate with `tools/` and `ui/` — copy-paste drift |
| 36 | `stress_tests` | DST 1.0 deterministic stress suite | Real cycle runner, drift analyzer, classifier, 12×12 scenario matrix, EE-1.0 runtime | **real** | self | Overlaps `replay/drift` and `runtime_orchestration/ode_drift_quantifier` |
| 37 | `tooling` | CTC-R 1.0 tool result contract | Real classifier, envelope, memory extraction, replay semantics, safety escalation (5 modules, dated 2026-07-13) | **real** | self | Duplicates safety-lattice (`tool_result_safety`) vs `safety-lattice-contract.md` semantics; own `MemoryItem` schema |
| 38 | `tools` | Dev tooling: benchmark, persona dashboard, trace viewer | Real CLIs driving `CognitionEngineRuntime` + renderer (`chorais/cognition/tools/benchmark.py:124`, `debug_personas.py:108`, `trace_viewer.py:76`) | **real** | `cognition.engine/runtime`, `cognition.trace` | Depend on engine facade whose subsystems are real; benchmark wraps runtime stage methods directly |
| 39 | `trace` | Deterministic trace engine + model | Real hash-chained event recording + canonical finalize (`chorais/cognition/trace/engine.py:27-138`), real `Trace/TraceModel` (`model.py:8-95`) | **real** | `cognition.engine.contracts` (TYPE_CHECKING) | `Trace` model duplicated in `engine/__init__.py:111` stub; chorais runtime has separate `RuntimeTraceEvent` |
| 40 | `ui` | Persona/cluster/trace TUI viewers | Real CLI + viewers + TUI helpers; uses `chord.cli_helpers.output_system` (`chorais/cognition/ui/cli.py:8-11`) | **real** | `chord.cli_helpers.output_system`, `cognition.ui.*` | Entry via `python -m cognition.ui` only; no console-script |
| 41 | `validator` | CEIT-1.3 CRC schema validator | Real CRC 1.0 validation (`chorais/cognition/validator/crc_validator.py:9-67`) | **real** | stdlib | "scaffolding" docstring stale |
| 42 | `verification` | Full-suite verification runner | Real pytest-subprocess suite runner + trace hash collection + tranche session log (`chorais/cognition/verification/runner.py:45-130`, `session_log.py:13`) | **real** | stdlib, subprocess | Runs `tests/cognition/**` patterns; depends on repo layout |
| 43 | `weights` | Weight composition | Real persona/cluster weight composition, averaging, effective-weight application (`chorais/cognition/weights/engine.py:32-153`) | **real** | `cognition.engine.contracts` | Stale skeleton docstring `:28` |

**Package-root file:** `chorais/cognition/execution_integration.py` — REAL, fully implemented 5-stage semantic pipeline + 6 CLI-command handlers + global registry (`chorais/cognition/execution_integration.py:59-296,470-514`). Shallow heuristics (substring-based semantic tags `:166-170`, fixed scores `:234-236`) — functional but not a "cognition engine".
**Package `__init__`:** `chorais/cognition/__init__.py:1` = comment only; most subpackage `__init__.py` are 0-1 lines (no re-exports) — internal imports go via deep paths, which is why the `metadata/__init__.py` shadow stub silently wins for short imports.

**Count summary:** real 37 · partial 3 (`adapter`, `invocation`, `engine`) · stubbed 1 (`normalisation`) · mocked-stubbed 0 · spec-only 0 · empty-shell 0 (of 43).

---

## 2. Template A — Cognition Artefact Inventory

### 2.1 CEIT / CIET document artefacts

Git facts (verified): repo has only `main` (+`origin/main`); no CEIT branches survive as branches — CEIT history lives as docs/session-logs on main (`git branch -a`, `git --no-pager log --oneline -3`).

| Artefact | Location | Type | Status | Notes | Required Action M.1+ |
|---|---|---|---|---|---|
| CEIT tranche ledger (32 tranches CEIT-2.1→2.6.V2, all `status: complete`, `result: success`, test counts recorded) | `chorais/docs/design/cognition/ledger.json` | machine ledger (JSON) | **active** | Entries e.g. CEIT-2.5.0 210 tests (L59-106); CEIT-2.6.V2 ovc2 (L1592-1645). Ledger stops at 2.6 — no entries for 2.7/2.8 tranches | Reconcile ledger with docs for 2.7.0/2.7.1/2.8.5.4/2.8.10 which have reports but no ledger entries |
| CEIT-2.8.10 Runtime Performance Certification Implementation Report | `chorais/docs/CEIT-2.8.10-IMPLEMENTATION-REPORT.md` (373 lines) | implementation report | **implemented&active (code location UNKNOWN)** | "successfully implemented as a comprehensive Runtime Performance Certification Engine" (L1-6) | Locate the 2.8.10 code; verify against inspection report |
| CEIT-2.8.5.4 Mesh Stress Testing & Chaos Implementation Report | `chorais/docs/CEIT-2.8.5.4-IMPLEMENTATION-REPORT.md` (494 lines) | implementation report | **implemented (frontend+backend ~2,800 LOC, "COMPLETE" 2026-03-27); code location UNKNOWN** | L1-8 | Map to dashboards/ code; note date anomaly (March 2026 predates July 2026 tranche logs) |
| CEIT-TEST-0.1 Full Test Suite Drift Report | `chorais/docs/CEIT_TEST_0_1_FULL_REPORT.md` (323 lines) | drift analysis report | **implemented&active (analysis artefact)** | Generated 2026-07-16T10:04:40 — same timestamp embedded in `chorais/tests/results/CEIT/2.9.23/CEIT_TEST_0_1_SUMMARY.json` (`generated_at`) | Treat docs+JSON as one artefact pair; 16 HIGH / 17 MEDIUM drift files flagged |
| CEIT-2.7.0 Implementation Summary (5 distributed substrate modules + specs) | `chorais/docs/implementation-summary-ceit-2.7.0.md` (298 lines) | implementation summary | **partial / code location UNKNOWN** | "Phase 1 implementation files created" (L3-5) | Locate the 5 substrate modules; confirm implemented vs spec-only |
| CEIT-2.7.1 Distributed Modules Audit | `chorais/docs/audits/CEIT/CEIT-2.7.1-DISTRIBUTED-MODULES-AUDIT.md` (659 lines) | audit | **active audit artefact** | Scope: `chorais/runtime/` and `cognition/` (L1-5) | Use as evidence base for M.2 unification |
| CEIT-2.8.10 Deep Inspection Report | `chorais/docs/audits/CEIT/CEIT-2.8.10-INSPECTION-REPORT.md` (933 lines) | inspection | **active** | Focus: performance UI routes, distributed routing (L1-5) | Cross-check dashboards/ |
| CEIT-2.8.5.4 Completion Report | `chorais/docs/audits/CEIT/CEIT-2.8.5.4-COMPLETION-REPORT.md` (370 lines) | completion report | **implemented ("INFRASTRUCTURE COMPLETE", 99 tests passing, 2026-03-27)** | L1-5 | Verify 99 tests still present |
| CEIT-TEST-0.1 Diagnostic Report | `chorais/docs/audits/CEIT/CEIT_TEST_0_1_DIAGNOSTIC_REPORT.md` (569 lines) | diagnostic | **active** | Same drift analysis, deeper (2026-07-16T10:05:38) | Merge findings into M.0 report |
| CEIT-2.5.x/2.6.x session logs (23 files: 2.5.0→2.5.14, 2.6.0→2.6.5, 2.6.3.V1, 2.6.V2) | `chorais/docs/conversation_history/2026-07-13-*.md` + `2026-07-14-*.md` | session logs | **implemented&active (historical evidence on main)** | Exactly 23 files verified by listing; dates 2026-07-13/14 | Keep as provenance; index in tranche index |
| CEIT_TEST results JSONs | `chorais/tests/results/CEIT/2.9.23/{CEIT_TEST_0_1_SUMMARY.json, ceit_test_report.json}` | machine results | **active** | 1,522 test files / 21,008 cases; tranche_distribution Cognition:131, Unclassified:539 (SUMMARY.json fields) | Re-run classification to shrink "Unclassified" |
| CEIT 2.9.25 results dir | `chorais/tests/results/CEIT/2.9.25/.gitkeep` | empty dir | **empty-shell** | Only `.gitkeep` | Populate or remove |
| CIET-2.9 cognition-engine integration tests (21 tranche dirs 2.9.1-2.9.21 + final/summary/index/audit reports) | `chorais/conversation_history/CIET-2.9_cognition-engine-integration-tests/` (37 entries) | system-test flight evidence | **implemented&active** | `CIET-2.9-Final-Report.md`: "22/22 passed, Pass Rate 100%, 2026-08-20, production-ready for RC Freeze" (L1-11) | Note: these test the **chorais runtime** (Persona/Scena/Runtime locks), not the `cognition/` package — naming conflation risk |
| CIET-2.10 lock tranches (session logs + technical blueprints + reconciliation) | `chorais/conversation_history/CIET-2.10/` (74 files) | freeze/lock evidence | **implemented&active** | Reconciliation doc: 27/27 core tests pass, 22 canonical hashes locked; deferred: cross-engine integration tests, determinism safeguards, distributed consensus (L1-25) | Feed deferred items into Batch M scope |
| **CEIT vs CIET naming divergence** | docs use `CEIT-2.x` for implementation tranches; `CIET-2.9/2.10` for system-test/lock tranches; `cognition/e2e_envelope` docstrings use "CEIT-2.5.x" | naming | **finding** | Two expansions coexist (`Cognition Engine Integration Tests` vs `Chorais Engine Implementation Tranches` — exact expansions not documented, UNKNOWN) | Canonicalize in glossary; ledger.json uses CEIT only |

### 2.2 Cognition Engine code artefacts

| Artefact | Location | Type | Status | Notes | Required Action M.1+ |
|---|---|---|---|---|---|
| Cognition↔chorais execution integration (Phase 8B.9) | `chorais/cognition/execution_integration.py` | integration pipeline | **active** (real code) but **unwired** (only importer `chorais/cli/cognition_commands.py:17` is itself unwired) | 5-stage pipeline + 6 handlers (trace/profile/replay/determinism/lineage/distributed) `:303-464`; registry `get_cognition_registry` `:503` | Decide: wire into chorais CLI or fold into M.2 unification |
| Engine canonical stub contract | `chorais/cognition/engine/__init__.py:1-516` | contract stubs | **stubbed / spec-only core** | "implementations are stubs" `:7-8`; 34 NotImplementedError sites; `CognitionEngineRuntime.execute` raises `:492-513` | Reconcile with `engine/runtime.py` facade; pick one CognitionEngineRuntime |
| Engine contract models | `chorais/cognition/engine/contracts.py:1-177` | data models | **active** | Authoritative ref: `docs/design/chorais/cognition-engine-api.md` `:4-5` | Keep as canonical; delete `engine/__init__.py` duplicates |
| Engine exceptions | `chorais/cognition/engine/exceptions.py:14-165` | exception hierarchy | **active** | 19 exception classes | — |
| Engine runtime facade | `chorais/cognition/engine/runtime.py:36-163` | facade | **active** (works over real subsystems) | Self-wires 10 subsystems `:54-63`; `main()` delegates to `cognition.cli.main` `:166-169` | — |
| Orchestrator (12-stage pipeline) | `chorais/cognition/engine/orchestrator.py:35-417` | orchestrator | **active** (stale "MVP no logic" docstring `:52-55`; bodies real) | Calls validator/hooks/memory/behaviour/weights/consensus/metadata/trace | Fix docstring; add end-to-end test |
| Registry (resolve + chord adapter) | `chorais/cognition/registry/resolve.py:44-317`, `chord_adapter.py:136-183` | resolver | **active** | Only cognition surface imported by chord (via `chord/cli_helpers/persona_resolver.py:15`); that resolver itself has no production callers (only `chorais/tests/test_hitl_3_batch_a_persona_resolution.py:7`) | Wire persona_resolver into chord CLI or park it |
| Router (CEIT-1.4) | `chorais/cognition/router/provider_router.py:8-145` | provider router | **active** (in-package only; no runtime registry feed) | — | — |
| Replay (RDBC 1.0) | `chorais/cognition/replay/*.py` (5 modules, ~1,180 lines) | replay determinism | **active** (cognition-scoped) | Drift detectors + RDE envelope + EE-1.0 logs | Overlap-check vs ODE drift quantifier |
| Provider (clients + PEC 1.0) | `chorais/cognition/provider/*.py` (16 modules) | LLM clients + error contract | **active**; `local.py` offline echo by default | openai.py:20-40 real HTTP; dispatcher `:16-70` env-driven | Decide single provider stack vs chorais runtime's own |
| Trace (engine + model) | `chorais/cognition/trace/engine.py:17-141`, `model.py:8-95` | deterministic trace | **active** | SHA-256 event hashes, canonical finalize `:76-138` | — |

### 2.3 docs/design/cognition/ artefacts (21 files — read cross-checked)

| Artefact | Lines | Self-reported status | Cross-check vs code | Verdict |
|---|---|---|---|---|
| `ledger.json` | 1,645 | machine ledger, 32 tranches all complete/success | matches tests/cognition tree (130 test files) | **implemented&active** |
| `intake.md` | 2 | "# CEIT-1 Intake Prompt / This is a placeholder intake prompt for CEIT-1.11" | `tests/cognition/test_fastlane_compliance.py:13-17` searches for it | **spec-only (placeholder)** |
| `verify.md` | 2 | "# CEIT-1 Verification Prompt / placeholder" | consumed by fastlane tests | **spec-only (placeholder)** |
| `cognitive-execution-contract.md` (CEC 1.0) | 68 | defines deterministic/replayable execution steps | analogues implemented in `engine/orchestrator.py` + `runtime_orchestration/ele_*`; no direct CEC module | **partial** |
| `cognitive-input-contract.md` (CIC 1.0, Final) | 208 | canonical input envelope | consumed by `renderer/*`, `crc_assembler`, `test_contract_compliance_x11x.py` — but no runtime producer | **implemented (package-scoped), orphaned** |
| `cognitive-memory-contract.md` (CMC 1.0) | 34 | memory extraction rules | extended by MESC 1.0 (`memory/memory_item_schema.py:16-62`) | **implemented-extended (superseded by MESC)** |
| `cognitive-persona-contract.md` (CPC 1.0) | 47 | persona metadata semantics | `persona/model.py:27` + CEPS modules; chorais runtime uses its own PersonaBundleLoader | **partial (parallel persona systems)** |
| `cognitive-replay-contract.md` (CRC-R 1.0) | 19 | replay requirements | implemented via `replay/*` + `tooling/tool_result_replay.py` | **implemented** |
| `cognitive-response-contract.md` (CRC 1.0 Final Locked) | 173 | canonical output envelope | `crc/crc_assembler.py:13`, `crc/execution_wrapper.py:23`, `validator/crc_validator.py:9` + tests | **implemented** |
| `cognitive-safety-contract.md` (CSC 1.0) | 20 | risk/confidence/dissent fields | fields in CRC assembler; escalation in `tooling/tool_result_safety.py`, `invariants/safety_invariants.py` | **implemented (thin doc, extended by lattice)** |
| `cognitive-semantic-contract.md` (CEIT-2.1) | 70 | semantic layer table over CEIT-1 | no direct code; governance/consistency doc (`analysis/contract_consistency_checker.py:8` checks contract consistency) | **spec-only (governance doc)** |
| `cognitive-tooluse-contract.md` (CTC 1.0) | 23 | tool invocation structure | extended by CTC-R 1.0 `tooling/*` | **implemented-extended** |
| `safety-lattice-contract.md` (CEIT-2.3) | 101 | 4-level lattice, escalation/override tokens | partial enforcement in `tooling/tool_result_safety.py:42-207` (escalator, override tokens) + invariants | **partial** |
| `execution-envelope-contract.md` (EE-1.0, Final Locked) | 254 | governance wrapper, audit-ready | EE logging implemented pervasively in cognition (every `*_runtime_integration.py` has EE log entries) + `crc/replay_envelope.py:17`; **collides with NATOS v1/v2 grammars in chorais** | **implemented (cognition side) — grammar duplication** |
| `execution-layer-enforcement-contract.md` (ELEC 1.0) | 1,089 | header `Status: DESIGN` (L5) | code exists: `runtime_orchestration/ele_*` 6 modules + `memory/memory_runtime_integration.py:237` ExecutionEnvelopeExtension | **implemented — doc status stale** |
| `cognition-engine-determinism-charter.md` (CEDC 1.0) | 209 | constitutional determinism invariants | enforced in `runtime_orchestration/ode_*` (determinism engine/gates) + `tests/cognition/test_determinism_regression.py:1-16` | **implemented (partial)** |
| `contract-hardening-plan.md` (CEIT-2.4.3) | 821 | `Status: DESIGN-ONLY (Implementation in CEIT-2.5+)` (L4-5) | its 13 gaps were executed as CEIT-2.5.x per ledger.json | **spec-only → superseded by execution** |
| `gap-to-prompt-mapping-governance-impact.md` (CEIT-2.4.3) | 391 | G1-G13 mapping table | same as above | **spec-only → superseded** |
| `persona-behavioural-invariants.md` (CEIT-2.2) | 63 | identity/behaviour-state/intent invariants | `behaviour/engine.py:30`, `persona/persona_state_*`, `invariants/persona_invariants.py:13` | **implemented** |
| `runtime-enforcement-flow-failure-modes.md` (CEIT-2.5) | 529 | execution flow + failure modes | `runtime_orchestration/ele_*/ode_*` failure handlers | **implemented** |
| `tool-invocation-behavioural-contract.md` (CEIT-2.4) | 64 | tool intent/schema/context invariants | `tooling/tool_result_classifier.py:27`, `invariants/tool_invariants.py:13` | **implemented** |

**Related design set** (cross-ref from code): `chorais/docs/design/chorais/cognition-engine-api.md`, `cognition-engine-folder-structure.md`, `cognition-engine-integration.md`, `cognition-engine-mvp-plan.md`, `persona-cognition-engine.md` — all five self-report "**CCE is not yet implemented**" in their Runtime Implementation Status headers (e.g. api.md L3-4, persona-cognition-engine.md L3-4) while `engine/runtime.py` + orchestrator + subsystems exist and are tested. Spec status lines are stale — the specs' "not yet implemented" claim contradicts observable code.

---

## 3. Template B — Cognition CLI Flow Map

### 3.1 Route registry (as defined vs as wired)

| Route | Defined at | Wired into a live parser? | Evidence |
|---|---|---|---|
| `chorais cognition run\|explain\|inspect <file>` + standalone `cognition run\|explain\|inspect <file>` | `chorais/cli/cognition_commands.py:176-245` (`setup_cognition_commands`, `setup_cognition_standalone_commands`) | **NO — dead code.** Repo-wide grep for the three setup/execute functions matches only their own definitions | grep result: only `cognition_commands.py:176,215,252` |
| `execute_cognition_command` (NATOS v2 emission) | `chorais/cli/cognition_commands.py:252-298` | **NO — never imported** | same grep |
| `chorais cognition run\|explain\|inspect\|trace\|replay` (query-style) | `chorais/cli/cognition_integration.py:59-226` (`register_cognition_subcommand`) | **NO — dead code**, and handlers are **mocked** (below) | grep: only `cognition_integration.py:59` |
| `cognition run` (engine CLI) | `chorais/cognition/cli/main.py:174-205` | **YES** via `python -m cognition.cli` (`chorais/cognition/cli/__main__.py:1-5`) — but **no console script** in `chorais/pyproject.toml:22-27` (scripts: chord, chord-sanity, chord-test-all, chorais, chorais-web) | pyproject read |
| `python -m cognition.ui` / `python -m cognition.simulation` | `chorais/cognition/ui/__main__.py:1`, `chorais/cognition/simulation/__main__.py:1` | YES (module entry points) | — |
| `chorais` CLI surface | `chorais/cli/main.py:138` subparsers: run, workspace*, exec-scena, validate-chord, debug, trace (timeline/stream/inspect/filter), profile, distributed, replay, determinism, lineage, validate, abyss*, registry*, governance*, sutarti, web, presence | **No `cognition` subcommand registered anywhere in main.py** (grep "cognition" in main.py → 0 hits) | main.py read + grep |

### 3.2 Flow per command

**A. `python -m cognition.cli run [--provider X] [--persona ...] [--cluster ...] [--query ...]`** — REAL path (code-complete; not executed per rules):
1. `chorais/cognition/cli/main.py:174-205` parser (`--provider` choices incl. openai/azure/local/gemini/claude/ollama/vllm `:180-184`; global flags via `chorais/cli/argparse_utils.py:28` with local fallback `:26-37`).
2. `run()` `:100-131`: `CognitionEngineRuntime()` → `resolve_persona_reference`/`resolve_cluster_reference` (`chorais/cognition/cli/resolve.py:13-38` → `cognition/registry/resolve.py:289`).
3. `runtime.execute` → `chorais/cognition/engine/runtime.py:77-96` → `orchestrator.execute` (`orchestrator.py:84-121`, 12 stages) over **real** subsystems (io/trace/behaviour/weights/consensus/metadata/hooks/memory/governance all implemented).
4. Selects persona, builds persona prompt (`main.py:77-97`), invokes LLM client (`:140-141`) — real HTTP clients (`provider/openai.py:20`), offline echo for `local` (`provider/local.py:17-19`).
5. Truncation detection (`provider/truncation.py:22`) + plain-text prints `:163-170`. **No NATOS envelope emitted on this path** (uses `print`).
Verdict: **real**, modulo unrun.

**B. `chorais cognition run|explain|inspect <file>` (Phase 8B.10)** — REAL code, UNWIRED route, MOCKED-ADJACENT semantics:
1. Handlers `chorais/cli/cognition_commands.py:28-169`: read file → `get_cognition_registry().get_handler("trace")` for **run** (`:47-61` — note: `run` reuses the **trace** handler; profile/determinism/lineage/distributed handlers are dead weight) or fresh `CognitionSemanticPipeline` for explain/inspect (`:95-109`, `:143-157`).
2. `execute_cognition_command` `:252-298`: handler result → `get_natos_envelope_v2(execution_id=args.execution_id, namespace=..., envelope_type=NatosEnvelopeType.LANGUAGE_EXPLAIN)` → `envelope.runtime_result = result` → `set_governance(pass|fail, "none", "ok")` → `format_envelope` (`chorais/cli/envelope_formatter.py:380`).
3. Envelope emission is **REAL** (`chorais/natos/natos_envelope_v2.py:375-386` factory; canonical dict/sort/hash `:208-296`) — but `args.envelope_version/namespace/execution_id` are never added by the cognition subparsers (`:191-212` add only `file`); they would only exist if a parent parser provided them. Since the route is never registered, this is **UNKNOWN at runtime / latent AttributeError**.
Verdict: **unwired (dead) + real code + missing flag wiring**.

**C. `chorais cognition run|explain|inspect|trace|replay` (integration layer)** — MOCKED-STUBBED, UNWIRED:
- `handle_cognition_run` returns hardcoded `"Cognition query execution placeholder"` (`chorais/cli/cognition_integration.py:243-250`) after pointlessly instantiating the real runtime `:241`.
- `handle_cognition_explain` returns fixed 4-stage fake steps `:290-299`.
- `handle_cognition_inspect` returns hardcoded persona/cluster/provider registry data `:327-341`.
- `handle_cognition_trace` returns fake fixed-timestamp events ("2026-09-08T14:00:0xZ") `:376-386`.
- `handle_cognition_replay` always returns `replay_status: complete, trace_hash_match: True` `:413-419` (determinism verdict is a constant).
- Uses NATOS **v1** types (`from chorais.natos import NatosEnvelopeType` `:16`; `OUTPUT_JSON`/`REGISTRY_INSPECTION` exist only in v1 enum `chorais/natos/natos_envelope.py:73,79` and `:52`).
Verdict: **mocked-stubbed + dead**.

**D. `chorais trace|profile|replay|determinism|lineage|distributed` (B3 Trace Viewer v1 / Profiler v1 / etc.)** — REAL, envelope-based, **no cognition involvement**: registered `chorais/cli/main.py:397-489`; none import cognition (repo grep: only 3 chorais files import cognition at all). The `execution_integration.py` docstring "Integrates the cognition inference engine into: trace, profile, replay, determinism, lineage, distributed commands" (`execution_integration.py:3-5`) is therefore **aspirational/stale** — the integration exists only through unwired `cognition_commands.py`.

**NATOS v2 envelope (`chorais/natos/natos_envelope_v2.py`):** real, complete dataclass with `natos_version/envelope_version/envelope_type/execution_id/trace_id/namespace/engine_id/llm_providers/metadata/fragment_versions/abyss_refs/governance/runtime_result/source_file` (`:137-181`); `get_natos_envelope_v2` factory `:375-386`; `NatosEnvelopeType` 9 values `:32-42`; deterministic `to_canonical_hash` `:293-296`; YAML fallback `:260-291`. Caveat: `metadata.deterministic` hardcoded `True` `:196` regardless of actual determinism; `cli_version` from env `:203-206`.

### 3.3 Integration points checklist

| Integration point | Status |
|---|---|
| `get_cognition_registry` "trace" handler (`execution_integration.py:503-514`) | real code; consumed only by unwired `cognition_commands.py:47` |
| `CognitionSemanticPipeline.initialize/execute` (`execution_integration.py:85-296`) | real (heuristic stages); consumed by unwired handlers + explain/inspect |
| `chorais/cli/main.py` wiring of `setup_cognition_commands` / `setup_cognition_standalone_commands` / `execute_cognition_command` | **MISSING** (0 grep hits in `chorais/cli/main.py`) |
| Standalone `cognition` console script in `pyproject.toml` | **MISSING** (`chorais/pyproject.toml:22-27`) |
| `unified_executor` CLIExecutor (NATOS v2 wrapping, `chorais/cli/unified_executor.py:25-80`) | real; mentions cognition as a `cli_name` `:38` but no cognition caller found |

---

## 4. Top-layer integration map (`from cognition` / `import cognition` in chorais/ + chord/)

| Import site | What it imports | Flow | Verdict |
|---|---|---|---|
| `chorais/cli/cognition_commands.py:17` | `cognition.execution_integration.get_cognition_registry` | file-analysis commands → semantic pipeline → NATOS v2 | **real flow, dead route** (module never imported by main.py) |
| `chorais/cli/cognition_integration.py:37,50` | `cognition.engine.runtime.CognitionEngineRuntime`, `cognition.engine` | lazy runtime load; then returns placeholder dicts | **mocked + dead route** |
| `chord/cli_helpers/persona_resolver.py:15-20` | `cognition.registry.resolve` (incl. private `_version_candidates`, `_persona_key_candidates`) | persona SemVer shortname resolution | **real code, no production callers** (only `chorais/tests/test_hitl_3_batch_a_persona_resolution.py:7`) |
| `chorais/natos/natos_envelope_v2.py` (chorais-owned) | n/a — consumed by `cognition_commands.py:18-20` and `unified_executor.py` | envelope emission | **real** |
| `cognition/registry/resolve.py:1-...` | `chord.stdlib.loader`, `chord.ir.*`, `chorais.scena.*`, `chorais.core_identity` | cognition → chorais/chord inward integration | **real** |
| `cognition/ui/cli.py:8` | `chord.cli_helpers.output_system` | UI output formatting | **real** |
| `cognition/debugger/adapter.py` / `bridge.py` | `chorais.runtime.runtime_classes`, `chorais.runtime.runtime_debugger_v1` | trace ↔ runtime debugger bridge | **real** |

**ECOS / Persona / runtime verdict:** no module under `chorais/runtime`, `ensemble/`, `presence/`, or ECOS surfaces imports `cognition` at all (repo-wide grep over `chorais/ ensemble/ chord/` returned only the 5 sites above). The live persona/runtime execution path (PersonaBundleLoader, PersonaExecutor, DeterministicRuntime, ECE per `conversation_history/CIET-2.10/CIET-2.10-reconciliation-suggestions.md:14-16`) does **not** route through the `cognition/` package. The Cognition Engine is currently an **adjacent implementation**, not the runtime substrate — the exact inversion of the CEDC charter's claim that "All higher-level systems — personas, Chord, Sutarti, governance... depend on its determinism" (`docs/design/cognition/cognition-engine-determinism-charter.md:5-7`).

---

## 5. Duplication & fragmentation risks

| Risk | Evidence | Unify in |
|---|---|---|
| **Two CognitionEngineRuntime classes** — stub (`engine/__init__.py:455`, execute raises) vs facade (`engine/runtime.py:36`, wired) | `chorais/cognition/engine/__init__.py:455-513` vs `engine/runtime.py:36-163` | M.2 |
| **Two persona/cluster model sets** — `engine/__init__.py:22-39` vs `engine/contracts.py:19-52` (+ loaders `persona/model.py`, `cluster/model.py`) | same | M.2 |
| **Duplicated subsystem stubs in `engine/__init__.py`** — ConsensusEngine `:345`, GovernanceAuthorityArbiter `:328`, MetadataPropagationEngine `:355`, HookOrchestrationRuntime `:364`, EphemeralMemoryManager `:392`, WeightCompositionEngine `:296`, PersonaPromptBuilder `:417`, DeterministicTraceEngine `:440`, SignalBus `:407` — each shadowing the real implementations in `consensus/`, `governance/`, `metadata/`, `hooks/`, `memory/`, `weights/`, `prompt_builder/`, `trace/` | list verified | M.2 |
| **Third MetadataPropagationEngine** — naive dict-merge stub in `metadata/__init__.py:4-13` shadows `metadata/engine.py:19` for short imports | verified | M.2 |
| **Two "cognition run" semantics** — engine CLI (`cognition/cli/main.py:100`, query+provider) vs file CLI (`chorais/cli/cognition_commands.py:28`, file pipeline); plus mocked integration variant (`cognition_integration.py:229`) | verified | M.3 |
| **Envelope grammar zoo** — NATOS v1 (`chorais/natos/natos_envelope.py:24-79`, 8 kinds incl. OUTPUT_*/CALL_*/MESSAGE_*), NATOS v2 (`natos_envelope_v2.py:32-42`, 9 types), cognition EE-1.0 (`docs/design/cognition/execution-envelope-contract.md`), cognition ECE 1.0 (`e2e_envelope/*`), cognition RDE 1.0 (`replay/replay_envelope.py:187`), PWIV 1.0 violation envelope (`pipeline_invariants/pipeline_violation_envelope.py:239`) | verified | M.3 |
| **`execution_integration.py` mirrors chorais commands** — handlers named trace/profile/replay/determinism/lineage/distributed while real chorais commands of the same names (`chorais/cli/main.py:397-490`) are envelope-based and cognition-free | verified | M.3 |
| **Provider stack duplication** — cognition `provider/` HTTP clients + `router/provider_router.py` vs chorais runtime provider/routing layers ( chorais-internal) | cognition side verified; chorais-side provider surface not itemized here (UNKNOWN detail) | M.3 |
| **Drift/mocked drift in docstrings** — at least 14 modules carry "All method bodies must raise NotImplementedError()" skeleton docstrings while bodies are real (behaviour `:26`, weights `:28`, consensus `:27`, memory/manager `:23`, metadata `:26`, hooks `:26`, governance `:24`, epistemic_ops `:26`, persona/model `:20`, cluster/model `:20`, io `:32`, prompt_builder/persona `:27`, trace `:23`, engine/orchestrator `:54`) | grep-verified | M.2 doc pass |
| **Two persona state systems** — cognition CEPS 1.0 (`persona/persona_state_*.py`, 5 modules) vs chorais runtime persona engine locked in CIET-2.10.1.1 | evidence: CIET-2.10 recon `:8-12` | M.3 |
| **Two verification stacks** — OVC 1.0 (4 modules) vs OVC 2.0 (6 modules) in `runtime_orchestration/` | file listing | M.2 |
| **Shadow analysis** — `cognition/analysis/placeholder_gap_detector.py:8` scans for placeholders but its findings are not surfaced anywhere (UNKNOWN if ever run in CI) | — | M.2 |

---

## 6. tests/cognition/ coverage map

130 test files total (`find tests/cognition -name "test_*.py" | wc -l` → 130).

| Area | Files | What they exercise | Gap vs contracts |
|---|---|---|---|
| `runtime_orchestration/` (45) | test_{rol_*, mes_*, dre_*, emm_*, ovc_*, ovc2_*, ode_*, ele_*} | 1:1 unit coverage of ROL/MES/DRE/EMM/OVC/OVC2/ODE/ELE modules — matches ledger tranches 2.6.0-2.6.5, 2.6.V2 test summaries | No cross-layer orchestration test (OVC engine is unit-tested, not run end-to-end) |
| `contracts/` (5) | CEG 1.0 modules | version/diff/compat/guard/runtime-integration | No test binds CEG to actual contract files under docs/ |
| `e2e_envelope/` (5) | ECE builder/schema/serializer/validator/runtime | ECE 1.0 in isolation | ECE never exercised with real CEIT-2.5.x subsystem outputs |
| `fault_injection/` (5) | FIM vectors/engine/matrix/classifier/runtime | unit logic | No injection into a live pipeline |
| `final_verification/` (5) | FVC matrix/engine/bundle/runtime | unit logic | Certification runs on synthetic data only |
| `invariants/` (9) | SIT 1.0: 7 domains + base + runtime | invariant checks | Invariants not wired to any executor outside their own module |
| `pipeline_invariants/` (4) | PWI engine/graph/runtime/violation envelope | unit logic | Abstract checker raise paths (`pipeline_invariant_engine.py:82,86`) covered only via Default checker |
| `provider_certification/` (5), `stress_tests/` (5) | MPDC / DST | unit logic | No real-provider replay loops |
| Root-level (~30) | e.g. `test_contract_compliance_x11x.py` (749 lines: CIC/CEC/CRC/CMC/CPC/CSC/CTC/EE/CEDC schema compliance), `test_determinism_regression.py` (536: determinism/replay/trace-hash), `test_persona_state_*.py` (5 CEPS suites), `test_query_*`, `test_replay_*`, `test_tool_result_*`, `test_provider_error_*`, `test_e2e_pipeline.py`, `test_fastlane_compliance.py`, `test_determinism_regression.py`, `test_crc_assembler.py`, `test_crc_validator.py`, `test_json_renderer.py`, `test_text_renderer.py`, `test_execution_wrapper.py`, `test_placeholder_gap_detector.py`, `test_provider_adapter.py`, `test_provider_invoker.py`, `test_provider_router.py`, `test_provider_normaliser.py` | CEIT-1.x + CEPS + PEC + QNC + CTC-R | see gaps below |

**Explicit gaps:**
- `test_e2e_pipeline.py:4-6` self-declares "minimal scaffolding; they do not enforce contract logic" — the only "pipeline e2e" test is explicitly not e2e.
- **No test executes `CognitionEngineRuntime.execute` end-to-end** (engine facade + orchestrator + subsystems) — largest single gap (`engine/runtime.py:77`).
- **No test covers `chorais/cli/cognition_commands.py` or `cognition_integration.py` handlers** (dead code has zero direct tests; UNVERIFIED whether any test imports them — none found by grep).
- **No test covers `cognition/cli/main.py` run flow** (the only wired cognition CLI).
- `test_provider_normaliser.py` tests a module that returns `{}` (`normalisation/provider_normaliser.py:231`) — tests certify a stub.
- CEIT-2.7/2.8 cognition-adjacent code has no tests/cognition presence (UNKNOWN where those modules live).
- `tests/cognition/__pycache__` shows 84 cached test files vs 30 root-level sources — stale caches of renamed/moved tests (hygiene note only).

---

## Key findings for M.2/M.3 (most important first)

1. **The `cognition/` package is architecturally orphaned from the chorais runtime**: zero imports from `chorais/runtime`, `ensemble/`, ECOS or Persona surfaces; the live persona/runtime stack (CIET-2.10 locks) never routes through cognition. All integration claims are aspirational.
2. **All three cognition CLI routes are unwired**: `setup_cognition_commands`/`setup_cognition_standalone_commands`/`execute_cognition_command` (`chorais/cli/cognition_commands.py:176,215,252`) and `register_cognition_subcommand` (`chorais/cli/cognition_integration.py:59`) have zero importers; `chorais/cli/main.py` has no cognition references; pyproject has no `cognition` console script.
3. **`chorais/cli/cognition_integration.py` is fully mocked** — hardcoded placeholder run results, fake trace timestamps, hardcoded registry, replay always `trace_hash_match: True` (`:243-419`).
4. **`cognition/engine/__init__.py` is a parallel stub universe** (34 NotImplementedError sites, duplicated models/subsystems) sitting next to a real facade (`engine/runtime.py`) + real orchestrator + 10 real subsystem engines — the engine exists twice, once dead, once alive.
5. **`engine/orchestrator.py` docstrings lie** ("No logic is implemented", `:52-55`) while bodies are fully implemented; 14 subsystem modules carry the same stale skeleton docstrings — systematic doc drift.
6. **The CEIT-1.x structural pipeline is broken mid-chain**: normalisation (1.7) returns `{}` (`provider_normaliser.py:231`), adapter (1.6) and invocation (1.5) only call injected callables — no stage actually reaches a provider; CEIT-1.8/1.9/1.3 (crc/wrapper/validator) are real but starve without 1.5-1.7.
7. **`execution_integration.py` (Phase 8B.9/8B.10) is real but shallow** — semantic analysis by substring matching and fixed scores (`:166-170`, `:234-236`); and its `run` handler reuses the `trace` handler (`cognition_commands.py:47-48`).
8. **NATOS v1 vs v2 vs EE-1.0 vs ECE-1.0 envelope grammars coexist**; cognition integration layers use v1 types (`cognition_integration.py:16`) while `cognition_commands.py` uses v2 (`:18-20`) — envelope unification is a hard M.3 dependency.
9. **NATOS v2 hardcodes `deterministic: True`** (`natos_envelope_v2.py:196`) — envelope metadata asserts determinism regardless of execution reality.
10. **CEIT vs CIET naming divergence** — CEIT (implementation tranches, ledger.json) vs CIET (system-test/lock tranches, conversation_history) for the same cognition-engine lineage; also CEIT-2.7.0/2.7.1/2.8.5.4/2.8.10 have reports but no ledger entries.
11. **All 5 CCE design docs self-report "CCE is not yet implemented"** (`docs/design/chorais/cognition-engine-api.md:3-4` et al.) while partial implementations + 130 test files exist — spec status lines are stale and would mislead M.1 planning.
12. **Test coverage is unit-shaped, not integration-shaped**: no test runs `CognitionEngineRuntime.execute`, none exercise the dead CLI routes, and `test_e2e_pipeline.py` self-declares it enforces nothing (`:4-6`).
13. **`chord/cli_helpers/persona_resolver.py` → `cognition.registry.resolve` is real but caller-less** (only `tests/test_hitl_3_batch_a_persona_resolution.py`), and it imports cognition **private** functions (`:17-20`) — fragile seam for Batch M wiring.
14. **OVC vs OVC2 and CEPS-vs-runtime-persona are shadow stacks** to reconcile before grammar unification (M.2/M.3).
15. **`cognition/metadata/__init__.py` shadow stub** (naive dict-merge) silently replaces the real `metadata/engine.py` implementation for short imports — small but sneaky correctness trap.

## Mocked / stubbed / missing register

| Artefact | Evidence | Impact on M.3 |
|---|---|---|
| `chorais/cli/cognition_integration.py` — all 5 handlers mocked | `:243-250` placeholder result; `:290-299` fake steps; `:327-341` hardcoded registry; `:376-386` fake trace; `:413-419` replay always complete/hash-match | Any M.3 CLI unification must delete or re-implement before exposing `chorais cognition` |
| `setup_cognition_commands` / `setup_cognition_standalone_commands` / `execute_cognition_command` never registered | grep: only self-definitions; `chorais/cli/main.py` 0 hits | Route wiring is M.3 work item; else commands don't exist |
| No `cognition` console script | `chorais/pyproject.toml:22-27` | Standalone cognition CLI reachable only via `python -m` |
| `cognition/normalisation/provider_normaliser.py` returns `{}` | `:24` skeleton docstring; `:188-230` TODOs; `:231` return | CEIT-1.x chain cannot produce real normalised responses; blocks CRC assembly pipeline realism |
| `cognition/adapter/provider_adapter.py` placeholder invoke | `:95-100` | No real provider invocation through adapter layer |
| `cognition/invocation/provider_invoker.py` placeholder invoke | `:91-99` | Same as above for invocation layer |
| `cognition/engine/__init__.py` full stub contract | `:7-8` + 34 NotImplementedError sites (L240-513) | Dead parallel API; must be reconciled/deleted in M.2 |
| `CognitionSemanticPipeline` shallow heuristics | `execution_integration.py:166-170` substring tags; `:234-236` fixed scores | "Cognition run" outputs are heuristic, not inference; rename or deepen |
| `local` provider offline echo default | `provider/local.py:17-19` (env default 1) | Default `cognition run --provider` path returns truncated echo, not model output |
| `query_runtime_integration.py` placeholder metrics | `:236,238` "Placeholder" fields | QNC runtime logs carry placeholder metrics |
| `intake.md` / `verify.md` placeholders | 2-line files; referenced by `test_fastlane_compliance.py:13-25` | CEIT-1.11 fastlane flow is vacuous — prompts are placeholders |
| `tests/results/CEIT/2.9.25/` empty (`.gitkeep` only) | dir listing | CEIT-2.9.25 results never materialized — UNKNOWN cause |
| Missing: main.py cognition wiring; console script; e2e runtime test; CEIT-2.8.x code location | Sections 3, 6 | Each is a concrete M.1+ verification/wiring task |
| EE-1.0 replay wrapper emits `uuid4` replay ids | `cognition/crc/replay_envelope.py:36-37` | Violates CEDC determinism charter expectations for replay lineage |

*End of draft A. All citations relative to repo root; `chorais/` prefix = repo-root package dir per path convention. UNKNOWN items explicitly marked inline.*