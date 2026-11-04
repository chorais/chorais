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