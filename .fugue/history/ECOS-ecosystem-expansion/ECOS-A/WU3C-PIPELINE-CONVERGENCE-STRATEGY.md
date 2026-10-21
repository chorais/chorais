# WU-3C — Pipeline Convergence & Assimilation Strategy

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR anchor | DECOR-ECOS.1 |
| Work unit | WU-3C — Pipeline Convergence & Assimilation Strategy |
| Status | COMPLETE — authority preparation / architecture assessment / design investigation |
| Authority | figurativelycthulhu (Tech Lead); rulings G1–G6 and standing pauses unchanged and not re-litigated here |
| Boundary | No runtime refactoring. No semantic contract ratification. No ADR modification. No retirement enacted. No authority act performed. ADR drafts permitted (one produced, marked DRAFT — NOT RATIFIED). |

---

## 1. Executive Summary

1. **Assimilation-based convergence is feasible.** The v2 fork can be converged into the executed v1 path by **assimilating concepts** (digest-chained state transitions, deterministic recovery ladder, micro-batch planner layering, canonical error families, dataclass-aware canonical digests, local envelope-sealing discipline) rather than **promoting or porting v2 code**. Concept-level assimilation is semantically loss-neutral and behaviour-preserving; type-level adoption without the WU-3 lossless type model would reintroduce the erosion documented in WU-3A §8 and WU-3 §3.7.

2. **The v2 fork decomposes into two materially different halves.** Investigation performed under this work unit (§2.3–2.5, §6, §12 F1–F4) established:
   - a **local execution spine** — `runtime_loop_v2` plus seven local modules (`persona_gate_v2`, `routing_v2`, `invocation_planner_v2`, `invocation_executor_v2`, `state_transition_v2`, `recovery_v2`, `errors_v2`), ≈ 1,715–1,815 LOC, zero distributed tokens in the seven local modules;
   - **distributed-shaped surfaces** — `distributed_hooks_v2` (785 LOC, 100% distributed-domain: hooks, drift scoring, gates, six chaos simulators) and the distributed machinery inside `sealing_v2` (≈ 312 LOC: create/merge/hash + governance/provenance embeds), ≈ 1,100–1,200 LOC combined (≈ 38–41% of the runtime-v2 family);
   - **zero sutarti coupling in either direction** — the v2 fork does not import the `sutarti/` distributed runtime, and `sutarti/` does not import any `*_v2` module (§2.4). The v2 distributed material is a self-contained parallel model of the distributed domain, produced by the CEIT-2.7.x distributed-substrate workstream (§2.5), not evidence of v2 execution adoption.

3. **`chord/pipeline_v2` is not distributed.** Of 2,443 LOC, only 65 lines carry distributed tokens (≈ 2.7%); the distributed content is a compiler-side **metadata axis** (`DistributedLineageV2`, `chord/pipeline_v2/types.py:17–23`) plus validation families (`E-EIR-DISTRIBUTED-*`, `E-CSAF-DIST-*`). It carries no mesh execution semantics (§2.3, §5).

4. **Three convergence paths are sized** (§8): **Minimal** (contract-first assimilation; v2 modules untouched; low blast radius; no behaviour change), **Moderate** (adds concept adoption into v1 execution surfaces behind existing interfaces), **Full** (adds compiler-side lowering convergence; blocked on ADR-0078 ratification). The evidence-supported lowest-blast-radius path to a single authoritative pipeline is the Minimal path followed by staged Moderate steps (§8.4, §10).

5. **Test-tier constraints are concentrated in the distributed tier.** The `SealingEngineV2` distributed machinery and `DistributedRuntimeHooksV2` are consumed across dark/golden/integration x27 suites and unit suites (§7), while the executed-path golden suites do not consume the v2 loop. Any distributed-surface disposition therefore requires its own test-tier plan, separate from ECOS-A's single-instance convergence.

6. **One erratum against WU-3A is recorded** (§12 F5, §6.7): WU-3A §9.2 characterised `distributed_hooks_v2` as "wired as runtime hooks on the executed stack's distributed surfaces". The import graph proves its only in-package consumers are the dormant `runtime_loop_v2` and the package export surface; the executed-stack-consumed v2-named module is `drift_detection_framework` (via `chorais/chorais/cli/runtime_cli.py:47–51`, an operator surface). The F9 naming-hazard finding stands — sharpened by this erratum.

7. **Deliverables produced by this work unit:** this strategy document, and `ADR-DRAFT-PIPELINE-CANONICALISATION-CONVERGENCE.md` (same directory; status **DRAFT — NOT RATIFIED**; placeholder number ADR-XXXX). No existing ADR was modified.

---

## 2. Convergence Feasibility Assessment

### 2.1 Target state (mandate)

One semantic model, one lowering pipeline, one execution path, one authority chain — consistent with the recorded ECOS strategy **"Unify first, extend second"** (ECOS programme-open authority Q4) and with ruling G1 (ADR-0074 authoritative as contract anchor), G2 (`chord/ir/types.py` semantic authority; `pipeline_v2` non-authoritative until ADR-0078 ratifies), G5 (sutarti external semantics converge at `sutarti_bridge`).

### 2.2 Executed path (unchanged from WU-3A)

The executed spine remains v1 end-to-end: `run_chord_source` (`chord/bootstrap/run_chord.py:583–593`) called by `chord_runner.py:242–252`, `debug_cli.py:250–259`, `chord_executor.py:199–203`, `runtime_adapter.py:28–31`; documented by X.11 (`x11-runtime-wiring-blueprint.md:14–21,32–35`). WU-3A §4/§6 consumer evidence is incorporated by reference and was not re-derived.

### 2.3 v2 inventory decomposition — local spine vs distributed-shaped surfaces

Measured this session (`wc -l` and case-insensitive token census for `distributed|partition|lease|reconcile|mesh|sutarti`):

