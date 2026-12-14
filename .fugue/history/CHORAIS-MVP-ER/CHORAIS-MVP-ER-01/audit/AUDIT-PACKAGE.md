# AUTHORITY-CHORAIS-MVP-ER-WS1-SEMANTIC-REALISATION-AUDIT-01 — Audit Package

**Commission:** Bidirectional Chord and Chorais Execution Semantics Audit
**Authority:** Calum Shaw-Mackay · **Executor:** Zed
**Proposed tranche:** CHORAIS-MVP-ER-01 · **Workstream:** WS-1
**Classification:** Read-only architecture, implementation and historical-acceptance audit
**Record class:** Working State (staging; non-authoritative until promoted)
**Date:** 2026-12-12 · **Repository baseline:** `chorais` branch `main` @ `5ddbb88c` (clean of tracked modifications; untracked working files present, none created by this audit beyond this package)

**Method:** Four parallel read-only investigation streams (Audit A Chord-side; Audit B runtime-side; Audit C historical-acceptance integrity; Audit D execution-stack/G-14 evidence), synthesised by the Executor. One read-only compile+run verification of `examples/chord/basic.chord` through the bootstrap pathway was performed by Audit B (no mutation; no servers started; no credentials used). All classifications are evidence-cited `path:lines` at HEAD `5ddbb88c`.

---

## 0. Headline Findings (read first)

**H-1. Chord's executable surface divides into four fidelity layers, and the system is faithful only through part of Layer 3.** Every fidelity loss in the Chord→runtime pathway occurs at one of five identifiable points (§2). The composition core (scena/stage graph, sequential order, transitions, metadata-sourced providers/memory, tool stages **when anchored**) is genuinely Chord-executable; the persona/cluster/cognition/parallel/governance-envelope surface is declared, parsed, and largely validated, then lost at Layer 0–2 before any executor sees it.

**H-2. G-14's premise is corrected: there is no stale Engine stack.** No staleness, deprecation or fence flag exists on the runtime `ExecutionEngine`/`AssemblyExecutor`/`ClusterExecutor`/`PersonaExecutor` machinery (`runtime/execution_engine.py` is a **frozen API symbol** in `api_freeze_manifest.json`). The prior assessment's "stale-flagged Engine stack" conflated XM8 hash-pinning and the (record-authority-removed) ChorusExecutor surface fence with deprecation. The real structure is: one canonical Chord-reachable loop, one rich but Chord-unreachable runtime stack, one cognition stack behind delegation bridges, and several genuinely test-only/mock-first duplicates (§6). G-14 is therefore a *wiring and precedence* decision, not a rescue decision — which materially lowers its risk.

**H-3. The stacks are less disconnected than previously recorded.** `POST /api/execute` (sutarti) bridges the operator origin to BOTH the bootstrap loop (chord-file mode) and the full cognition pipeline (actor/provider mode); the runtime stack reaches cognition internally via `PersonaExecutor._invoke_cognition_delegation`; `chorais cognition run` is CLI-reachable. The precise disconnection is: **no Chord-authored construct dispatches to persona/cluster/consensus machinery on the bootstrap pathway** (§6.4).

**H-4. Historical acceptance classifications quantified.** Of the 14 material execution-capability claims reviewed: 2 VALID-END-USER (one bounded certified demo; one single-capability CLI corpus), 6 VALID-CONTRACT, 4 VALID-COMPONENT, 1 VALID-TEST-ONLY, plus one recorded OVERSTATED precedent corrected by a dedicated alignment programme. The canonical plugin-chain proof (ECOS-HELLO) is **VALID-CONTRACT**: the plugin's behaviour module is recorded as "importable, not platform-executed" — it must not be cited as evidence that plugin capabilities execute (§5).

**H-5. The smallest coherent convergence path is bootstrap-canonical convergence with delegation bridges (Option A′ + selective consolidation).** The bootstrap loop is the canonical governed path (ECOS-A AO-3), has the deepest test estate, and the delegation-bridge pattern it needs is already proven twice (ChorusExecutor; sutarti congregation). See §7 for the full comparison and recommendation.

**H-6. Governance refusal and consensus are real but must be attributed correctly.** Refusal: `DefaultToolGovernanceEnforcer` decision point `chorais/runtime/tool_invoker.py:167–179`, unit-tested green. Consensus with dissent/veto: `cognition/consensus/engine.py:55–107` (veto at dissent_ratio > 0.66), reachable only via delegation routes. `ClusterExecutor`'s arbitration is **explicitly not consensus** (`first_non_empty`, `cluster_executor.py:84–91`, O-R10 prohibition in code). Any MVP claim must name the right mechanism (§4).

---

## 1. AC-01 Repository Baseline

| Repository | Branch | HEAD | Working tree (relevant) |
|---|---|---|---|
| chorais | main | `5ddbb88c` — "preserve(ecos-f17): record WS-G post-baseline preservation SHAs" | Untracked: prior assessment package, tranche-candidates, this audit directory |
| tree-sitter-chord | main | `1ac2930` — "Pin grammar rev to commit SHA" | clean |
| lattice | main | `d50c2f8` — "preserve(ecos-f17): accepted WS-G runtime baseline" | untracked interview-session files |

**Topology (current, discovered):** `chord/` = Chord language (grammar/, parser/, ir/, lowering/, expansion/, validation/, bootstrap/, emitter/, stdlib/, tools/, cli.py). `chorais/` = runtime (runtime/, scena/, cognition/, execution/, cluster/, persona/, registry/, governance/, memory/, providers/, cli/, execution/governor/). `sutarti/` = operator API + engine services. `presence/` = SvelteKit UI. `.fugue/` = governance estate.

---

## 2. D1 — Chord Executable Semantics Inventory & D2 — Consumption Matrix

### 2.1 The authoritative pipeline and the fidelity layers

```
chord/bootstrap/run_chord.py:612–798   run_chord_source()            [entry]
  └─ chord/bootstrap/chord_to_scena.py:279–354
       ├─ parse + IRBuilder.build_file_ir               (default scena synthesised :122–167)
       ├─ EffectiveIRBuilder.build_scena_effective_ir   chord/ir/effective_builder.py:3167–3262
       │     ← preserves ALL scena blocks (providers/memory/safety/ingress/allow/deny/
       │       resources/run/entry_stage/artifact_graph/governance_envelope/stage_order/
       │       concurrency_determinism/replay_metadata — fields at :3233–3262)
       ├─ ScenaAST.from_effective_ir   chorais/scena/ast.py:218–371   ← LAYER-1 DISCARD
       ├─ validate_scena → expand_scena → canonicalise → provenance → assembly lowering
  └─ build_runtime_context        chorais/runtime/context_builder.py:113–317
  └─ ExecutablePlanBuilder        chorais/runtime/executable_plan.py:152–421
  └─ DefaultRuntimeLoop + DefaultStageExecutor   ← LAYER-3 DISPATCH
```

**The four fidelity layers (reconciles Audit A vs Audit D framings — both correct at their layer):**

| Layer | Mechanism | Evidence |
|---|---|---|
| **L0 — Declaration exclusion** | Standalone `persona`/`cluster` decls never enter `ScenaEffectiveIR` (no persona/cluster fields; `chord_to_scena.py` contains zero persona references). They die before the materialisation hop. | `chord/bootstrap/chord_to_scena.py` (absence, grep-verified); `chord/ir/effective_builder.py:3233–3262` |
| **L1 — Field discard at materialisation** | `ScenaAST.from_effective_ir` reads only stages/transitions/invocations/stage-governance/registry-overlays/uses/metadata. It never reads `providers`, `memory`, `safety`, `ingress`, `allow`, `deny`, `resources`, `entry_stage`, `artifact_graph`, `governance_envelope`, `stage_order`, `concurrency_determinism`, `replay_metadata` — all silently discarded. | `chorais/scena/ast.py:218–371` (read-set verified); `chord/ir/effective_builder.py:3233–3262` |
| **L2 — Intra-stage routing loss** | Parallel qualifiers route invocations **exclusively** into `parallel_actions` and clear `invocations` (`chord/ir/builder.py:1134–1142`); the hop reads only `stage.invocations` → all parallel/barrier/deterministic/wait/aggregate semantics die. Authored `provider_id:` inside tool-call args rides as a plain argument, never extracted as selection. Unanchored stages get `kind="custom"`. | `chord/ir/builder.py:1134–1142, 1368–1369`; `chorais/scena/ast.py:236–250, 312–321` |
| **L3 — Dispatch non-consumption** | `DefaultStageExecutor` dispatches only `prompt|tool|decision|composite|terminal|error|custom`. No persona/cluster/memory kind → anchors are **loud** at runtime (`runtime.stage.unsupported_stage_type`); unanchored stages are `custom` → **"walk, not execute"** — invocations return success without executing. `config["invocations"]` has zero runtime consumers (grep-verified); runtime args come only from `input_bindings`, which the Chord path never populates. `provider_id` forced `"default"` for tool-kind stages (`ast.py:318–319`), binding to the first registered provider. | `chorais/runtime/stage_executor.py:159–181, 183–191, 263–288, 300–314`; `chord/bootstrap/run_chord.py:470–472` |
| **L4 — Registry-reconstruction loss** | Every registry-routed persona/cluster reconstruction rebuilds IR with `cognition={}` (6 sites). Authored cognition survives only while the original IR object stays on-path. | `cluster_executor.py:159`; `assembly_executor.py:463, 486`; `scena_executor.py:779, 790` (version also hard-coded "1.0.0"); `cognition/engine/runtime.py:141`; chord-side authoring confirmed `chord/ir/builder.py:1763–1792`; on-path consumption `persona_executor.py:1347–1354` |

