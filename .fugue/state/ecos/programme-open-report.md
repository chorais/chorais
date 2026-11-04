# ECOS Programme Open Report — ECOS-ecosystem-expansion

> **Relocation note (2026-11-04):** Relocated from `.fugue/state/programme-open-report.md`
> to `.fugue/state/ecos/programme-open-report.md` under ADR-GOV-CLARIFICATION-01
> (Programme State Domain Normalisation). Content unchanged except locators
> updated to the new programme state domain. Map:
> `.fugue/history/governance/ADR-GOV-CLARIFICATION-01-programme-state-domain-normalisation.md`.

**Artefact class:** Working state — `programme-open-report.md` (programme-open Phase 10)
**Programme:** ECOS-ecosystem-expansion — Ecosystem Expansion (Capability Expansion Programme)
**Date:** 2026-10-15
**Skill:** `programme-open` (current version), bound by Fugue Governance Core v1.1 — phases 1–11 executed in order, none skipped
**Authority of record:** figurativelycthulhu (Tech Lead) — readiness authority decisions AD-1…AD-5 (2026-10-15) and programme-open interview responses Q1–Q11 (2026-10-15, §4 below)
**Mandate compliance:** this report documents readiness consumption (§2), authority decisions exercised (§5), roadmap divergences surfaced (§6), inherited obligations (§3), and ECOS identity / mission / boundaries (§4, §7; full detail in the programme records).

---

## 1. Evidence Sources

Consumed during Phases 1–2 (discovery) and Phases 8–10 (generation):

| Class | Source |
|---|---|
| Governance | `.agents/skills/fugue-governance/SKILL.md` (v1.1) — read before execution; `.agents/skills/programme-open/SKILL.md` |
| Repository context | `.fugue/codebase-guide.md`, `.fugue/repository-map.md`, `.fugue/fugue-config.yaml` (history root = `.fugue/history/`, canonical tier) |
| Readiness evidence (authoritative entry context) | `.fugue/state/ecos-readiness/ECOS_READINESS_DETERMINATION.md`, `ECOS_READINESS_GAP_REGISTER.md`, `ECOS_READINESS_AUTHORITY_BRIEF.md`, `ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` (AD-1…AD-5) |
| HITL-3 programme history | `.fugue/history/HITL-3/programme-history/` (closure record, completion authority record, completion determination); `.fugue/history/HITL-3/completion-authority-record.md` (programme-root original) |
| Successor material | `.fugue/history/HITL-3/Batch-P/SUCCESSOR_INPUTS.md`; `.fugue/history/HITL-3/Batch-P/SUCCESSOR_TRANCHE_CHARTER.md` (DRAFT — raw material only per AD-2, never an approved charter) |
| Recorded ECOS tranche frame | `.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` §4 (L212–298) — programme record, higher standing than the roadmap |
| Inter-tranche state (pre-replacement) | `.fugue/state/prior-tranche.md`; `.fugue/state/tranche-map.md` (HITL-3 map, all CLOSED — preserved at `.fugue/history/HITL-3/programme-state/tranche-map.md` before replacement); `.fugue/state/fm-29-validation/` |
| Project Artefact (positioning only, non-authoritative) | `.fugue/project-roadmap.md` — consumed per Governance Core §8; no mutation performed |
| Architectural substrate | `docs/adr/` (registry family 0001–0052; ecosystem content 0064–0072), `ecosystem/`, `governance/` |

Path-mapping note: source records citing pre-migration `conversation_history/<X>` paths resolve via `conversation_history/<X>` = `.fugue/history/<X>` (Governance Core §7, 2026-10-13 relocation).

## 2. Readiness-Stage Consumption

The readiness determination is the authoritative entry context for this programme-open. Consumption:

- **Classification of record:** CONDITIONALLY_READY, confidence 75 (MEDIUM) — accepted by **AD-5**; the readiness stage is exercised and its determination is the determination of record. The 75-MEDIUM assessment was not re-litigated or upgraded by this run.
- **Outstanding-condition mapping (resulting state):** C2 SATISFIED (AD-5) · C3 SUBSTANTIALLY SATISFIED at the readiness stage (identity fixed; charter path authorised) and **completed by this programme-open** (formal charter generated and approved through the interview authority) · C4 DISPOSITIONED by **AD-3** and executed here (register consolidated during programme-open — `programme-debt-register.md`). C1, C5, C6 were previously satisfied.
- **Critical gaps consumed where cited in this run:** G1 (CLI Mode B + installed-CLI provider invocation) → debt register §A1, OPEN, first disposition candidate · G2 (entry-debt register consolidation) → debt register §A4 / §D R5, RESOLVED by this artefact set · G5 (suite-green early concern) → register §A5, CARRIED with recorded owners · G8 (FM queue) → not ECOS work (register §B13; expectation E6). The full gap register remains available as entry evidence; nothing was reclassified by this run.
- **Risks and boundary statements consumed:** readiness risk R2 (suite drift, owners recorded) → register §A5/B1–B2; the DP-7 arbitrary-provider validation boundary → register §A2 (OPEN boundary — must be explicitly re-affirmed or narrowed, never drifted); the inherited honest capability floor (E9) carried un-upgraded.
- **Boundary statements honoured:** Discovery = ECOS / distributed discovery validation = HITL-4 (AD-1 + interview Q5); memory store = ECOS / memory reasoning integration = not ECOS (interview Q6); registry posture unify-first (interview Q4).