| Module (runtime v2) | LOC | Distributed tokens | Domain classification | Consumption state |
|---|---|---|---|---|
| `distributed_hooks_v2.py` | 785 | 113 | **Distributed** (100%) — 24 symbols: partition/lease/commit/reconcile hooks (`:24–65`), replay collector (`:67–86`), failure envelope (`:88–111`), reconcile/equivalence (`:113–143`), determinism scoring/drift/gate (`:145–363`), governance drift/gates/confidence (`:365–519`), six chaos simulators (`:522–761`), `run` orchestrator (`:763–785`) | Dormant-loop-integrated + test-consumed (§7) |
| `runtime_loop_v2.py` | 781 | 29 | Local spine (7-phase loop) with distributed-first event integration: success-path distributed events (`:177–204`), failure-path distributed failure envelopes + reconcile (`:278–342`) | Dormant (test-only; WU-3A §4) |
| `sealing_v2.py` | 467 | 53 | Mixed — local sealing (`seal` `:40–106`, `seal_failure` `:108–151`, ≈ 151 LOC) + distributed machinery (`create_distributed_envelope` `:153–185`, `merge_distributed_envelopes` `:187–273`, `distributed_envelope_hash` `:275–317`, governance/provenance embeds `:321–467`, ≈ 312 LOC) | Local: loop + unit suites. Distributed: x27 dark/golden/integration suites (§7) |
| `routing_v2.py` | 190 | 0 | Local — RoutePlanV2 freeze + signature (`:29–38`), degraded routes (`:134–153`) | Dormant |
| `invocation_executor_v2.py` | 208 | 0 | Local — batch-ordered execution, canonical output normalisation, stable merge ordering | Dormant |
| `invocation_planner_v2.py` | 135 | 0 | Local — topological micro-batch layering, cycle detection, `(batch, id)` ordering | Dormant |
| `persona_gate_v2.py` | 100 | 0 | Local — fail-closed persona validation, attestation (`:82–99`) | Dormant |
| `errors_v2.py` | 99 | 0 | Local — canonical error envelope; `E-DIST-` → COMPENSATING_ACTION_REQUIRED class (`:41–42`) | Dormant |
| `recovery_v2.py` | 82 | 0 | Local — priority ladder FAIL_STOP → DETERMINISTIC_FALLBACK_ROUTE → DETERMINISTIC_RETRY → COMPENSATING_ACTIONS_ONLY → FAIL_STOP | Dormant |
| `state_transition_v2.py` | 68 | 0 | Local — pure SHA-256 digest chain over canonical JSON per invocation record | Dormant |
| **Runtime v2 total** | **2,915** | — | Distributed-shaped ≈ 1,100–1,200 LOC (≈ 38–41%); local spine ≈ 1,715–1,815 LOC | — |

| Module (chord pipeline_v2) | LOC | Distributed tokens | Note |
|---|---|---|---|
| `types.py` | 177 | 6 | `DistributedLineageV2` (`:17–23`, six fields) carried by `ScenaIRv2` (`:84–94`) and `EffectiveScenaIRv2` (`:125–135`) |
| `semantic_enforcement.py` | 738 | 18 | `E-CSAF-DIST-*` families incl. `_collect_distributed_diagnostics` (`:626–664`) |
| `handoff.py` | 115 | 13 | Distributed keys embedded in both envelopes (`:30–38`, `:84–94`); transition-vector omits predicate (`:54–63,101` — WU-3A §7) |
| `lowering.py` | 326 | 12 | `DistributedLineageV2` **fabricated defaults** (`:178–187`: `partition_key=f"{name}@{version}"`, `lease:default`, `commit:default`, `reconcile:default`, `collector:default`) |
| `projection.py` | 192 | 12 | `E-EIR-DISTRIBUTED-MISSING-KEYS` gate (`:91–109`) |
| others | 895 | 4 | `errors.py` `E-EIR-DISTRIBUTED` family registration; `semantic_projection.py` 1; `__init__.py` 2 |
| **chord pipeline_v2 total** | **2,443** | **65** | Metadata axis + validation only — **no mesh execution semantics** |

Combined v2 fork: **5,358 LOC**.

### 2.4 Sutarti coupling assessment — none in either direction

- `sutarti/` is the top-level distributed-runtime subsystem (cluster, mesh, scena, persona, provider, registry, ir, web — `.fugue/codebase-guide.md` repository topology): **178 Python files, 25,632 LOC**.
- sutarti imports **down from** the v1 chorais stack only: `RuntimeRegistryHub` + eight registries (`sutarti/engine/runtime/engine.py:982–993`), `ExecutionEngine` with delegated local execution (`engine.py:1003–1010`, `:1614–1618`), `chorais.runtime.mcp.unified_error_mapping` (`sutarti/persona/error_mapper.py:18–21`, `sutarti/web/error_formatter.py:20–23`, `sutarti/web/ws_error_formatter.py:19–22`), `chorais.cli.argparse_utils` (`sutarti/cli/main.py:11–24`), `chorais.web.live.resilience` (`sutarti/web/websocket_handlers.py:14–21`).
- **No `*_v2` runtime module and no `chord.pipeline_v2` module is imported by sutarti; the v2 fork imports nothing from sutarti.** A full-repository consumer sweep for `distributed_hooks_v2|DistributedRuntimeHooksV2|sealing_v2|SealingEngineV2` (140+ matches reviewed) produced no sutarti, cognition, ensemble, or v1-production consumer.
- The executed v1 side carries its **own** distributed substrate, larger than the entire v2 fork's distributed half: `execution_engine.py` 550 LOC (Phase 5 `SutartiBridge` wiring `:80–83`, `execute_sutarti_persona/scena/cluster` `:203–277`), `sutarti_bridge.py` 436 LOC, `distributed_consistency.py` 984 LOC, `distributed_envelope_propagation.py` 331 LOC, `distributed_determinism_scoring.py` 239 LOC, `drift_detection_framework.py` 1,462 LOC — six modules totalling **4,002 LOC** — plus `chaos/` mesh-partition simulators, `distributed_planner.py`, `distributed_routing.py`, and the `DistributedRouter`/`DistributedDebuggingEngine` surfaces.

**Feasibility conclusion:** the v2 fork and the sutarti distributed runtime are **disjoint architectures modelling the same domain in parallel**. Convergence of the v2 fork into the executed path neither touches nor requires sutarti; per ruling G5, sutarti internal semantics remain internal and external semantics converge at `sutarti_bridge` — a boundary this strategy does not cross.

### 2.5 Why v2-named files carry distributed machinery — CEIT-2.7.x lineage

The distributed shape of the v2-named files is a product of the **distributed-substrate workstream**, not of v2 execution adoption:

- CEIT-2.7.0 (`docs/audit/ceit-2.7.0-distributed-substrate-audit-and-design.md`) audited `distributed_hooks_v2` as distributed primitive A.1.1 and `SealingEngineV2` as A.1.4; its design (§B.2 `:360–365`, §B.3 `:387–392`) and extension plan (§C.1 table `:464–474`; §C.4 sequence `:496–504`) explicitly scheduled: extend `sealing_v2` with distributed envelope types/merging; extend `distributed_hooks_v2` with scoring/drift/gates; create `distributed_envelope_propagation.py` and `distributed_determinism_scoring.py` (the latter two were created as **v1-side siblings**, consistent with `docs/implementation-summary-ceit-2.7.0.md:40–41,119–120` "extends ... without duplication").
- CEIT-2.7.1 (`docs/audit/CEIT/CEIT-2.7.1-DISTRIBUTED-MODULES-AUDIT.md`) classifies `distributed_hooks_v2` as fully distributed (✅, §1.3) and `sealing_v2` as partially distributed (⚠️, §2.3).
- B1.2 (ADR-0074 implementation record, `docs/adr/0074-runtime-loop-v2.md:149–152`) and B1.3.1 (ADR-0075, `docs/adr/0075-error-propagation-and-recovery-v2.md:121–123,147–150`) introduced/extended both files as part of the Path B v2 lane.

