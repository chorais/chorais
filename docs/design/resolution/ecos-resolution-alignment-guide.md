# Registry Design Note: ECOS Resolution Alignment Guide

Status: Mutable design baseline (ECOS-C:6 DESIGN-05) — guidance only; awaiting authority acceptance
Directive: ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation
Evidence base: ECOS-C:4 §4.8 RH-8 (dependency matrix) · ECOS-C:5 §4.11 FS-4 (alignment matrix, AD-accepted) · `.fugue/state/ecos/tranche-map.md` L106–129 (relocated 2026-11-04 under ADR-GOV-CLARIFICATION-01 from `.fugue/state/tranche-map.md` L100–123; line range adjusted for the relocation header)
Scope: How future ECOS tranches consume the ECOS-C architectural foundations. Classification only — no work migration, no scope allocation, no sequencing.

---

## 1) Purpose

The ECOS-C:6 success condition: future tranches align directly against ratified architectural artefacts instead of inferring architectural intent from session logs, ECOS-C records, and narrative history. This guide maps each downstream tranche to the foundations it consumes.

## 2) The foundations

| Foundation | What it provides |
|---|---|
| ADR-0095 Semantic Resolution Domains (proposed) | The four-domain model (capabilities / traits / constraints / identity) and its boundary rules |
| ADR-0096 Deterministic Selection & Identity Freeze (proposed) | The Selection → Freeze → Audit → Replay → Recovery pattern with evidenced owners and determinism requirements |
| ADR-0097 RegistryHub Architectural Role (proposed) | The hub's evidenced responsibilities and non-responsibilities; no definitiveness designation |
| ADR-0098 Semantic Resolution Participation Model (proposed) | Domain-participation-by-lifecycle-stage matrix; surface role classes; layered binding model |
| ADR-0099 Common Resolution Vocabulary (proposed) | Canonical terms with evidence anchors and "not" boundaries |
| [`registry-semantic-resolution-model.md`](./registry-semantic-resolution-model.md) | Working model: lifecycle, actors, convergence, information flow |
| [`trait-capability-domain-model.md`](./trait-capability-domain-model.md) | Working model: domain inventories, interaction pattern, ownership |
| [`identity-freeze-lifecycle.md`](./identity-freeze-lifecycle.md) | Working model: freeze-chain stages, artefacts, bounds |
| [`registryhub-participation-model.md`](../registry/registryhub-participation-model.md) | Working model: hub composition, responsibilities, non-responsibilities, convergence |
| [`future-alignment-register.md`](./future-alignment-register.md) | Future opportunities classified by ownership fit (no commissioning) |

## 3) Per-tranche consumption (from RH-8 + FS-4; classification only)

### ECOS-D — Plugin Formalisation & Architecture (1st pass)
**Consumes:** plugin-injected category mechanism incl. the `get_entry` fallback population question (H1; U-C4-2); load order stdlib→plugins→workspace (census §F6); precedence layers incl. workspace overlay + plugin override (§F3; I6); registration ingestion paths — registration is registry-side, the hub hosts none (F9); entry-surface census E1–E12; CLI Mode B routed item (charter §7); dependency/requirement grammar material (U-C3-2; TR-9 identity/trait/hybrid forms); capability-advertisement inputs (U-C2-3; U-C3-4); plugin-category instance census (U-C1-2).
**Foundations:** ADR-0095 §Decision 3 (capability/trait/identity boundaries are the material dependency semantics would reference — TR-9); ADR-0097 §Decision 2 (registration is not a hub responsibility); participation model registration row; vocabulary (ADR-0099).
**Standing boundaries:** the plugin architecture itself is not drafted in ECOS-C (charter §7); no dependency grammar is designed here (U-C3-2 unsurveyed).

