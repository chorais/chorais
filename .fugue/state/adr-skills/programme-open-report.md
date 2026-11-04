# ADR-SKILLS Programme Open Report

## ADR Capability Suite Design and Implementation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-SKILLS |
| Document Type | Working State — Programme Open Report |
| Stage | Programme Open — COMPLETE |
| Classification | Operational |
| Discipline | Governance |
| Confidence Score | 92 |
| Confidence Level | HIGH |
| Date | 2026-11-04 |

---

# 1. Programme Identity

| Field | Value |
|---------|---------|
| Programme | ADR-SKILLS |
| Name | ADR Capability Suite Design and Implementation |
| Type | Capability Creation Programme |
| Status | OPEN |
| Working-State Domain | `.fugue/state/adr-skills/` (exclusive) |
| Historical Record | `.fugue/history/governance/ADR-SKILLS/` |

# 2. Opening Authority Interpretation

The ADR-SKILLS-01 commission (Type: Capability Creation Programme, **Status: Authorised**) was issued by the programme authority together with an explicit Reading-1 directive. The commission header field `Programme: ADR-GOV` is interpreted — per that directive, not by agent inference — as **lineage and authority provenance, not programme ownership**. ADR-SKILLS is a standalone programme, separate from ADR-GOV, not a sub-programme and not a tranche. ADR-GOV remains OPEN · DORMANT; no PROGRAMME-RESTART-01 is issued; no ADR-GOV-T5 is opened. The interpretation is recorded at Charter §1 and Inputs Report §1 (FM-M5 programme-open precedent: recorded interpretation rather than re-request).

Phase 7 (user confirmation) note: the commission supplied identity, purpose, required capabilities, quality framework, deliverables, success criteria and explicit non-goals verbatim, and the authority's Reading-1 directive responded directly to the routing question raised before opening — the Phase 7 programme-summary confirmation is treated as pre-confirmed by the issuing authority (recorded precedent: FM-M5 programme open §2). No re-request is made; amendments to the summary would proceed through recorded authority.

# 3. Evidence Sources

| Source | Use |
|--------|-----|
| ADR-SKILLS-01 commission (verbatim) | Programme purpose, required capabilities, quality framework Q-01…Q-11, deliverables D1–D5/D3A, success criteria SC-01…SC-07, explicit non-goals |
| Authority Reading-1 directive (2026-11-04) | Standalone-programme interpretation; IC-2/IC-3 constraints; no restart act; no ADR-GOV-T5 |
| `.fugue/state/adr-gov/programme-dormancy.md` | ADR-GOV dormant state, restart conditions R1/R2 (both unsatisfied), preserved populations — consumed as dependency evidence |
| `.fugue/history/governance/ADR-GOV/` (0101–0105 authority acts; T1–T4 records) | Accepted-governance dependency surface — consumed by reference |
| `.fugue/history/governance/FM-M5/programme-history/programme-closure-record.md`; `FM-M5-EVIDENCE-REVIEW-01.md` | FM-M5 capability status (ADOPTED · APPLIED · VALIDATED); UF-1…UF-5 lessons (context only) |
| `.fugue/programmes/INDEX.md` | Registry state; placement precedent; programme conventions (R-1…R-6) |
| `.fugue/fugue-config.yaml` §protected L106–122 | Protected-area constraints (IC-7) |
| Corpus search `ADR-SKILLS` across `.fugue/**/*.md` (2026-11-04) | Zero pre-existing matches — no routing, no inherited debt |
| `.fugue/state/programme-close-report.md` L50; `.fugue/state/prior-tranche.md` §Standing Pauses | Standing pauses (ADR-RX-01; unfencing authority) — recorded, not applicable |

# 4. Inherited Discoveries (Summary)

| Discovery | Result |
|-----------|--------|
| Inherited debt | **None** — exhaustively scanned; no record routes work to ADR-SKILLS |
| Inherited constraints | IC-1 … IC-7 (recorded and dispositioned at Charter §7) |
| Inherited pauses | ADR-RX-01 in force but **not applicable** (no cluster execution); recorded, not lifted |
| Inherited expectations | IE-1…IE-5 (consume-not-recreate governance; FM-M5 capability as environment; ADR-is-primary-artefact; architectural quality highest-order; applied skill discipline binds) |
| Inherited successor inputs | **None routed** — the dependency relationship runs from ADR-SKILLS toward the ADR-GOV corpus and FM-M5 capability |
| Corpus gap | The gap ADR-SKILLS addresses is unoccupied — no prior ADR-capability suite exists in the corpus |

