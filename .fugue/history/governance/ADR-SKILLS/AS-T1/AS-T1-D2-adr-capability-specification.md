# AS-T1-D2 — ADR Capability Specification

## ADR-SKILLS / AS-T1 — ADR Capability Suite Design & Specification

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-SKILLS |
| Tranche | AS-T1 — ADR Capability Suite Design & Specification |
| Deliverable | AS-T1-D2 — ADR Capability Specification (commission Deliverables; Charter PO-2) |
| Status | COMPLETE — capability specification; authority-authored and recorded verbatim |
| Type | Capability Specification |
| Authority Basis | AS-T1 Opening Commission (Status: AUTHORISED, 2026-11-04); DECOR-ADR-SKILLS.T1 (rulings R1–R8); AS-T1-D1 (dependency — architecture) |
| Author | Programme authority (user), 2026-11-04 |
| Recorded By | Fugue agent (executor session ADR-SKILLS-T1-OPEN-01), 2026-11-04 |
| Record Date | 2026-11-04 |

---

# Recording Note

This record captures the AS-T1-D2 deliverable exactly as issued by the programme authority (Status: COMPLETE). Sections 1–14 are verbatim authority content; §15 is executor-added observation, informational and non-authoritative. D2 formally resolves the two observations raised in AS-T1-D1 §10 (O-1, O-2) — resolutions are recorded in the authority content itself (§2 O-1 Resolution, §3 O-2 Resolution) and are therefore authoritative. No authority outcome is rendered beyond the specification.

---

# 1. Purpose

This document provides the behavioural specification for the ADR capability suite defined by AS-T1-D1.

The purpose of the suite is to enable the creation, evaluation, maintenance and governance of high-quality Architectural Decision Records.

The ADR remains the primary artefact.

All capabilities exist to support:

- ADR Quality
- ADR Correctness
- ADR Traceability
- ADR Maintainability
- ADR Governance

The suite shall remain capable of producing industry-standard ADRs independent of Fugue.

# 2. Canonical ADR Structure

An ADR produced by the suite shall contain:

1. Title
2. Status
3. Context
4. Problem Statement
5. Decision Drivers
6. Options Considered
7. Decision
8. Consequences
9. Risks
10. Alternatives Rejected
11. Follow-On Considerations

## O-1 Resolution

The originating ADR-SKILLS commission required `Alternatives Rejected` as a mandatory ADR section. This section is restored as a first-class artefact.

Rationale: `Options Considered` answers *What options existed?*, while `Alternatives Rejected` answers *Why was a specific option not chosen?* The distinction is architecturally significant.

# 3. ADR Lifecycle Specification

## Canonical Lifecycle

```text
IDEA
    ↓
CANDIDATE
    ↓
UNDER REVIEW
    ↓
ACCEPTED
```

Alternative outcomes:

- REQUIRES REVISION
- DEFERRED
- REJECTED
- SUPERSEDED

## O-2 Resolution

The suite shall not introduce `ADR DORMANT` as a lifecycle state.

Rationale: Programme Dormancy and ADR Lifecycle State are separate concepts. Dormancy remains a programme-level capability provided by FM-M5. The ADR suite may track Dormant Programmes, Dormant ADR Repositories, Dormant Governance Domains — but shall not create a dormant ADR state.

# 4. ADR-DISCOVER

## Purpose

Discover architectural context required for ADR creation.

## Inputs

- Architectural Questions
- Existing ADRs
- Governance Records
- Questions
- Concerns
- Programme Registry
- Related Documentation

## Outputs

ADR Context Package containing:

- Relevant Decisions
- Related ADRs
- Applicable Constraints
- Applicable Governance
- Architectural Dependencies

## Authority Boundary

ADR-DISCOVER may: Read, Analyse, Summarise, Identify.

ADR-DISCOVER may not: Create ADRs, Modify ADRs, Create Governance, Render Decisions.

## Failure Modes

- Insufficient Context
- Missing Evidence
- Conflicting Sources
- Traceability Gaps

## Quality Expectation

Discovery outputs must identify Known, Unknown, Assumed information explicitly.

# 5. ADR-ANALYSE

## Purpose

Transform context into architectural understanding.

## Inputs