The same five-key distributed model appears in both v2 halves (`partition/lease/commit/reconcile/replay_collector` — hooks outputs in `distributed_hooks_v2:24–86`; lineage keys in `chord/pipeline_v2/types.py:17–23`), evidencing a shared conceptual model rather than shared execution.

### 2.6 Feasibility verdicts per convergence object

| Convergence object | Feasible by assimilation? | Governing condition |
|---|---|---|
| Digest-chained state transitions | Yes | Transition vector must carry predicate + priority (WU-3 §7) |
| Deterministic recovery ladder | Yes | Vocabulary alignment with v1 recovery machinery; no behavioural change |
| Micro-batch planner layering + attestation | Yes | Types under the lossless model; payloads typed at contract level |
| Canonical error envelope + recoverability classes | Yes, after refactor | Align with canonical error-family registry (WU-1 A-series; `chord/pipeline_v2/errors.py` family model) |
| Local envelope sealing discipline | Yes | Map onto ADR-0094 snapshot model (WU-1 §4 candidate contract) |
| RoutePlan freeze + signature | Yes | Single RoutePlan vocabulary (WU-1 S-series) |
| Canonical-JSON/digest helpers | Yes | Dedupe to one helper family |
| Semantic enforcement diagnostics model | Yes | Family registry assimilable; enforcement of v2 vocabularies not |
| v2 IR **types** (StageIRv2/InvocationIRv2/TransitionIRv2) as canonical | **No** | Lossy (WU-3A §8; WU-3 §3.7); requires ADR-0078 lossless model (WU-3 §8) first |
| `compile_scena_ir_v2` compile entry as input to execution | **No (today)** | Broken at canonical input (`lowering.py:104` AttributeError; WU-3A F4/M.2.1 D-6) |
| Runtime loop 7-phase spine as execution replacement | **Not recommended by evidence** | Zero production soak, untyped `Mapping` loop contract (defer list, `state-of-the-union.md:321`), duplicates live v1 spine; contract-level unification (WU-2/G1) achieves the mandate without a spine swap |
| Distributed hooks / distributed envelope machinery | **Out of scope** | CEIT-2.7.x substrate lineage; HITL-4-facing under recorded ECOS ownership (Q5: distributed validation = HITL-4); test-tier consumption only (§7) |

### 2.7 Feasibility blockers

1. **ADR-0078 unresolved** — v2 type layer remains lossy and non-authoritative (G2; WU-3 posture open). All type-shaped convergence is gated on the WU-3 §8 lossless model.
2. **Input boundary broken** — `compile_scena_ir_v2` raises `AttributeError` on canonical scena (`lowering.py:104`), schema-version gate ordering at `:195–204` (`chord/pipeline_v2/canonical_scena.json` carries top-level `schema_version`; WU-3A empirical check).
3. **Untyped loop contract** — `RuntimeLoopV2Request/Result/Error` are `Mapping[str, Any]`-shaped; recorded defer item ("revisit when the loop contract is ratified", `state-of-the-union.md:321`).

---

## 3. Assimilation Matrix

Classifications per mandate vocabulary. "Assimilate" means adopt the concept into the contract/executed path; it never means promote the v2 module as-is.

| # | v2 concept | Location | Classification | Rationale & conditions |
|---|---|---|---|---|
| 1 | Digest-chained state transitions (pure SHA-256 chain over canonical JSON per invocation record) | `state_transition_v2.py:28–68` | **Assimilate** | Resolves fork A5 (v1 `RuntimeState` mutable); pure and deterministic; must carry predicate + priority in the transition vector (WU-3 §7 digest treatment) |
| 2 | Deterministic recovery priority ladder | `recovery_v2.py:1–82` | **Assimilate** (as vocabulary) | Ladder (FAIL_STOP → DETERMINISTIC_FALLBACK_ROUTE → DETERMINISTIC_RETRY → COMPENSATING_ACTIONS_ONLY → FAIL_STOP) formalises recovery ordering; align with v1 recovery semantics and `routing_v2` `recovery_action` metadata (`routing_v2.py:163`) |
| 3 | Planner/executor separation with micro-batch layering + attestation | `invocation_planner_v2.py` (topological layering, cycle detection, `(batch, id)` ordering; `batch_id`, `attestation` fields) | **Assimilate** (concept); **Refactor Required** (types) | Deterministic layering and per-entry attestation are additive semantics; payloads must be typed under the lossless model |
| 4 | Batch-ordered deterministic execution + stable merge ordering `(route_key, sequence_index, invocation_id)` + canonical output normalisation | `invocation_executor_v2.py` | **Assimilate** (concept) | Deterministic ordering/normalisation rules strengthen the executed path's determinism evidence |
| 5 | Canonical error envelope + recoverability classes (code-derived) | `errors_v2.py:29–71` | **Refactor Required → Assimilate** | Family registry should be the richer `chord/pipeline_v2/errors.py` `ERROR_CODE_FAMILY` model; `E-DIST` classification retained as a recoverability class, not as invocation semantics (G3) |
| 6 | Canonical error-family registry (`ERROR_CODE_FAMILY`, envelope factories) | `chord/pipeline_v2/errors.py:1–74` | **Assimilate** | Canonical families (`E-IR-*`, `E-EIR-*`, `E-SCENA-SEMANTIC-*`) are a convergence-ready error vocabulary (WU-1 A-series forks) |
| 7 | Local envelope sealing (result/replay/debug envelopes, `final_state_hash`) | `sealing_v2.py:40–151` | **Assimilate** (concept) | Maps onto the ADR-0094 digest-chained snapshot model (WU-1 §4); local-only, no distributed dependency |
| 8 | RoutePlan immutable freeze + signature | `routing_v2.py:29–38,84–87` | **Assimilate** (concept) | Single RoutePlan vocabulary (WU-1 §4); freeze semantics are contract material |
| 9 | Fail-closed persona gate with attestation | `persona_gate_v2.py:36–99` | **Retain As-Is (v1)** + assimilate attestation concept | v1 persona governance is richer (ChorusGovernance* family); v2 gate is a thin validator |
| 10 | Dataclass-aware `canonical_json`/`canonical_digest` | `chord/pipeline_v2/ordering.py:1–32`; duplicated per-module in `errors_v2.py:17–26`, `state_transition_v2.py`, `sealing_v2.py:13–26` | **Assimilate** (dedupe) | One canonical helper family; removes duplicated digest code (dead `deterministic_error_vector` in `ordering.py` is a retirement candidate, §9) |
| 11 | Semantic-enforcement diagnostics model (surface/path/severity/family metadata) | `chord/pipeline_v2/semantic_enforcement.py` | **Assimilate** (diagnostic shape) | Diagnostic metadata model is contract-useful; enforcement of v2 vocabularies (over-strict invocation kinds `:200`) is **not** assimilated (WU-3 §4) |
| 12 | Loop spine replacement (7-phase state machine) | `runtime_loop_v2.py` | **Retire (proposed)** — not assimilated as spine | Contract-level unification via WU-2/G1 anchors (`RuntimeStage`/`RuntimeTransition`/`RuntimeScena`) achieves the mandate; spine swap adds risk without recorded need (§2.6) |
| 13 | Distributed hooks (partition/lease/commit/reconcile/replay), drift scoring, gates, chaos simulations | `distributed_hooks_v2.py` (entire) | **Retain As-Is** — outside ECOS-A scope | CEIT-2.7.x substrate lineage; HITL-4-facing (ECOS Q5); zero production wiring (§6.7); x27/unit test consumption only (§7) |
| 14 | Distributed envelope machinery (create/merge/hash, governance/provenance embeds) | `sealing_v2.py:153–467` | **Retain As-Is** — outside ECOS-A scope | Same rationale as #13; cross-tier suite consumers (§7) |
| 15 | `DistributedLineageV2` metadata axis (six keys + vector) | `chord/pipeline_v2/types.py:17–23`; fabricated defaults `lowering.py:178–187` | **Under Review** | Whether lineage metadata is optional-carried in the unified contract is a contract-design decision (HITL-4 ownership of distributed validation); fabricated defaults must not survive into any canonical form |
| 16 | Compile chain `compile_scena_ir_v2` → L2 → L3 → semantic projection → envelopes | `chord/pipeline_v2/pipeline.py:1–46` | **Refactor Required** (post-ADR-0078) | Blocked on lossless types + input-boundary repair (§2.7); layering concept assimilable (§5) |
| 17 | `assembly_lowering` | `chord/pipeline_v2/assembly_lowering.py` (573 LOC) | **Retain As-Is** — already live | The one pipeline_v2 component with production soak (Batch M persona materialisation; `assembly_lowering.py:143,153` max_tokens default cited in Batch-M roundtrip certification) |
| 18 | Handoff envelope builders | `chord/pipeline_v2/handoff.py:30–94` | **Refactor Required** | Transition vector must carry predicate + priority (WU-3 §7) before any adoption |

