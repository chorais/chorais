# ADR-SKILLS Programme Charter

## ADR Capability Suite Design and Implementation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-SKILLS |
| Document Type | Programme Charter |
| Stage | Programme Open — COMPLETE |
| Classification | Programme Record |
| Discipline | Governance |
| Date | 2026-11-04 |
| Opening Authority | ADR-SKILLS-01 commission (Status: Authorised) + authority Reading-1 directive (2026-11-04) |

---

# 1. Programme Identity and Recorded Interpretation

| Field | Value |
|---|---|
| Programme | ADR-SKILLS |
| Name | ADR Capability Suite Design and Implementation |
| Type | Capability Creation Programme |
| Status | OPEN |
| Working-State Domain | `.fugue/state/adr-skills/` (exclusive — IC-1) |
| Historical Record | `.fugue/history/governance/ADR-SKILLS/` |
| Execution Model | Tranche-based; expected topology AS-T1, AS-T2 (programme map; expectation, not binding plan) |

**Recorded interpretation (authority-directed):** the commission header field `Programme: ADR-GOV` is **lineage and authority provenance, not programme ownership**. ADR-SKILLS is a new standalone programme, separate from ADR-GOV — not a sub-programme and not a tranche of ADR-GOV (IC-3). ADR-GOV remains OPEN · DORMANT; no PROGRAMME-RESTART-01 is issued; no ADR-GOV-T5 is opened (IC-2). Interpretation per the authority's Reading-1 directive, recorded under the FM-M5 programme-open precedent.

# 2. Foundational Principle

**The ADR itself is the primary artefact.**

Governance exists to support the quality and lifecycle of the ADR. Governance is not the goal.

Architectural quality is the highest-order concern: **before an ADR becomes governed, it must first be architecturally sound.** The suite must produce strong, defensible, evidence-based, architecturally sound, industry-standard ADRs even when Fugue-specific governance workflows are not used, and a generated ADR must remain valid as an ADR if removed entirely from Fugue (Q-10 — the highest-order validation rule).

# 3. Programme Purpose

ADR-GOV established a governance corpus; FM-M5 established, applied and validated the lifecycle environment (dormancy, restartability, discovery, registry, queryability) within which Architectural Decision Records may exist and evolve. But ADR governance's primary objective is not lifecycle machinery — it is the creation of high-quality ADRs.

ADR-SKILLS exists to close that gap: create a complete ADR capability suite that can discover ADR context, analyse evidence, draft, quality-assure, determine readiness for, and manage the lifecycle of Architectural Decision Records — integrating with ADR-GOV governance without recreating or modifying it.

# 4. Required Capabilities

The suite comprises eight capabilities:

| Capability | Purpose | Output |
|---|---|---|
| ADR-DISCOVER | Discover existing ADRs, related/superseded ADRs, deferred territory, concerns, questions, governance dependencies | ADR Context Package |
| ADR-ANALYSE | Evaluate evidence, alternatives, trade-offs, consequences, architectural and governance impacts | Architecture Analysis Package |
| ADR-DRAFT | Generate ADR documents (creation, revision, refinement, re-drafting) | ADR documents — minimum structure: Title, Status, Context, Problem Statement, Decision Drivers, Options Considered, Decision, Consequences, Risks, Alternatives Rejected, Follow-On Considerations |
| ADR-QUALITY | Assess ADR quality (mandatory — the suite never assumes generated ADRs are correct) | Quality review per Q-01…Q-10 |
| ADR-DECOR | Evaluate ADRs from a strategic architectural perspective (Design, Extensions, Constraints, Opportunities, Risks); supplements, never replaces, standard ADR evaluation; the ADR remains valid without DECOR | DECOR assessment per Q-11 |
| ADR-DETERMINE | Assess ADR readiness; recommend approval / rejection / additional evidence / further analysis — **advisory only** | Readiness Determination |
| ADR-LIFECYCLE | Manage ADR progression: Draft → Candidate → Under Review → Accepted / Rejected / Deferred / Superseded / Dormant | ADR lifecycle management |
| ADR-GOVERNANCE | Integrate with ADR-GOV (questions, concerns, determinations, carry-forwards, governance corpus) — **consumes governance, does not create governance models** | Governance integration |

