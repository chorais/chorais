# Batch M / M.2.0 — Round-Trip Seam Analysis (Deliverable I)

- **Phase:** M.2.0 — IR State-of-the-Union, Canonicality & Semantic Ownership Analysis
- **Tech lead:** Calum (figurativelycthulhu) · **Executor:** Zed (GC)
- **Date:** 2026-09-28
- **Mutation policy:** READ-ONLY ANALYSIS (as written). **M.2.0 CLOSED — ratified 2026-09-28 (§0 Ratification Overlay); M.2.1 OPEN.** Per **C-Q6**: no round-trip contract changes yet — R-H authorises a **draft package** only, returned for C-Q6 review before enforcement.
- **Companion documents:** `state-of-the-union.md` · `canonicality-matrix.md` · `semantic-ownership-map.md`.

---

## 0. Ratification Overlay (2026-09-28 — Tech Lead)

M.2.0 accepted; the seam table and defect register below remain the evidentiary record. Ratified outcomes applied (full record: session log §14.4):

| Item | Ratified outcome (2026-09-28) |
|---|---|
| **AF-3** — two-chain divergence (§3) | Recognised architectural concern: chains never rejoin, drop different fields, are not contract-compared |
| **AF-4 / R-C** — D-1 (on_error → always) | **Ratified as a correctness defect** — not design, not canonicalisation, semantic degradation. Repair authorised under M.2.1: mapping-table approach (goto→goto, when→conditional, on_error→error, default→always), pinned with contract tests, restoring authored semantics through Chain B |
| **M-S9** — new standing rule | No Silent Semantic Degradation: transitions must preserve, canonicalise, or fail; silent weakening of authored semantics prohibited (reference case: D-1) |
| **R-A option (c)** — D-6 (broken V2 wiring) | Unmask silent exception paths only — failures must surface as failures. NOT authorised: full V2 repair, full V2 retirement, ADR-0078 ratification. V2 recorded as Broken / Shadow / Non-authoritative / pending future disposition |
| **R-H** — round-trip contract | Implementation authority **withheld**. Authorised: **draft package** (field-survival matrix; chain-join equivalence subset; predicate mapping contract; unknown-resolution notes). Return for C-Q6 review before enforcement work begins |
| **R-D** — S4/S7/S8 adjacent | Effective consolidation approved as block, **structural only — no semantic field changes** |
| D-2…D-5, D-7…D-12 | No ruling issued — remain catalogued defects; D-5 (`ExecutionPlan` false docstring) falls under documentation truthing; D-8 unchanged (out of M.2.1 scope) |
| RS-U1…RS-U4 | RS-U1 answered by R-A (option c); RS-U2…RS-U4 feed the R-H draft package unknown-resolution notes |

---

## 1. Scope & Definitions

A **seam** is a lifecycle transition between two structural representations. Classification:

| Class | Meaning |
|---|---|
| **Lossless** | Every source surface field survives the transition (structurally or semantically) |
| **Lossy** | At least one source field does not survive |
| **Lossy+additive** | Lossless on surviving fields, plus new derived fields added |
| **Unknown** | Transition behaviour not fully verified in M.2.0 (entered in the Unknown Register) |

"Round-trip" here means source → representation → (re)source equivalence, per the Batch M round-trip semantics debate. The **owned truth** for authored semantics is: authored IR (`chord/ir/types.py`) + file declarations + stdlib registry (`ScenaRegistry`).

---

## 2. The Seam Table (S1–S8)

