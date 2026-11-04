# Programme Inputs — ECOS-ecosystem-expansion

> **Relocation note (2026-11-04):** Relocated from `.fugue/state/programme-inputs.md`
> to `.fugue/state/ecos/programme-inputs.md` under ADR-GOV-CLARIFICATION-01
> (Programme State Domain Normalisation). Content unchanged except locators
> updated to the new programme state domain. Map:
> `.fugue/history/governance/ADR-GOV-CLARIFICATION-01-programme-state-domain-normalisation.md`.

**Date:** 2026-10-15
**Skill:** `programme-open` (current version) — Phase 3 discovery artefact
**Governance:** bound by Fugue Governance Core v1.1 (Programme Records > Project Artefacts; Reality Over Intent)
**Standing:** Working-state discovery artefact. Every item below is inherited context discovered from recorded evidence, with source, rationale, and citation. **No disposition is applied by this document.** Dispositions occur at charter/completion-model definition (Phases 5–8) under authority confirmation.

---

## Discovery Method

Phases 1–2 of `programme-open` executed against:

- Governance Core (`.agents/skills/fugue-governance/SKILL.md`, v1.1) — read before execution.
- Repository context: `.fugue/codebase-guide.md`, `.fugue/repository-map.md`, `.fugue/fugue-config.yaml` (history root resolves to `.fugue/history/`, canonical tier).
- Readiness-stage evidence (authoritative entry context): `.fugue/state/ecos-readiness/` — all four artefacts.
- HITL-3 programme records: `.fugue/history/HITL-3/programme-history/` (closure record, completion authority record, completion determination), `.fugue/history/HITL-3/completion-authority-record.md` (programme-root original), `.fugue/history/HITL-3/Batch-P/SUCCESSOR_INPUTS.md`, `.fugue/history/HITL-3/Batch-P/SUCCESSOR_TRANCHE_CHARTER.md` (DRAFT).
- Inter-tranche state: `.fugue/state/prior-tranche.md`, `.fugue/state/tranche-map.md` (all tranches CLOSED), `.fugue/state/fm-29-validation/` (rehearsal workspace — superseded for readiness by the 2026-10-15 determination, retained as cited decision-support material).
- Project Artefact (positioning only, non-authoritative): `.fugue/project-roadmap.md`.
- Recorded ECOS tranche frame: `.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` §4 (programme record, higher standing than the roadmap).
- Substrate evidence: `docs/adr/` (registry family 0001–0052; ecosystem content 0064–0072), `ecosystem/` supporting root, `governance/`.

**Path mapping note:** several source records cite pre-migration `conversation_history/<X>` paths. Per Governance Core §7 (2026-10-13 relocation), the mapping is `conversation_history/<X>` = `.fugue/history/<X>`. Citations below use current paths.

**Pre-existing directory observation:** `.fugue/history/ECOS-ecosystem-expansion/` already exists containing only `.gitkeep` — recorded in the roadmap (§8, U11) as organisational scaffolding from the September 2026 record-reorganisation era (creation date Unknown). No programme record content exists in it; no overwrite conflict. Programme-open artefacts will be created inside it.

---

## 1. Inherited Debt (routed to this programme)