- ADR Context Package
- Requirements
- Architectural Goals
- Existing Evidence

## Outputs

Architecture Analysis Package including:

- Trade-Off Analysis
- Alternatives
- Constraints
- Risks
- Architectural Impacts

## Authority Boundary

May: Analyse, Compare, Evaluate, Recommend.

May not: Approve, Accept, Govern.

## Failure Modes

- Evidence Gaps
- Unjustified Assumptions
- Alternative Blindness
- Weak Trade-Off Logic

## Quality Expectation

All recommendations must be linked to evidence.

# 6. ADR-DRAFT

## Purpose

Produce ADR artefacts.

## Inputs

- Architecture Analysis Package
- Architect Direction
- Existing ADRs

## Outputs

- ADR Draft
- ADR Revision
- ADR Candidate

## Authority Boundary

May: Create, Refactor, Rewrite, Clarify.

May not: Accept ADRs, Reject ADRs, Determine Readiness.

## Failure Modes

- Incomplete ADR
- Missing Rationale
- Unsupported Conclusions
- Missing Alternatives

## Quality Expectation

Every generated ADR must conform to the canonical ADR structure (§2).

# 7. ADR-QUALITY

## Purpose

Assess ADR quality.

## Inputs

- ADR Draft

## Outputs

ADR Quality Assessment covering Q-01 through Q-10.

## Determinations

- PASS
- PASS WITH CONCERNS
- REQUIRES REVISION
- UNSUITABLE

## Authority Boundary

May: Assess, Critique, Score, Recommend.

May not: Approve, Accept, Reject.

## Failure Modes

- Weak Problem Definition
- Weak Evidence
- Missing Alternatives
- Poor Traceability
- Poor Maintainability

## Quality Expectation

Every criticism shall identify: Location, Reason, Improvement Path.

# 8. ADR-DECOR

## Purpose

Assess strategic architectural quality.

## Inputs

- ADR Draft
- Architecture Analysis Package

## Outputs

DECOR Assessment covering:

- Design
- Extensions
- Constraints
- Opportunities
- Risks

## Determinations

- PASS
- PASS WITH RISKS
- CONCERNS IDENTIFIED
- STRATEGIC REVIEW REQUIRED

## Authority Boundary

May: Assess Architecture, Identify Strategic Issues, Identify Opportunities.

May not: Determine Acceptance, Override ADR Decisions, Render Governance Outcomes.

## Failure Modes

- Strategic Drift
- Unrecognised Constraints
- Future Debt
- Architectural Misalignment

## Quality Expectation

DECOR evaluates architecture. It does not validate ADR correctness.

# 9. ADR-DETERMINE

## Purpose

Determine ADR readiness.

## Inputs

- ADR Quality Assessment
- DECOR Assessment
- ADR Draft

## Outputs

- Ready
- Requires Revision
- Requires Additional Evidence
- Not Ready

## Authority Boundary

May: Recommend Readiness.

May not: Accept ADRs, Reject ADRs, Create Governance Decisions. Authority remains external.

## Failure Modes

- Assessment Conflict
- Insufficient Evidence
- Quality Failure
- Strategic Concerns

## Quality Expectation

Determinations must explain: Why, What Is Missing, What Must Change.

# 10. ADR-GOVERNANCE

## Purpose

Provide governance integration.

## Inputs

- Questions
- Concerns
- Determinations
- Carry-Forwards
- Governance Corpus

## Outputs

Governance Traceability Package

## Authority Boundary

May: Consume Governance, Reference Governance, Link Governance.

May not: Create Governance, Modify Governance, Replace Governance.

## Failure Modes

- Broken References
- Governance Drift
- Missing Traceability

## Quality Expectation

Governance links must remain traceable.

# 11. ADR-LIFECYCLE

## Purpose

Manage ADR progression.

## Inputs

- ADR State
- Review Outcomes
- Determinations

## Outputs

- Lifecycle Position
- Promotion Recommendation
- State Transition Recommendation

## Authority Boundary

May: Track States, Recommend Transitions.

May not: Render Authority Decisions, Apply Programme Dormancy, Redesign Lifecycle Rules.

## Failure Modes

- Illegal State Position
- Missing State
- Traceability Failure

## Quality Expectation

Lifecycle tracking must remain consistent with the canonical lifecycle (§3).

