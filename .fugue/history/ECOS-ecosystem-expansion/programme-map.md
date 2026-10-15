# ECOS Programme Map — ECOS-ecosystem-expansion

**Artefact class:** Programme Record — `programme-map.md` (programme-open Phase 8)
**Programme:** ECOS-ecosystem-expansion — Ecosystem Expansion
**Programme type:** Capability Expansion Programme
**Status:** OPEN — opened 2026-10-15
**Authority basis:** ECOS readiness authority decisions AD-1…AD-5 (2026-10-15, `.fugue/state/ecos-readiness/ECOS_READINESS_AUTHORITY_DECISION_RECORD.md`) + programme-open interview authority responses (figurativelycthulhu, Tech Lead, 2026-10-15 — captured in `.fugue/state/programme-open-report.md` §Interview Record). Topology adopted at interview Q11.
**Sources:** `programme-charter.md` (this directory) §1, §5, §6, §7, §10, §11 · recorded tranche frame `.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` §4 (L212–298) · interview Q11 (topology adoption as starting frame)
**Predecessor:** HITL-3 (PROGRAMME CLOSED 2026-10-14; AUTHORISED_COMPLETE_WITH_ROUTED_DEBT)
**Successor direction:** HITL-4 → GOV → RC (recorded lineage retained by AD-1); DX-developer-experience a recognised future programme candidate (not formally sequenced)

---

## 1. Programme Identity

| Field | Value |
|---|---|
| Programme ID | `ECOS-ecosystem-expansion` |
| Working name | Ecosystem Expansion |
| Programme type | Capability Expansion Programme |
| Status | OPEN — opened 2026-10-15 |
| Predecessor | HITL-3 (closed 2026-10-14) |
| History root | `.fugue/history/ECOS-ecosystem-expansion/` |
| Programme records | `programme-charter.md` · `programme-completion-model.md` · `programme-debt-register.md` · this map |

Identity fixed by AD-2 and confirmed at interview Q1. Distinction from HITL-3, per authority (Q1): **HITL-3 proved the foundation. ECOS expands the capability surface built upon that foundation.**

## 2. Programme Mission

Authoritative purpose, verbatim (interview Q2):

> Transform Chorais from a validated governed capability foundation into a coherent operational ecosystem by unifying ecosystem architecture, formalising extension surfaces, consolidating registry and discovery models, expanding provider capabilities, and consuming inherited entry debt so that governed cluster capabilities become consumable, distributable, and operationally usable.

Target distinction recorded with the purpose: an **operational ecosystem**, not merely a capability ecosystem — *discoverability, reuse, distribution and operation are all explicit goals.*

## 3. Expected Tranches (starting topology)

The recorded frame ECOS-A…I (`.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` §4) adopted at interview Q11 as the **starting topology**. One-line scopes below are from the recorded frame §4.1–§4.6; outcome loci reference completion-model outcomes O1–O9.

| Tranche | Title | Scope (one line) | Dependencies | Outcome locus | Closure shape (recorded frame) |
|---|---|---|---|---|---|
| ECOS-A | Stage & Action Semantics Unification | Unify stage/action semantics across scena, chord, and runtime execution — one authoritative model for stages, actions, tools, and their invocation semantics | Batch M (unified grammar), Batch N (unified runtime contracts) — inherited | O1 | Single stage/action semantic contract ratified by ADR; lowering and runtime consume it without per-surface special cases |
| ECOS-B | Lowering Pipeline Unification | Unify the lowering pipelines (chord → scena → IR → EffectiveIR) across all grammar surfaces, including the cluster/assembly surface boundary left open by Batch K (subject to the Batch M boundary ruling) | ECOS-A | O2 | One lowering pipeline — deterministic, round-tripable, per-surface provenance semantics preserved |
| ECOS-C | Registry Unification & Semantic Resolution | Unify the registry family (canonical, runtime, federation, provider, capability registries) under a single resolution model with semantic (capability-aware) resolution. **Consolidation tranche** — authority posture: *unify first, extend second* (Q4); RegistryHub (Registry of Registries) = the definitive local Registry entrypoint for a singular chorais instance; canonical registry layer serving blueprints, providers, capabilities, extensions | Batch N; ECOS-A/B surfaces; ADR registry/provenance/version-compatibility contract line | O3 (+ O8 anchor) | One registry hub with deterministic semantic resolution; federation precedence and conflict arbitration consistent across surfaces |
| ECOS-D | Plugin Formalisation & Architecture — First Pass | Formalise the plugin system and architecture in contracts: plugin manifest, lifecycle, discovery, capability advertisement, permissioning, versioning, provider interface taxonomy | ECOS-A, ECOS-B, ECOS-C | O4 | Plugin architecture specification ratified (ADR set); reference plugin skeleton validated against the contracts |
| ECOS-E | Provider Expansion: Cognition & Memory | LLM providers; memory stores (ephemeral, persistent, tabular, vector) | ECOS-D | O5, O9 | Domain implemented against the contracts; contract-evolution deltas ratified; integration tests green; capability negotiation hooks registered for HITL-4 validation |
| ECOS-F | Provider Expansion: Knowledge & Content | Knowledge repositories (file, RAG, Confluence, Git); Abyss providers (large-file storage) | ECOS-D | O5, O9 | (same closure shape as ECOS-E) |
| ECOS-G | Provider Expansion: Data & Flow | Database connectivity; interpolators; pipes | ECOS-D | O5, O9 | (same closure shape as ECOS-E) |
| ECOS-H | Provider Expansion: Identity & Trust | Authentication & identity; service accounts / "on behalf of" | ECOS-D | O5, O9 | (same closure shape as ECOS-E) |
| ECOS-I | Plugin Formalisation & Architecture — Second Pass | Capture every protocol/interface evolution that occurred during ECOS-E…H implementation, resolve accumulated deltas, and re-pin the plugin architecture as the frozen surface for successor validation | ECOS-E, ECOS-F, ECOS-G, ECOS-H all closed | O6 | Second-pass plugin architecture ADR set ratified; protocol/interface deltas reconciled; plugin surface frozen |

