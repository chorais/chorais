# WU-2 — Unified Stage & Action Semantic Contract — Design Draft (ECOS-A)

**Work unit:** WU-2 · **Tranche:** ECOS-A — Stage & Action Semantics Unification (DECOR-ECOS.1)
**Programme:** ECOS-ecosystem-expansion · **Date:** 2026-10-15
**Authorisation:** authority rulings G1–G6 (session-log §6) + WU-2 authorised scope. **This is a design draft — not a ratified contract, not an ADR.** ADR submission is approval-gated (DECOR exit expectation 1; authority Q13: ECOS-A may prepare ADR material, may not silently ratify).
**Input evidence:** `WU1-SEMANTIC-MODEL-SURVEY.md` (40-fork register S1–S10/A1–A9/T1–T8/O1–O7/X1–X6, with locators). Fork IDs below cite that register; locators are not repeated here.

---

## 0. Design principles (authority-bounded)

| # | Principle | Authority basis |
|---|---|---|
| P1 | **One authority per semantic concept.** Each concept (stage, action, transition, tool invocation, orchestration concern) has exactly one defining artefact; every other surface *consumes* that definition and may not re-derive it. | Working objective; survey S1/A1–A2 |
| P2 | **Intent is not deployment.** Semantic action kinds describe *what occurs*; provider selection describes *where/with what it executes*. The two are separate contract surfaces joined only by capability resolution. | G3 |
| P3 | **ADR wins over blueprint.** The execution spine is Runtime Loop v2 per ADR-0074. The X.11 blueprint's v1 references are a recorded correction item, approval-gated. | G1 |
| P4 | **`chord/ir/types.py` is the semantic model authority** until/unless ADR-0078 is ratified with lossless types. pipeline_v2 is convergence material, never canonical. | G2 |
| P5 | **One external contract, multiple internal implementations.** Internal subsystems (sutarti, legacy v1 paths) may implement freely; anything crossing a boundary must speak this contract. | G5 |
| P6 | **Design, not demolition.** Every disposition of an existing surface is a *proposal* (Retain/Adapt/Merge/Retire) recorded here; nothing is enacted by this tranche. | G6 |
| P7 | **Determinism is non-negotiable.** Every ordering, mapping, and identity rule below is total, closed, and deterministic; wall-clock is never hashed (CDC CI-2). | Governance core posture; survey O5 |
| P8 | **No grammar surface is touched.** AsBlock, phantom `input`, raising fidelity, reserved words, pins, sentinels are catalogued as future authority events only. | G4 |

---

## 1. Contract overview

Four layer-anchors, one per pipeline position, each already existing in code — the contract *names and binds* them rather than inventing new structures:

```text
Layer 1  SEMANTIC MODEL      chord/ir/types.py        StageIR · InvocationIR · TransitionIR
                                                      DependencyEdgeIR · ConcurrencyDeterminismIR   (P4, G2)
        ────────────────────── lowering consumes 1, emits 2 ──────────────────────
Layer 2  CANONICAL SCENA     scena/canonical.py       CanonicalScena · CanonicalStage · CanonicalTransition
        ────────────────────── plan bridge consumes 2, emits 3 ──────────────────────
Layer 3  EXECUTABLE MODEL    rt/hydration.py          RuntimeScena · RuntimeStage · RuntimeTransition   (G1)
                             rt/runtime_classes.py    ExecutablePlan · InvocationPlanEntryV2 (planner v2)
        ────────────────────── spine consumes 3 ──────────────────────
Layer 4  EXECUTION SPINE     RuntimeLoopV2 (ADR-0074) phases PREPARED→…→SEALED|FAILED                (G1)
                             + tool hot path: DefaultToolInvoker + tool_governance
                             + recovery: RecoveryEngineV2  + routing: routing_v2
```

**Single semantic contract statement (the closure target, restated as a testable property):** for any authored scena, there exists exactly one semantic model instance (L1), one canonical form (L2), one executable model (L3), and one spine execution (L4); every field, kind, and ordering at L3/L4 is derived by a total mapping from L1 — no per-surface vocabulary, no re-derivation, no lossy shadow.

