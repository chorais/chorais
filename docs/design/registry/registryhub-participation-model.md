# Registry Design Note: RegistryHub Participation Model

Status: Mutable design baseline (ECOS-C:6 DESIGN-04) — evidence-derived; awaiting authority acceptance
Directive: ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation
Evidence base: ECOS-C:1–ECOS-C:5 records + AD-ECOS-C-5 (primary: ECOS-C:4 §4.1–4.2, RH-6, RH-7; ECOS-C:1:B RC-5/RC-6/RC-7; ECOS-C:1:A RA-6)
Vocabulary: ADR-0097 (proposed — role baseline) · ADR-0098 (proposed — participation)
Scope: What RegistryHub is evidenced to do, what it is evidenced not to do, and how it participates across the resolution lifecycle.

---

## 1) Purpose and mutability

This document is the mutable architectural baseline for RegistryHub's role. It mirrors the ratified-posture evidence: RegistryHub's convergence role is Proven; its definitive-local-entrypoint status is Not Yet Proven (AD-ECOS-C-5); O3-R4 stands Partially Satisfied and criterion (c) remains reserved to authority. This document designates nothing.

## 2) Composition model

- One registry per category; hub immutable after construction (`execution/hub.py` L191–195, L314–318).
- Assembled by `RuntimeRegistryHubBuilder` with static-over-discovered precedence (`discovery.py` L854–856, enforced L2113).
- Plugin-injected categories via `extra_registries`; `categories()` surface (`hub.py` L2406–2410).
- Precedence vocabulary shared with ingestion: RUNTIME_HUB > WORKSPACE_OVERLAY > SCENA_OVERLAY > PLUGIN_OVERRIDE > LOADER_DISCOVERY > STDLIB_DEFAULT (`registry_precedence_overlay_contract.py` L17–63; `deterministic: True`; `immutable_after_resolution: True`).

## 3) Evidenced responsibilities (H1–H13, condensed)

| # | Responsibility | Key evidence |
|---|---|---|
| H1 | Category-registry composition layer | `hub.py` L191–195, L314–318 |
| H2 | Identity-keyed access surface (canonicalize → get_registry → get_entry → validation) | `hub.py` L377–417 |
| H3 | Metadata/contract carriage (X.6/X.7) | `canonical_registry_contract.py` L39–49, L136–183 |
| H4 | Evaluator-pipeline hosting (fixed order) | `evaluators/pipeline.py` L54–61 |
| H5 | X.9 enforcement choke point (last rejection-capable gate) | `hub.py` L419–463 |
| H6 | Precedence participation | `hub.py` L516–526; `precedence_engine.py` L159–169 |
| H7 | Pipe execution routing family | `hub.py` L1847–2253; `_pipe_caps` L1625–1629 |
| H8 | Provenance host (in-memory) | ECOS-C:4 §4.1 |
| H9 | Snapshot host (in-memory) | ECOS-C:4 §4.1 |
| H10 | Cache/trace coordination | ECOS-C:4 §4.1 |
| H11 | Diagnostics surface | ECOS-C:4 §4.1 |
| H12 | Convergence target (C1–C4 combination model) | ECOS-C:1:B RC-7 |
| H13 | Typed termination surface (typed errors, blocked-evaluator errors, unwrap) | `hub.py` L360–375, L337–358, L1767–1847 |

## 4) Evidenced non-responsibilities (F1–F9)

No trait selection; no capability ranking; no persona-capability resolution; no provider selection; no dependency arbitration; no requirement matching; no trait-expression evaluation; no selection freeze; no registration hosting (zero `register`/`unregister`/`add_entry`/`ingest` definitions on `hub.py`; 100-definition census found no traits→identity verb). Absence is recorded evidence, not deficiency.

## 5) Participation across the lifecycle

Per ADR-0098: the hub participates as **Carrier** (metadata, identity access) and **enforcement host** (H4/H5) across Lookup, Resolution, Execution Routing, Caching, and Provenance Recording; it does not participate in Registration (registry-side), Discovery (registry/CLI-side), Selection (domain engines), Freeze (orchestration/persona/admissibility), or as the durable Persistence owner (single site `scena/registry.py` L376–380).

## 6) Convergence model

Twelve entry surfaces (E1–E12) converge via four mechanisms (RC-2/RC-3/RC-7): C1 hub pipeline; C2 governed coercion (RuntimeError unless DOMINANT shim, `hub.py` L406–411); C3 CLI extraction (`cli/registry_loader.py` L161–189); C4 chord handoff (`chord/stdlib/loader.py` L645–649). Outcome: shared contracts → shared trust → shared precedence → shared enforcement pipeline → deterministic typed outcome. No competing authoritative resolution model evidenced (RA-7).

## 7) Surfaces outside hub accessors (classified estate facts)

Legacy deprecated-by-contract path (`execution/factory.py` L37–43, live-wired); chord stdlib domain (governed handoff); CLI RegistryLoader primary path; `_CliScenaRegistry` (`cli/runtime_cli.py` L230–234). These bound O3-R4 and remain recorded until authority rules on criterion (c).

## 8) Authority distribution (C-R6)

Resolution, trust, precedence, and identity authority are **not** evidenced at the hub; they reside in the contract layer, evaluators, registration guards, and freeze domains (ECOS-C:4 RH-7). The hub hosts enforcement; it does not originate it.

## 9) Open bounds (carried, unchanged)

U-C1-1 (legacy-vs-hub usage share); U-C1A-2 (hub→stdlib actor fallback enforcement site); U-C4-2 (plugin-injected registries on the `get_entry` fallback path, `hub.py` L395–417); U-C2-2 (activation/eviction).

---

*Mutable baseline — ECOS-C:6 DESIGN-04. Amendments via governance; role baseline lives in ADR-0097 (proposed, awaiting ratification). RegistryHub designation or definitiveness rulings are authority acts.*