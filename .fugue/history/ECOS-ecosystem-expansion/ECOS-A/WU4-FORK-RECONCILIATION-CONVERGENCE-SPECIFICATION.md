# WU-4 — Semantic Fork Reconciliation & Convergence Specification (ECOS-A)

**Work unit:** WU-4 Candidate A — commissioned 2026-10-16 at the ADR-0078 checkpoint (decision-form item 7, hold lifted; `ADR-0078-DISPOSITION-BRIEFING.md` §9). Non-implementing specification work unit.
**Programme:** ECOS-ecosystem-expansion · **Tranche:** ECOS-A — Stage & Action Semantics Unification · **DECOR anchor:** DECOR-ECOS.1
**Tech Lead:** figurativelycthulhu · **Date:** 2026-10-16
**Mandate lineage:** ECOS-A closure target — "Single semantic contract, ratified by ADR, **consumed by lowering and runtime without per-surface semantic forks**" (DECOR). ADR-0094 supplies the contract; consumption-without-forks is the remaining gap; this specification is the contract work that closes it on paper so the first implementation WU executes against a complete, authority-anchored specification.
**Status of this artefact:** tranche-record material consumed by implementation WUs (brief §6 Q3: **not ruled** for ADR/annex filing — filing remains approval-gated; filing material producible on authority request). **Non-implementing:** zero code/test/grammar/manifest changes; no ADR modifications; suite untouched.

---

## 1. Executive Summary

Every open element of the ECOS-A semantic-fork record is now dispositioned against a named authority surface:

- **ADR-0078 is RATIFIED (conditioned on C1–C5)** — the governance half of forks A1 and X1 is closed; what remains is the C1–C5 implementation obligation, now executable (hold lifted, decision-form item 7).
- **The converged architecture is the working baseline (AO-1…AO-5, ratified)** — one semantic authority (ADR-0094 + `chord/ir/types.py` under G2 + ADR-0074 design authority under G1), one lowering authority (`chord/lowering/`), one execution authority (`run_chord_source` → `DefaultRuntimeLoop` with the assimilated concept families), no hidden compatibility architecture.
- **The providers dialect is ruled** (decision-form item 5): providers are binding/routing material, never invocation kinds — binding the compile-input repair design.
- **§3 reconciles all 40 WU-1 forks** (S1–S10, A1–A9, T1–T8, O1–O7, X1–X6) against their disposition surfaces: two closed at governance level (A1, X1), one materially advanced (X4 via C3), one materially advanced (A5 via the assimilated lossless digest-chain engine), the rest carrying their WU-2 dispositions with gates updated from "IMP (held)" to executable-now, per-item-enactment-commissionable, or unchanged-FEA.
- **§4 states the per-surface consumption specification** (scena · chord/lowering · runtime) and binds ADR-0094's named artefacts onto the post-WU-3D single authorities via the concept-authority table (`POST-CONVERGENCE-PIPELINE-MAP.md` §4) — without re-litigating the ADR.
- **§6 proposes the implementation decomposition** (WU-5/WU-6/WU-7+ candidates) with standing gates; commissioning remains reserved to authority.

**One recorded tension, stated once (resolution already of record):** ADR-0094 §1 names `RuntimeLoopV2` as the execution spine (design authority per G1/ADR-0074); the ratified converged baseline (AO-3) has `run_chord_source` → `DefaultRuntimeLoop` as the executed authority with `RuntimeLoopV2` dormant. This was reconciled in `WU3-AUTHORITY-REEVALUATION.md` §4 (G1 **carried, refined** by the recorded WU-3D direction: *the executed pipeline remains the authoritative pipeline; the dormant pipeline converges into it*). This specification cites that reconciliation; it does not re-open it.

---

## 2. Inputs & Authority Basis