| # | Item | Source | Rationale | Evidence |
|---|---|---|---|---|
| D1 | **CLI Mode B transport wiring + operator-facing installed-CLI provider invocation** — the recorded first ECOS entry-debt candidate and the most-deferred item in HITL-3 (three deferrals, terminal-routed at Batch P) | Recorded destination: ECOS entry-debt register (`SUCCESSOR_INPUTS.md` §2 row 3, §3; addendum §8 row 4; P-R4 D2; determination Part 7; DRAFT charter §4 items 1–2, §8 S1–S2) | The exact gap between "installed deterministic reachability evidenced" and "operator-invocable provider execution evidenced" — determination §B.3 names it ECOS's likely first user-visible goal. Any work touches a certified surface and requires its own recorded authority event (D6-G posture); the deterministic path must remain byte-identical in transport's absence (D2 precedent) | `.fugue/history/HITL-3/Batch-P/SUCCESSOR_INPUTS.md` §2 row 3, §3; `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` §B.3 (L519); `SUCCESSOR_TRANCHE_CHARTER.md` §2–§4, §8 |
| D2 | **ECOS entry-debt register consolidation itself** — condition C4 of the readiness stage | `ECOS_READINESS_DETERMINATION.md` Phase 4 (T2 UNSATISFIED), Phase 5 G2; `completion-authority-record.md` §9 | The register exists only as routing rows across Batch P closure records; no standalone artefact. "Catalogued in one place is stronger than catalogued in several" (§B.2) | `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` §B.2 (L518), Part 7 Unknown table (L431) |
| D3 | **R2 residual class** — two Batch-M legacy test timeouts (M5S4A ×2) | Ratified as recorded drift; owner: **Batch-M legacy deferred items** (`SUCCESSOR_INPUTS.md` §2 row 4; reconciliation B2) | Inherited with 18,929 collected tests; a successor should want the taxonomy-back-to-zero ritual (K→L pattern) available early, not late (§B.4). Owner-recorded; ECOS carriage only under that owner's direction | `SUCCESSOR_INPUTS.md` §2 row 4, §4.2 item 7; `ECOS_READINESS_DETERMINATION.md` G5, R2 risk |
| D4 | **R3 residual class** — `tests/verification/test_fastlane_cli.py` intermittent failure | Ratified as recorded drift; owner: **verification-suite owning authority** (`SUCCESSOR_INPUTS.md` §2 row 5; reconciliation B3) | Same suite-green posture as D3; carriage only under that owner's direction | `SUCCESSOR_INPUTS.md` §2 row 5, §4.2 item 8 |

Debt ledger context at inheritance (frozen at HITL-3 close, unchanged by this run): 14 resolved · 12 routed (0 UNKNOWN destinations) · 1 deferred (D1) · 4 paused constraints-in-force · 11 abandoned · 5 posture-unknown each with a recorded disposition path — `programme-closure-record.md` §6; `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` Part 7.

---

## 2. Inherited Constraints