### 2.2 D1 construct inventory with fates

Fates: **CONSUMED** / **CARRIED-NOT-CONSUMED** / **SILENTLY-DISCARDED** / **LOUD**. All citations at HEAD `5ddbb88c`.

**A1 Personas**

| Construct | Locus | Fate | Evidence |
|---|---|---|---|
| `persona > Name@ver { cognition{} config{} … }` (unified + legacy split decls) | `Chord.g4` personaDecl; grammar.js:280–302; `chord/ir/builder.py:1717–1832` | SILENTLY-DISCARDED (L0) | effective_builder has no persona field; chord_to_scena absent-ref |
| Cognition/config fields | generic map capture, `PersonaIR.cognition/config` (types.py:487–488) | CARRIED-NOT-CONSUMED via `use`-stubs; L4 loss on registry route | `chord/ir/types.py:487–488`; `ast.py:341–348`; `cluster_executor.py:159` |
| Capabilities/visibility/inheritance (`PersonaEffectiveIR.persona_*`) | types.py:493–542 ("deferred to K.4" comment :534–535) | CARRIED-NOT-CONSUMED | types.py:536–542 |
| Governance envelope (posture/profiles/behavioral/lifecycle/forensics/ethics) | `GovernanceEnvelopeIR` types.py:408–418 | CARRIED-NOT-CONSUMED (runtime matrices `governance_matrices.py:42,54` are enforcement-side, not Chord-fed on this path) | types.py:408–418 |
| `identity{}` attribution | `PersonaIR.identity` types.py:491 | CARRIED-NOT-CONSUMED (downgraded to provenance metadata by lowering `assembly_lowering.py:189–203, 229–242`) | — |

**A2 Clusters**

| Construct | Fate | Evidence |
|---|---|---|
| `cluster > cognition/config` decls; weights; consensus/aggregation/dissent/veto/interaction rules | SILENTLY-DISCARDED (L0) as standalone; L4 loss via registry | `chord/ir/builder.py:411–424, 1983–2031`; `cluster_executor.py:159` |
| Cluster governance envelope | CARRIED-NOT-CONSUMED | `chord/ir/types.py:549+` (no bootstrap consumer verified by absence) |
| `stage > cluster X {}` anchor | **LOUD** at execution (`runtime.stage.unsupported_stage_type`) | `stage_executor.py:159–181`; anchor grammar grammar.js:366 |

**A3 Assemblies / Scenas**

| Construct | Fate | Evidence |
|---|---|---|
| scena/stage structure; sequential order | CONSUMED | `ast.py:218–371, 236–250` |
| Transitions `goto`/`when`/`on_error` | CONSUMED as graph (loud on violation, `transition_normalisation.py:40–155`); `when`-predicate runtime evaluation depth unverified | `context_builder.py:173`; `executable_plan.py:247–251, 313–314, 411–412` |
| Stage governance `@ident(ident)` | CARRIED-NOT-CONSUMED (metadata only) | `ast.py:298–302` |
| `assembly` decl + graph | CONSUMED when non-empty — **lowered to prompt stages** (personas → provenance aliases only; edges/routing/node-memory fail-closed loud `ChordIRError`); silent pass-through to default synthesis when empty/unresolvable | `assembly_lowering.py:1–51, 131–136, 169–172, 410–419`; `chord_to_scena.py:270–277` |
| Node routing/providers/models/execution/memory; node & assembly hooks/signals; event routes; graph error routes | SILENTLY-DISCARDED by lowering | `assembly_lowering.py:169–172` |
| `entry_stage`, `run{chorus}` | entry_stage SILENTLY-DISCARDED (L1); run/chorus chain CONSUMED (structure) | `effective_builder.py:2667, 3172–3175`; `ast.py:218–371` |

**A4 Providers & Tools**

| Construct | Fate | Evidence |
|---|---|---|
| `providers {}` scena block | SILENTLY-DISCARDED (L1); runtime registries source from `metadata{}` only | `context_builder.py:195–198` |
| Authored `provider_id:` in tool args | CARRIED-NOT-CONSUMED (plain argument; never extracted) — empirically confirmed: `basic.chord` compiles to `arguments: {'path': …, 'provider_id': 'intrinsic.local'}` | `chord/ir/builder.py:1368–1369`; `ast.py:236–250` |
| Tool-kind stage execution | CONSUMED **only when author anchors `> tool`** — no shipped example does; `provider_id` forced `"default"` → first registered provider | `ast.py:312–321`; `stage_executor.py:263–288, 300–305`; `run_chord.py:470–472` |
| Unanchored tool invocations | SILENTLY-DISCARDED in effect (custom stages "walk, not execute") | `stage_executor.py:183–191` (docstring) |
| Invocation args → `config["invocations"]` | CARRIED-NOT-CONSUMED (zero consumers; runtime reads `input_bindings` only, never populated from Chord) | `stage_executor.py:306–314`; `assembly_lowering.py:205–210` |

**A5 Scheduling**

| Construct | Fate | Evidence |
|---|---|---|
| Sequential stages | CONSUMED | `ast.py:236–250` |
| `>parallel` + `timeout continue/partial/freeze` + `strategy`; `>barrier` `>deterministic` `>wait` `>aggregate` | SILENTLY-DISCARDED (L2: `parallel_actions` cleared from `invocations`; hop reads only `invocations`; StageIR fields types.py:758–794 die at hop) | `chord/ir/builder.py:1134–1142, 1507–1567`; `ast.py:236–250` |
| Fan-out/joins/aggregation/retries/cancellation/partial failure | SILENTLY-DISCARDED | same |

**A6 Data & Memory**

| Construct | Fate | Evidence |
|---|---|---|
| `${ref}` interpolation, resolved | CONSUMED (loud on unknown refs) | `effective_builder.py:1630, 1635–1667` |
| Unresolved `InterpolatedStringIR`/`HeredocIR` | CARRIED-NOT-CONSUMED with **raw-IR-object leak risk**: `_to_python_value` handles `.value/.entries/.items` but not `.parts` (`ast.py:14–33`) — corrective hygiene item, not observed triggering in shipped examples | `ast.py:14–33` |
| `memory {}` scena block | SILENTLY-DISCARDED (L1); runtime memory scopes sourced from `metadata{}` only | `context_builder.py:223–226` |
| Memory-operation stages | LOUD when anchored (`> memory` → unsupported_stage_type); binding-driven memory ops exist on the loop (`stage_executor.py:620–715`) but Chord never populates bindings | `stage_executor.py:620–715, 159–181` |

**A7 Governance**

| Construct | Fate | Evidence |
|---|---|---|
| Scena `governance {}` envelope | SILENTLY-DISCARDED (L1) | `effective_builder.py:3233–3262`; `ast.py:218–371` |
| Stage governance metadata | CARRIED-NOT-CONSUMED | `ast.py:298–302` |
| `profile`/`posture` decls → registry overlays | CARRIED-NOT-CONSUMED (overlay values carried; no enforcement consumer found on bootstrap path) | `ast.py:333–339`; types.py:359–404 |
| Capability restrictions/admission/refusal authored | CARRIED-NOT-CONSUMED (posture requires/forbids types.py:387–388; runtime refusal exists but is runtime-policy-fed, not Chord-fed) | types.py:387–388; §4 refusal row |
| Value provenance tags (`authored/derived/injected`) | CARRIED-NOT-CONSUMED (designed internal signal; stripped by `_to_python_value`) | types.py:51–81, 63–67 |
| `replay_metadata`, `concurrency_determinism` | SILENTLY-DISCARDED — **except** these two get the sole projection records in `scena_provenance.py:91–97` | `chord/lowering/scena_provenance.py:79–98` |

**A8 Hooks, Signals, Events, Other**