### ECOS-E — Provider Expansion: Cognition & Memory
**Consumes:** durable-persistence boundary — single `persist_to_store` site at registry level (`scena/registry.py` L376–380; U-C4-1); in-memory-only hub stores (H8/H9); activation/eviction lifecycle absence (U-C2-2; SR-6 rows); recovery depth (U-C1B-1); freeze-chain persistence linkage (RH-6); P-6 versioning stubs (routed, charter §7); memory-provider capacity characteristics (U-C3-4 alignment).
**Foundations:** ADR-0096 (freeze/audit/replay/recovery owners and determinism requirements are the persistence surface's contract); [`identity-freeze-lifecycle.md`](./identity-freeze-lifecycle.md) §2 stage table; participation model persistence/recovery rows.
**Standing boundaries:** persistence extension is ECOS-E work, not authorised in ECOS-C; cognition alignment target per FS-1 — evidence/reference only, no re-platforming (Cognition Protection Rule).

### ECOS-F — Provider Expansion: Knowledge & Content
**Consumes:** knowledge-source absence finding (no knowledge-source registry surface located; U-C3-1; ECOS-C:3 TR-1 S12); registry-category extension mechanism (`RegistryProvider` protocol; `extra_registries`; plugin-injected categories) as the structural intake point for new domains (H1).
**Foundations:** ADR-0095 domain model (a new domain's capabilities/traits/constraints/identity would enter through the evidenced separation, not a new semantic model); participation model registration/discovery rows; ADR-0097 §Decision 1 (composition layer accepts new category registries).

### ECOS-G — Provider Expansion: Data & Flow
**Consumes:** pipe execution-routing family (H7, `execution/hub.py` L1847–2253); pipe capability contracts + streaming checks (`_pipe_caps` L1625–1629); ingress/governor registries (ECOS-C:3 TR-1 S8/S9); chain execution semantics — linear/branching/conditional (L2080–2149).
**Foundations:** ADR-0098 participation model execution-routing row (identity-keyed routing with capability checks); ADR-0099 execution-adjacent vocabulary.

### ECOS-H — Provider Expansion: Identity & Trust (tranche-map-evidenced)
**Consumes:** trust/federation enforcement surfaces (`_enforce_entry_federation` L554–558; SecurityEvaluator/FederationEvaluator); identity access-host boundary — identity authority not at the hub (H2; RH-7).
**Foundations:** ADR-0098 trust-enforcement and namespace rows; ADR-0095 identity-domain boundary rules; [`registryhub-participation-model.md`](../registry/registryhub-participation-model.md) §8 authority distribution.

## 4) Consumption rules

1. **Align against the artefacts, not the history.** Tranche records consume the ADR/design baselines above; where a baseline is ambiguous, the question is raised to authority rather than re-derived from session logs (ECOS-C:6 success condition).
2. **Evidence discipline carries forward.** New claims in future tranches cite new evidence; the baselines record what ECOS-C evidenced as of 2026-10-20 (VT-1 posture).
3. **Changes are authority acts.** Amending a domain boundary, the freeze pattern, the hub role baseline, the participation model, or the vocabulary requires a dedicated ADR (ADR-0095 §Decision 4; ADR-0099 §Decision binding rule 3).
4. **Routed-away estates stay routed.** Plugin architecture → ECOS-D; persistence/memory → ECOS-E (P-6); knowledge → ECOS-F; data/flow → ECOS-G; identity/trust → ECOS-H; P-5/P-8 → DX Programme. Nothing is absorbed into ECOS-C.
5. **Cognition protection is absolute.** HITL3-M mechanisms are evidence/reference only in every tranche's consumption (directive Special Treatment; VT-5).
6. **Blueprint domain is closed pending authority.** U-C5-1 (Undefined Domain Concept) is not resolved by any foundation; ECOS-D–ECOS-H encountering blueprint questions record them, they do not define them (AD-ECOS-C-5 row 2).

---

*Mutable baseline — ECOS-C:6 DESIGN-05. Guidance only; no work migration, no scope allocation, no sequencing recommendations.*