---

## 2. Stage contract

### 2.1 Two-axis stage descriptor (resolves S1 — the 5-vocabulary proliferation)

The fork exists because "kind" conflates two orthogonal axes. The contract splits them:

- **Axis 1 — Semantic category** (what the stage does; intent, P2). Closed set, from the authored/canonical vocabulary:
  `{provider, memory, persona, cluster, tool, custom}`
  Defining artefact: L1 (`StageIR.stage_type`, explicit-anchor-only, never inferred — existing invariant). This is the ONLY stage-kind vocabulary in the contract.
- **Axis 2 — Execution shape** (how the spine executes it; mechanics). Closed set, from the v2/execution vocabulary:
  `{prompt, tool_call, decision, composite, terminal, error}`
  Defining artefact: L3 (`ExecutableStageType`). Derived from Axis 1 + invocation contents by the plan bridge (total mapping, §2.3).

**Binding-mechanics variants are not kinds** (P2): `provider-direct`, `memory-only`, `sequential_only` etc. are **binding_mode** values on the binding surface (§5), not stage kinds.

**Pipeline-phase vocabulary is out of scope of stage kinds** (S4 disposition): the X.4.8 orchestrator's `ingress→safety→governor→provider→memory→persona→cluster→finalize` names *processing phases of the orchestrator pipeline*, not stage categories. The contract records this as a distinct, named vocabulary (`OrchestratorPhase`) with its own single owner, so it stops being mistaken for a third stage kind set.

**Total mapping (design table; conformance-checked, not enacted here):**

| Authored / legacy vocabulary | Maps to Axis 1 | Notes |
|---|---|---|
| Chord anchors `tool|persona|cluster|memory|custom` (`spec/chord.ebnf:450`) | identity | `provider` reachable via `custom` + binding, or explicit provider stage; G3 keeps provider out of the *invocation* kinds; stage category `provider` already exists and stays |
| Scena validation categories (6-set) | identity | same set as Axis 1 — declared the canonical source for the category axis |
| `ExecutableStageType` {prompt, tool, decision, composite, terminal, error} | → Axis 2 | renamed conceptually to execution shape; `tool`→`tool_call` |
| ScenaExecutor node kinds {persona, cluster, provider, provider-direct, tool, memory-*} | category = identity; `provider-direct`/`memory-*` splits → binding_mode | per G3 |
| `OrchestratorPhase` 8-set | not a stage kind | renamed, separately owned (S4) |

### 2.2 Stage identity, ordering, and entry (resolves S8, X6, S10)

- **Identity:** `stage_id` remains `slug__order` at L1; canonical id `stage_{name}` at L2; identity never uses generated randomness (S9 posture: uuid4 identities are contract violations anywhere they appear).
- **Ordering authority:** authored `source_order` is carried losslessly through validation (replacing name-sort as the sort key: key = `(source_order, name)`); canonical `index` therefore derives from authored intent, and `ordering_hash` hashes that derivation. Name-sort is retired *as a semantics-bearing choice* — it remains only as the deterministic tie-break. (Design decision; the code change itself is implementation work, not WU-2.)
- **Entry stage:** `entry_stage` becomes a declared field on L2 `CanonicalScena` and L3 `ExecutablePlan`, with the existing deterministic fallback chain formalised as the contract rule: explicit metadata hint → lexicographic-min root → lowest `(index, id)` among cycle members. No other entry rule is conformant.
- **Lifecycle:** stages have no lifecycle; lifecycle belongs to the scena run (ADR-0058 one-way table). Restated to close the S1-adjacent ambiguity.

### 2.3 Bridge obligation

`ExecutablePlanBuilder` is the **only** L2→L3 bridge. `scena/compiled.ExecutionPlan` is not a bridge and not a contract surface (disposition R1, §9). The bridge emits: stage descriptors (both axes), transition graph (§4), policies (§5), entry stage, and the determinism hash set — all as total functions of L2.

