# AS-T1-D1 — ADR Skill Architecture

## ADR-SKILLS / AS-T1 — ADR Capability Suite Design & Specification

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-SKILLS |
| Tranche | AS-T1 — ADR Capability Suite Design & Specification |
| Deliverable | AS-T1-D1 — ADR Skill Architecture (commission Deliverables; Charter PO-1) |
| Status | COMPLETE — architecture definition; authority-authored and recorded verbatim |
| Type | Architecture Definition |
| Authority Basis | AS-T1 Opening Commission (Status: AUTHORISED, 2026-11-04); DECOR-ADR-SKILLS.T1 (rulings R1–R8) |
| Author | Programme authority (user), 2026-11-04 |
| Recorded By | Fugue agent (executor session ADR-SKILLS-T1-OPEN-01), 2026-11-04 |
| Record Date | 2026-11-04 |

---

# Recording Note

This record captures the AS-T1-D1 deliverable exactly as issued by the programme authority (Status: COMPLETE). Sections 1–9 are verbatim authority content. §10 is executor-added observation, informational and non-authoritative — it alters nothing above and is flagged for reconciliation attention. No authority outcome is rendered by this record; determinations remain with ADR-DETERMINE/ADR-D3 governance as designed in §5.

---

# 1. Architecture Summary

The ADR capability suite exists to create, evaluate, maintain and govern high-quality Architectural Decision Records.

The architecture is built around a single principle:

**The ADR is the primary artefact.**

Everything else exists to help create, assess, govern or maintain it.

Accordingly, the architecture is deliberately centred on the ADR lifecycle rather than on the skill inventory.

# 2. Architectural Principles

| # | Principle | Content |
|---|---|---|
| AP-01 | ADR First | The ADR is primary. All capabilities exist to improve ADR Quality, ADR Correctness, ADR Traceability, ADR Maintainability. No capability may become more important than the ADR itself. |
| AP-02 | Governance Is Supportive | Governance exists to support ADR quality. Governance does not define architectural truth. A technically weak ADR is not made strong through governance compliance. |
| AP-03 | Architecture Before Process | Architectural soundness precedes process compliance. The capability suite shall optimise for Good Decisions before Good Process. |
| AP-04 | Governance Independence | An ADR must remain valuable if separated entirely from Fugue, ADR-GOV, Programme Registry, Questions, Concerns. The ADR shall be understandable as a standalone architectural document. |
| AP-05 | Evidence Over Assertion | The architecture shall favour Evidence, Reasoning, Trade-offs, Consequences over unsupported conclusions. |

# 3. Architectural Model

The capability suite operates as an ADR production pipeline.

```text
Problem
    ↓
Discovery
    ↓
Analysis
    ↓
ADR Draft
    ↓
Quality Review
    ↓
DECOR Review
    ↓
Readiness Determination
    ↓
Governance Lifecycle
    ↓
Accepted ADR
```

This pipeline represents information flow, not mandatory process sequencing.

# 4. ADR Lifecycle Model

## State Model

```text
IDEA
    ↓
CANDIDATE
    ↓
UNDER REVIEW
    ↓
ACCEPTED
```

Possible alternative outcomes:

- REQUIRES REVISION
- DEFERRED
- REJECTED
- SUPERSEDED

Dormancy and programme lifecycle remain governed by FM-M5 capabilities. The ADR lifecycle is not redefined by this tranche.

# 5. Capability Architecture

## Layer 1 — ADR-DISCOVER

Purpose: Find Existing Knowledge

Responsibilities:

- Locate ADRs
- Locate Prior Decisions
- Locate Questions
- Locate Concerns
- Locate Dependencies
- Locate Related Governance

Output: ADR Context Package

Consumers: ADR-ANALYSE, ADR-DRAFT

## Layer 2 — ADR-ANALYSE

Purpose: Understand The Problem

Responsibilities:

- Evaluate Evidence
- Evaluate Constraints
- Evaluate Alternatives
- Evaluate Risks
- Evaluate Trade-Offs
- Identify Gaps

Output: Architecture Analysis Package

Consumers: ADR-DRAFT, ADR-QUALITY, ADR-DECOR

## Layer 3 — ADR-DRAFT

Purpose: Create The ADR

Responsibilities:

- Generate ADR Drafts
- Update ADR Drafts
- Refine ADRs
- Restructure ADRs
- Consolidate ADR Content

Minimum ADR Structure:

- Title
- Status
- Context
- Problem Statement
- Decision Drivers
- Options Considered
- Decision
- Consequences
- Risks
- Follow-On Considerations

Output: Candidate ADR

Consumers: ADR-QUALITY, ADR-DECOR

## Layer 4 — ADR-QUALITY

Purpose: Determine ADR Quality

Responsibilities:

- Problem Review
- Evidence Review
- Traceability Review
- Alternative Review
- Decision Review
- Risk Review

Output: ADR Quality Assessment

Possible determinations:

- PASS
- PASS WITH CONCERNS
- REQUIRES REVISION
- UNSUITABLE

Consumers: ADR-DETERMINE

## Layer 5 — ADR-DECOR

Purpose: Determine Strategic Architectural Quality

Responsibilities:

- Design Assessment
- Extension Assessment
- Constraint Assessment
- Opportunity Assessment
- Risk Assessment

DECOR supplements ADR review. DECOR is not required for ADR validity.

Output: DECOR Assessment

Possible determinations:

- PASS
- PASS WITH RISKS
- CONCERNS IDENTIFIED
- STRATEGIC REVIEW REQUIRED

Consumers: ADR-DETERMINE

## Layer 6 — ADR-DETERMINE

Purpose: Determine ADR Readiness

Responsibilities:

- Consume ADR Review
- Consume DECOR Review
- Assess Readiness
- Identify Gaps
- Recommend Disposition