| Input | Role in this specification |
|---|---|
| `WU1-SEMANTIC-MODEL-SURVEY.md` | 40-fork register (S/A/T/O/X) with locators; G1–G6 gate context |
| `WU2-SEMANTIC-CONTRACT-DRAFT.md` (normative annex of ADR-0094) | The fork-traceability base (§8), dispositions R1–R12 (§9), convergence requirements (§10), contract sections §2–§7 |
| `docs/adr/ADR-0094-unified-stage-action-semantic-contract.md` | Filed contract of record (2026-10-15); Open Items 1–2 resolved; dispositions R1–R12 bound |
| `docs/adr/0078-effective-ir-v2.md` (as amended 2026-10-16) | RATIFIED (conditioned) — clauses 1–4; C1–C5 binding; clause 3 (G2 continues until C1–C4 evidenced) |
| `WU3-ADR-0078-RATIFICATION-PACKAGE.md` | Loss matrix (§3), vocabulary convergence plan (§4), merge design (§5), digest treatment (§7), lossless type model (§8), §11 ratified text |
| `WU3A/WU3B/WU3C/WU3D/WU3E` deliverables | Execution reality, canonicality history, convergence strategy, assimilation record, post-convergence validation |
| `POST-CONVERGENCE-PIPELINE-MAP.md` | Single-entry-point statement (§1), spine/lowering maps (§2–§3), concept-authority table (§4), dormant inventory (§5) |
| `WU3-AUTHORITY-REEVALUATION.md` | AO-1…AO-5 baseline; G-series current positions (§4); still-active set (§3); successor baseline (§10) |
| ADR-0078 checkpoint ruling set (2026-10-16) | Decision-form items 1–7: Posture A; digest option (b); merger defect → register; option (ii) provenance; providers dialect; ADR-0074 housekeeping; hold LIFTED + WU-4 commissioned (DECOR addendum of record) |
| `programme-debt-register.md` §A–§E | Standing rulings (A-R1…A-R5), transferred Forward Concerns (E1–E10) |

**Authority basis:** WU-4 Candidate A commissioning (decision-form item 7) executes the brief's Candidate-A scope under the lifted hold; the brief's non-goals (§5) remain binding: no code/test/manifest/sentinel changes, no grammar changes, no ADR modifications, no v2 promotion, no retirement execution, no reopening of WU-3, no absorption of transferred E-series items.

---

## 3. Fork Reconciliation Register v2 — all 40 forks

Base: `WU2-SEMANTIC-CONTRACT-DRAFT.md` §8 (Fork | Closed by | Gate), updated 2026-10-16. **Gate legend (v2):**
**IMP-E** = implementation work, **executable now** (hold lifted) · **DIS-C** = disposition proposal recorded (WU-2 §9), per-item enactment **commissionable** · **SUB** = approval-gated submission · **FEA** = future authority event (**unchanged** — G4 posture and C5).