| Seam | Transition | Classification | Justification (fields at stake) | Key evidence |
|---|---|---|---|---|
| **S1** | Parse → AST | **Lossy** | Comments and source locations dropped (parser design) | parser/ast |
| **S2** | AST → IR | **Lossy-with-augmentation** | Losses: none structural; **additions**: implicit constructs materialised, `block_presence` flags, `_conflicts` synthetic records (K.2). Interpolation filters preserved here (interpolation grammar was retired at C-2 — lexical flow documented) | chord/ir/builder.py |
| **S3** | IR → Lowering (ScenaMerger / inheritance merge) | **Lossy** | Extends merge is shallow: parent **resources/ingress/allow/deny/registry/uses/identity NOT inherited** — `copy.copy(fragments[-1])` | chord/lowering/scena_merge.py:201 (via builder.py:474–476) |
| **S4** | IR → Effective (`EffectiveIRBuilder`) | **Lossy-asymmetric** | Persona: drops merge trace, no profile_refs (inheritance.py producer). Chorus: drops `concurrency_determinism`. Scena: drops `seq`/`logical_tick` except `parallel_actions`. Governance + defaults + provenance tagging added | effective_builder.py:2188–2192, 2268–2272, 2328, 2441, 3074–3085 |
| **S5** | Effective → Hydration (`RuntimeHydrationLayer`) | **Lossy — WIDEST** | Drops: memory, ingress (×2), allow, deny, registry, run, artifact_graph, metadata, governance_envelope, stage_order, concurrency_determinism, replay_metadata, uses-beyond-first, `_conflicts`, injected values, provenance, `dsl_name`, `seq`, `logical_tick`, stage governance/parallel/timeout/with-block fields. Adds: `hydration_logs`, `ordering_index`, `safety_posture="default"` **hardcoded** (hydration.py:971), `entry_stage` default (:1099) | hydration.py:821–897, 971, 1099 |
| **S6** | Hydration → Envelope (`ExecutionEnvelope`) | **Lossless+additive** | Adds identity/determinism/lineage/governance/diagnostics. The 7 determinism hashes cover **RuntimeScena surfaces only** → every S5 drop is invisible to replay verification | runtime/envelope.py:79–90, 105–109, 558–571 |
| **S7** | Effective → text (`raising.py`) | **Lossy** | Drops interpolation filters/heredoc raw forms; only personas+scenas raised (assemblies unsupported); stages with origin `"extends:"` skipped (:282–286); INJECTED stripped by design (Addendum 7 §4) | chord/ir/raising.py:39–57, 87–109, 282–286 |
| **S8** | Bridge chain (`chord_to_scena`: Effective → ScenaAST → validate → expand → canonicalise → `CanonicalScena`) | **Lossy — HEAVIEST** | ScenaAST reconstruction loses surfaces `from_effective_ir` cannot carry; expansion to `ExpandedScena` loses ValueIR typing (plain mappings); canonicalisation defects (see §4) | scena/ast.py:208–218; chord_to_scena.py:165–308 |

---

## 3. The Two-Chain Divergence

From `ScenaEffectiveIR`, production forks into **two disjoint chains that are never joined**:

```mermaid
graph TD
    E[ScenaEffectiveIR] -->|Chain A: runtime CLI| H[RuntimeHydrationLayer]
    H --> RS[RuntimeScena]
    RS --> ENV[ExecutionEnvelope + 7 determinism hashes]
    E -->|Chain B: bootstrap| AST[ScenaAST.from_effective_ir]
    AST --> VAL[validate]
    VAL --> EXP[expand]
    EXP --> CAN[canonicalise → CanonicalScena]
    CAN --> PLAN[ExecutablePlanBuilder → ExecutablePlan]
    E -.->|broken V2 wiring| V2[pipeline_v2 → AttributeError]
```

| Property | Chain A (runtime CLI) | Chain B (bootstrap) |
|---|---|---|
| Entry | `chorais/cli/runtime_cli.py:318–322` | `chord_to_scena.py:165–308` + `run_chord.py:513–523` |
| Carrier | `RuntimeScena` → `ExecutionEnvelope` | `ScenaAST` → `CanonicalScena` → `ExecutablePlan` |
| Field survival | `entry_stage` **survives**; memory **lost** | `entry_stage` **lost**; memory **lost** |
| Provenance | `hydration_logs` + `origins` | dropped (plain mappings) |
| Determinism verification | 7-hash envelope (RuntimeScena surfaces) | none equivalent |
| Multi-scena files | full coverage | `chord_to_scena` bridges **only the FIRST scena** (:236) |

**Consequence:** "round-trippable" is chain-relative. A field surviving Chain A can be lost on Chain B and vice versa. No production path joins the chains; no equivalence check compares `RuntimeScena` ↔ `ExecutablePlan` representations of the same scena.

---

## 4. Defect Register (observed, evidence-anchored)