Output: Ready / Requires Revision / Requires Evidence / Not Ready

The capability remains advisory. Authority remains external.

## Layer 7 — ADR-GOVERNANCE

Purpose: Connect ADRs To Governance

Responsibilities:

- Questions
- Concerns
- Determinations
- Carry-Forwards
- Governance Traceability

Consumes governance. Does not create governance. Governance remains subordinate to ADR quality.

## Layer 8 — ADR-LIFECYCLE

Purpose: Manage ADR State

Responsibilities:

- Promotion
- Deferral
- Acceptance
- Rejection
- Supersession
- Dormancy Tracking

Consumes FM-M5 lifecycle capability where applicable. No lifecycle redesign is permitted.

# 6. Relationship Model

```text
ADR-DISCOVER
        ↓
ADR-ANALYSE
        ↓
ADR-DRAFT
      ↙ ↘
QUALITY  DECOR
      ↘ ↙
ADR-DETERMINE
        ↓
ADR-GOVERNANCE
        ↓
ADR-LIFECYCLE
```

This relationship model is normative. Implementations may vary. Responsibilities may not.

# 7. Architectural Boundaries

| # | Boundary |
|---|---|
| B-01 | ADR-GOV remains Dependency Only. No ADR-GOV modification. |
| B-02 | FM-M5 remains Closed, Retired, Read-Only. No lifecycle redesign. |
| B-03 | ADR quality remains more important than Governance Compliance, Lifecycle Compliance, Process Compliance. |
| B-04 | DECOR remains Architectural Analysis, not Architectural Determination. |
| B-05 | No capability may assume repository placement. Repository topology remains D4 territory. |

# 8. Design Question Responses

| # | Question | Response |
|---|---|---|
| DQ-01 | What constitutes a high-quality ADR? | High-quality ADRs solve real architectural problems through evidence-backed decisions. |
| DQ-02 | How should ADR quality be measured? | ADR quality is measurable through Q-01 to Q-10. |
| DQ-03 | What architectural review exists beyond ADR review? | DECOR provides the strategic architectural review layer. |
| DQ-04 | Where do generated ADRs live? | Repository placement remains open. Deferred to D4 (B-05). |
| DQ-05 | How do drafts become approved ADRs? | Promotion workflow exists. Repository implementation deferred to D4. |
| DQ-06 | What governance information do ADRs consume? | ADRs may consume Questions, Concerns, Governance, Prior ADRs, Evidence where beneficial. |
| DQ-07 | What remains outside ADR governance? | Architecture remains independent of governance ownership, programme structures, and lifecycle mechanics. |

# 9. Success Criteria Assessment

| SC | Assessment |
|---|---|
| SC-01 | Satisfied — the architecture defines capability boundaries, responsibilities, relationships, ADR prioritisation, DECOR position and governance position |
| SC-07 | Supported — the architecture requires no implementation assumptions; AS-T2 can be specified without reopening architectural questions |

SC-02…SC-06 remain open and are progressed by AS-T1-D2…D5/D3A respectively.

## Conclusion

ADR-SKILLS architecture is established as an ADR-centric capability suite. The resulting model places the ADR at the centre, QUALITY and DECOR as evaluation layers, and GOVERNANCE and LIFECYCLE as supporting capabilities. The architecture preserves governance independence, architectural primacy, and compatibility with the validated ADR-GOV and FM-M5 corpus.

---

# 10. Executor Observations (informational, non-authoritative)

Recorded under anti-hallucination discipline: observations only; the authority content above is unaltered. Flagged for reconciliation attention (RC-04 determination-fidelity class).

| # | Observation | Basis | Disposition path |
|---|---|---|---|
| O-1 | **Minimum ADR structure omits "Alternatives Rejected."** ADR-SKILLS-01 (§ADR-DRAFT) listed an 11-section minimum structure including `Alternatives Rejected`; this architecture (§5 Layer 3) lists 10 sections, ending at `Follow-On Considerations`. `Options Considered` may be intended to absorb rejected alternatives, but the intent is not stated. | ADR-SKILLS-01 commission vs AS-T1-D1 §5 Layer 3 | Authority may confirm (a) deliberate absorption into `Options Considered` or (b) restoration in AS-T1-D2's DRAFT specification. Either resolves it; unresolved, it would surface as a D2 fidelity question at reconciliation. |
| O-2 | **ADR lifecycle state names differ from the originating commission.** ADR-SKILLS-01 (§ADR-LIFECYCLE) listed Draft, Candidate, Under Review, Accepted, Rejected, Deferred, Superseded, Dormant; this architecture uses IDEA → CANDIDATE → UNDER REVIEW → ACCEPTED with REQUIRES REVISION / DEFERRED / REJECTED / SUPERSEDED as alternative outcomes — no DRAFT state and no first-class ADR DORMANT state (ADR dormancy absorbed into LIFECYCLE's `Dormancy Tracking` responsibility under FM-M5 consumption). | ADR-SKILLS-01 commission vs AS-T1-D1 §4 | AS-T1-D2 (LIFECYCLE specification) must state the full state/transition model explicitly, including how `Dormancy Tracking` behaves without a DORMANT ADR state. R2 (FM-M5 frozen) is not implicated: this concerns ADR lifecycle, not programme lifecycle. |
| O-3 | D1 renders no deliverable-status impact on DECOR rulings: R1–R8 all hold as authored (B-01/B-02 restate R1/R2; B-03 restates R6/R7; B-04 matches DECOR-as-analysis; B-05 restates R8). | AS-T1-D1 §7 vs DECOR-ADR-SKILLS.T1 | None — consistency verified. |

---

End of AS-T1-D1 — ADR Skill Architecture. STATUS = COMPLETE