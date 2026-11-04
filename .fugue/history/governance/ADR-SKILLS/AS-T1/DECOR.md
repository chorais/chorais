# AS-T1 Tranche DECOR

> Authoritative programme record — promoted from `.fugue/state/adr-skills/tranche-decor.md`
> (working-state staging copy) at opening, 2026-11-04. Promotion is verbatim; the staging
> copy in working state is not authoritative.

Status: ACTIVE
DECOR anchor: DECOR-ADR-SKILLS.T1 (AS-T1 Tranche Activation) — activated 2026-11-04 by the programme authority (user) under the AS-T1 Opening Commission (Status: AUTHORISED)
Charter provenance: TIER-3 (user-supplied AS-T1 Opening Commission; session-log.md serves as charter-of-record)

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| R1 | ADR-GOV dependency-only | ADR-GOV remains OPEN · DORMANT; no restart act, no ADR-GOV tranche opening, no ADR-GOV governance modification; ADR-SKILLS consumes ADR-GOV as evidence and does not operate as ADR-GOV (commission Recorded Interpretation; Constraints IC-1; Programme Charter §7 IC-2/IC-3) |
| R2 | FM-M5 capability frozen | FM-M5 remains closed; no lifecycle redesign, no dormancy redesign, no registry redesign; dormancy/registry/governance capabilities are consumed as adopted and applied (commission Constraints IC-2/IC-3) |
| R3 | Consume, not recreate | The suite consumes governance, questions, concerns, determinations, dormancy and registry capability rather than recreating them; no new governance models are created (commission Constraints IC-3; Charter §4 ADR-GOVERNANCE; Explicit Non-Goals) |
| R4 | Project-local skills only | All skill outputs are project-local; global skill promotion remains outside AS-T1 scope and is a separate authority act (commission Constraints IC-4; Charter §7 IC-6) |
| R5 | Design and specification only | AS-T1 implements nothing: no skills implemented, no ADRs created, no AS-T2 opened; D5 produces a plan, not an implementation (commission Constraints IC-5; Explicit Non-Goals) |
| R6 | The ADR is the primary artefact | The process remains secondary; architectural quality outranks process compliance (commission Constraints IC-6; Charter §2; SC-07) |
| R7 | Governance independence | A generated ADR must remain valuable — useful, understandable, defensible, architecturally sound — outside Fugue; Q-10 is the highest-order validation rule (commission Constraints IC-7; Charter §2) |
| R8 | D4 determines, never assumes | No generated-ADR location is assumed; AS-T1-D4 determines the preferred repository model, attending to `docs/adr/` (approval-gated), candidate locations, approval-controlled areas and generated artefacts (commission Deliverables AS-T1-D4; Charter §7 IC-7; Programme Open Report U-2) |

## Mandate and Scope

Mandate (commission Tranche Objective): produce a complete design and specification for an ADR capability suite able to discover ADR context, analyse ADR evidence, generate ADRs, evaluate ADR quality, evaluate ADR architecture, support determinations and manage ADR lifecycle — and establish a validated implementation plan for later execution.

Scope (commission Deliverables):

- AS-T1-D1 — ADR Skill Architecture: responsibilities and interactions across ADR-DISCOVER, ADR-ANALYSE, ADR-DRAFT, ADR-QUALITY, ADR-DECOR, ADR-DETERMINE, ADR-LIFECYCLE, ADR-GOVERNANCE
- AS-T1-D2 — ADR Capability Specification: full behavioural specification per capability (inputs, outputs, lifecycle, authority boundaries, failure modes, quality expectations)
- AS-T1-D3 — ADR Quality Methodology: Q-01…Q-10 (Problem Clarity; Context Sufficiency; Alternatives Assessment; Decision Justification; Consequence Awareness; Architectural Soundness; Evidence Quality; Future Maintainability; Traceability; Governance Independence)
- AS-T1-D3A — DECOR Methodology: Design, Extensions, Constraints, Opportunities, Risks — supplements ADR review, never replaces it, never required for ADR validity; evaluation process, scoring logic, assessment outputs, architectural review workflow
- AS-T1-D4 — Repository & Artefact Mapping: where generated/draft/reviewed ADRs reside; promotion and approval workflows; repository ownership; skill interaction points — preferred model determined, not assumed
- AS-T1-D5 — Implementation Plan: delivery order, dependencies, validation strategy, acceptance strategy, migration impacts, testing approach