---

## 3. Action contract

### 3.1 Invocation — the semantic action unit (P2, G3)

- **Model:** `InvocationIR` (L1) is the only semantic action model. Closed kind vocabulary, unchanged per G3:
  `{tool, persona, cluster, memory, custom}`
- **Provider is not a kind.** Provider selection is **binding material**: `capability_id`, provider resolution, route selection (L4 `routing_v2`), and `binding_mode`. The contract requires WU-2 successors to document the join explicitly: an invocation names *intent*; a `ProviderBinding` names *deployment*; capability resolution (RegistryHub, unify-first-extend-second) joins them.
- **`dsl_name`** (J.3 dual naming) stays on the invocation node (it is intent-adjacent naming), not on binding.

### 3.2 Planning and execution (resolves A4)

- **The v2 planner/executor pair is the canonical action semantics** (G1): `InvocationPlanEntryV2` micro-batches from declared `after` dependencies (cycle-guarded), sequence-indexed, attested. Planning is a pure function of (L3 stage graph + capability bindings + persona gate).
- **v1 inline execution is an adapter** until convergence completes: `StageResult`/`RuntimeState` remain as adapter types feeding the v1 loop during transition; they are not contract surfaces. Disposition A4/A5: Retain-as-adapter (proposal R4, §9).
- **State model:** the canonical state advance is the pure digest-chain fold (`StateTransitionEngineV2`), SHA-256 per transition over canonical JSON. Mutable accumulation is adapter-internal only and never appears in hashes or replay surfaces.
- **Errors and recovery:** one error envelope (`CanonicalErrorEnvelopeV2`, recoverability classes FAIL_STOP / RETRYABLE_DETERMINISTIC / RECOVERABLE_FALLBACK / COMPENSATING_ACTION_REQUIRED) and one recovery policy engine (`RecoveryEngineV2`). `StageResult.handled_error` is an adapter projection of the same underlying class, not a second taxonomy.

### 3.3 Action-vs-evaluator boundary (resolves A6)

`execution/evaluators/` is the X.8.2 **registry-admission** pipeline — never action dispatch. The contract names this boundary explicitly (`EvaluatorEnvelope` per the X.8.9.6 governance spec is the single evaluator identity/arbitration representation). `runtime_evaluator_invocation` consumes evaluators *inside* stage execution; it does not define action semantics.

---

## 4. Transition contract

### 4.1 One vocabulary, one mapping, applied once (resolves A2, A3)