| Fork | Disposition surface (of record) | Gate (v2) | Reconciliation note (2026-10-16) |
|---|---|---|---|
| S1 stage vocabularies (5+ closed sets) | §2.1 two-axis descriptor + total mapping (ADR-0094 §2) | IMP-E | Binding unchanged; lands across WU-5 (scena) and WU-6 (runtime) scope per §4 |
| S2 v1/v2 authority conflict | G1 (ADR wins) + ADR-0094 §1 spine anchor — **refined** by the recorded WU-3D direction (AO-3): executed pipeline authoritative; `RuntimeLoopV2` dormant, design authority retained | SUB (→ §E E7) | Reconciliation of record: `WU3-AUTHORITY-REEVALUATION.md` §4 G1 row — cited, not re-litigated. Blueprint correction remains approval-gated (E7) |
| S3 RuntimeStage vs ExecutableStage | §2.1 Axis 1+2 carried on L3 + §2.3 bridge obligation | IMP-E | Runtime consumption scope (proposed WU-6) |
| S4 orchestrator stage types | §2.1 `OrchestratorPhase` rename + separate ownership | IMP-E (naming) | Naming/orchestration scope |
| S5 two ExpandedScena models | R2 (Merge — one ExpandedScena, expansion/model shape) | DIS-C | Proposed WU-5 scope |
| S6 `compiled.ExecutionPlan` dead | R1 (Retire) + §2.3 single bridge (`ExecutablePlanBuilder`) | DIS-C | Per-item enactment commissionable |
| S7 live executor bypasses pipeline | §1 single-contract property + §2.3 bridge obligation | IMP-E | Bypass-path consumption = proposed WU-6 scope |
| S8 authored ordering destroyed at validation | §2.2 ordering authority — sort key `(source_order, name)`; name-sort demoted to tie-break | IMP-E | Proposed WU-5 scope; pairs X6 |
| S9 six state machines + uuid4 graph | §1 property; in-scope six machines IMP; cognition `rol_execution_graph` out-of-scope | IMP-E / FEA | FEA half unchanged (never in-scope without authority; WU-2 §12 item 3) |
| S10 authoritative doc drift vs code | ADR-0094 conformance corrects the record; design-doc correction approval-gated | SUB | Stays approval-gated (scena-execution design doc; not an E-series row); `entry_stage` expectation is carried as a WU-5 field obligation (§4.2) |
| A1 invocation-kind triple fork | **RESOLVED at governance level** — closed set `{tool, persona, cluster, memory, custom}` per G3 + ADR-0094 §3.1 + **ADR-0078 C2 (ratified)** + **providers-dialect ruling** (decision-form item 5) | IMP-E (remainder) | Remainder = v2-side convergence: `{tool,memory}` over-strict enforcement (`semantic_enforcement.py:200`) and `{tool,memory,provider}` misaligned projection (`semantic_projection.py:43`) → **C2 implementation obligation**; provider gating moves to capability/binding material (`provider_candidates`) |
| A2 transition-kind drift (three renames) | §4.1 single mapping applied **once** at L2 + **C2 (ratified)**: `target_stage_id` → `target_stage` convergence binding | IMP-E | Proposed WU-5 scope |
| A3 legality checks wrong axis | §4.1 edge-kind legality matrix (defect record; R5 Adapt) | IMP-E | Proposed WU-5 scope |
| A4 planner/executor split is v2-only | §3.2 planning/execution semantics — **refined** by the WU-3D direction: the executed path is authoritative; the planner/executor *separation concept* is retained; the v2 planner module is dormant (E6); the D5 deferral stands (micro-batch planner not adoptable without executed-behaviour change, SC2) | IMP-E | R4's "v1 as adapter" language reads, post-AO-3, as: **v1 types are authoritative**; v2 types consume; assimilated attestation concepts bind to `ProviderSelectionRecord` + `attestation.py` (map §4) |
| A5 state-advance duality | §3.2 digest-chain state advance — **materially advanced**: authoritative lossless implementation exists (`chorais/runtime/state_transition.py`, assimilated D4, predicate kind/expression/raw + priority + topology; deliberately unwired); lossy `state_transition_v2` = E6 retirement candidate | IMP-E | **Wiring is the first implementation candidate** (proposed WU-6); mutable accumulation becomes adapter-internal, never in hashes/replay |
| A6 evaluator name collision | §3.3 boundary (admission ≠ dispatch) | IMP-E (naming/docs) | Naming/docs scope |
| A7 raising loses anchor provenance | FEA per G4; exclusion **re-recorded as ratified condition C5** | FEA | Unchanged — no grammar/raising action authorised |
| A8 AsBlock grammar-only | Catalogued; G4 | FEA | Unchanged |
| A9 parallel dual-parse workaround | Catalogued; G4 | FEA | Unchanged |
| T1 four provider-invocation paths | §5.1 single dispatch route; R7/R8 converge into the hot path | IMP-E + DIS-C | `DefaultToolInvoker` + `tool_governance` already the executed authority (`rt/entrypoint.py:5–21`) |
| T2 three fallback policies | §5.1 one policy — **refined**: recovery-vocabulary authority landed (`admissibility.RECOVERY_ACTION_*` + `RECOVERY_ACTION_LADDER`, D3); `RecoveryEngineV2` module dormant (E6); the one-policy obligation binds the **authoritative** failure-semantics engine + `error_registry.classify_recoverability` | IMP-E | Named artefact re-bound per §4.1; concept unchanged |
| T3 MCP branching duplicated | §5.3; R10 (Merge into `rt/mcp/`) | DIS-C | Per-item enactment commissionable |
| T4 tool-policy split (three layers) | §5.2 layering table (capability contract / policy / recovery) | IMP-E | Cross-surface scope |
| T5 capability envelope unwired | §5.2; R9 (Adapt/wire `build_scena_execution_envelope` into preflight) | DIS-C | Proposed WU-6 scope |
| T6 tool tables vs declared authority | §5.3 single registry authority type | IMP-E | Tool-family scope |
| T7 payload vs binding in different subsystems | §5.1 join rule — **sharpened by the providers-dialect ruling**: action semantics vs provider-binding semantics are separate concerns; compile-input repair design is bound by the ruling | IMP-E | Lowering/compile-boundary scope (§4.3) |
| T8 `call_kind` vs route keys | §5.3 mapping (`model`/`tool`/`workspace` → invocation contexts) | IMP-E | Tool-family scope |
| O1 four orchestration stacks | §6.1 three named concerns + boundary emission duty | IMP-E | Orchestration scope |
| O2 CEIT-2.7.1 split-brain | §6.1; R11 (Merge — one planner, one scheduler) | DIS-C | Per-item enactment commissionable |
| O3 three router generations | §6.1 concern separation — v1 `transition_router` is the executed **StageNavigation** authority (AO-3) | IMP-E | Consistent with the converged baseline |
| O4 route-outcome vocabularies disjoint | §6.1 projection table (PRIMARY/DEGRADED → `EdgeType`) | IMP-E | Orchestration scope |
| O5 clock postures per-stack | §6.2 CDC rule (logical tick only hashed time) | IMP-E (enforcement) | Enforcement scope |
| O6 sutarti forks scena semantics | §6.3 bridge-external convergence; R12 (Adapt `sutarti/scena_ir` to the bridge-external surface); **G5 unchanged** — WU-3C F1 verified zero sutarti–v2 coupling; sutarti untouched by WU-3D | DIS-C + IMP-E | Boundary work executable; lower priority than WU-5/WU-6 |
| O7 ensemble consumer (note) | No action — consumer confirmed | — | Unchanged |
| X1 v2 shadow types lossy | **RESOLVED at governance level** — **ADR-0078 RATIFIED conditioned (C1–C5)**: lossless v2 type model; **hashed projection records = the only sanctioned dropping mechanism**; fabricated-default provenance = **option (ii) hashed projection records**; pipeline_v2 remains **non-authoritative until C1–C4 evidenced** (ratified clause 3); `chord/ir/types.py` remains the semantic authority | IMP-E (C1/C2 obligations) | v2 types remain dormant (G2 posture continues) and are E6 retirement candidates; nothing in the executed path depends on them |
| X2 emitter never emits stages | §1 round-trip invariant; emitter fix separate from raising (G4-adjacent) | FEA (code) / IMP-E (design note) | Design note now recordable in contract material; code fix unchanged-FEA |
| X3 phantom expander surface | Catalogued; G4 | FEA | Unchanged |
| X4 merge capabilities split/shallow | **C3 ratified**: merge stays **L1-authoritative** (`chord/lowering/scena_merge.py` sole path, documented reliance in the ratified text); merge evidence (`merge_report`/`conflicts`/`inheritance_traces`/`origins`) preserved into L2; **merger defect confirmed into the implementation register** (decision-form item 3); empty v2 merge module already removed (WU-3D D6) | IMP-E | Shallow-copy in-place mutation (`:201,226–233`), duplicated block (`:211–222`), last-wins re-key (`:195`) — tracked defects, remediation held for an implementation WU |
| X5 `ExecutionPlan` name collision | R3 (Retire the collision — rename/fold into `RoutePlan`) | DIS-C | Per-item enactment commissionable |
| X6 ordering-authority claim vs behavior | §2.2 (ordering derivation actually delivered) | IMP-E | Pairs S8 — proposed WU-5 scope |

