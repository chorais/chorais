# FM-M6-CANDIDATE — Future Concern: Project Scope, Themes and Cross-Cutting Artefacts

## Registered Future Concern (per AS-T1-CLOSE-01 §7)

---

# Document Metadata

| Field | Value |
|---------|---------|
| Concern ID | FM-M6-CANDIDATE |
| Status | FUTURE CONCERN — recorded, not scheduled work |
| Origin | ADR-SKILLS AS-T1 |
| Registered By | AS-T1-CLOSE-01 (Tranche Closure Record, Programme Authority, 2026-11-04) — required action "Record within `.fugue/future/` for future pickup" |
| Content Provenance | **Concern summary below is authority-verbatim** (issued with AS-T1-CLOSE-01). Wrapper metadata and this note are executor recording apparatus |
| Source | D4 Repository Assessment; D4 Refinement Assessment (`.fugue/history/governance/ADR-SKILLS/AS-T1/AS-T1-D4-REFINEMENT-01-project-scope-assessment.md`); AS-T1 Reconciliation (`…/AS-T1-RC1-reconciliation-and-closure.md`) |
| Placement Note | Held alongside the ED register (`future-concern-register.md`) as a separate methodology-level concern — it is not an ED evidence-disposition record and does not adopt that register's record contract |
| Record Date | 2026-11-04 |

# Recording Note

No FM-M6 programme or tranche is opened by this record. This is a recorded concern only: not a programme, not a tranche, not scheduled work. Per the concern's own terms: Record. Retain. Do not pursue. Revisit only under the Recommended Future Trigger below.

---

# FM-M6 Future Concern Summary
# Project Scope, Themes and Cross-Cutting Artefacts

Concern ID:
FM-M6-CANDIDATE

Status:
FUTURE CONCERN

Origin:
ADR-SKILLS AS-T1

Source:
D4 Repository Assessment
D4 Refinement Assessment
AS-T1 Reconciliation

## Summary

During completion of ADR-SKILLS AS-T1, analysis of candidate ADR ownership, repository placement, provenance and promotion workflows exposed a recurring architectural pattern not fully represented within the current Fugue model.

The repository appears to operate across multiple implicit scopes:

```
Project
    ↓
Programme
    ↓
Tranche
    ↓
Work Unit
```

Programme and tranche concepts are formalised through existing Fugue governance and lifecycle capabilities.

Project-level concepts exist informally through:

Project Roadmap

Repository Map

Fugue Configuration

Future Register

Project Artefacts

Cross-Programme Registry

but Project Scope itself is not currently a first-class operational model.

No action is required at this time.

## Observed Architectural Gaps

The following gaps were identified during ADR-SKILLS work.

### Project Working Artefacts

Current Fugue distinguishes:

Project Artefacts

Programme State

Programme Records

Architectural Corpus

A potential missing stratum was identified:

Project Working Artefacts

Examples may include:

Candidate ADRs

Cross-cutting Studies

Architecture Investigations

Repository-wide Reviews

Multi-programme Assessments

ADR-SKILLS resolved its immediate requirement through project-owned candidate ADRs without formalising this concept.

### Cross-Cutting Ownership

Certain architectural outputs do not naturally belong to a single:

Programme

Tranche

Work Unit

Examples include:

Cross-programme ADRs

Repository Architecture Decisions

Strategic Architecture Reviews

Project-wide Concerns

Future consideration may determine whether such outputs require explicit project-level ownership models.

### Themes

An adjacent concept emerged during discussion:

Themes

Themes may represent:

Cross-cutting concerns

Architectural priorities

Long-running initiatives

Strategic threads

Repository-wide objectives

that span:

Multiple Programmes

Multiple Tranches

Multiple ADRs

Themes are not currently defined.

No recommendation is made at this stage regarding whether themes should become:

Governance entities

Discovery entities

Planning entities

Purely informational constructs

The concept is recorded for future exploration only.

## Architectural Questions Worth Exploring

Future investigation may consider:

What constitutes Project Scope?

What constitutes Project Ownership?

Are Project Working Artefacts a distinct record class?

How should cross-cutting ADRs be represented?

Should themes exist?

How do themes differ from programmes?

How do themes differ from concerns?

Should architectural provenance operate at project level?

What project-level discovery surfaces are appropriate?

No answers are currently required.

## Explicit Non-Conclusions

ADR-SKILLS did not conclude that:

FM-M6 should be opened.

Project Scope should be formalised.

Themes should be implemented.

Governance should be expanded.

Repository structures should change.

These remain future discussion topics only.

## Current Position

The reconciliation outcome for ADR-SKILLS determined:

AS-T1 may close.

AS-T2 may open.

ECOS work may continue.

No FM-M6 work is required.

Accordingly:

FM-M6 remains a recorded concern.

Not a programme.

Not a tranche.

Not scheduled work.

## Recommended Future Trigger

This concern should only be revisited if future work repeatedly encounters questions involving:

Project-wide ownership

Cross-programme coordination

Cross-cutting ADRs

Themes

Project Working Artefacts

and existing Programme / Tranche structures prove insufficient.

Until then:

Record.

Retain.