Full detail with citations: `.fugue/state/adr-skills/programme-inputs.md`.

# 5. Interview Summary (Phase 4)

The programme interview was satisfied directly by the commission and the Reading-1 directive, which supplied: identity (ADR-SKILLS; Capability Creation Programme), purpose (close the gap between lifecycle machinery and the primary objective — high-quality ADRs), intended outcomes (an eight-capability suite: DISCOVER, ANALYSE, DRAFT, QUALITY, DECOR, DETERMINE, LIFECYCLE, GOVERNANCE), foundational principle (the ADR is the primary artefact; architectural quality outranks process compliance; governance independence is the highest-order rule), constraints (IC-1…IC-7), successor expectation (operational deployment as project-local capability; global promotion separate), and tranche-shape expectation (design/specification, then implementation). No open interview items remain.

# 6. Completion Model (Summary)

- **Objective:** design, specify and implement the complete ADR skill suite producing industry-standard ADRs independent of Fugue, consuming ADR-GOV governance and FM-M5 lifecycle capability without recreating or modifying either.
- **Outcomes:** PO-1…PO-6 (design/specification: D1, D2, D3, D3A, D4, D5) and PO-7 (implemented suite demonstrating SC-01…SC-07).
- **Completion conditions:** CC-1 … CC-6, all UNSATISFIED at opening (Completion Model §4).
- **Acceptance criteria:** AC-1 … AC-7, including the governance-independence test (AC-4/Q-10) and the consume-not-modify boundary (AC-5).

Full detail: `.fugue/history/governance/ADR-SKILLS/programme-completion-model.md`.

# 7. Generated Artefacts

| Artefact | Location |
|----------|----------|
| Programme Charter | `.fugue/history/governance/ADR-SKILLS/programme-charter.md` |
| Programme Completion Model | `.fugue/history/governance/ADR-SKILLS/programme-completion-model.md` |
| Programme Debt Register | `.fugue/history/governance/ADR-SKILLS/programme-debt-register.md` (empty at opening — substantive finding) |
| Programme Map | `.fugue/history/governance/ADR-SKILLS/programme-map.md` |
| Tranche Map (expectation only) | `.fugue/state/adr-skills/tranche-map.md` |
| Programme Inputs Report | `.fugue/state/adr-skills/programme-inputs.md` |
| Programme Open Report | `.fugue/state/adr-skills/programme-open-report.md` (this document) |

# 8. Boundary Compliance at Opening

ADR-SKILLS created state only within `.fugue/state/adr-skills/` and history only within `.fugue/history/governance/ADR-SKILLS/`. No mutation occurred to `.fugue/state/adr-gov/` (including its dormancy marker), `.fugue/state/` root (ECOS live state), `.fugue/state/fm-m5/` (retired), any ADR-GOV or FM-M5 record, or any protected area. ADR-GOV and FM-M5 were read and cited only. No PROGRAMME-RESTART-01 was issued; no ADR-GOV-T5 was opened; no tranche of any programme was touched. Registry updated by this open (R-2 write point): one new row, OPEN · INTER-TRANCHE.

# 9. Uncertainties

| # | Uncertainty | Treatment |
|---|-------------|-----------|
| U-1 | Tranche topology: whether implementation completes within AS-T1 or requires AS-T2 (D5 is a plan; SC-01…SC-06 require demonstrated capability) | Recorded as topology expectation with explicit conditionality (tranche map §3); resolved by recorded authority at/after AS-T1 — not assumed at opening |
| U-2 | Destination directory for suite-generated ADRs (`docs/adr/` is approval-required; alternative locations possible) | Left open as a D4 (File and Skill Mapping) design question; no assumption made at opening |
| U-3 | Relationship between the new suite's ADR-LIFECYCLE states (Draft…Dormant) and FM-M5's programme-level dormancy | Recorded as a design expectation (consume, not extend — Charter §10); precise alignment is a D2/D3 design question |
| U-4 | Whether any future commission adds, removes or re-scopes capabilities | Topology and capability set may evolve through recorded authority; Charter §4 records the commissioned set as of opening |

# 10. Next Recommended Action

Open the ADR-SKILLS design tranche (expected identifier **AS-T1**) under its own authorised opening commission using `fugue-tranche-open`. This programme-open activity explicitly does not open the tranche and does not authorise work.

---

End of ADR-SKILLS Programme Open Report