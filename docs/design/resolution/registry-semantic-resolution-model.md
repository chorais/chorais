# Registry Design Note: Registry Semantic Resolution Model

Status: Mutable design baseline (ECOS-C:6 DESIGN-01) — evidence-derived; awaiting authority acceptance
Directive: ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation
Evidence base: ECOS-C:1–ECOS-C:5 records + AD-ECOS-C-5
Vocabulary: ADR-0099 (proposed) · Domains: ADR-0095 (proposed) · Participation: ADR-0098 (proposed)
Scope: The lifecycle, actors, interactions, and information flow of semantic resolution across the registry estate.

---

## 1) Purpose and mutability

This document is the mutable architectural baseline for how capability resolution works in the estate. It formalises what ECOS-C evidenced; it proposes no new mechanism. Where future tranches change resolution behaviour, this document is amended through governance — the ADR layer (ADR-0095…0099) carries the ratified decisions; this layer carries the working model.

## 2) Resolution lifecycle (seventeen stages)

Frame: ECOS-C:2 §4.6 SR-6 (Authority Context lifecycle). Participation classes and stage detail: ADR-0098 §Decision 1.

Registration → Discovery → Lookup → Resolution → Instantiation → Activation → Execution Routing → Caching → Eviction → Persistence → Recovery → Replay → Version Selection → Namespace Enforcement → Trust Enforcement → Ownership Separation → Provenance Recording

Bounded stages (evidence silent, recorded unknowns): Activation, Eviction (U-C2-2). Persistence is evidenced at a single durable site (`scena/registry.py` L376–380; U-C4-1 — ECOS-E boundary).

Key evidence:
- ECOS-C-2-SEMANTIC-RESOLUTION-MODEL-ASSESSMENT.md §4.6 (SR-6 stage rows)
- docs/adr/ADR-0098-semantic-resolution-participation-model.md (participation matrix)

## 3) Actors

| Actor | Role (ADR-0098 vocabulary) | Evidence |
|---|---|---|
| Category registries (11-family) | Producer + Carrier; registration-time enforcement via guards | census §F1/F2; `base_registry.py` L134–158 |
| BaseCategoryRegistry substrate | Shared mechanical substrate across two domains (runtime + chord stdlib) | `base_registry.py` L192–246; `chord/stdlib/loader.py` L645–649 |
| RuntimeRegistryHub | Carrier (metadata, identity access) + enforcement host; convergence target; typed termination | `hub.py` L191–195, L377–417, L360–375; ADR-0097 |
| Evaluator pipeline (X.8.2, fixed order) | Interpreter + Enforcer | `execution/evaluators/pipeline.py` L54–61 |
| X.9 hooks | Enforcer (last rejection-capable gate) | `hub.py` L419–463 |
| Precedence contract + X.8.6.5 engine | Enforcer (precedence arbitration) | `registry_precedence_overlay_contract.py` L17–63; `precedence_engine.py` L159–169 |
| Registration/ingestion machinery | Producer-side ingestion (six-layer precedence vocabulary) | `discovery.py` L3092–3098; census §F5 |
| Domain selection engines (persona / provider chain / admissibility) | Interpreter + Arbitrator (+ Enforcer for admissibility) | `persona/capability_resolution.py` L450–453; `orchestration_surface.py` L8817–8830; `admissibility.py` L395–480 |
| Freeze domains (orchestration / persona / admissibility) | Freeze owners (Selection → Freeze → Audit → Replay → Recovery) | ADR-0096; `orchestration_surface.py` L8967–8999 |
| CLI surfaces (RegistryLoader primary; `_CliScenaRegistry`) | Carrier/transport; extraction convergence (C3) | `cli/registry_loader.py` L161–189; `cli/runtime_cli.py` L230–234 |
| Chord stdlib loader | Producer + Carrier via governed handoff (C4) | `chord/stdlib/loader.py` L278–520, L645–649 |
| Legacy path + shim | Coerced carrier (C2), deprecated-by-contract, live-wired | `execution/factory.py` L37–43; `execution/compat/provider_registry_shim.py` L113+/L330–457 |

## 4) Entry surfaces and convergence

Twelve independent entry surfaces (E1–E12) converge through four mechanisms (ECOS-C:1:B RC-2/RC-3):

- **C1 — hub pipeline:** accessor-entered resolution through the get_entry pipeline.
- **C2 — governed coercion:** legacy surfaces coerced into the hub model (RuntimeError unless the DOMINANT shim; `hub.py` L406–411).
- **C3 — CLI extraction:** RegistryLoader primary path extracts registry material for CLI consumers.
- **C4 — chord handoff:** the chord stdlib domain participates through its deterministic load order and shared substrate.

Convergence outcome: multiple entrypoints → shared contracts → shared trust → shared precedence → shared enforcement pipeline → deterministic typed outcome (RC-7). No competing authoritative resolution model is evidenced (RA-7).

Key evidence:
- ECOS-C-1-B-RESOLUTION-CONVERGENCE-REGISTRYHUB-PARTICIPATION-ASSESSMENT.md §RC-1–RC-7 (E1–E12; C1–C4; binding)
- docs/adr/ADR-0097-registryhub-architectural-role.md (hub role baseline)

## 5) Information flow (semantic)

Origin → enrichment → interpretation → enforcement → termination (ECOS-C:2 §4.7 SR-7):

1. **Origin:** producers declare capabilities (protocol verb; 35 consumption sites) and trait families (T1–T13).
2. **Enrichment:** registration assigns identity keys and metadata under X.6/X.7 contracts; mandatory semantic domains checked (`base_registry.py` L104–114).
3. **Interpretation:** evaluators consume traits/capabilities in fixed order; domain engines interpret semantics under deterministic policies.
4. **Enforcement:** registration guards, evaluators, X.9 hooks, trust theatres (`discovery_security_gate.py` L7–11, L808–865; `hub.py` L556–560), precedence enforcement (L516–526).
5. **Termination:** typed outcomes — entry return, typed errors (`hub.py` L360–375), blocked-evaluator errors (L337–358), or frozen records (TR-5).

## 6) Binding model

Authoritative resolution becomes binding through layered combination, not a single point (RA-1; RC-6): registration guards → evaluator pipeline (fixed order) → X.9 hooks (last rejection-capable gate) → typed termination. Freeze converts selections into canonical identity under the deterministic envelope (ADR-0096).

## 7) Open bounds (carried, unchanged)

- U-C1-1 legacy-vs-hub production usage share
- U-C2-1 capability-ranked lookup at lookup time (not located)
- U-C2-2 activation/eviction lifecycle depth (not located)
- U-C1A-2 runtime enforcement site of the hub→stdlib actor fallback
- U-C1B-1 recovery-lifecycle depth
- U-C4-1 durable audit/provenance persistence (single site; ECOS-E/P-6 boundary)
- U-C4-2 plugin-injected registries on the `get_entry` fallback path

---

*Mutable baseline — ECOS-C:6 DESIGN-01. Amendments via governance; decision records live in ADR-0095…0099 (proposed, awaiting ratification). Evidence locators inherited from the ECOS-C records.*