# 12. Capability Relationship Specification

```text
DISCOVER
      ↓
ANALYSE
      ↓
DRAFT
     ↙ ↘
QUALITY DECOR
     ↘ ↙
DETERMINE
      ↓
GOVERNANCE
      ↓
LIFECYCLE
```

No capability may bypass Discovery, Analysis, Drafting when creating an ADR.

# 13. Cross-Capability Rules

| # | Rule |
|---|---|
| CR-01 | ADR quality supersedes process compliance. |
| CR-02 | Governance supports ADRs. ADRs do not exist to satisfy governance. |
| CR-03 | Every ADR must remain understandable outside Fugue. |
| CR-04 | All recommendations must be evidence-backed. |
| CR-05 | Authority remains external to the capability suite. No capability may create Acceptance, Rejection or Governance Decisions without an external authority act. |

# 14. Success Criteria Assessment

| Item | Assessment |
|---|---|
| SC-02 | Satisfied — authority boundaries, inputs, outputs, failure modes and quality expectations are defined for all eight capabilities |

D2 resolves:

| Observation | Resolution |
|---|---|
| O-1 | Alternatives Rejected restored (§2) |
| O-2 | No ADR Dormancy State (§3) |

D2 establishes the complete behavioural specification required for later implementation.

## Conclusion

The behavioural specification is complete across all eight capabilities, with explicit authority boundaries preserving external authority (CR-05), governance independence (CR-03), and the ADR-first principle throughout.

---

# 15. Executor Observations (informational, non-authoritative)

Recorded under anti-hallucination discipline: observations only; the authority content above is unaltered. Flagged for reconciliation attention (RC-04 determination-fidelity class).

| # | Observation | Basis | Disposition path |
|---|---|---|---|
| O-1 | **O-1/O-2 from AS-T1-D1 §10 are formally resolved.** Canonical ADR structure restored to 11 sections (`Alternatives Rejected` first-class, §2); no ADR DORMANT state introduced (§3), with LIFECYCLE constrained accordingly (`May not: Apply Programme Dormancy`, §11). ADR-SKILLS-01 commission fidelity restored for both deltas. | D1 §10 O-1/O-2 vs D2 §2/§3/§11 | Closed — no reconciliation carry-forward required. |
| O-2 | **QUALITY's input list omits the Architecture Analysis Package.** D1 §5 Layer 2 names ADR-QUALITY among ANALYSE's consumers, and the relationship model (§12) shows ANALYSE flowing through DRAFT into QUALITY/DECOR; yet D2 §7 lists QUALITY inputs as `ADR Draft` only, while DECOR (§8) consumes both `ADR Draft` and `Architecture Analysis Package`. Interpretation: the Analysis Package reaches QUALITY indirectly via the draft, or the omission is inadvertent. | D1 §5/§6 vs D2 §7 vs D2 §12 | D3 (quality methodology) should state whether Q-01…Q-10 evaluation consumes the Architecture Analysis Package directly. Minor; resolvable in D3 or at reconciliation. |
| O-3 | **DETERMINE does not state its behaviour when DECOR is absent.** DECOR is optional — never required for ADR validity (D1 §5 Layer 5; ADR-SKILLS-01) — but D2 §9 lists `DECOR Assessment` as a DETERMINE input without an explicit DECOR-absent path, and §9's failure modes do not name it. | D2 §9 vs D1 §5 Layer 5 / ADR-SKILLS-01 DECOR optional-supplement principle | D3A (DECOR methodology) or D3 should specify DETERMINE's DECOR-absent handling (e.g. readiness determination proceeds on QUALITY alone with a recorded note). Minor. |
| O-4 | **DECOR rulings verified.** R1–R8 all hold as authored: CR-03 restates R7 (governance independence); GOVERNANCE consumes/never creates governance (R3); LIFECYCLE may not redesign lifecycle rules or apply programme dormancy (R2/FM-M5 frozen, D-1 consistent); authority external throughout (CR-05, R6 ADR-first). D2 creates no new governance model. | D2 §10/§11/§13 vs DECOR-ADR-SKILLS.T1 | None — consistency verified. |

---

End of AS-T1-D2 — ADR Capability Specification. STATUS = COMPLETE