Design questions DQ-01…DQ-07 (commission) shall be explicitly answered: what constitutes a high-quality ADR (DQ-01); how quality is measured (DQ-02); what architectural review exists beyond ADR review (DQ-03); where generated ADRs live (DQ-04); how drafts become approved ADRs (DQ-05); what governance information ADRs consume (DQ-06); what remains outside ADR governance (DQ-07).

## Programme Alignment

Supported Programme Outcomes

- PO-1 (skill architecture) → AS-T1-D1
- PO-2 (capability specifications) → AS-T1-D2
- PO-3 (quality methodology) → AS-T1-D3
- PO-4 (DECOR evaluation framework) → AS-T1-D3A
- PO-5 (file and skill mapping) → AS-T1-D4
- PO-6 (implementation plan) → AS-T1-D5
- PO-7 (implemented suite) → NOT supported by AS-T1 (design-only, R5); expected AS-T2 outcome

Programme Acceptance Criteria Supported

- AC-1…AC-3, AC-6 (design foundations); AC-4, AC-5, AC-7 (design must make them demonstrable in AS-T2). Acceptance is demonstrated at programme level, not by AS-T1 (design-only)

Inherited Programme Obligations

- None inherited (Debt Register §1–2: INHERITED DEBT: NONE; Inputs Report §2) — carry-in populations are consumed by reference, not owned (Debt Register §3)

Relevant Programme Constraints

- IC-1 state-domain exclusivity; IC-2 ADR-GOV dependency-only (dormant); IC-3 separation from ADR-GOV; IC-4 no new governance frameworks; IC-5 accepted governance by reference; IC-6 project-local skills; IC-7 protected areas (Charter §7; Inputs Report §3)

### Non-Goals

- Do not implement skills, create ADRs, or open AS-T2
- Do not modify ADR-GOV, restart ADR-GOV, or open any ADR-GOV tranche
- Do not modify FM-M5 records or capability
- Do not modify registry semantics
- Do not create governance models

## Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| — | None — AS-T1 is ADR-SKILLS's first tranche; no predecessor DECOR exists | — | — |

Carry-in populations (Debt Register §3) are consumed by reference as dependencies, not routed work: ADR-GOV accepted governance 0101–0105; ADR-GOV dormant state (dormancy marker, 39 ACTIVE questions, IC-A…IC-E, 0106); FM-M5 capability set; programme registry; FM-M5 closure lessons UF-1/UF-2/UF-4 (design context for D4/D2, not obligations).

## Inherited Constraints and Standing Pauses

- IC-1…IC-7 (Charter §7; restated as rulings R1–R8 where binding on this tranche)
- ADR-RX-01 standing pause — in force, does not name AS-T1, not lifted, carried (`.fugue/state/programme-close-report.md` L50)
- Post-closure cluster execution/activation authority — ungranted, carried (`.fugue/state/prior-tranche.md` §Standing Pauses)
- Protected areas: `archive/` always protected; `docs/architecture/`, `docs/design/`, `docs/adr/` approval-gated (IC-7) — AS-T1 does not expect to modify them; D4 determines where generated ADRs would live, which may implicate approval gates at implementation time

## Exit Expectations

Closure/ratification will require:

- AS-T1-D1…D5/D3A complete: architecture, eight capability specifications, Q-01…Q-10 methodology, DECOR framework, repository model, implementation plan (SC-01…SC-06)
- Design questions DQ-01…DQ-07 explicitly answered; DQ-04 resolved by determination, not assumption (R8)
- No implementation artefacts created (R5); no boundary violation against IC-1…IC-7; ADR-GOV verified unchanged (OPEN · DORMANT) at reconciliation
- SC-07 honoured throughout: quality ranked above process compliance in every produced methodology
- AS-T2 authorability: the implementation plan is complete and validated enough that AS-T2 can implement the suite without reopening design questions (SC-07 of the commission)
- Carry-forward integrity: any open design question, deferred territory or lesson recorded with ownership and destination at reconciliation/closure

---

End of Tranche DECOR — DECOR-ADR-SKILLS.T1