| # | Constraint | Source | Evidence |
|---|---|---|---|
| C1 | **ADR-RX-01 standing pause** — "no ADR-RX-01 implementation" | In force since Batch-M §39; explicitly not lifted through N/O/P/closure; carried into ECOS unchanged by AD-4 | `SUCCESSOR_INPUTS.md` §5 item 1; `ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` AD-4 |
| C2 | **Post-closure cluster execution/activation/unfencing require separate recorded authority** — P-S1/P-S2 expired with Batch P closure (2026-10-13); no renewal implied | `SUCCESSOR_INPUTS.md` §5 item 2; `completion-authority-record.md` §9(d); AD-4 carries unchanged | `ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` AD-4 |
| C3 | **xm8 provenance freeze discipline** — frozen digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`; any change to a pinned file breaks pins loudly and requires an authority-owned re-freeze (epochs unchanged; membership never expanded) | `SUCCESSOR_INPUTS.md` §4.2 item 12, §7 item 7; P7 freeze record | `SUCCESSOR_TRANCHE_CHARTER.md` §6 (xm8 row), risk PR3 |
| C4 | **HITL-3 reference corpus** — five fixtures standing as a parse/IR regression sentinel (P-R9); any grammar/parser work that breaks them breaks a standing accepted regression corpus — a loud, intended signal requiring authority disposition; grammar changes are separate authority events | `SUCCESSOR_INPUTS.md` §7 item 8; DRAFT charter §5 (grammar non-goal) | `SUCCESSOR_TRANCHE_CHARTER.md` §5 |
| C5 | **O-R10 consensus-before-arbitration ordering** — binding on any arbitration work, including CS5 items if ever contemplated | `SUCCESSOR_INPUTS.md` §5 item 4 | `prior-tranche.md` §Standing Pauses |
| C6 | **Artifact-set-wide SHA pinning owned by RC** — delegated debt, not ECOS scope | `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` Part 7 (deferred/paused); addendum §5 condition 3, §8 row 2 | `.fugue/project-roadmap.md` §9 RC row |
| C7 | **Certified-surface authority requirement** — any provider-path / transport / ChorusExecutor-surface work requires its own recorded authority event (D6-G posture); CLI Mode B authority never granted | `SUCCESSOR_TRANCHE_CHARTER.md` §6 (authority requirements table); P-R4 D2 | `SUCCESSOR_INPUTS.md` §4.2 item 5 |
| C8 | **Deterministic-path byte-identity expectation** — the deterministic path must remain byte-identical in transport's absence (D2 precedent) for any transport wiring | D2 pinned through P1–P5 | `SUCCESSOR_TRANCHE_CHARTER.md` §3, risk PR2 |
| C9 | **Federated-platform shape** — six peer implementation roots; no single authoritative implementation directory; frozen API surface; cross-subsystem changes respect per-subsystem contract tests | `.fugue/codebase-guide.md` §Repository Overview, §Implementation Locations | `.fugue/fugue-config.yaml` `locations.implementation` |
| C10 | **Governance lifecycle rules** — protected areas (`archive/` always; `.fugue/history/` normally with open-tranche exception; `docs/architecture/`, `docs/design/`, `docs/adr/` approval-required); tranche-scoped records; standing pauses remain in force unless lifted by recorded authority | `.fugue/fugue-config.yaml` `protected`; `.fugue/codebase-guide.md` §Protected Areas | Governance Core §9–§10 |
| C11 | **Scope exclusions inherited from recorded positioning (each amendable at charter):** ECOS does not own governance completion (GOV), developer tooling/adoption UX (DX), release qualification/freezing (RC), multi-node networked execution validation (recorded HITL-4 scope — AD-1: no re-homing required at this time), or Fugue methodology evolution (FM queue → baseline review) | `.fugue/project-roadmap.md` §9 ECOS row (positioning-derived); AD-1 | `ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` AD-1 |

---

## 3. Inherited Pauses (constraints in force, unchanged by AD-4)

| # | Pause/Expired Grant | State at ECOS entry | Evidence |
|---|---|---|---|
| P1 | **ADR-RX-01 implementation** | Standing pause IN FORCE since Batch-M §39; carried into ECOS unchanged; any lift is its own separate recorded authority decision | `SUCCESSOR_INPUTS.md` §5 item 1; `prior-tranche.md` §Standing Pauses; AD-4 |
| P2 | **Cluster execution/activation + unfencing authority** | EXPIRED with Batch P closure; post-closure exercise requires separate recorded authority — an authority question, not a capability question (the provider-backed governed route remains in the shipped engine) | `SUCCESSOR_INPUTS.md` §5 item 2; `prior-tranche.md`; AD-4 |
| P3 | **P-R2 docstring first-contact grant** | EXPIRED with Batch P, unexercised; stale-docstring finding (`cognition/governance/arbiter.py`; `cognition/cluster/model.py`) remains a recorded finding for its owning authority | `SUCCESSOR_INPUTS.md` §5 item 3, §4.2 item 9 |
| P4 | **O-R10 consensus-before-arbitration** | Binding constraint, not a pause in the lift sense — carried | `SUCCESSOR_INPUTS.md` §5 item 4 |

No artefact in this run lifts, narrows, or reclassifies any pause (Governance Core §9; AD-4 decision: "ECOS should begin under the exact governance posture inherited from HITL-3").

---

## 4. Inherited Expectations (forward-looking obligations)

| # | Expectation | Source | Evidence |
|---|---|---|---|
| E1 | **ECOS is the authorised successor destination — and nothing more.** Opening, charter approval, identity, and tranche naming were separate future authority acts; identity is now fixed by AD-2; charter generation + approval occur through this programme-open | `completion-authority-record.md` §10; `programme-closure-record.md` §7; AD-2 | `ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` AD-2 |
| E2 | **P-R15 post-closure sequence** — Completion Determination (exercised 2026-10-14) → ECOS Readiness Determination (exercised 2026-10-15, AD-5) → charter approval via programme-open → tranche-open. This run is the charter-approval stage | `SUCCESSOR_INPUTS.md` §2 row 1; `completion-authority-record.md` §9(c); AD-2/AD-5 | `ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` §Next Stage |
| E3 | **Post-ECOS lineage retained: ECOS → HITL-4 → GOV → RC** (AD-1). ECOS outputs feed HITL-4 validation — capability-negotiation hooks registered for HITL-4 validation are an ECOS-E…H closure criterion in the recorded frame; HITL-4's programme status is contingent on post-DX testing; no re-homing required at this time | `.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` §4.5, §8.1; AD-1 | `ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` AD-1 |
| E4 | **Entry-debt register becomes ECOS's first operational artefact**, consolidated at programme-open (AD-3), sourced from `SUCCESSOR_INPUTS.md` §2–§4 and determination Part 7 | AD-3 | `ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` AD-3, §Next Stage item 5 |
| E5 | **Suite-green as an early ECOS concern** — R2/R3 ratified drift with recorded owners; 18,929 collected tests inherited; the taxonomy-back-to-zero ritual should be available early (determination §B.4; roadmap §11 A5 — positioning-consistent) | `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` §B.4 (L520); `ECOS_READINESS_DETERMINATION.md` G5 | `SUCCESSOR_INPUTS.md` §2 rows 4–5 |
| E6 | **FM queue → next baseline review** (18 deferred items + 2 open methodology questions; FM-29 layer record PROPOSED/PENDING VALIDATION/Approved NO) — not ECOS work | `ECOS_READINESS_DETERMINATION.md` G8 | `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` Part 7 |
| E7 | **Recorded future-authority items with existing destinations (not ECOS work unless re-routed by authority):** CS5 underlying decisions (consensus/response-contract placement; route-level dissent-sourcing mandate) → Batch-O destinations; runtime posture forks ×3 → post-closure tech-lead decisions; Sutarti internals assessment → future-activation territory; foundations promotion into `docs/design/` → separate-authority activity; memory-output integration → future work (inherited non-goal); renderer retirement / stub consolidation / client-family consolidation (CR-12/CR-13/CR-06) → tech-lead streams; census observations → retained findings; V-3 defect + grammar-gate re-closure UNKNOWN → governance maintenance; promotion application of baseline-review findings → separate authority review; xm8 manifest owning authority — UNKNOWN by recorded design | `SUCCESSOR_INPUTS.md` §2, §4.1, §6 | `prior-tranche.md` §Deferred Items |
| E8 | **P-S4–P-S8 standing-rule re-adoption mechanism** — the five Batch-P disciplines carry to the next opening via the recorded charter-evaluation re-adoption mechanism | `SUCCESSOR_INPUTS.md` §2 row 11, §4.3 item 13 | `SUCCESSOR_TRANCHE_CHARTER.md` §6 (last row) |
| E9 | **Capability floor inherited** (ratified P-R10, ratified P-R14): governed cluster cognition executes end-to-end — deterministic and, on the provider route, LLM-executing — within the ONE authoritative pipeline; per-run evidence persisted and trace-hash-retrievable; installed-surface deterministic reachability; provenance frozen. Honest boundaries never upgraded: installed-CLI provider invocation NOT evidenced; provider validation bounded to recorded target (DP-7); suite not green; CS5 Closed Not Exercised; multi-node networked distributed execution unproven; claim triage 11 Reasonable / 5 Premature / 6 False | `prior-tranche.md` §Capability Summary; `SUCCESSOR_INPUTS.md` §4 preamble, §7 item 6 | `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` Part 6 (L318–346) |
| E10 | **Governance corpus inherited:** verbatim authority capture (A1/A2/A3); ratified tranche records with reconciliation/closure; standing-pause discipline; routing with 0 UNKNOWN destinations; user-run full-suite protocol; late-stage provenance freeze as default pattern; Batch-J contract/compliance-matrix and Batch-K provenance/enforcement patterns as substrate GOV later generalises | `.fugue/project-roadmap.md` §5 (positioning), §9 GOV row; determination Part 3 | `programme-closure-record.md` §1 |

---

## 5. Inherited Successor Inputs (material handed forward)

| # | Instrument | Standing | Location |
|---|---|---|---|
| S1 | **`SUCCESSOR_INPUTS.md`** (Batch P) — 12 routing rows (0 UNKNOWN), 1 deferred item, 14 capability boundaries in three groups, standing pauses, successor-consumption notes | Programme record, protected post-ratification; consumed without rediscovery | `.fugue/history/HITL-3/Batch-P/SUCCESSOR_INPUTS.md` |
| S2 | **`SUCCESSOR_TRANCHE_CHARTER.md`** — DRAFT successor charter (TIER-1 shape; strategic/capability objectives, proposed scope, non-goals, authority requirements, entry preconditions, candidate work streams S1–S4, success criteria, risks PR1–PR6, DECOR seed, consumption map) | **DRAFT / NOT APPROVED** — approved by AD-2 as **programme-open raw material only**, never as an approved charter; consume as raw material, not commitment (determination §B.5) | `.fugue/history/HITL-3/Batch-P/SUCCESSOR_TRANCHE_CHARTER.md` |
| S3 | **ECOS Readiness evidence set** — determination (CONDITIONALLY_READY 75 MEDIUM, **accepted** AD-5 → determination of record), gap register, authority brief, authority decision record (AD-1…AD-5) | Accepted determination of record + authority decisions; ECOS programme records do not yet exist; consumed without rediscovery | `.fugue/state/ecos/ecos-readiness/` |
| S4 | **HITL-3 programme-history set** — completion determination (COMPLETE WITH ROUTED DEBT, accepted as determination-of-record), completion authority record (AUTHORISED_COMPLETE_WITH_ROUTED_DEBT), programme closure record (PROGRAMME CLOSED 2026-10-14) | Programme records, frozen at close | `.fugue/history/HITL-3/programme-history/`; `.fugue/history/HITL-3/completion-authority-record.md` |
| S5 | **Inter-tranche state** — `prior-tranche.md` (Batch P post-closure reference), `tranche-map.md` (HITL-3 tranches, all CLOSED), FM-29 validation workspace (rehearsal outputs, superseded for readiness, retained as cited material) | Working state | `.fugue/state/ecos/` (relocated 2026-11-04, ADR-GOV-CLARIFICATION-01; FM-29 validation workspace remains at `.fugue/state/fm-29-validation/`) |
| S6 | **Recorded ECOS tranche frame** — ECOS-A…ECOS-I (semantics unification → lowering unification → registry unification → plugin formalisation first pass → provider expansion E–H across four domain groups → second-pass formalisation), with per-tranche scope, dependencies, closure criteria, and dependency diagram; standing note: protocols will evolve during implementation; two-pass formalisation at ECOS-D and ECOS-I | Programme record (higher standing than roadmap positioning); cited by the roadmap as a valid starting frame **amendable at ECOS charter stage** (roadmap §11 A2) | `.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` §4 (L212–298) |
| S7 | **Project roadmap** — Project Vision, Current Strategic Understanding, Programme Sequence, Programme Identities, Programme Boundaries, Strategic Assumptions, Known Uncertainties, Reconciliation Model | **Project Artefact — non-authoritative positioning only** (Governance Core §8); consumed as positioning-derived context; Programme Records take precedence; divergences surfaced, never auto-resolved | `.fugue/project-roadmap.md` |
| S8 | **Architectural substrate** — registry ADR family (0001–0007, 0014–0017, 0019–0021, 0041–0045; federation 0046–0052; discovery security gate 0018), ecosystem-content ADRs (0064 blueprints + 0064 ecosystem-blueprints, 0065 audit, 0066 agent-context bundles, 0067 scena-pattern library, 0068 provider-capability catalogue, 0069 blueprints-publishing, 0071 runtime-contract suite, 0072 agent-bundle publishing), `ecosystem/` supporting root (agent-bundle-publishing, agent-context-bundles, blueprints, provider-capability-catalogue, runtime-contract-suite, scena-pattern-library), `governance/` operating constraints | Priority-1/2 architecture; read-before-implementation convention | `docs/adr/`, `ecosystem/`, `governance/` |

---

## 6. Readiness-Stage Consumption Summary (entry context)

- **Readiness classification of record:** CONDITIONALLY_READY, confidence 75 (MEDIUM) — accepted by AD-5; the readiness stage is exercised.
- **Condition mapping resulting state:** C2 SATISFIED (AD-5) · C3 SUBSTANTIALLY SATISFIED (identity fixed, charter path authorised; formal charter generation + approval pending this programme-open — AD-2) · C4 DISPOSITIONED (consolidation at programme-open — AD-3). C1, C5, C6 previously satisfied.
- **Authority decisions already recorded (2026-10-15):** AD-1 lineage retained (ECOS → HITL-4 → GOV → RC; DX recognised as future candidate; CR-1 resolved) · AD-2 identity fixed `ECOS-ecosystem-expansion`, DRAFT charter approved as raw material · AD-3 register consolidated at programme-open · AD-4 pauses carried unchanged · AD-5 readiness accepted.
- **Divergences surfaced by the readiness stage:** CR-1 (post-ECOS lineage) — RESOLVED by AD-1; roadmap updated via `ROADMAP_ADDENDUM_CR1_RESOLUTION.md` (2026-10-15). No unresolved divergence currently blocks ECOS entry.
- **Capability posture at entry:** capability floor evidenced; no capability blocker; the largest capability gap (D1) is routed by design into this programme's own register as its first work candidate.

**Discovery confidence: HIGH (88).** Basis: every item above cites explicit, mutually consistent authority/closure/readiness records; the four readiness artefacts and three programme-history records agree with the routing table and the DRAFT charter; no contradictions were found among the consumed programme records. Deductions: placeholder-directory creation date Unknown (roadmap U11); a small number of posture-unknowns with recorded disposition paths remain open by design (determination Part 7); one recorded programme-level open note (grammar-gate re-closure UNKNOWN) is unresolved by design as governance-maintenance visibility.

---

## 7. Items Requiring Authority Interaction at Interview (surfaced, not resolved)

Per the programme-open mandate, the following are routed to the Phase 4 interview:

1. **Identity confirmation** — AD-2 has recorded `ECOS-ecosystem-expansion` as fixed; programme-open must still obtain programme approval through the normal process (AD-2's own direction). Confirm / amend / replace.
2. **Registry posture** — whether ECOS establishes new registry systems (inventory, registry, capability catalogues, provider registries, blueprint registries, extension registries) or unifies the existing registry family under the recorded ECOS-C mandate; expected ownership boundaries.
3. **Discovery posture** — how ecosystem discovery should function across local/distributed/multi-node/provider/capability ecosystems; whether discovery is a core ECOS responsibility (note inherited boundary: multi-node networked execution unproven, HITL-4 scope retained by AD-1).
4. **Ecosystem substrate ownership** — memory capabilities, persistence, databases, provider integrations, cloud integrations, distributed discovery, registries, blueprint ecosystems, templates, operational surfaces: which are ECOS-owned vs. excluded (note the memory nuance: memory *stores as provider surfaces* (ECOS-E domain group) vs. *memory-output integration into the cognition engine* (inherited non-goal, E7)).
5. **Governance separation** — test the working hypothesis: ECOS owns ecosystem capability; GOV owns governance maturity; DX owns human usability; RC owns release qualification.
6. **Entry-debt consolidation timing** — AD-3 directs: during programme-open, as ECOS's first operational artefact. Confirm execution of the recorded direction.
7. **Inheritance catalogue** — confirm capabilities/governance/debt/constraints/pauses/boundaries inherited (§1–§5, E9–E10) are correctly distinguished from new ECOS responsibilities.
8. **Successor expectation** — what follows ECOS completion (recorded lineage per AD-1: HITL-4 contingent → GOV → RC).

*End of discovery artefact. No disposition has been applied; every item awaits interview confirmation and charter-stage treatment.*