Do not pursue.

---

End of FM-M6-CANDIDATE — Future Concern. STATUS = FUTURE CONCERN (recorded; do not pursue)

---

## ADDENDUM 01 — Design-Input Linkage to D-ACT-1 and WR Evidence (additive, 2026-12-15)

**Authority basis:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-4-WORK-STATE-GOVERNANCE-CLARIFICATION-01 §3 and §7 ("FM-M6 SHALL consume the D-ACT-1 execution evidence and WR-D1..D12 assessment as design inputs"; "Link FM-M6 to the completed D-ACT-1 evidence"). Additive note only; the concern's status (FUTURE CONCERN, recorded; do not pursue) is unchanged and FM-M6 remains unimplemented.

**Design inputs consumed by reference (not copied):**

- D-ACT-1 execution evidence: DACT1-D1..D12 in `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-1-HISTORICAL-PRESERVATION-01/` — including the locked source-population manifest, historical-destination authority assessment, preservation execution record, source-to-history reference mapping, retirement eligibility register, and post-execution work inventory.
- WR assessment: WR-D1..D12 in `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01/` — including the W-A..W-I classification model, artefact inventory and digest manifest, ownership matrix, reference-integrity report, and consolidated authority decision register.
- D-ACT-2 assessment deliverables D2-D1..D6 (cross-programme ownership and owner-gated transfer).
- D-ACT-3 retirement verification record (bounded retirement precedent).

**Future-formalisation scope per D-ACT-4 §3:** working-artefact lifecycle; programme and tranche ownership; promotion into authoritative history; historical preservation; reference migration; working-copy retirement; cross-programme transfer; retention and reproducibility; archive protection; authority and approval requirements.

**Interim governance (binding until FM-M6 is separately accepted):** the eight D-ACT-4 §4 interim rules apply — `.fugue/work/` remains the working surface, `.fugue/state/` remains authoritative for active state, `.fugue/history/` remains the historical surface; promotion, retirement and cross-programme transfer each require explicit applicable Authority; ADR/FCQR/XM8 specialised lifecycles retained; no accepted evidence silently discarded, rewritten or made untraceable. D-ACT-1 (Preserve → Verify → Map → Assess Retirement → Retire Only When Eligible) is recognised as a bounded precedent, not standing permission.

PWA-6/CR-05 remains the governing mechanism for individual work-state dispositions until an accepted Fugue lifecycle supersedes or supplements it.

---

## ADDENDUM 02 — Authority Disposition: CONSUMED-BY-FM-M8 for work-state and tranche-lifecycle formalisation (additive, 2026-12-15)

**Authority basis:** AUTHORITY-FUGUE-FM-M8-RATIFICATION-AND-IMPLEMENTATION-DIRECTION-01 §4 (R-2) and §5 (R-3 — "CONSUMED BY FM-M8, WITH RESIDUAL SCOPE PRESERVED"). Additive entry only; historical content above remains intact. Disposition record: `.fugue/history/governance/FM-M8/RAT-D3-FM-M6-CANDIDATE-DISPOSITION-01.md`.

**Consumed scope** (now governed by the ratified FM-M8 directive — Fugue Work-State and Tranche Lifecycle Model, ratified text at `.fugue/history/governance/FM-M8/RAT-D2-FM-M8-RATIFIED-DIRECTIVE-01.md`): project working artefact recognition; programme and tranche alignment; cross-programme ownership; historical promotion; reference migration; working-copy retirement; session-log integration; preservation governance.

**Residual scope PRESERVED within this concern** (not established by FM-M8; no covering future concern exists; per the disposition's anti-duplication instruction these remain recorded here rather than in a new concern):

- Project Scope as a first-class operational model.
- Themes (cross-cutting concerns / strategic threads spanning programmes, tranches and ADRs).
- Project-level ownership models for cross-cutting outputs (cross-programme ADRs, repository architecture decisions, strategic reviews).
- Cross-cutting ADR representation.
- Project-level provenance and discovery surfaces.

FM-M8 establishes no new record class; the question "Are Project Working Artefacts a distinct record class?" is answered by FM-M8's ratification boundary (working artefacts recognised within existing classes).

**Interim governance update:** ADDENDUM 01's interim rules were framed "until FM-M6 is separately accepted". The FM-M8 ratification resolves that framing for the work-state lifecycle: FM-M8 is RATIFIED and, once operationalised via AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-01, governs new work-state transitions (forward-only). PWA-6/CR-05 remains binding where FM-M8 does not apply (ratification R-8). The eight D-ACT-4 §4 interim rules remain in force for anything FM-M8 does not cover.

---

End of FM-M6-CANDIDATE — Future Concern. STATUS = CONSUMED-BY-FM-M8 (work-state and tranche-lifecycle scope) · RESIDUAL FUTURE CONCERN (themes, project scope, cross-cutting ownership/ADR representation, project-level provenance) — recorded; do not pursue pending the Recommended Future Trigger; unimplemented residual scope; design inputs linked 2026-12-15 per D-ACT-4 (ADDENDUM 01); disposition recorded 2026-12-15 per FM-M8 ratification (ADDENDUM 02)