| # | Defect | Mechanism | Evidence | Blast radius |
|---|---|---|---|---|
| D-1 | **on_error → always degradation** | Canonicalisation hardcodes `type="default"` (comment: "ExpandedTransition carries no type; X.5.3+ may set"); `_normalise_predicate` then falls through "default" → `PredicateIR(kind="always")`. Authored `on_error` semantics silently lost on Chain B | transition_normalisation.py:59; executable_plan.py:130–139 (verified 2026-09-28) | Chain B error-routing correctness |
| D-2 | **Stage-name key collapse** | Stage normalisation keys stages by NAME — duplicate names collapse | canonicalisation StageNormalisationPass | Duplicate-stage scenas on Chain B |
| D-3 | **Origin history flattening** | Origins flattened to last entry during canonicalisation | canonicalisation passes | Provenance history on Chain B |
| D-4 | **Parallel-edge collapse** | Parallel graph edges collapse | canonicalisation passes | Graph fidelity on Chain B |
| D-5 | **`ExecutionPlan` false docstring** | `scena/compiled.py:248–258` claims "only structure consumed by runtime"; zero production callers (real plan = `runtime/executable_plan.py:ExecutablePlan`) | verified | Documentation truthing (R-3) |
| D-6 | **Broken V2 production wiring** | `compile_scena_ir_v2` typed for `ScenaIR` but fed `CanonicalScena` → AttributeError (lowering.py:121); blanket except in chord_runner.py:120–132 makes every `run()` report failure; debug_cli fallback-masked | pipeline.py:11–27; chord_runner.py:198; debug_cli.py:255; `chorais validate` reproduced failing 2026-09-28 | CLI correctness; unknown ratification status (U-1) |
| D-7 | **`ScenaAST._to_python_value` typing leak** | Raw IR objects embed in AST mappings | scena/ast.py | Bridge typing integrity |
| D-8 | **RuntimeTransition re-declaration** | Field-identical twin of `TransitionIR` instead of import | hydration.py:358–369 vs types.py:679–685 | Drift risk (none observed) |
| D-9 | **Shallow extends merge (S3)** | Parent resources/ingress/allow/deny/registry/uses/identity not inherited | scena_merge.py:201 | Inheritance semantics |
| D-10 | **`safety_posture` hardcoded** | hydration writes `safety_posture="default"` regardless of authored safety | hydration.py:971 | Chain A governance fidelity |
| D-11 | **Predicate vocabulary triple** | `TransitionIR.kind` (goto/when/on_error) vs `CanonicalTransition.type` (default/conditional/error/always) vs `PredicateIR.kind` (always/conditional/error/never) with no lossless mapping table | types.py:681; canonical.py:353; executable_plan.py:21 | Language clarity (O7) |
| D-12 | **Round-trip tests shallow** | Existing round-trip goldens never compare invocation args, predicates, or metadata | tests | Test coverage (§6) |

---

## 5. Test-Coverage Gaps

1. Round-trip goldens compare **structure presence**, not invocation arguments, predicates, transition kinds, or metadata.
2. No test joins Chain A and Chain B for the same source and asserts semantic equivalence.
3. No test asserts `on_error` transitions survive Chain B (D-1 is invisible to the suite).
4. Zero-test classes (M.0/M.2.0 flags): `ConcurrencyDeterminismIR`, `DependencyEdgeIR`, `ScenaArtifactGraphEffectiveIR`.
5. Expansion/inheritance producers (`chord/expander.py`, `chord/expansion/`, `inheritance.py` producer) exercised only in tests — no contract test covers the divergence between the two Effective producers.

---

## 6. C-Q6 Boundary Note

Round-trip **contract definition remains under tech-lead approval authority** (C-Q6: Zed proposes, Calum approves). This document records seams and defects only. The P8 item in the M.2.1 proposal (`state-of-the-union.md` §M.2.1) is the *proposal* vehicle; nothing here changes a contract.

**M.2.1 update (2026-09-28, §14.14):** the R-H draft package is now written —
`docs/design/ir/round-trip-contract-draft.md` (DRAFT / NON-BINDING / C-Q6 return).
D-1 repair executed and pinned (§14.5.3); D-2/D-3/D-10 remain catalogued defects
feeding the draft's unknown-resolution notes; D-12 coverage gaps are addressed by
the draft's proposed J-row pin sequencing, not yet enforced.

---

## 7. Unknown Register (seam-specific)

| # | Unknown | Impact |
|---|---|---|
| RS-U1 | Whether V2 wiring breakage (D-6) is ratified Path B behaviour | Gates P2 ruling |
| RS-U2 | Whether any consumer relies on duplicate-stage-name collapse (D-2) as intended behaviour | Gates P3 ruling |
| RS-U3 | Whether Chain B multi-scena limitation (first-scena-only) is known/ratified | Gates P8 scope |
| RS-U4 | `execution/` router surfaces (sync_engine, event_router, error_router) seam behaviour vs chains A/B — referenced but not forensically traced in M.2.0 | M.2.1 routing decisions |

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead) — M.2.0 M-S7 review