---

## 4. Semantic Preservation Assessment

Baseline fidelity losses recorded in WU-3A §8 and WU-3 §3.7 are incorporated: StageIR 28→6 fields (21.4% field retention), InvocationIR 7→4 (57.1%), TransitionIR 5→4 (80%; dropped field = predicate), ScenaIR 29→19 (65.5%), `dict[str, ValueIR]` type-erasure via `value_ir_to_primitive`, MetadataV2 fabricated defaults.

| Semantic axis | v2 state (WU-3A §7) | Assimilation without loss possible? | Condition |
|---|---|---|---|
| Stage semantics | Modified (eroded) | Only via WU-3 §8 lossless typed-carrier model | Mandatory field additions per WU-3 §8; no `StageIRv2` adoption before ADR-0078 |
| Invocation semantics | Modified (eroded) | Same condition | Includes invocation-kind vocabulary convergence (L1 authority `{tool,persona,cluster,memory,custom}`; G3) |
| Transition semantics | Modified (predicate dropped in v2 digests) | Yes — assimilate the digest-chain mechanism, define the vector over L1-authoritative forms with predicate + priority | WU-3 §7 |
| Dependency | Lost in v2 | Yes — by not adopting v2 dependency handling; contract defines it | WU-2 contract material |
| Concurrency | Lost in v2 (invented: micro-batches) | Yes — micro-batch layering is additive, not replacement | #3 above |
| Determinism | Extended in v2 | Yes — additive (deterministic ordering, attestation, lineage-vector uniqueness checks) | Lineage vector check `semantic_enforcement.py:538–551` usable as validation pattern |
| Capability binding | Lost in v2 | Yes — contract defines | G3: capability-resolution is binding/routing material |
| Provider binding | Lost in v2 | Yes — G3: provider invocation remains out-of-band binding material | Documented as separate concern from action semantics (G3 constraint) |
| Tool invocation | Lost in v2 | Yes — contract defines | WU-2 |
| Recovery | Extended in v2 | Yes — ladder assimilation is additive | #2 above |
| Routing | Lost in v2 (invented: RoutePlan freeze) | Yes — freeze concept assimilable | #8 above |
| Error semantics | Extended in v2 | Yes — envelope/family assimilation additive | #5, #6 above |

**Anything requiring semantic erosion (explicit list):**
1. Adopting `StageIRv2` / `InvocationIRv2` / `TransitionIRv2` as canonical forms without the WU-3 §8 mandatory field additions — erosion 21.4% / 57.1% / 80% respectively.
2. Carrying `MetadataV2` fabricated defaults into any canonical artefact (`lowering.py:42–55,178–187`).
3. Digesting transitions over the v2 `{from,to,kind}` vector (`handoff.py:54–63,101`) without predicate + priority — collision risk between semantically distinct transitions (WU-3A §7, WU-3 §7).
4. Enforcing the v2 over-strict invocation-kind vocabulary `{tool,memory}` (`semantic_enforcement.py:200`) or the misaligned projection `{tool,memory,provider}` (`semantic_projection.py:43`) against the L1 authority (WU-3 §4).

**Verdict:** convergence without semantic loss is achievable — (a) unconditionally for concept-level assimilation (mechanisms, vocabularies, ordering rules, diagnostic shapes), and (b) conditionally for type-shaped assimilation, with the condition being the ADR-0078 lossless model (WU-3 §8).

---

## 5. Lowering Strategy

### 5.1 Current layering

- **Executed:** chord IR → `chord_to_scena` → CanonicalScena → v1 runtime (`run_chord_source` hot path). No v2 lowering participation on the executed path (WU-3A §6).
- **Parallel (pipeline_v2):** `compile_scena_ir_v2`/`compile_scena_ast_v2` (`pipeline.py:1–46`) → L2 lowering (`lowering.py`) → L3 projection (`projection.py`) → semantic projection (`semantic_projection.py`) → enforcement (`semantic_enforcement.py`) → two envelopes (`handoff.py`). Input boundary broken at canonical scena (`lowering.py:104`); gate ordering `:195–204`.
- **Partially adopted:** `assembly_lowering.py` — live on the persona materialisation path (Batch M handoffs; WU-3A §6).

### 5.2 Can pipeline_v2 be re-expressed as a lower layer inside the authoritative execution path?

