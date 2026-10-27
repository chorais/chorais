# D6 — Implementation Sequence Proposal
## ECOS-E Preparatory Evidence Review — Plugin Architecture Authority Discussion Review

Status: executor evidence review — non-binding. Sequencing recommendation only; no work is commissioned by this document.

---

## 0. Authority Preconditions (before any phase below)

These are authority acts, not implementation — they block, and are listed first because every phase depends on at least one:

| # | Precondition | Blocks | Evidence |
|---|---|---|---|
| A1 | Plugin Architecture ADR commissioning (ADR-A first per D5) | All substrate implementation | D5; SU §14 intent |
| A2 | Capability-vocabulary unification decision (single matching architecture across capability/trait/resource) | ADR-B drafting; provider capability authoring | SU T2 "Capability Engine" emerged, unadopted |
| A3 | Identity-category determination (OQ-1: ADR-0100 category vs dedicated ADR — executor leaning dedicated) | ADR-A drafting | D2 T1.11; D5 §4 |
| A4 | P-4 timing determination (DEFER currently recorded, AD-ECOS-D-R1) | ADR-E unification portion only | AD-ECOS-D-R1; D5 ADR-E |
| A5 | XM8 posture for any new certified surfaces entering byte-identity scope | Persisted candidate sets; provenance payloads on certified surfaces | Census 78F; no local refreeze |

---

## Phase 1 — Foundations (declaration + identity + seams)

**Objective:** make the substrate *describable* — identity exists, declarations exist, unfed enforcement seams get fed, hook surfaces are marked. No matching engine, no new runtime types yet.

1. **Manifest + distribution identity (P1/P2 core):** manifest schema; `name@version` composition; discovery stops hardcoding `"1.0.0"` (discovery.py L451, L785–789); plugin dimension added **additively** to registry identity (INV-25 constraint, canonical_registry_contract.py L774–780).
2. **FB-3 disposition (P18):** resolution-may-fail semantics replacing fallback fabrication (hub.py L395–417, Inherited) — prerequisite for honest version-freeze and for ADR-D's "resolution may fail despite valid object".
3. **Boundary-adapter preservation (P4):** stop dropping plugin markers (registry_entry_boundary_adapter.py L105–119, Inherited) — cheapest change in the set, unlocks plugin-origin provenance (P12) immediately.
4. **Capability/trait/resource registry categories (P5/P8 skeleton):** additive enum members + declaration schemas; **declaration-only** — no matching yet. Feeds CA-1/CA-2 closure: authoring paths populate `required_tool_capabilities` and `ProviderCapabilityEnvelope` through the existing unfed seams (admissibility.py L452–482, L2204–2224).
5. **Selection-policy seam (P17 groundwork):** formalise the precedence **inputs** (scena intent / governance constraint / node defaults / runtime fallback) without changing the lexicographic default — determinism posture unchanged (ADR-0096 holds).
6. **Resource declaration wiring (P8):** consume the existing declarative `scenaResourcesBlock` (Chord.g4 L553–567) at runtime — the grammar Exists and is currently decorative.

**Phase-1 acceptance shape:** version freezes end-to-end; plugin-origin survives the boundary; capability declarations flow into existing admissibility checks; resources parse and reach runtime.

## Phase 2 — Machinery (matching + candidate sets + trust/provenance surfaces)

**Objective:** make the substrate *reasoned about* — matching, candidate sets, admission ordering, provenance/integrity records.