| Construct | Fate | Evidence |
|---|---|---|
| Node/assembly `hooks{}`, `signals`, `event_routes`, graph directives | SILENTLY-DISCARDED | `assembly_lowering.py:169–172`; types.py:278–306 |
| `resources{}`, `ingress{}`, `allow`, `deny`, `safety` blocks | SILENTLY-DISCARDED (L1) | `ast.py:218–371` (absence) |
| `expansion` decls + `uses` | CARRIED-NOT-CONSUMED (empty `ExpansionAST` stubs; runtime reads expansions from metadata fields only) | `ast.py:341–348`; `orchestration_surface.py:318–325, 583, 635, 700` |
| `compatibility {}` blocks | CARRIED-NOT-CONSUMED | types.py:366, 390 |
| **Discovered:** two expansion engines — bootstrap uses `chorais/scena/expansion/`; `chord/expansion/engine.py` + `chord/expander.py` are a separate L1/CLI path **not on the bootstrap chain** (governance written against the L1 engine does not bind the bootstrap path) | structural finding | `chord/expander.py`; `chorais/scena/expansion/` |
| **Discovered:** `validate_minor` (`chord/validation/minor_validator.py:468`) is **not** on the bootstrap path (only ir_validator + test adapter) | structural finding | `chord/test_runner/ir_adapter.py:31` |

### 2.3 Grammar reconciliation

`Chord.g4` (1212 lines) vs `/Users/calum.shaw-mackay/dev/tree-sitter-chord/grammar.js` (549 lines): identical top-level decl set, unified + legacy persona/cluster forms, all five stage type anchors, all scheduling qualifiers, full scena block set. Tree-sitter absorbs persona bodies as generic map entries (coarser), but **no executable construct appears in one and not the other**. No contradiction. (High confidence for construct presence; medium for rule-level exhaustive parity — not a line-by-line diff.)

### 2.4 Shipped-example exposure

**No shipped `.chord` example uses any type anchor (`> tool`/`> persona`/`> cluster`/`> memory`), any parallel qualifier, or any persona/cluster decl with non-empty assembly nodes** — the entire persona/cluster/scheduling surface is exercised by zero shipped examples; every example stage is `custom` (walked, not executed). Examples inventory: `basic.chord` (verified by compile this session), `provider.chord`/`mcp.chord`/`replay_inspection.chord` (characterised at same HEAD in prior session; medium-high), inheritance/demo-typo examples (read this session).

---

## 3. D3 — Runtime-to-Chord Capability Matrix (condensed; 25 capabilities audited)

Master findings; full table held in the Audit B stream report summarised here. "Chord-reachable" = a Chord-authored construct causes execution on the bootstrap pathway.