**Analysis (design material, no decision):** Yes, conditionally — as a **post-canonical lowering/refinement pass**, not as a competing pipeline:

1. **Merged layering (proposed target shape):** chord IR → CanonicalScena (single canonical form; `chord/ir/types.py` authority per G2) → *optional* refinement passes (the v2 L2/L3 pass structure, re-implemented over the lossless type model) → execution surfaces. The pass structure (lower → project → enforce semantics → emit handoff envelopes) is the assimilable concept; the lossy types and broken input are the disqualifiers.
2. **Required adapters:** input-boundary repair (`lowering.py:104` — providers-bearing scena dialect per WU-3A Q1/WU-3B Q1; schema-version gate ordering `:195–204`); type-model convergence per WU-3 §8 (typed-carrier convergence with hashed-projection-record fallback); transition-vector enrichment (`handoff.py` predicate + priority); invocation-kind alignment to the L1 authority (`semantic_projection.py:43` vs `semantic_enforcement.py:200`).
3. **Required removals:** parallel vocabulary forks (WU-1 S-series/A-series); the empty `scena_merge.py`; the CLI `debug_plan` decorative compile path's claim to semantic authority (G2).
4. **Bridge components:** none required toward the v1 runtime — runtime-side v2 modules are dependency-light (intra-family + stdlib only; verified imports `runtime_loop_v2.py:1–18`). The chord-side bridge is the type model itself, not an adapter layer.
5. **No v2 promotion by default:** re-expression as a lower layer is proposed **after** ADR-0078 ratification; until then the executed lowering chain remains authoritative (G2; W-3 hold).

---

## 6. Runtime_v2 Assessment

Component classification per mandate vocabulary (Reusable / Redundant / Conflicting / Broken / Dormant).

### 6.1 Planner — `invocation_planner_v2.py`
**Reusable** (concept). Topological dependency layering with cycle detection, deterministic `(batch, id)` ordering, `batch_id` + `attestation` plan-entry fields. No v1 counterpart provides plan-level attestation.

### 6.2 Executor — `invocation_executor_v2.py`
**Redundant** (as code — duplicates v1 stage execution), **Reusable** (as rules): batch-ordered deterministic execution, canonical output normalisation, stable merge ordering `(route_key, sequence_index, invocation_id)`, `InvocationExecutionRecordV2/ReportV2` evidence shapes.

### 6.3 Recovery — `recovery_v2.py`
**Reusable** (vocabulary). Priority ladder + payload-driven fallback/retry/compensating fields (`recovery_fallback_providers`, `retry_attempt_ids`, `compensating_actions`). Complements ADR-0075 recovery semantics; v1-side machinery remains the executed implementation.

### 6.4 State transition — `state_transition_v2.py`
**Reusable** (mechanism). Pure digest-chain snapshot per invocation record — the strongest assimilation candidate (fork A5). Requires predicate + priority in the transition vector before adoption (WU-3 §7).

### 6.5 Digest layers
- `state_transition_v2` chain — **Reusable** (above).
- `sealing_v2` local digests (`final_state_hash`, input hash, route-plan digest, transition digest chain, `:40–151`) — **Reusable concept**, mapped onto ADR-0094 snapshots; partially **Redundant** with v1-side digest surfaces (admissibility `_compute_envelope_hash`, `distributed_envelope_propagation` merge evidence — WU-3A §9.2); dedupe under one contract definition.
- `distributed_hooks_v2` digests (`commit_hook` state hash, `governance_drift_detection` ordering hash `:365–422`) — **Dormant**; substrate lineage; not part of the single-instance contract.