**Register summary:** 2 forks closed at governance level (A1, X1) · 1 resolved historically (S2's interpretive conflict; remainder = E7 correction) · 13 DIS-C items now per-item enactable · 21 IMP-E items executable under the lifted hold · 7 FEA items unchanged (A7/A8/A9/X3, S9-cognition half, X2-code half, O7-no-action) · 0 forks implicitly open.

---

## 4. Per-Surface Consumption Specification

The contract's obligations are unchanged from ADR-0094/WU-2; what this section adds is the **binding of each named artefact onto the post-WU-3D authoritative implementation**, so implementation WUs consume the contract through the converged baseline rather than through dormant names.

### 4.1 ADR-0094 named artefacts → converged-baseline binding

Join of ADR-0094 §1–§8 (Decision clauses) with `POST-CONVERGENCE-PIPELINE-MAP.md` §4 (concept-authority table). Status legend: **STABLE** = named artefact is already the converged authority · **RE-BOUND** = the contract obligation is unchanged but its defining implementation is the converged-baseline authority (named below) · reconciliation basis cited, never re-litigated.

| ADR-0094 named artefact | Contract role | Post-WU-3D authoritative binding | Status |
|---|---|---|---|
| `chord/ir/types.py` (L1 semantic model) | Semantic authority (G2) | Unchanged — ratified clause 3 continues G2 until C1–C4 are evidenced by implementation | STABLE |
| `scena/canonical.py` (L2 canonical scena) | Canonical form | Unchanged; carries the WU-5 obligations (§4.2) | STABLE |
| `rt/hydration.py` RuntimeStage/RuntimeTransition/RuntimeScena (L3) | Shared execution-contract anchor (G1) | Unchanged as the shared anchors | STABLE |
| "v2 planner types" (L3 action records, §3.2) | Planning/attestation concepts | `ProviderSelectionRecord` + `attestation.py` (assimilated concepts; map §4); the v2 planner module is dormant (E6) | RE-BOUND |
| `RuntimeLoopV2` (L4 spine, ADR-0074/G1) | Execution spine (design authority) | **Executed spine = `run_chord_source` → `DefaultRuntimeLoop`** (AO-3); `RuntimeLoopV2` dormant, design authority retained (G1 carried refined — `WU3-AUTHORITY-REEVALUATION.md` §4) | RE-BOUND |
| `DefaultToolInvoker` + `tool_governance` (§5 hot path) | Sole dispatch route | Unchanged — already the executed authority | STABLE |
| `RecoveryEngineV2` (§5 sole fallback authority) | One recovery policy | Recovery-vocabulary authority = `admissibility.RECOVERY_ACTION_*` + `RECOVERY_ACTION_LADDER` (D3); classification = `error_registry.classify_recoverability`; the module itself is dormant (E6). The one-policy obligation lands in the authoritative failure-semantics engine; `StageResult.handled_error` remains a projection of the same underlying class, not a second taxonomy | RE-BOUND |
| `StateTransitionEngineV2` (§8 digest-chain canonical) | Canonical state advance | **`chorais/runtime/state_transition.py`** — authoritative lossless implementation (assimilated D4; predicate kind/expression/raw + priority + topology), **deliberately unwired**; the lossy `state_transition_v2` is an E6 retirement candidate | RE-BOUND |
| `routing_v2` (§6.1 CapabilityRouting) | Provider-route selection semantics | Module dormant (E6); the PRIMARY/DEGRADED→`EdgeType` projection obligation lands in the authoritative path when CapabilityRouting consumption is implemented; v1 `transition_router` = StageNavigation (executed) | RE-BOUND |
| RegistryHub / `ProviderRegistryRecordV1` (§5 binding authority) | Provider selection | Unchanged — sharpened by the providers-dialect ruling: gating via capability/binding material (`provider_candidates`), never kind membership | STABLE |
| `RoutePlan` vocabulary (`rt/distributed_routing` primitives, §6.1) | DistributedPlacement | Unchanged — v1-side, the real substrate (WU-3C F3) | STABLE |
| `sutarti_bridge` (§6.3 external surface, G5) | One external contract | Unchanged — zero sutarti–v2 coupling verified (WU-3C F1); internals untouched | STABLE |

### 4.2 Scena surface — consumption obligations (proposed WU-5 material)

1. **Ordering (S8/X6):** authored `source_order` carried losslessly through validation; sort key **`(source_order, name)`** replaces name-sort as the semantics-bearing key; canonical `index` derives from authored intent; `ordering_hash` hashes that derivation; name-sort retained only as deterministic tie-break (WU-2 §2.2).
2. **Entry stage (S10 expectation):** `entry_stage` declared on L2 `CanonicalScena` (and L3 `ExecutablePlan`), with the formalised fallback chain: explicit metadata hint → lexicographic-min root → lowest `(index, id)` among cycle members. No other entry rule is conformant.
3. **Transition mapping (A2):** the §4.1 authored→canonical mapping applied **exactly once at L2 canonicalisation** — `goto`→`always`; `when(c)`→`conditional` (condition mandatory; absent condition is a canonicalisation error); `on_error`→`error`; `default`→`always` valid only as the lowest-priority outgoing edge (one `always`-class edge per priority class; more is a canonicalisation error). Predicates closed to `{always, conditional, error}` at L3; `never` = reserved-but-unused, treated as error-precedence unreachable, never scheduled (R6 proposal stands).
4. **Legality (A3/R5):** the edge-kind legality matrix over (source category, target category, predicate) replaces the `_ALLOWED_TRANSITION_KINDS` stage-category set (`transition_validation.py:21`).
5. **One ExpandedScena (S5/R2):** merge to the expansion/model shape (transitions with kind); canonicalisation consumes one input shape.
6. **Two-axis descriptor (S1/S3 scena half):** category axis from the authored/canonical vocabulary; binding-mechanics variants (`provider-direct`, `memory-only`, `sequential_only`) as `binding_mode` values, not kinds.

### 4.3 Chord/lowering surface — consumption obligations (C1–C5 material)

1. **L1 authority unchanged:** `chord/ir/types.py` remains the semantic authority until C1–C4 are evidenced (ratified clause 3). Any L2/L3 v2 work is governed by **C1–C5** as binding conditions: C1 lossless carriers (hashed projection records = the only sanctioned dropping); C2 vocabulary convergence (closed kinds; mapping applied once; `target_stage` naming); C3 documented L1 merge reliance + evidence preservation; C4 digest posture; C5 exclusions.
2. **Merge stays at L1 (C3/X4):** `ScenaMerger` (`chord/lowering/scena_merge.py`) is the sole merge path; the v2 chain consumes already-merged `ScenaIR`. Implementation register (decision-form item 3): shallow-base in-place mutation (`:201,226–233`), duplicated `merge_report` block (`:211–222`), last-wins re-key (`:195`) — tracked defects, remediation held for an implementation WU, **not a ratification blocker**.
3. **Providers (item 5):** providers are binding/routing material, **not invocation kinds**. The compile-input repair design (broken `compile_scena_ir_v2` input, `lowering.py:104` — providers-dialect mismatch, WU-3A F4) is bound by this ruling: provider gating resolves through capability/binding material (`provider_candidates`), not kind membership. Compile-entry retire-or-repair remains a per-item authority decision (E6).
4. **Digests (C4 + option (b), §5 below):** erasure-free carriers, then digest-over-v2; no dual L1 digests.

### 4.4 Runtime surface — consumption obligations (proposed WU-6 material)

1. **Single execution authority (AO-3):** `run_chord_source` (`chord/bootstrap/run_chord.py:583`) → `DefaultRuntimeLoop`; no new entry points, no dual-path execution, no feature-flagged divergence (WU-3D Rules 1–4 continue to bind all implementation WUs).
2. **State advance (A5):** wire `chorais/runtime/state_transition.py` into the executed state-advance path per ADR-0094 §8 posture — digest-chain fold over lossless carriers; mutable accumulation becomes adapter-internal and never appears in hashes or replay surfaces. **First implementation candidate.**
3. **Recovery/error (T2):** one ladder (`admissibility.RECOVERY_ACTION_*` + `RECOVERY_ACTION_LADDER`), one classification (`error_registry.classify_recoverability`), one payload/error canonicalisation (`runtime_classes.canonical_payload`/`canonical_error`); `handled_error` as a projection of the same underlying class (ADR-0094 §3.2 semantics, authoritative implementation bound per §4.1).
4. **Bypass removal (S7):** the live executor consumes contract artefacts (CanonicalScena → `ExecutablePlanBuilder` → plan), not raw dicts; the two bypass paths (`scena_executor._normalize_scena`; `scena_persona_builder` direct `ScenaIR` consumption) come under the §2.3 bridge obligation.
5. **Capability envelope (T5/R9):** `build_scena_execution_envelope` wired into executor preflight for scena subjects (replacing the synthetic-subject hub path), per WU-2 §5.2.
6. **Tool hot path (T1/T2/R7/R8):** `DefaultToolInvoker` + `tool_governance` remains the sole dispatch route; the dormant provider paths converge as internal strategies (per-item enactment commissionable).
7. **Orchestration (O1–O4):** three named concerns; StageNavigation = the executed v1 `transition_router` semantics; CapabilityRouting and DistributedPlacement obligations land in the authoritative path with the O4 projection table; R11 merge commissionable.
8. **Sutarti boundary (O6/G5):** everything crossing `sutarti_bridge` speaks this contract (stages as Axis1+Axis2 descriptors, edges as §4 predicates, invocations as §3 models, binding as §5 material); internals free; no dialect recognised (R12 Adapt).

---

## 5. Digest & Determinism Obligations

| # | Obligation | Source | Posture |
|---|---|---|---|
| D1 | Digests computed over **L1-authoritative forms** | ADR-0094 consequence; C4 | Terminal posture = **option (b)**: erasure-free carriers, then digest-over-v2 — digest(v2) = digest(authoritative semantic content). Dual L1 digests **not adopted** (decision-form item 2) |
| D2 | Transition vector carries **predicate + priority** | C4; package §7 | Predicate-blind `{from,to,kind}` vectors (`handoff.py:54–63,101`) are non-conformant once C1 lands |
| D3 | Ordering digest hashes the **authored-order derivation** | C4; §4.2 item 1 | Names-only ordering digests (`semantic_projection.py:101`) are non-conformant |
| D4 | Fabricated-default provenance = **hashed projection records** | Decision-form item 4 (option (ii)) | Authored-absence distinguishable from synthesised values in replay evidence; `derived: true` marker not adopted |
| D5 | `state_transition.py` wiring **unblocked** | Hold lifted (item 7) | The authoritative lossless digest-chain engine may be wired in the first implementation WU; predicates + priority + topology carried |
| D6 | Wall-clock never hashed | CDC CI-2 (unchanged) | Logical tick is the only hashed time; wall-clock confined to `timestamp_started` |

---

## 6. Implementation Work-Unit Decomposition (PROPOSED — commissioning reserved to authority)

Per the brief's §6 Q4: this specification **proposes**; authority commissions.

| Candidate | Scope | Fork coverage | Layer / blast radius |
|---|---|---|---|
| **WU-5 — "Scena Canonical Convergence"** | `(source_order, name)` ordering key (S8/X6); `entry_stage` field + fallback chain (S10 expectation); §4.1 mapping applied once at L2 (A2); edge-kind legality matrix (A3/R5); one ExpandedScena (S5/R2) | S5, S8, X6, A2, A3 (+ S1/S3 scena half) | scena canonicalisation + validation + canonical consumers (`ExecutablePlanBuilder` inputs); lowest-risk landing, no runtime behaviour change |
| **WU-6 — "Runtime Contract Wiring"** | `state_transition.py` wiring (A5/D5); S7 bypass-path consumption; R9/T5 envelope wiring; digest obligations (D2/D3) once carriers land | S7, A5, T5 (+ S3 runtime half) | runtime spine; phase-gated like WU-3D; SC discipline applies |
| **WU-7+ candidates** | Tool-invocation family (R7/R8/R10; T4/T6/T8); orchestration (R11; O4 projection); retirement stream (E6 per-item G6 acts); E8 naming normalisation; E7 blueprint correction; S10 design-doc correction | T1–T8, O1–O5, X5, S4, S6 | Per-item commissioning; retirement acts are authority-dispositioned individually |

**Standing gates on every implementation WU (binding, from the record):**

1. **Suite-green clause** (mandate Q8): existing tests and the regression suite remain green; any failure raised and surfaced immediately — never reinterpreted.
2. **Golden-pinned surfaces untouched:** xm8 freeze (§C5 discipline; E3 programme-closure ownership), HITL-3 five-fixture sentinel (P-R9), `replay_contract.py`.
3. **Export gates:** any `runtime/__init__.py` export change is x140/x141-gated.
4. **WU-3D stop/safety discipline:** SC1–SC8 stop conditions and R0–R2 rollback levels apply to all implementation work; the default response to uncertainty is stop → record → escalate.
5. **C1–C5 binding** on any L2/L3 v2 work; pipeline_v2 non-authoritative until C1–C4 evidenced (ratified clause 3).
6. **No new entry points, no compatibility layers, no canonicality ambiguity** (WU-3D Rules 1–4; AO-4/AO-5).
7. **E-series non-absorption:** E1–E10 remain transferred Forward Concerns; none enters a WU scope without a recorded authority re-route.

---

## 7. WU-4 Acceptance Criteria Closure

| AC (brief §3 Candidate A) | Requirement | Verdict | Where |
|---|---|---|---|
| AC1 | Every open fork carries an explicit disposition surface with locator citations | **MET** | §3 — 40/40 rows with disposition surface + reconciliation note; §4.1 artefact bindings |
| AC2 | Zero forks left implicitly open | **MET** | §3 register summary — every row gated (IMP-E / DIS-C / SUB / FEA / —) |
| AC3 | Specification is non-implementing and states its own hold boundary | **MET** | Header status + Constraints record (below); hold lifted 2026-10-16 — the specification itself performs no implementation |
| AC4 | Suite untouched | **MET** | Constraints record — zero code/test/grammar/manifest changes; suite not exercised |

---

## 8. Open Items for Authority

1. **R1–R12 enactment commissioning** — the DIS-C gates are now per-item enactable under the lifted hold; commissioning (individually or bundled into WU-6/WU-7+) is authority's. Overlaps the E6 retirement stream (per-item G6 acts).
2. **E7 — X.11 blueprint correction** — approval-gated follow-on (S2 remainder); unchanged by this specification.
3. **E5 — ADR-0074 status-line amendment** — housekeeping ruling recorded 2026-10-16 (Retained; historical design + convergence-source authority, not execution authority); the amendment itself remains pending with the normal governance path (register §E, row stays visible).
4. **Specification filing (brief §6 Q3) — NOT ruled** — this specification stands as tranche-record material consumed by implementation WUs; ADR/annex filing remains approval-gated; filing material producible on authority request.
5. **WU-5/WU-6 commissioning** — §6 proposals; sequencing reserved to authority (the original hold-lift direction commissioned WU-4 only).

---

## 9. Evidence Register

| Source | Locator(s) relied on |
|---|---|
| `WU1-SEMANTIC-MODEL-SURVEY.md` | §3 fork register (all locators), §5 G1–G6 |
| `WU2-SEMANTIC-CONTRACT-DRAFT.md` | §2–§7 contract sections; §8 traceability table (base of §3); §9 R1–R12; §10 convergence requirements |
| ADR-0094 | §1–§8 decision clauses; §Open items 1–2; Consequences/Conformance |
| `docs/adr/0078-effective-ir-v2.md` (amended) | Status line; Ratification Record (2026-10-16): clauses 1–4, C1–C5, clause 3 G2 continuation |
| `WU3-ADR-0078-RATIFICATION-PACKAGE.md` | §3 loss matrix; §4 vocabulary; §5 merge design; §7 digests; §8 type model; §11 ratified text; §12 items |
| `WU3A/WU3B/WU3C/WU3D/WU3E` | F4 (broken compile input); F1 (zero sutarti coupling); §9 inventories; AC tables; WU-3E §4 (S7), §5 (timeouts) |
| `POST-CONVERGENCE-PIPELINE-MAP.md` | §1 entry point; §2–§3 spine/lowering; §4 concept-authority table; §5 dormant inventory |
| `WU3-AUTHORITY-REEVALUATION.md` | §4 G-series current positions (G1 carried refined); §10 successor baseline; §11 authorisation |
| ADR-0078 checkpoint ruling set (2026-10-16) | `ADR-0078-DISPOSITION-BRIEFING.md` §9 decision form items 1–7; DECOR addendum "ADR-0078 Disposition, Hold Lift & WU-4 Commissioning" |
| `WU4-PREPARATION-BRIEF.md` | §3 Candidate-A scope (executed here); §5 non-goals; §7 commissioning record |
| `programme-debt-register.md` | §A–§C standing rulings/constraints; §E E1–E10 transferred concerns |

---

## Constraints Honored (WU-4 record)

- **Non-implementing:** zero code, test, grammar, manifest, or ADR changes; `docs/adr/`, `docs/architecture/`, `docs/design/` untouched; golden-pinned surfaces (xm8, HITL-3 sentinel, `replay_contract`) untouched; suite untouched (read-only work unit — suite-green clause not exercised, no failures observed).
- **No authority acts performed:** the ADR-0078 amendment was the separately-authorised checkpoint act, not a WU-4 act; WU-5/WU-6 commissioning, R1–R12 enactment, and any filing decision remain reserved to authority.
- **No WU-3 reopening; no E-series absorption; no closure acts** — ECOS-A remains active. Commit deferred to tranche-close.
- Writes this session: this deliverable + DECOR addendum + register §E E5 update + brief §7 commissioning record + session-log entries.

---

## Addendum — Authority Disposition Record (2026-10-16)

**Record type:** authority-disposition recording addendum — records the authority dispositions of this specification's §8 open items as ruled in the post-WU-4 directive of 2026-10-16 (rulings AD-1…AD-8). The specification body above is unchanged; this addendum records dispositions taken elsewhere and neither re-opens nor amends any ruling of record.

| §8 open item | Authority disposition (2026-10-16) |
|---|---|
| 1. R1–R12 enactment commissioning | **AD-3:** R1–R12 are **not bulk approved** — each item remains independently governed, independently evidenced, independently dispositioned via the G6 retirement process and the E6 retirement stream; **no omnibus enactment authority** granted. **AD-7** reinforces the boundary: retirement ≠ convergence — the RuntimeLoopV2 family, pipeline_v2 remnants, v2 exports, remaining fallback surfaces, and other G6 candidates are retirement-stream concerns and shall not be absorbed into WU-5/WU-6 unless explicitly commissioned |
| 2. E7 — X.11 blueprint correction | **AD-6:** remains an approval-gated Forward Concern — not an ECOS-A blocker; no corrective action authorised within the current work unit |
| 3. E5 — ADR-0074 status-line amendment | **AD-5:** remains a Forward Concern — owned, tracked, until the governance amendment path executes; no further ECOS-A gating effect exists |
| 4. Specification filing (brief §6 Q3) | **AD-4:** this specification remains **ECOS-A tranche-record material** at this time — no ADR conversion authorised. Rationale: it is an execution specification deriving from already-ratified authority and creates no new policy → **Reference Document, not Normative Authority Document**. Future ADR extraction remains permitted if later warranted |
| 5. WU-5/WU-6 commissioning | **AD-1/AD-2:** WU-5 "Scena Canonical Convergence" **COMMISSIONED** (AD-1) — executes against ADR-0094, ADR-0078 (conditioned obligations C1–C5), AO-1…AO-5, and this specification; shall not reopen WU-3/3A/3B findings or convergence-strategy decisions except where directly required to evidence an ADR-0078 condition. WU-6 sequence **provisionally accepted** (WU-5 → WU-6 "Runtime Contract Wiring") but commissioning **deferred** until WU-5 completion review — no automatic activation |

**Also ruled (directive context):** **AD-8** — programme emphasis shifts from Authority Discovery / Convergence Validation to **Contract Consumption / Canonical Surface Alignment / Implementation Delivery** under the ratified baseline; future work units consume the established authority model rather than revisit it (no v1/v2 re-litigation without new evidence).

*End of addendum. Specification body unchanged; no filing decision implied.*