Notes:

- The E–H four-domain-grouping was *proposed* in the recorded frame ("to be ratified at ECOS open"); it is ratified by this programme-open — provider implementations across all four recorded domain groups are confirmed programme outcomes (interview Q3, charter §3 item 5).
- Entry debt (register §A rows, first candidate A1) is dispositioned at the earliest ECOS charter evaluation — cross-tranche concern, not a dedicated tranche (O7).

## 4. Dependency Diagram

Mirrors the recorded frame §4.7 (`.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` L282–298):

```mermaid
graph TD
    A[ECOS-A Stage and Action Semantics] --> B[ECOS-B Lowering Pipeline Unification]
    A --> C[ECOS-C Registry Unification and Semantic Resolution]
    B --> D[ECOS-D Plugin Formalisation First Pass]
    C --> D
    D --> E[ECOS-E Cognition and Memory Providers]
    D --> F[ECOS-F Knowledge and Content Providers]
    D --> G[ECOS-G Data and Flow Providers]
    D --> H[ECOS-H Identity and Trust Providers]
    E --> I[ECOS-I Plugin Formalisation Second Pass]
    F --> I
    G --> I
    H --> I
```

## 5. Topology Standing — starting, not frozen

Authority ruling (interview Q11, verbatim intent): the ECOS-A…I frame is adopted as the **recorded starting topology — not a frozen topology**. The charter may amend tranche structure later if execution evidence demands it, through recorded authority.

- Protocols and interfaces **will evolve** as providers are implemented; two-pass formalisation (ECOS-D first pass, ECOS-I second pass) is by design (recorded frame §4 standing note).
- ECOS-E…H may run in sequence (safest) or in parallel (**only where write-surfaces are disjoint**) — choice deferred to execution.
- The working-state tranche map derived from this topology lives at `.fugue/state/tranche-map.md`; it may evolve during execution and is not a completion artefact.

## 6. Governance Separation & Successor Lineage

Confirmed at interview Q7 (the authority's working model now includes HITL-4 explicitly, consistent with AD-1):

| Programme | Owns |
|---|---|
| **ECOS** | Ecosystem capability |
| **HITL-4** | Ecosystem validation (distributed / multi-node validation of ECOS discovery and mechanisms) |
| **GOV** | Governance maturation |
| **DX** | Human usability & adoption |
| **RC** | Release qualification |

Successor lineage (recorded, AD-1; interview Q9): **ECOS → HITL-4 → GOV → RC**, with DX a recognised future programme candidate rather than a formally sequenced programme today, and HITL-4's programme status contingent on post-DX testing. ECOS's handoff obligation to HITL-4: the frozen plugin surface, provider domain implementations, capability-negotiation hooks, ratified contract-evolution deltas, and the consolidated entry-debt register disposition.

## 7. Operational State Pointer

- Working tranche map: `.fugue/state/tranche-map.md` — all tranches **NOT OPENED** at programme opening; any opening proceeds through `fugue-tranche-open` with its own charter evaluation.
- The earliest ECOS charter evaluation dispositions debt-register §A1 (never-silently-carried rule).
- Inherited standing pause ADR-RX-01 remains in force; no pause is lifted by any artefact in this programme-open (AD-4).

---

*End of programme map. This map records expected topology; it authorises no implementation. Tranche structure is amendable by recorded authority (starting topology, not frozen).*