| # | Capability | Executes | Entry points | Chord-reachable | Key evidence |
|---|---|---|---|---|---|
| 1 | Bootstrap loop (`DefaultRuntimeLoop` + governed executor/router wrappers) | ✅ | CLI `chord run` / `chorais run` / debug CLI; programmatic `run_chord_source`; HTTP via sutarti `/api/execute` | **YES — the only Chord-reachable loop** | `run_chord.py:612–798, 224–286, 289–460`; `runtime_loop.py:152,294`; **live run of `basic.chord` → terminated, `final_stage_id=stage_Complete`, 25 trace events** |
| 2 | Stage execution (7 kinds) | ✅ | via 1 | YES | `stage_executor.py:42–179` |
| 3 | Tool invocation + governance refusal | ✅ | via 1 | YES (tool stages) | refusal decision `tool_invoker.py:167–179`; `tests/unit/test_tool_invoker_x1355.py` green |
| 4 | LLM providers (ollama/openai/vllm/lmstudio + mock) | ✅ | programmatic registration; ollama fail-closed on env | Partial (mock/intrinsic from chord) | `providers/mock_provider.py:15–48`; `run_chord.py:668–687` |
| 5 | Intrinsic tools | ✅ | via 1 | YES | `intrinsic_tools.py:76,115,650` |
| 6 | MCP transport/tools | ✅ | programmatic + `mcp.chord` example; frozen API manifest | Partial/example-driven | `chorais/runtime/mcp/`; `api_freeze_manifest.json` |
| 7 | Governor gating | ✅ | mandatory wrapper on loop 1 | YES (non-authorable) | `run_chord.py:240–286`; `execution/governor/runtime.py:27` |
| 8 | Transition routing + precedence arbitration | ✅ | via 1 | YES | `run_chord.py:289–460` |
| 9 | PersonaExecutor | ✅ | programmatic; cognition delegation; sutarti engine services | **NO direct** (no bootstrap stage kind) | `persona_executor.py:107–214, 504–614` |
| 10 | ClusterExecutor | ✅ | programmatic; via ExecutionEngine | **NO** | `cluster_executor.py:44–106` (sequential loop **66–81**; arbitration `first_non_empty` **84–91**, O-R10 prohibition in code) |
| 11 | AssemblyExecutor (DAG) | ✅ | programmatic; via ExecutionEngine | **NO** | `assembly_executor.py:67–120` |
| 12 | ScenaExecutor | ✅ | `ExecutionEngine.execute_scena`; CLI `exec-scena` (stub providers by default) | **NO** | `scena_executor.py:770–795`; `exec_scena.py:37–74` |
| 13 | Runtime `ExecutionEngine` (+ SutartiBridge) | ✅ | CLI exec-scena; sutarti SutartiEngine (test-only consumer); tests | **NO** — second stack | `execution_engine.py:48–83`; **frozen API symbol**; ~10 green unit files |
| 14 | `execution/` engine family (ABC + Sync/Mock engines) | ✅ (tests) | factory; **no production caller** | **NO**; async+distributed modes structurally fenced | `execution/factory.py:37–64`; fences pinned `test_runtime_surface_fencing_xm4.py:12–38` |
| 15 | CognitionOrchestrator (fan-out, epistemic ops, consensus) | ✅ | CLI `chorais cognition run`; `ChorusExecutor`; `/api/execute` congregation; persona delegation bridge | **Indirect only** (requires authored `governance_metadata['delegation']` + flags) | `cognition/engine/orchestrator.py:128–192, 680–778`; `persona_executor.py:579–614` |
| 16 | Consensus (dissent/veto) | ✅ | inside 15 | via 15 only | `cognition/consensus/engine.py:55–107` (**veto at dissent_ratio > 0.66** :90–91); **no unit test for ConsensusEngine**; smoke tests pass (2) |
| 17 | Plugin admission/registry/capability resolution | ✅ | programmatic; entry-point groups `chorus.providers/.memory/.safety/.pipes/.scenas`; version fail-closed | **NO**; **pyproject.toml declares zero entry points** | `admission.py:514–561, 892–900`; `admission_runtime.py:160–275` |
| 18 | Memory (adapters/backends) | ✅ | loop-1 in-memory; richer backends programmatic | YES for in-memory; backend selection UNKNOWN from chord | `run_chord.py:714–715`; `memory/backends/` |
| 19 | Sutarti operator runtime | ✅ | HTTP `/api/execute` — **routes chord files → bootstrap; actor/provider → cognition congregation** | YES (chord files) | `sutarti/runtime/core.py:260–316, 484–533, 573–698` |
| 20 | Replay/determinism | ✅ | CLI `chorais run --mode replay`; operator surface (not chord-authored) | NO | `replay_harness.py:161–166`; four overlapping replay modules |
| 21 | Admission security / compatibility / addressability gates | ✅ | programmatic + CLI `governance *` | NO | `admission_security_gate.py:49–389`; `addressability.py:72–130` |
| 22 | Trace/observability | ✅ | all executions; CLI trace; sutarti telemetry + `/ws/live` | YES | `runtime_loop.py:294+`; `chord/bootstrap/observability.py:35` |
| 23 | Scheduling/concurrency | **Sequential only** on the execution paths (runtime-loop `while True`; cluster for-loop; assembly topological iteration). Concurrency harness proves deterministic concurrent *invocations* (ThreadPool), not parallel intra-execution. | — | — | `runtime_loop.py:294`; `cluster_executor.py:66`; `tests/concurrency/harness.py:32–37` |
| 24 | Presence/browser APIs | ✅ (UI over #19) | `/api/execute`, `/api/personas`, `/api/clusters` | YES (chord files via /api/execute) | `sutarti/web/api.py:547–581`; `presence/src/lib/api/personas.ts:85–93` |
| 25 | ChorusExecutor | ✅ | **tests only** (no CLI/HTTP wiring found) | NO | `chorus_executor.py:1–58`; surface fence **removed** under Batch P P1 authority |

**Test status at HEAD:** `tests/unit` = **9687 passed / 12 skipped / 0 failed** (green), including stdlib loader (48 passed). Red population is in top-level batch/integration files: **61 failures observed across 11 files** (prior "~23" undercounts; see §8 C-7).

---

## 4. Verification of prior-assessment leads (AC-03/AC-05 revalidation)

| Prior lead | Verdict at HEAD |
|---|---|
| "Personas/clusters/cognition/parallel/aggregation/providers/governance dropped at `scena/ast.py:217–371`" | **Confirmed in substance, corrected in mechanism.** Path is `chorais/scena/ast.py` (no `chorais/chorais/` nesting). The hop discards L1 scena-block fields; standalone personas/clusters die earlier (L0); parallel dies at L2; personas/clusters/cognition never dispatch (L3). Four layers, not one drop point (§2.1). |
| "Args dropped at materialisation" | **Nuance:** args are CARRIED verbatim into `config["invocations"]` and never consumed — CARRIED-NOT-CONSUMED, not dropped (§2.2 A4). |
| "`provider_id` forced 'default'" | **Confirmed, scoped:** forcing at `ast.py:318–319` applies to tool-kind stages; unconditional in effect because authored selection never reaches `stage_config` (§2.2 A4). |
| "First-success arbitration" | **Confirmed:** `first_non_empty` at `cluster_executor.py:84–91`, explicitly labelled and O-R10-prohibited from being treated as consensus. |
| "Persona cognition loss" | **Confirmed and widened:** `cognition={}` at **6** registry-routed sites (§2.1 L4). On-path chord-IR personas preserve cognition (`persona_executor.py:1347–1354`). |
| "Synthetic cognitive results / unexecuted cluster semantics / missing inter-actor communication" | Partially superseded: real consensus machinery exists (§4, #15/16) but is delegation-routed; CIET-2.9 persona/cluster claims classified VALID-TEST-ONLY (§5 C5). |
| "Genuine concurrency absent; sequential for-loop at cluster_executor.py:66–81" | **Confirmed exactly.** |
| "Governance refusal REALISED + TESTED (tool_invoker.py:111–185)" | **Confirmed, line-corrected:** decision point 167–179; unit-tested green. |
| "Stale-flagged Engine stack (G-14)" | **NOT CONFIRMED — premise corrected.** No staleness/deprecation flags on any execution machinery; `ExecutionEngine` is a frozen API symbol; the surface fence on ChorusExecutor was removed under recorded Batch P authority; the "stale" impression conflates XM8 hash-pinning + removed fence (§6.3). |
| "~23 red tests (stdlib persona resolution)" | **Undercount:** 61 failures across 11 batch/integration files. Root cause cheaply evident: stdlib loader registers `core.Analyst@1.0` (normalised version, `chord/stdlib/loader.py:14–21`) while resolver candidates all use the literal `1.0.0` (`cognition/registry/resolve.py:78–91, 124–134`); ADR-0151 fail-closed no-aliasing rule (`resolve.py:65–68`) means no rescue by design. |
| "Two disconnected execution stacks" | **Sharpened:** true for Chord-source → rich machinery; false at operator origin (sutarti bridges both) and internally (delegation bridge). Precise disconnection = no bootstrap stage kind dispatches persona/cluster/consensus (§6.4). |
| "Presence/Sutarti ~80% of demo UI exists" | Consistent: UI is pure presentation over `/api/execute` + persona/cluster APIs (§3 #24). |

---

## 5. D4 — Historical Acceptance Integrity Review (14 material claims)

Full claims table in the Audit C stream; condensed here. Classifications are audit labels (commission §5), not new canonical states.

| # | Claim | Source | Classification | Impact |
|---|---|---|---|---|
| C1 | ECOS-HELLO: "real plugin authored/admitted… real scena can reference the capability… deterministic replay succeeds" | `.fugue/history/ECOS-ecosystem-expansion/ECOS-HELLO/closure-authority-record.md` §Verbatim Direction | **VALID-CONTRACT** (+ CARRIED-NOT-CONSUMED for the capability body — controlling disclosure: behaviour module "importable, **not platform-executed**") | ECOS-HELLO proves the admission/lowering/replay contract, **not plugin-chain execution**. WS-1's System Probe exists precisely to close this distance |
| C2 | ECOS-F:16 OUV determinations (Understanding Persists/Evolves/Survives Provider Diversity/Moves/Recovers/Remains Governed = "Realised") | F:16 disposition-02 §3–§4 | **VALID-COMPONENT** (clean-room `lrv` instrument, single DP-7 provider `gemma4:12b`; Authority itself recorded lrv "cannot be the only command") | Strongest semantic-execution evidence; on the reference instrument, not the operational CLI |
| C3 | F:14 "Lattice 1.0 Infrastructure substantially realised; Understanding Layer defined/stored/addressable but not behaviourally realised" | F:14 closure-disposition §2–§4 | **VALID-CONTRACT** (honestly bounded; mesh/federation "Authorised-Absent") | Model acceptance — cite as boundary, not behavioural proof |
| C4 | F:15 "LATTICE REALISED WITH CARRIED ITEMS" | Tranche-15 closure report header | **VALID-CONTRACT**/CARRIED-NOT-CONSUMED | "Realised" = semantics established; runtime effect arrived via F:16 LRV2 |
| C5 | CIET-2.9: "Multi-Persona Debate — ✅ PASS — convergence validated"; "Memory Distribution: synchronized across distributed persona instances" | `CIET-2.9-Final-Report.md` L63–64, L140–145 | **VALID-TEST-ONLY** (pytest batteries, stub golden transforms, in-process; multi-node "unproven" per readiness determination) | Must not back end-user persona/cluster-consensus claims |
| C6 | Cluster-execution authority gate: "Post-closure cluster execution/activation/unfencing require separate recorded authority — P-S1/P-S2 expired with Batch P closure (2026-10-13); no renewal implied… an authority question, not a capability question" | `.fugue/state/ecos/programme-inputs.md` §C2/P2; ADR-RX-01 (HITL-3 Batch-M §39) | **DISCONNECTED** (recorded) | Gates ALL cluster/multi-persona WS work; both pause #1 (ADR-RX-01) and pause #2 in force |
| C7 | ALPHA-DEMO certified surfaces verified live 2026-11-22 (chord run/test on basic.chord, replay hash stable; sutarti start→status→exec; cognition.cli --provider local; Batch O/P cluster fan-out 47 passed; live fail-closed mesh-visibility denial) | `.fugue/history/ALPHA-DEMO/programme-state/programme-inputs.md` L56 | **VALID-END-USER** (bounded to the certified surface; re-execution now gated by pause #2 + certified-surface authority) | The reference point for end-user realisation on the Python estate |
| C8 | DEMO-AL-3 misalignment findings: chord run "produces no evidence artefact", sutarti WS channels bypass enforcement, fabricated handshake docs — corrected | `DEMO-ALIGNMENT/DEMO-AL-3/session-log.md` §1 | **OVERSTATED** (historically; corrected; evidence parity later built in DEMO-AL-5) | Direct precedent: this drift class occurred before and required a dedicated programme. Expect similar drift; the WS-1 audit re-checks it |
| C9 | F:17 Registry Resolve "REALISED… DETERMINISTIC and REPLAYABLE" | Tranche-17 session-log §44–§45 | **VALID-END-USER** (lattice CLI pathway, 30-leg RRV corpus, byte-identical replay) | The estate's template for end-user-realisation evidence |
| C10 | WS-G register rows "REALISED · ACCEPTED" (Synthesis/Synaptic/Tension/… ) | `WSG-C1-CAPABILITY-ACCEPTANCE-REGISTER.md` §2 | **VALID-COMPONENT** (batteries + commission receipts) | "REALISED" is polysemous across the estate (see Themes) |
| C11 | F:16 OUV-4: knowledge transfer/extension/lineage/replayable/governed exchange "through operational evidence" | OUV-4 disposition §2–§3 | **VALID-COMPONENT** (`lattice-exchange` runner; receiver-side fail-closed refusal exercised operationally) | Governance refusal demonstrated at exchange layer, not user layer |
| C12 | ECOS readiness boundary ledger: "operator-facing provider invocation from the installed CLI NOT evidenced… post-closure cluster execution authority expired… multi-node networked distributed execution unproven" | `ecos-readiness/ECOS_READINESS_DETERMINATION.md` L40, L179 | Recorded acknowledgment | The audit's headline gaps were already self-recorded — cite, don't re-derive |
| C13 | ECOS-A WU7: tool-invocation route singular and converged; 18,910 executed / 18,908 passed | `ECOS-A/WU7-TOOL-INVOCATION-CONVERGENCE.md` §1, §6 | **VALID-CONTRACT** | Governance-in-invocation-path structurally proven; no live end-user tool invocation beyond C7 |
| C14 | Safety-compliance VERIFICATION lineage (golden/dark/fastlane, semantic enforcement) | `.fugue/history/VERIFICATION_safety-compliance/` | **VALID-CONTRACT** | Admission/refusal contract-proven; user-visible refusal UX unevidenced beyond C7 |

**Evidence-gap themes:** (1) validation-instrument ≠ user pathway (the triangle leg missing is end-user); (2) "Realised" is polysemous — contract/component/battery/CLI-realisation all collapse to one label in derived artefacts (systemic overstatement vector in registry rows and headlines, even where underlying acceptances were bounded); (3) test-only and stub-based evidence underpins persona/cluster claims; (4) exactly one recorded end-user demonstration (C7), now double-gated; (5) the OVERSTATED precedent (C8) shows this drift has required dedicated correction before; (6) governance refusal proven at contract/exchange layer, not user layer.

**Standing pauses (13, all UNLIFTED)** — WS-1-critical: **#1 ADR-RX-01 implementation pause** ("no Batch N, no ADR-RX-01 implementation, no cluster cognition work — the programme awaits new authority", HITL-3 Batch-M §39); **#2 post-closure cluster execution/activation/unfencing gate** (P-S1/P-S2 expired with Batch P; blocks execution, activation AND unfencing); #3 XM8 freeze discipline; #5 O-R10 consensus-before-arbitration; #6 certified-surface authority requirement; full list in the Audit C stream. **R-17-4** (serial commissioning — each workstream activation needs its own commission) and **R-17-6** (first WS-1 package must explicitly disposition CF-LRV2-1..3, CF-WSG-1..5, CF-WSS-1..2, DP-1..6; no silent disappearance) both bind WS-1.

---

## 6. D5 — Duplicate and Disconnected Implementation Register

### 6.1 Execution-stack map (10 stacks discovered)

| # | Stack | Entry points | Executes | Chord-reachable | Flags | Evidence |
|---|---|---|---|---|---|---|
| 1 | Chord bootstrap loop (`run_chord.py` + DefaultRuntimeLoop) | CLI (4 shells: `chord run`, `chorais run`, chord_runner, debug_cli), programmatic, HTTP via sutarti | prompt/tool/decision/composite/terminal/error stages; memory ops; predicates; governed pre/postflight; retries; circuit breakers | **YES** | none; canonical per ECOS-A AO-3 (DECOR.md:130–134) | `run_chord.py:612–798`; `stage_executor.py:43–1310` |
| 2 | runtime/ `ExecutionEngine` + Assembly/Cluster/Persona/Scena executors | programmatic; sole non-test caller `sutarti/engine/runtime/engine.py:1005–1009` (test-only consumer) | assembly DAGs, clusters (broadcast), personas (safety/memory/provider/delegation), scena graphs | **NO** | **no staleness/fence flags**; frozen API symbol | `execution_engine.py:39,65–83,180–190,215–277` |
| 3 | `execution/` node-graph engine (ABC + Sync/Mock) | factory; **no production caller** | Chord AssemblyEffectiveIR graph execution | NO | **retained fences**: async + distributed (`factory.py:47–64`), pinned by tests | `execution/engine.py:28–46`; `sync_engine.py:31–49` |
| 4 | Cognition engine (Orchestrator + Runtime) | CLI `chorais cognition run`; ChorusExecutor; sutarti congregation; persona delegation bridge | full cognition pipeline: admissibility ceiling → fan-out → epistemic ops → weights → consensus → cluster execution → governance → trace | indirect only | formerly fenced (Chorus), unfenced under Batch P P1 authority | `orchestrator.py:128–192, 638–700`; `chorus_executor.py:1–53` |
| 5 | Sutarti operator runtime | HTTP `/api/execute` | **router** (chord→stack 1; actor/provider→stack 4), evidence persistence | YES (chord files) | none | `sutarti/runtime/core.py:260–316, 484–533, 573–698` |
| 6 | Chord assembly lowering | bootstrap chain only | assembly graphs **as flattened prompt stages**; persona aliases → provenance only; edges/routing/memory fail-closed loud | YES | self-described "wiring gap, not capability expansion" | `assembly_lowering.py:1–51`; `chord_to_scena.py:270–277` |
| 7 | ScenaExecutor direct transport | `chorais exec-scena` CLI, LSP | scena specs via stub providers by default (validation/transport harness, not real-provider path) | NO | X.7 transport surface | `exec_scena.py:37–74, 135–158` |
| 8 | ChordExecutor | **test-only** (RA-ADR-1: "test-only; both real run paths bypass routing entirely") | delegates to stack 1 | NO | governance-recorded test-only | `chorais/runtime/chord_executor.py:20,36–69,200–202`; RA-ADR-1 session-log:3388–3398 |
| 9 | Replay engines (two) | operator surface + evidence suites | simulation-based replay (`replay_harness.py`) vs evaluator-pipeline replay (`runtime_replay.py` + `replay_engine.py`) | NO | both suite-backed, different roles | `replay_harness.py:161,506`; `runtime_replay.py:193`; `replay_engine.py:24,505` |
| 10 | Presence/browser | pure UI over stack 5 | nothing itself | YES (via /api/execute) | none | `sutarti/web/api.py:5` |

Note: `chorais/runtime/orchestration_legacy_surface.py` (cited in a prior lead) **does not exist at HEAD** — removed or misrecorded.

### 6.2 Duplicate pairs

| Pair | Overlap | More complete | Disposition signal |
|---|---|---|---|
| P1 | Two `ExecutionEngine` classes (runtime/ DAG vs execution/ ABC) | runtime/ (real providers, broad tests) vs execution/ (mock-first, fenced modes, no production caller) | execution/ engine = consolidation/retire candidate (§7 D6) |
| P2 | Two assembly-execution paths (lowering→prompt stages vs AssemblyExecutor DAG) | DAG richer but Chord-blind; lowering executes real Chord but flattens | Do NOT wire AssemblyExecutor into Chord in WS-1; re-evaluate WS-4/5 |
| P3 | Two persona-invocation routes (PersonaExecutor provider path vs cognition delegation bridge) | delegation bridge = the ONE shared bridge (R8, Batch P authority) | Bridge is the convergence seam |
| P4 | Two cluster routes (ClusterExecutor `first_non_empty` vs CognitionOrchestrator consensus) | consensus stack (O-R10 ordering) | ClusterExecutor retained as DAG-node executor; NOT to be presented as consensus |
| P5 | Two stage-loop sets (bootstrap vs ScenaExecutor) | different semantics (governed stage loop vs pipes/provenance scena loop) | Bootstrap canonical; ScenaExecutor transport/validation role |
| P6 | Two replay engines | both suite-backed, different roles (simulation vs evaluator) | RETAIN both with a disposition note |
| P7 | Four CLI shells over one bootstrap stack | same stack | cosmetic |

### 6.3 The staleness question (G-14 premise)

Grep across `execution_engine.py`, `assembly_executor.py`, `cluster_executor.py`, `persona_executor.py`, all of `chorais/execution/*.py`: **exactly one irrelevant deprecation hit** (a comment about deprecated snake_case governance keys, `assembly_executor.py:190`). The repo's staleness mechanism is the **surface fence** (`surface_fence.py`), whose current live fences are: `ExecutionEngineFactory` async+distributed modes (`execution/factory.py:47–64`) and distributed scena manifest admission (`execution/admission.py:1301–1310`), both test-pinned. The ChorusExecutor fence was **removed under recorded Batch P P1 authority** (`chorus_executor.py:1–53`; unfencing test `test_hitl_3_batch_p_p1_unfencing_act.py:14–43`). XM8 listings are hash-pins (integrity bookkeeping across 37 surfaces), not deprecation (`xm8-repin-m21.py:30–40`).

### 6.4 The precise disconnection (revised from "two disconnected stacks")

- **True:** no bootstrap stage kind dispatches persona/cluster/memory/consensus; standalone persona/cluster decls die at L0; the bootstrap pipeline never constructs `ExecutionEngine` (zero imports of Persona/Cluster/Assembly executors in `chord/bootstrap/`, `stage_executor.py`, `runtime_loop.py`, `context_builder.py`, `executable_plan.py`).
- **False (bridges exist):** sutarti `/api/execute` reaches both stacks from the operator origin; `PersonaExecutor._invoke_cognition_delegation` connects stack 2→4 internally (`persona_executor.py:809–830`); `chorais cognition run` is CLI-reachable.
- **Governance corroboration:** RA-ADR-1 already recorded "both real run paths bypass routing entirely" — consistent with rich-machinery-bypassed, not machinery-absent.

---

## 7. D6 — G-14 Architecture Options Assessment and Recommendation

### 7.1 Options compared (evidence from §6)

**Option A — Extend the bootstrap pathway.** Requires: new `stage_type` anchors → lowering; new dispatch branches in `DefaultStageExecutor` + plan-builder support (`executable_plan.py:152, 227–231`); reuse of existing runtime classes (entire stack-2/4 surface importable; lazy-import pattern already proven in `run_chord.py:47–60` and `chorus_executor.py:85–100`). Obstacles: zero current wiring; lowering deliberately rejects the feeding semantics fail-closed (`assembly_lowering.py:132–136, 153–172`); governance authority pinned to `DefaultRuntimeLoop` by ECOS-A AO-3 — any new route must carry equivalent governance carriage. **Assets:** deepest test estate (unit/golden/mvp/dark/onboarding suites + sutarti bootstrap dark tests); canonical per recorded decision; live-verified end-to-end this audit.

**Option B — Extend assembly lowering toward the existing DAG machinery.** Requires un-rejecting edges/routing/memory/hooks and emitting persona/cluster stage kinds. Assets: the DAG executors are unflagged and tested directly. Obstacles: **no Chord-fidelity tests exist for stack 2** (tests exercise executors directly, not via Chord); L4 cognition-carriage loss sits on its registry route (6 sites); sole non-test consumer (`SutartiEngine`) is test-only; bypasses the ECOS-A AO-3 governance pin unless new carriage is built.

**Option C — Canonical execution representation.** Requires bridging two divergent semantics sets (stage/predicate/memory-loop vs persona/cluster/cognition) or picking one as canonical — i.e., a convergence programme, not a workstream. Shared machinery already exists (governance envelopes, RuntimeRegistryHub, replay/provenance concepts), reducing but not eliminating the cost. Highest migration and replay risk.

**Option D — Selective consolidation.** Signals (test coverage + completeness): stack 1 + lowering = deepest coverage, canonical; stack 2 = broad but Chord-blind tests; stack 3 = mock-first, no production caller; cognition stack = most recently developed (HITL-3 Batches M–P, provider-backed route in P2); ChordExecutor = test-only per RA-ADR-1 (consolidation candidate); both replay engines suite-backed (retain). Gates: `addressability.py` gates naming (X7500–X7549), `compatibility_gate.py` gates resolution on stack-2/4 persona route but not the bootstrap's invoker/adapter.

### 7.2 Recommendation (proposal — not an adopted architecture decision)

**Recommended: Option A′ — bootstrap-canonical convergence with delegation bridges, combined with Option D selective consolidation.**

1. The bootstrap pathway remains the single authoritative Chord execution boundary (it already is by recorded decision ECOS-A AO-3, `.fugue/history/ECOS-ecosystem-expansion/ECOS-A/DECOR.md:130–134`, and has the deepest estate).
2. Extend it with `persona` and `cluster` (and later `memory`) stage kinds that **delegate to the existing proven machinery via the delegation-bridge pattern** (R8 one-bridge; precedent: ChorusExecutor unfencing riding the shared bridge, `chorus_executor.py:14–53`; sutarti congregation route). Clusters should route to the **cognition consensus stack** (O-R10 ordering), not to `ClusterExecutor.first_non_empty`.
3. Fix fidelity layers L1–L2 first (field carriage + loud diagnostics) before adding kinds — otherwise new kinds inherit silent-loss behaviour (§2.1). L0 (persona/cluster entry into EffectiveIR) and L4 (cognition carriage on registry routes) are WS-1/WS-5-scoped corrections within the same principle.
4. Selective consolidation: retain-with-limitation stack 3 (execution/ ABC engine — fence-documented, no production caller) pending separate disposition; record ChordExecutor as test-only (already recorded); retain both replay engines with an explicit roles note; retain ClusterExecutor as a DAG-node executor while prohibiting its presentation as consensus (O-R10 respected).
5. Do NOT wire the stack-2 `AssemblyExecutor` into Chord in WS-1; re-evaluate at WS-4/WS-5 when scheduling/persona semantics land.

**Why:** smallest architecturally coherent path; preserves the recorded canonical-route decision and governance pin; reuses the two proven bridge precedents; avoids re-architecture (the corrected G-14 premise removes the "stale stack" rescue risk); keeps replay/trace/governance guarantees by construction.

**Risks:** L4 carriage loss must be fixed before any registry-routed persona/cluster work; closed tool vocabulary + entry-point version-carrier rulings are prerequisites (§9); cluster work remains behind pauses #1/#2 until lifted; consensus has **no unit test** (only smoke + currently-red batch-O tests) — a coverage gap the MVP must close.

---

## 8. Contradictions Record (per Governance Core §5)

| # | Conflict | Sources | Resolution status |
|---|---|---|---|
| C-1 | Audit A framed `ast.py:218–371` as THE drop point; Audit D framed the drop as happening later at dispatch. | §2.1 vs §6.4 | **Reconciled (not a true contradiction):** four-layer fidelity model — both framings correct at their layer (L1 field discard vs L3 dispatch non-consumption vs L0 upstream exclusion vs L2 routing loss). Confidence: HIGH. |
| C-2 | Prior assessment's "stale-flagged Engine stack" (G-14 premise) vs current code: no staleness flags; frozen API symbol; fence removed under recorded authority. | Prior package §G-14 vs `execution_engine.py` + `api_freeze_manifest.json` + `chorus_executor.py:1–53` | **Resolved by this audit (premise corrected).** H-2. Confidence: HIGH. |
| C-3 | Prior "two disconnected stacks" vs operator-origin bridge (sutarti) + internal delegation bridge. | Prior package vs `sutarti/runtime/core.py:260–316, 573–698`; `persona_executor.py:809–830` | **Reconciled:** disconnection is Chord-source→rich-machinery specifically. Confidence: HIGH. |
| C-4 | `ConsensusEngine` docstring ("No logic is implemented. All method bodies must raise NotImplementedError") vs fully implemented veto/consensus body. | `cognition/consensus/engine.py:24–28` vs `:51–107` | **Unresolved (stale docstring, not stale code).** Recommend corrective doc fix in WS-1; no behaviour impact. |
| C-5 | Two aggregation mechanisms coexist under one "cluster" vocabulary: `ClusterExecutor.first_non_empty` vs cognition consensus (dissent/veto). | `cluster_executor.py:84–91` vs `cognition/consensus/engine.py:55–107` | **Unresolved (architectural ambiguity).** O-R10 prohibits arbitration-before-consensus; disposition matrix (§9 D7) assigns consensus to the cognitive route. Requires explicit WS-1/WS-6 naming discipline. |
| C-6 | `.fugue/state/ecos/active-tranche.md` records "WS-S ACTIVE" vs ratified PRESERVATION-AND-TRANSITION-01 routing WS-S to ECOS-F:18 (confirmed current 2026-12-12; registry INDEX row also stale). | `.fugue/state/ecos/active-tranche.md` §A2 vs AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01 §Routing of Record | **Unresolved (state-vs-act divergence; carried from prior assessment, confirmed).** Ratified acts take precedence; requires recorded R-4 refresh. No WS-1 impact — WS-1 does not depend on WS-S. |
| C-7 | Prior "~23 red tests" vs **61 failures** observed across 11 batch/integration files at HEAD (unit suite 9687 green). | Prior package vs Audit B test runs | **Resolved (undercount corrected).** Root cause cheaply evident: stdlib version-normalisation mismatch `core.Analyst@1.0` vs resolver candidates `1.0.0` (`chord/stdlib/loader.py:14–21`; `cognition/registry/resolve.py:78–91`), fail-closed by design per ADR-0151. Diagnostic-first, out of audit mandate. |
| C-8 | Prior "args dropped at materialisation" vs carried-then-unconsumed. | §2.2 A4 | **Resolved (nuance).** |
| C-9 | ECOS-HELLO accepted as plugin-chain proof while its behaviour module is recorded "not platform-executed". | `.fugue/history/ECOS-ecosystem-expansion/ECOS-HELLO/closure-authority-record.md` §Verbatim Direction | **Not a contradiction (honestly bounded acceptance); classified VALID-CONTRACT (§5 C1).** The System Probe is the instrument that converts contract-proof into execution-proof. |

---

## 9. D7 — Semantic Disposition Matrix

Dispositions: ELIMINATE / WIRE / MERGE / REALISE / RETAIN WITH LIMITATION. WS-1 scope = fidelity + System Probe + conformance; later workstreams noted.

| Construct/capability | Disposition | Rationale & dependencies |
|---|---|---|
| Scena/stage structure, sequential order, transitions graph, resolved interpolation, `run{chorus}` | **RETAIN** (working) | CONSUMED; deepest coverage |
| `metadata{}`-sourced providers/memory | **RETAIN**; **WIRE** authored `providers{}`/`memory{}` blocks to feed the same runtime sources | Removes L1 silent discard; cheap, bounded |
| Authored `provider_id:` in tool args | **WIRE** | Extract as provider selection; kills forced-"default" (§2.2 A4) |
| `config["invocations"]` carriage | **WIRE** | Give tool/custom stages an invocation consumer, or make unanchored tool invocations LOUD. Custom-stage "walk, not execute" contract: **RETAIN WITH LIMITATION** only with loud diagnostics for tool-bearing custom stages |
| `> tool` anchor pathway | **RETAIN + REALISE coverage** | Exists and works; no shipped example uses it — add conformance examples |
| `> persona` / `> cluster` / `> memory` anchors | **REALISE** (persona/cluster in WS-5/WS-6 behind pauses; memory in WS-3) | Currently LOUD-unsupported; requires stage-kind dispatch + bridge (§7.2). Memory anchor → WS-3 binding-driven memory |
| Parallel/scheduling qualifiers (`>parallel`, `>barrier`, `>deterministic`, `>wait`, `>aggregate`, timeouts) | **RETAIN WITH LIMITATION for WS-1** (loud diagnostics required); **REALISE in WS-4** | L2 routing loss; WS-4 owns bounded fan-out/joins; do not silently discard in the interim |
| L1 scena-block fields: `safety`, `ingress`, `allow`, `deny`, `resources`, `artifact_graph`, `stage_order` | **WIRE progressively; minimum: LOUD** | R-17-6 no-silent-disappearance demands explicit disposition; governance fields (safety/allow/deny) WIRE at earliest governance touchpoint |
| `governance_envelope` (scena), posture/profile overlays | **WIRE** (governance carriage), sequencing per WS-7 | Runtime enforcement machinery exists and is Chord-fed only via metadata today |
| `entry_stage` | **WIRE** | Cheap, obvious semantics |
| `concurrency_determinism` / `replay_metadata` | **WIRE** (already partially projected in provenance) | `scena_provenance.py:91–97` |
| Standalone persona/cluster decls (L0) | **WIRE** into EffectiveIR + runtime (WS-5/WS-6) | Requires ScenaEffectiveIR persona/cluster fields |
| Cognition carriage (L4, 6 sites) | **REALISE (fix)** | Prerequisite for any registry-routed persona/cluster work |
| Node hooks/signals/event routes; assembly hooks/signals | **RETAIN WITH LIMITATION** (recorded-deferred; each carries its own governance discipline) | Consistent with prior assessment; loud disposition required |
| Unresolved `InterpolatedStringIR`/`HeredocIR` raw-object leak | **REALISE (corrective hygiene)** | `_to_python_value` gap `ast.py:14–33`; serialise or raise loud |
| `validate_minor` off-path | **WIRE or explicit exclusion** | Minor-validator not on bootstrap path; record decision |
| Dual expansion engines (bootstrap `scena/expansion` vs `chord/expansion/engine.py`) | **MERGE or explicit dual-role record** | Governance written against the L1 engine does not bind the bootstrap path — must be recorded either way |
| `ExecutionEngine` (execution/ ABC family) | **RETAIN WITH LIMITATION** (fenced modes documented; no production caller) — separate consolidation disposition | P1 |
| ChordExecutor | **RETAIN AS TEST-ONLY** (already governance-recorded, RA-ADR-1) | P8 |
| Two replay engines | **RETAIN BOTH** with explicit roles note | P6 |
| `ClusterExecutor` | **RETAIN** as DAG-node executor; **prohibited** from consensus presentation (O-R10) | P4 |
| ConsensusEngine | **RETAIN + add unit tests** (coverage gap) | #16 |
| Stdlib resolution red tests (61) | **DIAGNOSE + disposition** (maintenance, out of audit mandate) | C-7 |

---

## 10. D8 — Proposed Execution Boundary Contract (proposal, not adopted architecture)

**EBC-1: Chord→Chorais Execution Boundary Contract (draft for WS-1 ratification)**

1. **No silent loss (carriage rule).** Every field of `ScenaEffectiveIR` MUST, at materialisation, be either (a) mapped to a runtime-consumable form, (b) explicitly deferred with a recorded disposition, or (c) rejected with a loud diagnostic. The L1 discard set (`providers, memory, safety, ingress, allow, deny, resources, entry_stage, artifact_graph, governance_envelope, stage_order, concurrency_determinism, replay_metadata`) violates this rule today; EBC-1 requires its elimination. (R-17-6 no-silent-disappearance is the governing constraint.)
2. **Declared-construct accounting.** Every executable construct in the grammar must appear in a machine-checkable disposition table (the §9 matrix, maintained as a conformance artefact) with fate ∈ {CONSUMED, DEFERRED-AUTHORISED, REJECTED-LOUD}. Unlisted = audit failure.
3. **Stage-kind dispatch closure.** The set of stage kinds the executor dispatches MUST equal the set of stage-type anchors the grammar emits, minus recorded DEFERRED-AUTHORISED kinds. Today: grammar emits 5 anchors; executor dispatches 0 of them as dedicated kinds (tool via tool_ids only when anchored) — closure violation to be fixed by WS-1/WS-5.
4. **Invocation carriage.** Authored tool invocations MUST carry: canonical tool identity, extracted provider selection (`provider_id`), typed arguments, and result/failure contracts into `ExecutableStage` payloads. Interim rule until wired: a stage bearing invocations that will not execute MUST emit a loud diagnostic (today: silent walk).
5. **Identity & configuration integrity.** Persona/cluster identity and cognitive configuration authored in Chord MUST survive to execution on every route (L4 carriage fix). Version normalisation MUST follow one recorded rule across loader and resolver (the `1.0`/`1.0.0` mismatch violates this).
6. **Governance carriage.** Governance envelopes, capability restrictions and refusal decisions MUST be attributable to their authored or runtime-policy source, with refusal evidence retained and permitted execution continuing per policy (existing refusal pathway `tool_invoker.py:167–179` is the reference implementation).
7. **Failure typing.** Unsupported constructs at runtime produce typed loud failures (`runtime.stage.unsupported_stage_type` pattern); silent success without execution is prohibited for invocation-bearing stages.
8. **Provenance.** Every executed stage identifies its plugin/capability/invocation provenance; deterministic-path byte-identity expectation (standing pause #7) respected.
9. **Entry-point parity (SP-15).** Where equivalent behaviour is claimed across CLI/HTTP/programmatic entry points, the same semantic contracts are honoured (sutarti chord-file mode already shares the bootstrap stack — the parity test pins this).
10. **Bridge discipline.** Any new bootstrap→cognition/runtime delegation MUST use the one shared delegation bridge (R8) with governance carriage equivalent to `_GovernedBootstrapStageExecutor` (ECOS-A AO-3 pin respected).

---

## 11. D9 — System Probe Conformance Specification (proposal — audit does NOT implement)

**Purpose:** convert the ECOS-HELLO VALID-CONTRACT posture into execution-proof through the canonical Chord pathway (§5 C1, §8 C-9).

**Distribution identity (proposed):** distribution `chorais-probe`; plugin `probe` versioned `0.1.0` (version carriage mandatory — versionless admission is fail-closed, `admission.py:555–561`); entry-point group `chorus.providers` (existing canonical group). **Prerequisite authority rulings (blockers):** entry-point version-carrier ruling (currently fail-closed); tool-vocabulary extension ruling (closed vocabulary must admit probe capabilities); pyproject entry-point declaration (repo currently declares zero — the ingestion machinery is code-complete but unused, `pyproject.toml`).

**Operations:**

| Operation | Input | Output | Contract notes |
|---|---|---|---|
| `system_name` | none | `uname`-derived system name | zero-arg fidelity (SP-02) |
| `greet` | one string | greeting embedding the exact string | argument fidelity (SP-03) |
| `read_fixture` | none | fixed packaged file content | deterministic content (SP-04) |
| `delayed_echo` | identifier + delay | identifiable result after bounded delay | identity+delay preservation (SP-12); concurrency readiness (SP-13) |

**Execution boundary:** independently executable shell process (subprocess) behind the canonical plugin/provider boundary — NOT in-process import (distinguishes SP from ECOS-HELLO's "importable, not platform-executed"). Subprocess lifecycle, argument/result contracts, and failure must produce trace + provenance + replay evidence. Governance requirements: admission through the canonical registry; unauthorised operations refused **before subprocess start** with evidence proving the process was not started (SP-08); unknown capabilities fail explicitly (SP-09). Namespacing, manifest structure and capability registration follow the canonical plugin architecture (ECOS-A..E corpus; no parallel mechanism permitted — AC-15).

**Conformance tests (SP-01..SP-15) and workstream assignment:**

| ID | Test | WS-1 | Later |
|---|---|---|---|
| SP-01 | Shell operation executes outside the Chorais Python process | ✔ | |
| SP-02 | Zero-argument invocation | ✔ | |
| SP-03 | Exact authored argument fidelity | ✔ | |
| SP-04 | Fixed packaged content retrieval | ✔ | |
| SP-05 | Provider identity = declared + authorised provider | ✔ | |
| SP-06 | Capability resolves through canonical registry | ✔ | |
| SP-07 | Subsequent stage consumes a prior result | partial (binding-propagation leg) | WS-3 (full typed carriage) |
| SP-08 | Unauthorised operation refused before subprocess execution; prohibited process provably not started | ✔ | |
| SP-09 | Unknown/unsupported capability → explicit failure, not silent success | ✔ | |
| SP-10 | Provenance identifies plugin, capability, invocation | ✔ | |
| SP-11 | Deterministic replay evidence | ✔ | |
| SP-12 | `delayed_echo` preserves identity + requested delay | ✔ | |
| SP-13 | Execution model supports independent delayed invocations | specify now | WS-4 (implement) |
| SP-14 | ALL/ANY/NAMED/QUORUM join semantics specified | specify now | WS-4 (implement) |
| SP-15 | Entry-point parity: CLI/HTTP/programmatic honour the same contracts | ✔ | |

---

## 12. D10 — WS-1 Implementation Recommendation (smallest coherent implementation)

**Proposed sequence (commissioning boundaries; nothing herein authorises implementation):**

1. **Authority acts first (no code):** lift/disposition pause #2 + ADR-RX-01 (cluster work); entry-point version-carrier ruling; tool-vocabulary extension ruling; adopt-or-amend EBC-1 (§10); WS-1 commission under R-17-4 with R-17-6 CF/DP disposition register included in the opening package.
2. **Fidelity corrections (L1/L2 + diagnostics):** carry or loudly disposition the L1 field set; parallel-qualifier loud diagnostics (realisation stays WS-4); extract authored `provider_id`; invocation-bearing custom stages loud-or-executed; interpolation raw-object hygiene. Exit: no executable construct within WS-1 scope silently disappears (charter completion gate).
3. **System Probe:** implement plugin per §11 within the canonical plugin architecture; wire entry-point participation; subprocess execution boundary; governance negative path. Exit: SP-01..06, SP-08..SP-12 green through the Chord pathway.
4. **Conformance estate:** SP-15 entry-point parity test; golden tests extended to qualifier/anchor coverage; EBC-1 disposition table as a maintained conformance artefact; regression gates — `tests/unit` (9687 green) remains green unmodified; the 61-test stdlib-resolution red diagnosed and dispositioned before WS-1 closes (M-1 maintenance, separate authority).
5. **Explicit exclusions:** no parallel scheduler (WS-4), no cluster/persona realisation (WS-5/WS-6, pause-gated), no MCP transport build-out (WS-8), no Lattice integration (WS-10), no frontend work (WS-9), no grammar redesign, no ADR changes without Authority approval.

**Acceptance gates:** charter completion gate ("no silent disappearance" + System Probe canonical-pathway execution with correct arguments, provider identity, results and evidence) + SP estate + regression green + R-17-6 disposition register complete.

---

## 13. D11 — Executive Decision Briefing

**Which Chord constructs are genuinely executable today?** Scena/stage structure, sequential ordering, transition graphs (`goto`/`when`/`on_error`), `run{chorus}` chains, non-empty assembly graphs (lowered to prompt stages with fail-closed edge rejection), `metadata{}`-sourced providers/memory, resolved interpolations, and tool stages **when explicitly anchored `> tool`** (with forced "default" provider selection). Live-verified: `basic.chord` executes end-to-end through the governed loop.

**Which are silently discarded?** L1 field set (`providers{}`, `memory{}`, `safety`, `ingress`, `allow`, `deny`, `resources`, `entry_stage`, `artifact_graph`, `governance_envelope`, `stage_order`, `concurrency_determinism`, `replay_metadata`); all parallel/scheduling qualifiers (L2); node routing/models/memory, hooks/signals/event routes; standalone persona/cluster decls (L0); assembly graph error routes.

**Which are merely carried?** Authored tool-call arguments and `provider_id` (carried into `config["invocations"]`, zero consumers); stage governance metadata; registry overlays; expansion stubs; persona/cluster effective fields; posture/profiles; provenance tags.

**Which runtime capabilities are disconnected from Chord?** PersonaExecutor, ClusterExecutor, AssemblyExecutor, ScenaExecutor, the full cognition pipeline (fan-out → consensus with dissent/veto → governance evaluation), plugin entry-point admission (repo declares zero entry points), replay-as-operator-surface. All are real, tested, and unflagged — reachable only programmatically, via dedicated CLIs, or via sutarti's non-Chord modes.

**Which historical acceptance claims require qualification?** ECOS-HELLO (contract, not execution — capability body never platform-executed); CIET-2.9 persona/cluster (test-only, stub-based); WS-G "REALISED" rows (battery-validated component); F:15 "LATTICE REALISED" (semantics carried). The estate's two VALID-END-USER anchors: ALPHA-DEMO certified surface (bounded, now pause-gated) and F:17 Registry Resolve (lattice CLI, RRV corpus).

**Which implementations should be retained / merged / retired?** Retain: bootstrap loop (canonical), cognition stack (behind the one bridge), ClusterExecutor (as DAG-node executor only), both replay engines (roles recorded). Retain-with-limitation: execution/ ABC engine family (fenced, no production caller). Record test-only: ChordExecutor. Merge-or-record: dual expansion engines. The prior "stale Engine stack" retirement premise is withdrawn — nothing is stale.

**Recommended G-14 decision:** Option A′ + D — bootstrap-canonical convergence with delegation bridges + selective consolidation (§7.2). The corrected premise (no stale stack) makes this a wiring decision with low re-architecture risk.

**Smallest implementation needed for System Probe:** fidelity corrections (§12 step 2) → probe plugin through canonical admission/registry → SP-01..12 green; blocked by three rulings (version carrier, tool vocabulary, entry-point declaration) and the WS-1 commission itself (R-17-4).

**What should be commissioned next?** (1) The WS-1 execution commission (with R-17-6 register + pause dispositions attached); (2) the three authority rulings; (3) M-1 maintenance (61-test diagnosis + ConsensusEngine docstring correction); (4) WS-3 data-flow commission immediately after (SP-07 dependency).

**Overall confidence: 87/100 (HIGH).** Deductions: `when`-predicate runtime evaluation depth unverified (medium); example characterisations for `provider/mcp/replay_inspection.chord` from same-HEAD prior reads, not re-diffed; hook/signal/event-route fate verified by targeted lowering read, not exhaustive consumer sweep; consensus coverage gap (no unit test) limits behavioural-confidence on veto paths; C7 end-user evidence relies on the record's own verification claim, not independent re-execution (pause-gated).

---

## 14. Acceptance Criteria Trace (AC-01..AC-20)

| AC | Evidence |
|---|---|
| AC-01 baseline recorded | §1 (all three repos, HEAD verified by all four streams) |
| AC-02 construct inventory complete within scope | §2.2 A1–A8 + discovered items (§2.2 tail); grammar cross-checked against tree-sitter-chord |
| AC-03 every construct classified | §2.2 fate columns (CONSUMED/CARRIED-NOT-CONSUMED/SILENTLY-DISCARDED/LOUD) |
| AC-04 runtime capabilities independently inventoried | §3 (25 capabilities) |
| AC-05 test-only vs end-user distinguished | §3 entry-point column; §5 classifications; §12.3 prior-lead revalidation |
| AC-06 carriage vs consumption distinguished | CARRIED-NOT-CONSUMED class throughout (§2.1 L2/L4, §2.2) |
| AC-07 historical acceptance evaluated against evidence | §5 (14 claims, quoted wording where classification hinges on it) |
| AC-08 disconnected pathways identified | §6.4 (precise disconnection restated) |
| AC-09 duplicated implementation identified | §6.2 (P1–P7) |
| AC-10 G-14 alternatives critically compared | §7.1 |
| AC-11 recommended approach evidence-backed | §7.2 (ECOS-A AO-3, bridge precedents, test-estate signals) |
| AC-12 every material gap has a disposition | §9 (all rows dispositioned) |
| AC-13 System Probe contract specified | §11 (operations, identity, boundary, prerequisites) |
| AC-14 conformance tests defined | §11 SP-01..SP-15 with WS assignment |
| AC-15 existing plugin architecture preserved | §11 (canonical groups only; no parallel mechanism proposed anywhere in this package) |
| AC-16 governance and replay implications assessed | §3 #3/#7/#20; §10 EBC-1 rules 6/8; §6.1 per-stack governance/replay notes |
| AC-17 existing authority restrictions identified | §5 pauses #1/#2 + full 13-pause inventory in stream C; R-17-4/R-17-6 |
| AC-18 no implementation changes | Read-only verified by all four streams (one read-only compile+run; no writes; no servers; no credential use). Only this package written, to Working State |
| AC-19 smallest coherent WS-1 implementation identified | §12 |
| AC-20 unsupported claims and uncertainties recorded | §13 confidence deductions; Unknowns flagged inline (§2.2, §2.4, §3 #18) |

---

*End of audit package. Working State record — promotion into programme records requires the Authority's acceptance disposition. No implementation is authorised by this document.*