## 3. Inherited Obligations (discovery summary)

Full discovery catalogue: `.fugue/state/ecos/programme-inputs.md` (confidence HIGH 88, every item cited). Headline at opening:

- **Inherited debt (D1–D4):** D1 CLI Mode B transport wiring + operator-facing installed-CLI provider invocation (first entry-debt candidate; register §A1 — "D1 is inherited debt. It is not the programme mission." — interview Q8); D2 register consolidation itself (RESOLVED by AD-3 execution); D3/D4 R2/R3 residual test classes (ratified drift, owners recorded — register §A5/B1–B2).
- **Inherited constraints (C1–C11):** ADR-RX-01 standing pause; post-closure cluster authority expiry; xm8 freeze discipline (digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`); HITL-3 reference corpus sentinel; O-R10 consensus-before-arbitration; SHA pinning owned by RC; certified-surface authority requirement; deterministic-path byte-identity expectation; federated-platform shape (six peer roots); governance lifecycle/protected-area rules; recorded scope exclusions.
- **Inherited pauses (P1–P4):** carried unchanged per AD-4 — no pause lifted, narrowed, or reclassified by this run.
- **Inherited expectations (E1–E10):** authorised-successor standing; P-R15 post-closure sequence (this run = the charter-approval stage); post-ECOS lineage ECOS → HITL-4 → GOV → RC; register as first operational artefact; suite-green as an early ECOS concern; FM queue → baseline review; recorded future-authority items with existing destinations; P-S4–P-S8 re-adoption mechanism; capability floor (deterministic + provider-route LLM execution end-to-end, evidence persisted, honest boundaries never upgraded); governance corpus.
- **Inherited successor inputs (S1–S8):** SUCCESSOR_INPUTS.md; DRAFT successor charter (raw material only); readiness evidence set; HITL-3 programme-history set; inter-tranche state; recorded ECOS-A…I frame; project roadmap (positioning only); architectural substrate.
- **Inheritance review outcome (interview Q8):** the authority confirmed the catalogue's separation between inherited capability/governance/debt/constraints/pauses and new ECOS scope is correct; no inherited item was moved into programme objectives except where explicit charter wording requires it.

## 4. Interview Record — Authority Responses (Q1–Q11)

**Record convention:** captured verbatim-faithfully from the authority (figurativelycthulhu, Tech Lead, 2026-10-15). The only normalisation is typo correction (e.g. "teh" → "the"); no wording, ordering, or emphasis was altered. All eleven questions were answered; nothing was silently assumed, and no response was inferred on the authority's behalf.

### Q1 — Identity — **Confirmed**

Programme ID: `ECOS-ecosystem-expansion`. Working Name: Ecosystem Expansion. Programme Type: Capability Expansion Programme.

> "I agree with distinguishing this from HITL-3. HITL-3 proved the foundation. ECOS expands the capability surface built upon that foundation."

### Q2 — Purpose — **Amended** (authority wording adopted verbatim)

> "Transform Chorais from a validated governed capability foundation into a coherent operational ecosystem by unifying ecosystem architecture, formalising extension surfaces, consolidating registry and discovery models, expanding provider capabilities, and consuming inherited entry debt so that governed cluster capabilities become consumable, distributable, and operationally usable."

> "The distinction I would add is: Operational ecosystem — not merely Capability ecosystem — because discoverability, reuse, distribution and operation are all explicit goals."

### Q3 — Intended Outcomes — **Confirmed with one addition**

Outcomes confirmed: one semantic model · one lowering pipeline · one deterministic registry hub · one ratified plugin architecture · provider implementations across all four recorded domain groups · second-pass frozen plugin surface · entry debt consumed · capability negotiation hooks available for HITL-4 validation.

Authority addition: **Unified ecosystem discovery model** — "because otherwise registry expansion, capability catalogues and provider expansion risk evolving independently."

### Q4 — Registry Posture — **Authority decision**

> "Primary posture: Unify first, Extend second. ECOS-C should be treated as a consolidation tranche before expansion."

- **New registry creation — not automatically approved.** "RegistryHub (Registry of Registries) should be taken as the definitive local Registry entrypoint for a singular chorais instance."
- **In-scope only if discovered necessary during execution:** capability catalogue refinement; provider registry refinement; extension discovery refinement.
- **Already existing concepts — consolidated rather than recreated:** blueprint registry; provider catalogue; registry family; discovery substrate.
- **Current preference:** a **canonical registry layer** serving blueprints, providers, capabilities, and extensions — "rather than separate first-class registry systems everywhere."

### Q5 — Discovery Posture — **Confirmed with boundary clarification**

> "Discovery is absolutely an ECOS responsibility. However: Discovery ≠ Multi-node validation."

- **ECOS owns:** local discovery; registry discovery; provider discovery; capability discovery; blueprint discovery; extension discovery.
- **HITL-4 owns:** validation that those mechanisms operate correctly across distributed / multi-node environments.
- Summary ruling: "Discovery = ECOS. Distributed discovery validation = HITL-4."

### Q6 — Ecosystem Substrate Ownership — **Confirmed**

**ECOS-owned:** registries · provider integrations · capability catalogues · blueprint ecosystems · template ecosystems · persistence connectors · database integrations · memory stores as provider surfaces · operational ecosystem surfaces · cloud integrations · discovery systems.

**Not ECOS-owned:** governance maturity · release qualification · human usability · DX tooling · core cognition-engine memory integration.

> "Important distinction: Memory store = ECOS. Memory reasoning integration = not ECOS. That remains future/core capability territory."

### Q7 — Governance Separation — **Confirmed**

ECOS = Ecosystem Capability · HITL-4 = Ecosystem Validation · GOV = Governance Maturation · DX = Human Usability & Adoption · RC = Release Qualification.

> "I would actually update my own mental model now to include HITL-4 explicitly because AD-1 retained it."

### Q8 — Inheritance — **Confirmed**

The inheritance catalogue in `programme-inputs.md` is correctly separated between inherited capability / governance / debt / constraints / pauses and new ECOS scope.

> "I would not move any inherited item into programme objectives unless explicit charter wording requires it. Particularly: D1 is inherited debt. It is not the programme mission."

### Q9 — Successor Expectation — **Confirmed**

Recorded expectation: **ECOS → HITL-4 → GOV → RC**, with DX remaining a recognised future programme candidate rather than a formally sequenced programme today.

> "Charter wording should reflect the recorded authority position, not the superseded working model."

### Q10 — Entry-Debt Consolidation — **Confirmed**

> "Execute AD-3 exactly as recorded. Create programme-debt-register.md during programme-open as ECOS's first operational artefact. Source from: SUCCESSOR_INPUTS.md, HITL-3 determination Part 7, readiness gap register. No redirection."

Executed: `programme-debt-register.md` created (Phase 8).

### Q11 — Tranche Topology — **Confirmed as starting topology**

Adopted: ECOS-A, ECOS-B, ECOS-C, ECOS-D, ECOS-E, ECOS-F, ECOS-G, ECOS-H, ECOS-I as the initial programme map.

> "Recorded starting topology, not frozen topology. The charter may amend tranche structure later if execution evidence demands it."

### Authority Summary — Approved Posture

Identity `ECOS-ecosystem-expansion` · purpose: operational ecosystem expansion · registry strategy: unify first, extend second · discovery: ECOS owns discovery, HITL-4 owns distributed validation · substrate ownership: registries, providers, discovery, persistence, memory stores, blueprints, cloud integration · governance separation: ECOS → HITL-4 → GOV → RC · inheritance model: confirmed · debt register: created during programme-open · tranche topology: ECOS-A…I adopted as starting frame.

## 5. Authority Decisions Exercised

| Act | Disposition | Consumed in |
|---|---|---|
| **AD-1** — post-ECOS lineage retained (ECOS → HITL-4 → GOV → RC; DX recognised candidate, placement unresolved; HITL-4 status contingent on post-DX testing; CR-1 resolved) | Recorded 2026-10-15; carried unchanged | Charter §7, §11 · map §6 · completion model evaluation note |
| **AD-2** — identity fixed `ECOS-ecosystem-expansion`; DRAFT charter approved as programme-open raw material only | Consumed: charter generated from raw material + interview authority; raw material never treated as commitment | Charter header, §1 · completion model · report §1 |
| **AD-3** — entry-debt register consolidated at programme-open as ECOS's first operational artefact | **Executed** — `programme-debt-register.md` created (sourced per the recorded direction; no redirection) | Register (whole artefact) · charter §9 |
| **AD-4** — standing pauses carried unchanged ("ECOS should begin under the exact governance posture inherited from HITL-3") | Honoured — no pause lifted, narrowed, or reclassified by any artefact in this run | Register §C · charter §8, §12 · tranche map governance-posture note |
| **AD-5** — readiness determination accepted (CONDITIONALLY_READY 75 MEDIUM = determination of record) | Entry posture; not re-litigated | Report §2 · charter header |
| **Interview Q1–Q11** — identity, purpose, outcomes, registry, discovery, substrate, governance separation, inheritance, successor, debt timing, topology | Recorded 2026-10-15; nothing silently assumed | Charter §1–§12 · completion model · map · report §4 |

## 6. Roadmap Divergences Surfaced

The project roadmap (`.fugue/project-roadmap.md`) was consumed as positioning-derived context only (Project Artefact — non-binding; Programme Records > Project Artefacts). Divergences examined and surfaced:

1. **CR-1 — post-ECOS lineage.** Surfaced and resolved at the readiness stage by **AD-1**; the roadmap was updated at that time via `ROADMAP_ADDENDUM_CR1_RESOLUTION.md` (2026-10-15). No action in this run; the divergence is closed, not re-opened.
2. **Roadmap §7.2 four-programme working model (ECOS → GOV → DX → RC).** Stands superseded as a *sequence ruling* by AD-1 and the interview (Q7, Q9); it survives in the roadmap only as a positioning hypothesis. Surfaced; **not mutated** — the recorded lineage ECOS → HITL-4 → GOV → RC is authoritative in the programme records, and this run performed no roadmap amendment.
3. **Roadmap §8/U11 — placeholder directory.** `.fugue/history/ECOS-ecosystem-expansion/` pre-existed with only `.gitkeep` (September 2026 scaffolding era; creation date Unknown). Surfaced as an uncertainty (§10 UNK-3); `.gitkeep` retained; no conflict with generated records.
4. **Roadmap §11 A5 — suite-green early concern.** Positioning-consistent with determination §B.4 and register §A5; no divergence.

**No new divergences** were discovered during this programme-open. No divergence was resolved automatically; none required resolution by this run.

## 7. Completion Model Summary

Full detail: `programme-completion-model.md` (Programme Record). Summary:

- **Objective (verbatim, Q2):** transform Chorais from a validated governed capability foundation into a coherent **operational ecosystem** so that governed cluster capabilities become **consumable, distributable, and operationally usable**.
- **Outcomes O1–O9:** one semantic model (ECOS-A) · one lowering pipeline (ECOS-B) · one deterministic registry hub (ECOS-C) · one ratified plugin architecture, first pass (ECOS-D) · providers across four domain groups (ECOS-E…H) · second-pass frozen plugin surface (ECOS-I) · entry debt consumed (cross-tranche) · **unified ecosystem discovery model** (authority addition, Q3; anchored in ECOS-C) · capability negotiation hooks for HITL-4 (ECOS-E…H closure criteria).
- **Acceptance criteria AC1–AC7:** capability demonstrated · debt dispositioned (zero silent rows) · governance integrated · registry posture verified (unify-first; RegistryHub definitive local entrypoint) · discovery unified across the six ECOS-owned surfaces · readiness evaluated at the boundary · honest boundaries maintained (truth-scale triage).
- **Completion conditions CC1–CC8:** all **UNSATISFIED** at programme opening (2026-10-15). Nothing was upgraded. The post-ECOS lineage question does not affect CC1–CC8 evaluability.
- **ECOS identity / mission / boundaries:** identity and mission as §4 Q1/Q2; boundaries as charter §4 (ECOS-owned), §4.1 (not ECOS-owned), §12 (non-goals).

## 8. Generated Artefacts

**Programme Records** — `.fugue/history/ECOS-ecosystem-expansion/`:

1. `programme-charter.md` — Phase 8 (authority basis, purpose, outcomes, scope, registry/discovery strategy, governance separation, inheritance, topology, successor direction, non-goals, approval record)
2. `programme-completion-model.md` — Phase 8 (objective, O1–O9, AC1–AC7, CC1–CC8 all UNSATISFIED)
3. `programme-debt-register.md` — Phase 8, created per AD-3 as **ECOS's first operational artefact** (§A ECOS-owned rows A1–A5; §B visible-with-destinations B1–B16; §C constraints in force; §D resolved at entry)
4. `programme-map.md` — Phase 8 (identity, mission, ECOS-A…I topology, dependency diagram, governance separation, operational pointers)
5. `.gitkeep` — pre-existing scaffolding, retained unchanged

**Working state** — `.fugue/state/ecos/` (ECOS programme state domain; relocated 2026-11-04 under ADR-GOV-CLARIFICATION-01):

6. `programme-inputs.md` — Phase 3 discovery artefact (pre-existing from this run)
7. `tranche-map.md` — Phase 9, **replaced**: HITL-3 map superseded after lossless preservation at `.fugue/history/HITL-3/programme-state/tranche-map.md`; all ECOS tranches NOT OPENED
8. `programme-open-report.md` — Phase 10 (this artefact)

## 9. Confidence Assessment

**Overall: HIGH (88)** — unchanged from the discovery artefact's evidence-derived score; generation neither added nor removed evidence.

**Basis:**

- Every inherited item cites explicit, mutually consistent authority/closure/readiness records; the four readiness artefacts and three programme-history records agree with the routing table and the DRAFT charter (programme-inputs.md §6).
- The interview was **complete** — all eleven questions answered by the authority; no open questions remained; Phase 7 confirmation was received through the interview's explicit "Authority Summary — Approved posture".
- Generated artefacts were cross-checked during generation: charter ↔ completion model ↔ debt register ↔ programme map ↔ tranche map ↔ this report agree on identity, purpose wording, outcome loci, topology, AD-1…AD-5 consumption, and boundary statements.

**Deductions (why not higher):**

- Placeholder-directory creation date Unknown (roadmap §8/U11).
- A small number of posture-unknowns remain open **by design**, each with a recorded disposition path (determination Part 7).
- One recorded programme-level UNKNOWN (grammar-gate re-closure declaration) is unresolved by design as governance-maintenance visibility.

## 10. Uncertainties & Open Items

| # | Uncertainty | Disposition path |
|---|---|---|
| UNK-1 | Grammar-gate re-closure declaration — standing programme-level UNKNOWN | Governance-maintenance visibility (register §B4); not tranche scope |
| UNK-2 | Posture-unknowns with recorded disposition paths: 001 semver-resolver integration; D-9…D-13 contents; D+1 replay-surface coverage; xm8 manifest owning authority UNKNOWN by recorded design | Recorded disposition paths (determination Part 7; register §B15) — noted, never invented |
| UNK-3 | Placeholder directory creation date Unknown (roadmap §8/U11) | Recorded; no governance consequence |
| UNK-4 | HITL-4 programme status contingent on post-DX testing (AD-1) | Does not affect ECOS completion evaluability (completion-model evaluation note) |
| UNK-5 | ECOS-E…H sequence-vs-parallel choice | Deferred to execution; parallel only where write-surfaces are disjoint (map §5) |
| UNK-6 | Debt-register §A1 disposition and §A2 boundary decision | Open **by design** until the earliest ECOS charter evaluation (register disposition rule; never silently carried) |

## 11. Compliance Statement

- Governance Core v1.1 and the `programme-open` skill were followed: Phases 1–11 executed in order, none skipped; no implementation authorised; no tranche opened; no reconciliation, ratification, closure, or determination performed.
- **Project Artefacts are non-binding:** the roadmap was consumed as positioning only; **no roadmap amendment** was performed by this run (CR-1 was already resolved at the readiness stage via AD-1 + `ROADMAP_ADDENDUM_CR1_RESOLUTION.md`). Programme Records take precedence everywhere they diverge from positioning.
- **Reality Over Intent:** every claim in the generated artefacts cites path + locator; inherited honest capability boundaries (E9) were carried **un-upgraded**; the 75-MEDIUM readiness classification was consumed as the determination of record without re-grading.
- **Pauses:** ADR-RX-01 remains in force; P-S1/P-S2 remain expired; no pause was lifted, narrowed, or reclassified (AD-4). Any future lift is its own separate recorded authority decision.
- **Debt discipline:** no register §A row was dispositioned beyond §A4 (the AD-3 consolidation act itself); A1 remains OPEN for the first ECOS charter evaluation.
- **No silent assumptions:** all authority positions in §4–§5 are recorded responses; where the roadmap diverged from programme records, the divergence was surfaced (§6), never auto-resolved.

---

*End of programme-open report. Working state; programme records in `.fugue/history/ECOS-ecosystem-expansion/` are the authoritative artefacts. Next lifecycle stage: `fugue-startup`, then the first ECOS tranche-open.*