1. **Matching engine (P7/P16):** extract the inline candidate construction from `_build_chorus_provider_invocation_profile` (orchestration_surface.py L8760–8973) into a named, reusable matching stage; matching output is **not frozen** (determinism begins at selection — ADR-0096 boundary).
2. **Candidate Set first-class type (CS):** generalise the frozen `provider_selection` mapping pattern (L8967–8973) into the Unrealised/Realised-empty/Realised lifecycle with Realise/Refresh/Count/Select/Iterate/Aggregate APIs; breadth diagnostics (L9075–9081) migrate onto the type.
3. **Selection precedence resolution (P17 completion):** the authority-unresolved precedence lattice lands here — most determinism-sensitive change (D3); selection output remains the only frozen artefact.
4. **Registry-candidate progression (P20):** fail-→-next-candidate loop with candidate ordering frozen for AF-6 replay equality.
5. **Admission inexpensive-first (P19):** reorder admissibility checks (reachability → existence → resources → trust → governance); outcomes byte-identical, order-only.
6. **Plugin-origin provenance + levels (P12):** chain extension to Plugin Distribution/Version; INFO/DEBUG/TRACE additive tiers.
7. **Integrity events + tolerances (P13):** event records; dev/production tolerance profiles via governance decisions (never automatic execution failure — SU T4 principle).
8. **Trust classifier inputs (P14):** extend composite-score inputs (distributed_routing.py L47–141) with plugin-origin/trust-class signals.
9. **Resource collectors + observation federation (P9/P10):** measurement/availability surfaces; observations-not-assumption federation with a verification posture **stronger than** the registry-sync `verify_signatures=False` (L184–224, Inherited); freshness via the existing federated-invalidation pattern (runtime_cache.py L219–232; hub.py L938–942, Inherited).

**Phase-2 dependencies:** 1–3 depend on Phase 1.1/1.4 (identity + categories); 9 is parallelisable internally (independent write surface); 6–8 are parallelisable as a provenance/trust track once 1–2 land.

## Phase 3 — Surfaces (Chord + exposure + persistence)

**Objective:** make the substrate *reachable* — developer-facing surfaces, only after runtime models stabilise.

1. **Chord B-class extensions (D4 rows 2/3/8/14):** capability-class requirement semantics behind existing `REQUIRES`/`uses`/`with`; AllInOrder as a named `STRATEGY`; collection iteration via existing constructs. **No new keywords** (D4 §3).
2. **Exposure consents (P11):** manifest-declared exposure consent enforcement at web/CLI/Sutarti seams.
3. **Candidate persistence/rehydration (P23):** realised-snapshot persistence first (checkpoint/digest pattern, runtime_debugger_v1.py L356–456); unrealised (query-definition) persistence deferred until query objects exist; XM8 byte-identity assessment mandatory before certified-surface entry (precondition A5).
4. **Query surfaces (P22):** only post-ADR-F commissioning — C-class grammar (operators, find/map/filter/query); the B-path for resource predicates (named strategies, D4 §3) is available if query surfaces are needed earlier without grammar change.

---

## Dependency Summary

```text
Phase 1:  manifest/identity ─┬─→ FB-3 fix ──→ boundary fix ─→ provenance (Ph2)
                             ├─→ categories (cap/traits/resources, declaration-only)
                             ├─→ selection-policy seam (inputs only)
                             └─→ resource wiring (consume existing grammar)
Phase 2:  matching ─→ candidate-set type ─→ precedence resolution ─→ candidate progression
          provenance track (origin → levels → integrity events → trust inputs)  [parallel]
          resource track (collectors → observation federation → freshness)      [parallel]
Phase 3:  Chord B-class ─→ exposure consents ─→ candidate persistence ─→ (ADR-F) query surfaces
```

## Blockers and Prerequisites

- **Hard blockers:** authority preconditions A1–A3 gate Phases 1–2; A4 gates only ADR-E unification scope; A5 gates Phase 3.3.
- **Internal prerequisites:** FB-3 disposition before version-freeze honesty; categories before matching; matching before candidate-set type; precedence resolution before candidate progression; identity before provenance chain extension.
- **Parallelisable:** within Phase 2, the provenance/trust track and the resource track are disjoint write surfaces (D3 shows separate primary locations); within Phase 3, exposure consents are independent of Chord work. Across tranches, ECOS-E…H parallelism holds only where write-surfaces are disjoint (ECOS-A tranche-map posture, L62).

## Sequencing Notes (Inferred)

- **Lowering is a time-limited cheap surface** (D3 §3.2): placeholder lowering makes all LOW-column costs artificially low; runtime models specified before lowering matures avoid retrofitting.
- **Nothing in Phases 1–2 requires new grammar** (D4) — the entire substrate can land while grammar stays frozen, which minimises XM8 and compatibility exposure until ADR-F is deliberately commissioned.
- **Do not sequence candidate persistence before replay-under-trust positions (P15)** — rehydration under changed trust must be governed by decided semantics, not discovered behaviour (D3 CS hidden coupling).