- **Authored kinds (source syntax, frozen posture per G4):** `goto`, `when`, `on_error`, `default`.
- **Canonical predicate semantics (L3, authoritative per G1):** `{always, conditional, error}` — the closed edge-action set.
- **Total authored→canonical mapping (the contract's single mapping table; applied at L2 canonicalisation, exactly once):**

| Authored kind | Canonical predicate | Condition rule |
|---|---|---|
| `goto` | `always` | none |
| `when(c)` | `conditional` | condition mandatory; absent condition is a canonicalisation error |
| `on_error` | `error` | none |
| `default` | `always` | valid only as the lowest-priority outgoing edge of a stage; more than one `always`-class outgoing edge per (stage, priority class) is a canonicalisation error |

- **`never`:** reserved-but-unused legacy value. Disposition R6 (§9): Retire from the closed set (proposal only). Until retirement, conformant consumers must treat `never` as `error`-precedence unreachable and never schedule it.
- **Legality validation is fixed to check edge kinds, not stage categories** (A3 defect): the legal-edge matrix is defined over (source category, target category, predicate) in the contract; the current `_ALLOWED_TRANSITION_KINDS` stage-category set is recorded as a defect to be corrected by implementation, not re-designed here.
- **Field naming:** `target_stage` (L1) is authoritative; `target_stage_id` (pipeline_v2) converges to it at ratification (§8).
- **Priority:** edge priority is an L3 field only (scheduling order among multiple outgoing edges); it never alters predicate semantics.

### 4.2 Graph obligations

- The transition graph is a directed graph over stage ids with deterministic iteration order `(priority, from, to)`.
- `transition_graph_hash` (ExecutionEnvelope) hashes exactly this canonical graph — no extra metadata (P7).

---

## 5. Tool-invocation contract

### 5.1 Separation of concerns (G3; resolves T1–T8 directionally)

Three named surfaces, one join:

| Surface | Owns | Defining artefacts |
|---|---|---|
| **Invocation** (semantic) | kind, target, arguments, dsl_name | `InvocationIR` (L1) |
| **Binding** (deployment) | capability_id, provider resolution, binding_mode, registry authority | RegistryHub / `ProviderRegistryRecordV1` (declared single authority, R-E merge M-R3); RegistryHub strategy: unify first, extend second |
| **Execution** (mechanics) | dispatch, governance enforcement, retry/fallback, MCP | `DefaultToolInvoker` + `tool_governance` (authoritative hot path, `rt/entrypoint.py`), `RecoveryEngineV2` |

**Join rule:** an invocation executes only through a binding resolved via capability resolution; the hot path is the only dispatch route. `ProviderInvokerV2` and `ProviderInvocationEngine` converge *into* the hot path as internal strategies (dispositions R7/R8, §9) — the contract admits exactly one dispatch route and one fallback policy (`RecoveryEngineV2`), with `ProviderContext.fallback_to_next_provider` recorded as adapter-internal until convergence.

### 5.2 Policy layering (resolves T4)

One table per layer, one owner each:

| Layer | Content | Owner |
|---|---|---|
| Capability contract (scena-level) | required providers/personas/pipes for the run | `ScenaCapabilityContract` → wired capability envelope (disposition R9: Adapt — wire `build_scena_execution_envelope` into executor preflight, replacing the synthetic-subject hub path for scena subjects) |
| Policy (plan-level) | timeout/retries/max_tool_calls, tool allow/deny, rate limits, sensitivity labels | `StagePolicy`/`ToolPolicy` on `ExecutablePlan` |
| Recovery (execution-level) | fallback/retry/compensation precedence | `RecoveryEngineV2` |

### 5.3 MCP and tool tables (resolves T3, T6, T8)

- MCP wrapping lives in `rt/mcp/` only; the adapter's MCP branch is an internal delegation to it (disposition R10: Merge).
- Intrinsic vs provider-backed tool tables may remain separate *catalogues* but must expose entries conforming to the single registry authority type; `call_kind {model, tool, workspace}` is retained and mapped onto invocation kinds: `model`→persona/cluster invocation context, `tool`→tool/custom, `workspace`→memory/provider-binding contexts (design mapping; conformance-checked).

---

## 6. Orchestration contract

### 6.1 Three named concerns (resolves O1–O4)

The fork exists because three different concerns share the word "routing". The contract names them:

| Concern | Semantics | Canonical artefact |
|---|---|---|
| **StageNavigation** | next-stage selection within the stage graph from stage results (edge predicates, §4) | v1 `transition_router` semantics, retained as the navigation contract; consumed by the v2 spine where a stage graph exists |
| **CapabilityRouting** | choosing a provider route for an invocation | `routing_v2` (`RouteEntryV2`, PRIMARY/DEGRADED outcomes, persona-gated, fail-closed) |
| **DistributedPlacement** | choosing where (node/cluster) an invocation or stage executes | single `DistributedPlanner` + `RoutePlan` vocabulary (`rt/distributed_routing` primitives) |

**One `RoutePlan` vocabulary (O4 mapping):** `PRIMARY_ROUTE`→primary edge; `DEGRADED_ROUTE`→fallback edge + degraded marker; `EdgeType` gains no new members; v2 outcome values are a projection of `EdgeType`, defined by this table and owned here.

**CEIT-2.7.1 split-brain (O2) disposition R11 (Merge proposal):** one planner implementation and one scheduler, with the `chorais/routing/` side owning chord-side planning *inputs* and `rt/` owning execution; duplicate modules converge. The X.4.8 orchestrator pipeline and Chorus lowering remain distinct *layers* (pipeline processing vs graph lowering) and must emit/consume the unified stage contract (§2) at their boundaries.

### 6.2 Clock posture (resolves O5)

Logical tick is the only hashed time; wall-clock appears only in `timestamp_started` and never in hashes, ordering, or identity (CDC CI-2, normative). `SystemClock` confinement to serialization is restated as the contract rule; the logical/wall split is owned here, not per-stack.

### 6.3 Sutarti boundary (G5; resolves O6)

One external semantic contract, multiple internal implementations. `sutarti/scena/*` internals may keep their node family, flow controller, and engines; **everything crossing `sutarti_bridge` must be expressed in this contract** — stages as Axis1+Axis2 descriptors, edges as §4 predicates, invocations as §3 models, binding as §5 material. `sutarti/scena_ir` invocation/envelope rules converge to the bridge-external surface (disposition R12: Adapt). No dialect is recognised unless future authority approves one.

---

## 7. Semantic ownership model (single-owner table)

| Concept | Owner (defining artefact) | Authority basis | Consumers (must not re-derive) |
|---|---|---|---|
| Syntax / grammar | `spec/chord.ebnf` (+ reserved-words pin) | G4 (frozen posture) | parser, builder |
| Semantic model (L1) | `chord/ir/types.py` | G2 | lowering, expansion, canonicalisation, pipeline_v2 |
| Stage-category axis | `StageIR.stage_type` (explicit anchors only) | §2.1; P4 | validation, canonicalisation |
| Canonical form (L2) | `scena/canonical.py` | §1 | plan bridge, persistence/sealing |
| Executable model (L3) | `rt/hydration.py` + `rt/runtime_classes.py` (v2 planner types) | G1 | spine, adapters |
| Execution spine (L4) | `RuntimeLoopV2` (ADR-0074) | G1 | all executors as strategies |
| Edge predicates | §4 mapping table (applied at L2) | §4 | navigation, hashing |
| Invocation kinds | `InvocationIR.kind` closed set | G3 | everything |
| Provider binding | RegistryHub / `ProviderRegistryRecordV1` | G3; RegistryHub strategy | hot path, routing |
| Dispatch + recovery | `DefaultToolInvoker`+`tool_governance`; `RecoveryEngineV2` | §5 | adapters |
| CapabilityRouting | `routing_v2` | G1 | spine |
| DistributedPlacement | single planner (post-R11) | §6.1 | chord executor, schedulers |
| Run lifecycle | ADR-0058 lifecycle table | existing ADR | registries, persistence |
| Evaluator identity | X.8.9.6 evaluator envelope spec | existing governance spec | registry admission only |
| Expansion | consumes L1; never re-derives stage meaning | survey F4 direction | expansion engine |
| Distributed external surface | `sutarti_bridge` contract boundary | G5 | sutarti internals |

---

## 8. Fork traceability — authority mapping (all 40 forks)

Closed-by column cites the contract section that defines the reconciling semantics. "Gate" = what stands between design and effect: **IMP** = implementation work in a later WU (in-scope for ECOS-A execution), **SUB** = approval-gated submission (ADR/blueprint/pins), **FEA** = future authority event, **DIS** = disposition proposal recorded (§9), no enactment.

| Fork | Closed by | Gate |
|---|---|---|
| S1 stage vocabularies | §2.1 two-axis descriptor + total mapping | IMP |
| S2 v1/v2 authority | P3 (G1): v2 spine; blueprint correction item | SUB (blueprint, approval-gated) |
| S3 RuntimeStage vs ExecutableStage | §2.1 Axis 1+2 carried on L3; §2.3 bridge obligation | IMP |
| S4 orchestrator stage types | §2.1 `OrchestratorPhase` rename + separate ownership | IMP (naming) |
| S5 two ExpandedScena models | disposition R2 (Merge) | DIS |
| S6 compiled.ExecutionPlan dead | disposition R1 (Retire) + §2.3 single bridge | DIS |
| S7 executor consumes raw dict / bypass | §1 single-contract property + §2.3 bridge obligation | IMP |
| S8 authored ordering destroyed | §2.2 ordering authority | IMP |
| S9 six state machines + uuid4 graph | §1 property; cognition graph out-of-scope noted (never in-scope without authority) | IMP (in-scope 6) / FEA (cognition) |
| S10 doc drift | ADR material §Conformance corrects the record; design-doc correction approval-gated | SUB |
| A1 kind triple fork | §3.1 closed set (G3) + §8 convergence at ADR-0078 ratification | SUB (via G2 material) |
| A2 transition drift | §4.1 single mapping, applied once | IMP |
| A3 legality wrong axis | §4.1 defect record | IMP |
| A4 planner/executor split | §3.2 v2 canonical; v1 adapters | IMP |
| A5 state duality | §3.2 digest-chain canonical | IMP |
| A6 evaluator collision | §3.3 boundary | IMP (naming/docs) |
| A7 raising fidelity | §1 property (round-trip invariant); fix itself = FEA per G4 | FEA |
| A8 AsBlock grammar-only | catalogued; G4 | FEA |
| A9 parallel dual-parse | catalogued; G4 | FEA |
| T1 four provider paths | §5.1 single dispatch route; R7/R8 converge | IMP + DIS |
| T2 three fallback policies | §5.1 one policy (`RecoveryEngineV2`) | IMP |
| T3 MCP duplication | §5.3; R10 | DIS |
| T4 policy three layers | §5.2 layering table | IMP |
| T5 envelope unwired | §5.2; R9 (Adapt/wire) | DIS |
| T6 tool tables vs authority | §5.3 single authority type | IMP |
| T7 payload vs binding split | §5.1 join rule | IMP |
| T8 call_kind vs route keys | §5.3 mapping | IMP |
| O1 four orchestration stacks | §6.1 three concerns + boundary emission duty | IMP |
| O2 planner/scheduler split-brain | §6.1 R11 (Merge) | DIS |
| O3 three router generations | §6.1 concern separation; v1 retained as StageNavigation | IMP |
| O4 outcome vocabularies | §6.1 projection table | IMP |
| O5 clock postures | §6.2 CDC rule | IMP (enforcement) |
| O6 sutarti fork | §6.3 bridge-external convergence; R12 | DIS + IMP |
| O7 ensemble consumer (note) | no action — consumer confirmed | — |
| X1 v2 lossy shadow | §10 convergence requirements (G2) | SUB (ratification material) |
| X2 emitter never emits stages | §1 round-trip invariant; emitter fix separate from raising (G4-adjacent, design recorded) | FEA (code) / IMP (design note) |
| X3 phantom input | catalogued; G4 | FEA |
| X4 merge split/shallow | catalogued in §10 convergence list | SUB |
| X5 ExecutionPlan collision | disposition R3 (Retire/rename) | DIS |
| X6 ordering claim vs behavior | §2.2 | IMP |

---

## 9. Dead-surface disposition proposals (G6: recorded, NOT enacted)

| # | Surface | Proposal | Rationale |
|---|---|---|---|
| R1 | `scena/compiled.ExecutionPlan` | **Retire** (remove + update `scena/__init__` exports) | Dead code claiming runtime authority; real bridge is `ExecutablePlanBuilder` |
| R2 | `scena/expanded.py` vs `scena/expansion/model.py` | **Merge** — one ExpandedScena (expansion/model shape, transitions with kind) | Two input shapes for canonicalisation; keep the richer, newer model |
| R3 | routing `ExecutionPlan` name | **Retire the name collision** (rename to `RouteExecutionPlan` or fold into `RoutePlan`) | Unrelated semantics sharing a name with the retired S6 type |
| R4 | v1 `StageResult`/`RuntimeState`/`stage_executor` v1 path | **Retain as adapters** during ECOS-B convergence; contract surfaces are v2 types | G1 spine; adapters keep suite green during transition |
| R5 | `_ALLOWED_TRANSITION_KINDS` stage-category legality set | **Adapt** — replace with edge-kind legality matrix per §4.1 | Live validation defect (A3) |
| R6 | `never` predicate value | **Retire** from closed set (§4.1) | Unreachable; vocabulary hygiene |
| R7 | `ProviderInvokerV2` | **Merge** into the hot path as an internal strategy | One dispatch route (§5.1) |
| R8 | `ProviderInvocationEngine` (+ `MemoryInvocationEngine` policy dicts) | **Merge** policy resolution into `RecoveryEngineV2` + policy layer (§5.2); keep engines as strategies | Three fallback policies → one |
| R9 | `build_scena_execution_envelope` | **Adapt/wire** into executor preflight for scena subjects | Capability binding currently dormant (T5) |
| R10 | adapter MCP branch | **Merge** into `rt/mcp/` single home | T3 |
| R11 | `rtg` vs `rt` planner/scheduler pair | **Merge** — one planner, one scheduler; package boundary keeps chord-side inputs | O2 split-brain |
| R12 | `sutarti/scena_ir` invocation/envelope rules | **Adapt** to bridge-external contract surface | G5 |

## 10. pipeline_v2 convergence requirements (G2 ratification material)

ADR-0078 ratification requires, at minimum (each is a checklist item for the ratification package):

1. **Losslessness:** `StageIRv2`/`InvocationIRv2` carry every L1 field (or an explicit, hashed projection record per field dropped) — no silent field-dropping (X1).
2. **Vocabulary convergence:** one invocation-kind set and one transition field naming across L1/v2 (A1, A2 tail).
3. **Merge capability:** non-empty, semantics-preserving scena merge in v2 or documented reliance on the legacy merger (X4).
4. **Round-trip evidence:** raise/emit fidelity matrix per `docs/design/ir/round-trip-contract-draft.md`, with raising-fidelity fixes **excluded** until the G4 future authority event (A7).
5. **Digest surfaces:** transition-vector/semantic/ordering/metadata digests computed over L1-authoritative forms (P4).
6. **Status transition:** ADR-0078 Proposed → Ratified via the approval gate; until then §1 P4 stands.

## 11. Conformance & verification expectations (how closure will be evidenced)

- **No-fork property test surface (design):** for the reference corpus and golden fixtures, L1→L2→L3 derivation must be a total function; conformance checks assert single-vocabulary conformance at each layer boundary (kinds, predicates, ordering keys, hash inputs).
- **Suite green:** all conformance and adapter work lands with the existing suite green; failures raised and surfaced immediately (authority Q8 clause). WU-2 itself changes no code — suite untouched.
- **Sentinels:** HITL-3 five-fixture corpus and xm8 pins untouched by this WU; any future touch is a separate authority event (G4).
- **ADR material:** `WU2-ADR-DRAFT-STAGE-ACTION-SEMANTIC-CONTRACT.md` (companion artefact) carries this contract into the approval-gated submission path; it is Proposed, never ratified here.

## 12. Open items

1. Blueprint correction (S2) — approval-gated follow-on; content ready in ADR material appendix reference.
2. `provider` stage category vs custom+binding — retained as-is (existing authored category); revisit only if authority reopens G3 for *stage* categories (G3 ruling addressed *invocation* kinds).
3. Cognition `rol_execution_graph` uuid4 identity (S9) — out of ECOS scope; recorded for governance-maintenance visibility.
4. `default`-edge priority semantics (§4.1) — design decision marked for authority review at ADR submission.

---

*End of WU-2 contract draft. Design material under rulings G1–G6; nothing herein modifies code, grammar, pins, blueprints, or ratified records. Programme records take precedence where they diverge.*