### 6.6 Envelope models
- Local sealing envelopes (result/replay/debug) — **Reusable concept** (§3 #7).
- Distributed envelopes (`create_distributed_envelope`, `merge_distributed_envelopes`, `distributed_envelope_hash`, governance/provenance embeds, `:153–467`) — **Dormant**, CEIT-2.7.x lineage, out of ECOS-A scope; x27-consumed (§7).
- Handoff envelopes (chord-side) — **Conflicting** with canonical contract until predicate/priority remediation (WU-3 §7).

### 6.7 DistributedRuntimeHooksV2 — wiring status (erratum to WU-3A §9.2/F9)
Import-graph verification performed this session:
- In-package consumers of `distributed_hooks_v2`/`sealing_v2`: **only** `chorais/chorais/runtime/__init__.py` (export surface, `:267–272`) and `runtime_loop_v2.py:1–18` (dormant). No v1 production module imports either.
- `drift_detection_framework` (v2-named, 1,462 LOC) **is** imported by `chorais/chorais/cli/runtime_cli.py:47–51` — a live CLI operator surface, not the execution hot path; it is a separate module, not part of the v2 loop family, and does not import `distributed_hooks_v2`.
- Corroborating record: `docs/audit/rc-reconciliation/ARCHITECTURAL_TRUTHS.md` §8 lists `distributed_hooks_v2` among surfaces where "All distributed contracts are defined, but execution paths are not wired".
- **Erratum:** WU-3A §9.2 row for `distributed_hooks_v2` ("wired as runtime hooks on the executed stack's distributed surfaces") and the §9.3/F9 wording "wired despite the v2 name" overstate the wiring for `distributed_hooks_v2`. The F9 **naming hazard** finding stands and is sharpened: the name now misleads in three distinct ways (dormant v2 family; v2-named-but-substrate-extended files; v1 substrate modules). No governance conclusion of WU-3A changes — participation classification "dormant" (WU-3A §6) was already correct.

### 6.8 Loop spine
**Conflicting** with the executed v1 spine (`DefaultRuntimeLoop`, stage executor, transition router). Resolution is contract-level (WU-2/G1), not spine replacement (§2.6, §3 #12).

---

## 7. Test Impact Matrix

Impact ratings are per convergence path (§8): **M** = Minimal, **D** = Moderate, **F** = Full.

| Test tier / suite | Consumes | M | D | F | Notes |
|---|---|---|---|---|---|
| Golden executed-path suites | v1 spine (no v2) | No | Low | Low–Moderate | Behaviour-preserving stages must not touch these; Full-path compiler convergence touches inputs only via canonical forms |
| `tests/unit/test_runtime_loop_v2_b12.py` (19 tests) | `RuntimeLoopV2` end-to-end | No | High (if spine retired) | High | Retirement requires suite disposition; retention = no impact |
| `tests/unit/test_runtime_errors_v2_b13.py` (11) | `errors_v2`, recovery | No | Moderate | Moderate | Error-family refactor changes codes only if authority approves |
| `tests/unit/test_compiler_pipeline_v2_b24.py` (22) | `compile_scena_ir_v2` chain | No | Moderate | High | Input-boundary repair changes failure modes (M.2.1 D-6 fail-closed preserved) |
| `tests/unit/test_distributed_hooks_v2.py` (25+; CEIT-2.7.0 A.1.1) | `DistributedRuntimeHooksV2` | No | No | High (only if distributed surfaces retired — out of scope) | Substrate lineage; ECOS-A leaves untouched |
| `tests/unit/test_sealing_v2.py` | `SealingEngineV2` | No | No | High (same condition) | Same |
| **x27 dark/golden/integration distributed suites** — `test_distributed_envelope_dark_x27.py` (setUp `:21–31`; create/merge/hash), `test_distributed_governance_dark_x27.py` (`:10–20` confidence scoring, `:80–88` ordering-hash sensitivity, `:119–129` merge), `test_distributed_determinism_dark_x27.py` (`:22–25`), `test_end_to_end_dark_x27.py` (`:14–18` tamper/corruption/registry-divergence), plus golden + integration envelope/governance counterparts (`test_distributed_envelope_golden_x27.py` — frozen deterministic-seal golden, `test_distributed_governance_golden_x27.py`, `test_distributed_envelope_flow_x27.py`, `test_distributed_governance_flow_x27.py`) | `SealingEngineV2` distributed machinery; `DistributedRuntimeHooksV2` | No | No | Out of scope (excluded) | **SealingEngineV2 has cross-tier consumers beyond its unit suite** — a key discovery: distributed-surface disposition is a cross-tier event requiring its own evidence package |
| x27 replay/routing distributed suites (`test_distributed_replay_*_x27`, `test_distributed_routing_*_x27`, dark/golden/integration) | v1-side distributed surfaces | No | No | Low | Not v2-consuming; untouched by all paths |
| `tests/unit/test_runtime_api_surface_freeze_x140.py` | `chorais.runtime` export surface | Low | Moderate | Moderate | File exists; contains **no** v2 references today. Historical record (`docs/references/sutari.final.regression-30s.txt:4787–4893`) shows a freeze assertion over `runtime.__all__` that flagged v2 names (`SealingEngineV2`, `DistributedRuntimeHooksV2`, `RuntimeLoopV2` among the then-unexpected exports). Any retirement/rename of v2 exports must be verified against x140 (approval-gated surface change) |
| Fastlane — `test_fastlane_persona_verification.py` (pipeline_v2 types), `test_fastlane_runtime_debugger_stability.py` (`compile_scena_ir_v2`) | chord pipeline_v2 | No | Moderate | High | Debugger-envelope path is currently **broken** (WU-3A F4); input-boundary repair would change these suites' behaviour — must be sequenced with D-6 fail-closed discipline |
| Batch-M roundtrip certification surfaces | `assembly_lowering` | No | No | Low | Retained as-is in all paths |

**No test-regression acceptance** (non-goal): stages are sequenced so behaviour-preserving stages (M, early D) carry No/Low impact, and any impact-bearing step requires its own evidence before execution (§10, §11).

---

## 8. Blast Radius Analysis

### 8.1 Minimal Convergence Path (contract-first)
- **Content:** WU-2 contract design + ADR-0094 + ADR-0078 package (already produced/pending); assimilation happens **in the contract**, not in code; digest-helper dedupe and error-family registry adoption deferred to implementation only after hold lift.
- **Files touched:** contract/governance artefacts only (ECOS-A tranche directory; `docs/adr/` filing is approval-gated post-review per ADR-0094 precedent).
- **Subsystem impact:** none at runtime; none at compiler.
- **Test impact:** Low (documentation-level; x140 verification on any export change).
- **Risk:** lowest; unblocks authority decisions without code motion.

### 8.2 Moderate Convergence Path (contract + concept adoption)
- **Content:** Minimal + implement assimilable concepts in v1-side surfaces behind existing interfaces: digest-chained snapshots, recovery ladder vocabulary, plan-entry attestation, error-family registry, canonical-helper dedupe.
- **Files affected (estimated):** `chorais/runtime/` v1 execution modules (stage executor, transition router, executable plan, admissibility/context digest call sites), new shared canonical-helper module, `chorais/chorais/runtime/__init__.py` exports; v2 local-spine modules retired **after** concept port + suite disposition.
- **Subsystem impact:** runtime services (execution, transitions, recovery evidence); tooling none; developer workflows minor (import surface).
- **Test impact:** Moderate — v2 unit suites (b12/b13) need disposition; x27 distributed tier untouched; executed-path goldens must stay green (regression discipline).
- **Dependencies:** W-3 hold lift; ADR-0078 disposition for any type-shaped payload.

### 8.3 Full Convergence Path (compiler + runtime)
- **Content:** Moderate + chord-side lowering convergence (post-ADR-0078): input-boundary repair, L2/L3 passes over lossless types, semantic_projection alignment, handoff enrichment, retirement of `chord/pipeline_v2` shadow types and duplicates.
- **Files affected (estimated):** `chord/pipeline_v2/*` (10 files, 2,443 LOC), `chord/ir/types.py`-adjacent convergence material (no modification of `chord/ir/types.py` itself — it remains authoritative), `chord/bootstrap/run_chord.py` display paths, fastlane surfaces, v2 shadow types.
- **Subsystem impact:** compiler services + runtime + CLI debug surfaces + fastlane.
- **Test impact:** High tier (b24 compiler suite, fastlane debugger stability); x27 distributed tier remains untouched (distributed surfaces still out of scope).
- **Dependencies:** ADR-0078 ratified + W-3 hold lifted + providers-dialect decision (WU-3A Q1).

### 8.4 Lowest-blast-radius path to a single authoritative pipeline

**Minimal path first** (establishes single contract authority on paper), then **Moderate stages gated on the hold decision**, then **Full compiler convergence gated on ADR-0078**. The distributed-shaped v2 surfaces (≈ 1,100–1,200 LOC) are excluded from all three paths in this tranche; their disposition is a separate substrate/HITL-4-facing decision (§14).

---

## 9. Retirement Candidate Inventory

Identified only — no retirement enacted (G6 discipline; WU-2/authority disposition).

| # | Candidate | Evidence | Post-convergence status |
|---|---|---|---|
| 1 | `chord/pipeline_v2/scena_merge.py` (empty file) | 0 LOC, no consumers (WU-3A §3) | Retire |
| 2 | CLI `debug_plan` decorative v2 compile display | WU-3A §6 (live, decorative) | Retire or re-home post-repair (authority) |
| 3 | `_fallback_*` uncalled surfaces | WU-3A Q4; WU-3B Q2/Q4 (orphaned D-6 masking scaffolding) | Retire (G6 catalogue) |
| 4 | v2 local-spine modules as code (`runtime_loop_v2`, `persona_gate_v2`, `routing_v2`, `invocation_planner_v2`, `invocation_executor_v2`, `state_transition_v2`, `recovery_v2`, `errors_v2`) under the contract-first path | Concepts assimilated; zero production consumers | Retire after concept port + suite disposition (b12/b13) |
| 5 | `chord/pipeline_v2` shadow types (`ScenaIRv2`/`StageIRv2`/`InvocationIRv2`/`TransitionIRv2`/`MetadataV2` and kin) once the lossless model (WU-3 §8) is ratified | G2; WU-3 §8 | Retire after ADR-0078 ratification + lowering convergence |
| 6 | Per-module duplicated canonical-JSON/digest helpers (`ordering.py`, `errors_v2.py:17–26`, `sealing_v2.py:13–26`, `state_transition_v2.py`) | Verified imports/duplicates this session | Merge into one helper family |
| 7 | `deterministic_error_vector` in `chord/pipeline_v2/ordering.py` | Dead code (WU-3A; verified in module read) | Retire |
| 8 | `ExecutionPlan` collisions, `ExpandedScena` duplication, dead authority surfaces | G6 examples; WU-1 D-5; WU-3B Q5 | Catalogued in contract material; disposition by authority |
| 9 | Broken debugger-envelope compile path | WU-3A §6 (`AttributeError` `lowering.py:104`) | Repair or retire post-ADR-0078 |
| — | **NOT retirement-eligible in ECOS-A:** `distributed_hooks_v2` (entire), `sealing_v2` distributed machinery (`:153–467`) | x27 dark/golden/integration + unit consumers (§7); CEIT-2.7.x substrate lineage; HITL-4-facing ownership (§14) | Retain As-Is; disposition deferred to substrate/HITL-4 coordination |

---

## 10. Convergence Roadmap

Staged; every stage gated on recorded authority checkpoints. No stage is authorised by this document.

| Stage | Content | Gate / dependency | Test posture |
|---|---|---|---|
| 0 — Governance dispositions | WU-3 disposition (Posture A/B + §12 items); W-3 hold Lift/Extend; ADR-0074 status disposition (WU-3B F6); ADR-0078 package review; convergence-direction confirmation (this document + ADR draft) | Authority | None (paper) |
| 1 — Contract | WU-2 semantic contract draft over ADR-0094 anchors; assimilation decisions recorded in contract (§3 matrix) | ADR-0094 filed (done); WU-3 dispositioned | None |
| 2 — No-behaviour-change code prep *(post-hold only)* | Canonical-helper dedupe (#10); error-family registry adoption (#5/#6); dead-code removals (§9 #1/#7) | Hold lift; ADR-0078 disposition | Unit + golden green; x140 verification if exports change |
| 3 — Concept adoption *(post-hold)* | Digest-chained snapshots (#1), recovery ladder vocabulary (#2), plan attestation (#3/#4) behind existing v1 interfaces | ADR-0078 ratified (for typed payloads) | Goldens green; b12/b13 dispositioned per retirement decision |
| 4 — Lowering convergence | §5.2 merged layering over lossless types; input-boundary repair; vocabulary alignment | ADR-0078 ratified; providers-dialect decision | b24 + fastlane evidence packages |
| 5 — Retirement sweep + naming normalisation | Execute §9 dispositions; F9/Q5 naming corrections (`distributed_hooks_v2` documentation, v2-name disentanglement); ADR index repair (WU-3B F7) | Per-item authority | Full suite green; x27 untouched |

---

## 11. WU-3D Implementation Scope

Prepared for authority; **not authorised** by this document. WU-3D exists only if the convergence direction is confirmed and the hold is lifted in whole or part.

**In scope (candidate):** Stage-2 no-behaviour-change code prep; Stage-3 concept adoption; suite dispositions for retired v2 local-spine modules; export-surface changes with x140 verification.

**Out of scope (candidate):** distributed-shaped v2 surfaces (`distributed_hooks_v2`, `sealing_v2:153–467`) — substrate/HITL-4-facing; sutarti subsystem and `sutarti_bridge` internals (G5); grammar items (G4); ADR ratification acts; X.11 blueprint correction (approval-gated follow-on per G1); `chord/ir/types.py` modification (G2 authority); retirement of x27-consumed surfaces.

**Preconditions:** ADR-0094 filed (✓, recorded); WU-3 dispositioned; W-3 hold decision; ADR-0078 reviewed/dispositioned; convergence direction confirmed.

**Success measures (inherited from mandate):** authority ambiguity removed; duplicated infrastructure reduced; semantic fidelity preserved (WU-3 §8 lossless model); test fidelity preserved (no regression acceptance); execution behaviour preserved.

---

## 12. Findings

- **F1. The v2 fork is local-spine + distributed-shaped, with zero sutarti coupling.** Runtime-v2 family 2,915 LOC splits ≈ 1,715–1,815 local vs ≈ 1,100–1,200 distributed-shaped (≈ 38–41%); chord pipeline_v2 (2,443 LOC) carries only a metadata-lineage axis (65 token sites, ≈ 2.7%). No import connects any `*_v2` module to `sutarti/` in either direction (§2.3–2.4). The answer to the commissioning question — *is a large amount of v2 sutarti and distributed mesh based?* — is therefore: **distributed-shaped, substantially; sutarti-based, not at all.**
- **F2. The distributed shape of v2-named files is CEIT-2.7.x substrate lineage.** CEIT-2.7.0 design/extension plan and CEIT-2.7.1 classification scheduled and recorded the `sealing_v2`/`distributed_hooks_v2` distributed extensions (§2.5). The v2-named distributed machinery is substrate work that happened to live in v2-lane files — it is not evidence of v2 execution adoption.
- **F3. The real distributed substrate is v1-side and larger.** Six measured v1-side modules total 4,002 LOC (`execution_engine` Phase 5 + `sutarti_bridge` 436 LOC + `distributed_consistency` 984 + `distributed_envelope_propagation` 331 + `distributed_determinism_scoring` 239 + `drift_detection_framework` 1,462), plus `chaos/` mesh-partition simulators, `distributed_planner.py`, `distributed_routing.py`; sutarti itself is 178 files / 25,632 LOC consuming the v1 stack (§2.4).
- **F4. Assimilation feasibility is high for concepts, conditional for types, nil for the compile entry today.** §2.6 matrix; blockers §2.7 (ADR-0078; broken input boundary; untyped loop contract).
- **F5. Erratum to WU-3A §9.2/F9:** `distributed_hooks_v2` is not wired into the executed stack; only in-package consumers are dormant `runtime_loop_v2` + package export; the CLI-consumed v2-named module is `drift_detection_framework` (`runtime_cli.py:47–51`). Corroborated by `ARCHITECTURAL_TRUTHS.md` §8. Naming hazard stands; participation classification (dormant) unchanged (§6.7).
- **F6. `SealingEngineV2` has cross-tier test consumers beyond its unit suite** — dark/golden/integration x27 distributed envelope + governance suites exercise create/merge/hash/governance-provenance machinery (§7). Any distributed-surface disposition is a cross-tier event.
- **F7. The x140 API-surface freeze test is an export-change gate.** Current file has no v2 references, but the historical `sutari.final` regression record shows freeze assertions over `runtime.__all__` flagging v2 names (§7).
- **F8. Three convergence paths are evidence-supported; Minimal-first sequencing is the lowest-blast-radius route** to a single authoritative pipeline while honouring the hold and ADR-0078 dependency (§8.4, §10).
- **F9. The v2 loop spine is not needed as an execution replacement.** Contract-level unification (WU-2/G1 anchors) achieves the ECOS-A mandate; the spine has zero production soak and an untyped contract (§2.6, §3 #12, §6.8).
- **F10. `assembly_lowering` is the only pipeline_v2 component with production soak** (Batch M persona path) and is retained as-is in all paths (§3 #17).
- **F11. Both v2 halves share the same five-key distributed model** (partition/lease/commit/reconcile/replay_collector) — hooks outputs and `DistributedLineageV2` — evidencing one conceptual distributed model expressed twice (§2.5); the unified contract must decide its carriage deliberately (Under Review, §3 #15), and its fabricated defaults (`lowering.py:178–187`) must not survive.

---

## 13. Open Risks

- **R1. ADR-0078 unresolved** — all type-shaped convergence is gated; the lossy-type defects (WU-3A §8) remain standing until formal resolution (G2).
- **R2. WU-3 disposition open** — Posture A/B and §12 items (digest terminal posture, merger defect register, fabricated-default provenance) are authority checkpoints this work unit must not resolve.
- **R3. W-3 hold posture open** — Lift/Extend decision scheduled after ADR-0078 package review (recorded authority sequencing).
- **R4. Providers-dialect question open** (WU-3A Q1 / WU-3B Q1) — blocks the compile-input repair design; G3 constrains but does not resolve it.
- **R5. Distributed-surface disposition requires cross-programme coordination** — the x27-consumed distributed machinery is substrate/HITL-4-facing; ECOS-A cannot dispose of it unilaterally without touching recorded ownership boundaries (ECOS Q5/Q7).
- **R6. x27 distributed suites may be the only executable specification** of merge/equivalence semantics (`merge_distributed_envelopes` behaviours, ordering-hash sensitivity); retirement or relocation without an evidence package would lose specification value.
- **R7. Naming hazard is now three-layered** (F5) — future contributors can reasonably misread v2-named files as canonical-stack evidence; documentation/naming normalisation is pending authority action (Q5/WU-3B).
- **R8. ADR-0074 `Proposed` status is load-bearing** (WU-3B F6) — contract anchoring (G1) rests on a non-ratified ADR; status disposition remains open.
- **R9. ADR index gap** (WU-3B F7) — ADR-0072–0089 absent from `docs/adr/README.md`; governance traceability for the convergence record set depends on index repair.

---

## 14. Authority Implications

Decisions surfaced for authority — **none taken here**:

1. **Convergence direction confirmation** — whether ECOS-A pursues assimilation-based convergence (this document's §3 matrix, Minimal-first sequencing §8.4/§10) via the draft ADR (`ADR-DRAFT-PIPELINE-CANONICALISATION-CONVERGENCE.md`), versus the alternative option-space paths already enumerated in WU-3B Q6.
2. **Scope ruling on distributed-shaped v2 surfaces** — whether `distributed_hooks_v2` + `sealing_v2:153–467` are formally declared out of ECOS-A scope (retained as substrate lineage, HITL-4-facing per ECOS Q5/Q7), leaving their disposition to substrate/HITL-4 coordination.
3. **Existing open checkpoints (unchanged):** (a) WU-3 disposition — Posture A/B + §12 items; (b) W-3 hold Lift/Extend after ADR-0078 package review; (c) G-series/option-space rulings on the WU-2 contract.
4. **Erratum acknowledgement** — whether to record the WU-3A §9.2/F9 wiring correction (F5) in the tranche record.
5. **ADR draft handling** — number assignment, review, and filing of the draft ADR (approval-gated; ADR-0094 precedent), including its declared supersede/amend map.
6. **Retirement dispositions** — the §9 inventory (including the empty `scena_merge.py`, dead helpers, and spine-retirement-under-contract-first) requires per-item authority disposition under G6.
7. **Naming normalisation** — whether to authorise the F9/Q5 documentation/naming corrections as a follow-on item.

---

## Acceptance Criteria Closure

| AC | Verdict | Where |
|---|---|---|
| AC1 — Can useful v2 concepts be assimilated into the executed path? | **Yes** — ten concepts classified Assimilate / Refactor-Required-then-Assimilate (§3 #1–#11); spine replacement not needed (F9) | §2.6, §3 |
| AC2 — Without semantic loss? | **Yes, conditionally** — concept-level assimilation is loss-neutral; type-shaped assimilation requires the WU-3 §8 lossless model (ADR-0078); explicit erosion list identified and excluded | §4 |
| AC3 — Without behavioural regression? | **Yes, for Minimal + early Moderate stages** — behaviour-preserving by construction; behavioural change confined to hold-gated stages behind existing interfaces; executed-path goldens untouched in all paths | §7, §8, §10 |
| AC4 — Without increasing test failures? | **Yes, by sequencing** — no-regression is a non-goal constraint; impact matrix shows Minimal = Low, distributed tier untouched; impact-bearing stages carry their own evidence gates | §7, §10 |
| AC5 — What becomes retirement-eligible? | Nine candidates identified, none enacted; distributed-shaped surfaces explicitly **not** eligible in ECOS-A | §9 |
| AC6 — Lowest-blast-radius path? | **Minimal-first** (contract-first assimilation → staged concept adoption → compiler convergence gated on ADR-0078), with distributed surfaces excluded | §8.4, §10 |
| AC7 — Credible WU-3D implementation path? | **Yes** — scope, preconditions, and success measures defined; existence conditional on authority decisions | §11 |
| AC8 — Coherent draft supercession ADR? | **Yes** — `ADR-DRAFT-PIPELINE-CANONICALISATION-CONVERGENCE.md` produced: DRAFT — NOT RATIFIED; context/decision/convergence-rules/non-goals/success-measures/disposition-map; no existing ADR modified | Deliverable 2 |

---

*Evidence basis: WU-1 Semantic Model Survey (§3–§5), WU-3A Pipeline Authority Assessment (§3–§11), WU-3B Canonicality Reconciliation Assessment (C1–C5, Q1–Q7), WU-3 ADR-0078 Ratification Package (§3–§8, §11), and session code/citation verification listed inline (paths and line numbers current at HEAD `0d20ecba`). Read-only session: no code, specification, ADR, or test modifications; xm8 digest and HITL-3 sentinel untouched; commit deferred to tranche-close.*