# 5. ADR Quality Framework

Every ADR must be assessed against Q-01…Q-10 (Problem Clarity; Context Sufficiency; Alternatives Assessment; Decision Justification; Consequence Awareness — purely positive ADRs flagged; Architectural Soundness; Evidence Quality with classification Observed/Measured/Referenced/Assumed/Speculative; Future Maintainability; ADR Traceability; **Governance Independence** — "if all Fugue artefacts disappeared tomorrow, would this still be a good ADR?" — highest-order rule).

Every review outputs: ADR Strength Score; Architectural Soundness Assessment; Evidence Sufficiency Assessment; Risk Coverage Assessment; Missing Alternatives Assessment; Governance Independence Assessment; and one determination band — PASS / PASS WITH CONCERNS / REQUIRES REVISION / UNSUITABLE.

Q-11 (Strategic Architectural Assessment, implemented via ADR-DECOR) adds: Architecture Alignment Score; Strategic Risk Profile; Future Opportunity Profile; Architectural Debt Exposure; band PASS / PASS WITH RISKS / CONCERNS IDENTIFIED / STRATEGIC REVIEW REQUIRED.

# 6. Deliverables

| ID | Deliverable |
|---|---|
| ADR-SKILLS-D1 | ADR Skill Architecture |
| ADR-SKILLS-D2 | ADR Capability Specification (for all eight capabilities) |
| ADR-SKILLS-D3 | ADR Quality and DECOR Methodology (implementing Q-01…Q-10) |
| ADR-SKILLS-D3A | DECOR Evaluation Framework (aligned to Q-11: Design, Extensions, Constraints, Opportunities, Risks; assessment logic; scoring model; output model) |
| ADR-SKILLS-D4 | File and Skill Mapping (repository integration) |
| ADR-SKILLS-D5 | Implementation Plan |

# 7. Constraints

The binding constraints IC-1…IC-7 recorded at the Programme Inputs Report §3 apply in full to all ADR-SKILLS activity:

- IC-1 — exclusive working-state domain `.fugue/state/adr-skills/`
- IC-2 — ADR-GOV consumed as dependency only; OPEN · DORMANT; never transitioned or mutated; no PROGRAMME-RESTART-01; no ADR-GOV-T5
- IC-3 — separate from ADR-GOV; not a sub-programme or tranche
- IC-4 — no new governance frameworks; no modification of ADR-GOV or FM-M5; no portfolio/organisational governance, ownership or funding models
- IC-5 — accepted governance consumed by reference, never re-adjudicated
- IC-6 — project-local skills only; global promotion is a separate authority act
- IC-7 — protected areas respected (`archive/`; `docs/adr/`, `docs/design/`, `docs/architecture/` approval-required)

# 8. Success Criteria

SC-01 Skills can generate ADRs.
SC-02 Skills can critique ADRs.
SC-03 Skills can identify weak ADRs.
SC-04 Skills can recommend revisions.
SC-05 Skills can integrate with ADR-GOV.
SC-06 Skills remain capable of producing industry-standard ADRs independent of Fugue governance.
SC-07 ADR quality is treated as more important than process compliance.

# 9. Explicit Non-Goals

Do not: invent new governance frameworks; modify ADR-GOV; modify FM-M5; create portfolio governance; create organisational governance; create ownership models; create funding models.

The purpose is better ADRs, better ADR evaluation, better ADR quality — not additional governance.

# 10. Successor Direction

The expected successor of programme completion is **operational deployment**: the skill suite becomes standing project-local capability, consumed by future programmes and repository ADR practice. Global skill promotion remains a separate authority decision (IC-6). No successor programme is required by this charter; ADR-LIFECYCLE's ADR-dormancy behaviour consumes the FM-M5 capability rather than extending it.

---

End of ADR-SKILLS Programme Charter