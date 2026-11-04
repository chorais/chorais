# AS-T1-D3 — ADR Quality Methodology

## ADR-SKILLS / AS-T1 — ADR Capability Suite Design & Specification

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-SKILLS |
| Tranche | AS-T1 — ADR Capability Suite Design & Specification |
| Deliverable | AS-T1-D3 — ADR Quality Methodology (commission Deliverables; Charter PO-3) |
| Status | COMPLETE — quality methodology; authority-authored and recorded verbatim |
| Type | Quality Methodology |
| Authority Basis | AS-T1 Opening Commission (Status: AUTHORISED, 2026-11-04); DECOR-ADR-SKILLS.T1 (rulings R1–R8); AS-T1-D1 (architecture); AS-T1-D2 (capability specification) |
| Author | Programme authority (user), 2026-11-04 |
| Recorded By | Fugue agent (executor session ADR-SKILLS-T1-OPEN-01), 2026-11-04 |
| Record Date | 2026-11-04 |

---

# Recording Note

This record captures the AS-T1-D3 deliverable exactly as issued by the programme authority (Status: COMPLETE). Sections 1–20 are verbatim authority content; §21 is executor-added observation, informational and non-authoritative. D3 formally resolves the D2 §15 observation O-2 (QUALITY inputs) — the resolution is in the authority content itself (§3) and is therefore authoritative. The remaining D2 observation O-3 (DETERMINE DECOR-absent path) is not addressed here and is expected to resolve in AS-T1-D3A or D4.

---

# 1. Purpose

This methodology defines how ADR quality is evaluated.

Its purpose is to identify:

- Strong ADRs
- Weak ADRs
- Incomplete ADRs
- Misleading ADRs
- Unsupported ADRs

The methodology does not determine authority outcomes.

It determines ADR quality.

Authority decisions remain external.

# 2. Core Principle

ADR quality shall be assessed against the architectural decision itself.

The methodology evaluates:

- Decision Quality
- Evidence Quality
- Reasoning Quality
- Architectural Quality

rather than:

- Process Compliance
- Governance Compliance
- Template Compliance

alone.

A compliant ADR may still be a poor ADR.

A strong ADR must remain strong even outside Fugue.

# 3. Inputs

ADR-QUALITY consumes:

- ADR Draft
- Architecture Analysis Package

## Resolution of D2 Observation O-2

ADR quality evaluation consumes both artefacts.

Reasoning: the ADR Draft contains the decision; the Architecture Analysis Package contains the reasoning. An ADR may appear internally consistent while omitting crucial analysis. Quality assessment therefore requires both.

# 4. Evidence Classification Framework

All evidence used by ADR evaluation shall be classified.

| # | Class | Definition | Examples | Reliability |
|---|---|---|---|---|
| E-1 | Observed | Directly observed facts | Source Code; Measurements; System Behaviour; Current State | Highest |
| E-2 | Measured | Evidence produced through measurement | Benchmarks; Latency Tests; Load Tests; Cost Analysis | High |
| E-3 | Referenced | External sources | Documentation; Standards; RFCs; Vendor Guidance | Moderate to High, depending on source |
| E-4 | Experienced | Professional architectural judgement | Operational Experience; Historical Experience; Domain Expertise | Moderate — requires justification |
| E-5 | Assumed | Unverified assumptions | Expected Usage; Expected Growth; Expected Behaviour | Low — must be identified |
| E-6 | Speculative | Future-state prediction | Potential Opportunities; Possible Market Changes; Theoretical Benefits | Lowest — must never be represented as evidence |

# 5. Quality Scoring Framework

Each quality criterion is scored:

| Score | Meaning |
|---|---|
| 0 | Absent |
| 1 | Poor |
| 2 | Weak |
| 3 | Adequate |
| 4 | Strong |
| 5 | Excellent |

Maximum score: 50 across ten criteria.

The score is diagnostic. It does not replace judgement.

# 6. Q-01 Problem Clarity

**Question:** Can the reader clearly identify: The Problem; Why It Exists; Why A Decision Is Needed?

**Scoring:**

| Score | Standard |
|---|---|
| 0 | No identifiable problem |
| 1 | Problem implied |
| 2 | Problem stated but unclear |
| 3 | Problem understandable |
| 4 | Problem clear and bounded |
| 5 | Problem precise, bounded, and demonstrably important |

**Failure indicators:** Solution looking for problem; Vague dissatisfaction; Undefined objective; Missing motivation.

# 7. Q-02 Context Sufficiency

**Question:** Does the ADR provide sufficient context?

**Scoring:**

| Score | Standard |
|---|---|
| 0 | No context |
| 1 | Minimal context |
| 2 | Important gaps |
| 3 | Adequate context |
| 4 | Strong context |
| 5 | Future maintainers can fully understand the decision |

**Failure indicators:** Assumed knowledge; Missing background; References without explanation.

# 8. Q-03 Alternatives Assessment

**Question:** Were credible alternatives examined?

**Scoring:**

| Score | Standard |
|---|---|
| 0 | No alternatives |
| 1 | Token alternatives |
| 2 | Weak exploration |
| 3 | Reasonable exploration |
| 4 | Strong exploration |
| 5 | Comprehensive architectural comparison |

**Failure indicators:** Single-option ADR; False choice; Strawman alternatives; Unexamined competitor approaches.

# 9. Q-04 Decision Justification

**Question:** Is the chosen option justified?

**Scoring:**

| Score | Standard |
|---|---|
| 0 | Unsupported decision |
| 1 | Assertion only |
| 2 | Weak rationale |
| 3 | Adequate rationale |
| 4 | Strong rationale |
| 5 | Evidence-backed reasoning chain |

**Failure indicators:** Appeal to authority; Preference masquerading as evidence; Reasoning gaps.

# 10. Q-05 Consequence Awareness

**Question:** Does the ADR recognise consequences?

**Scoring:**

| Score | Standard |
|---|---|
| 0 | No consequences |
| 1 | Benefits only |
| 2 | Minor acknowledgement |
| 3 | Balanced assessment |
| 4 | Strong trade-off awareness |
| 5 | Comprehensive consequence analysis |

**Failure indicators:** Pure benefit analysis; No costs; No trade-offs; No risks.

# 11. Q-06 Architectural Soundness

**Question:** Does the decision solve the stated problem?

**Scoring:**

| Score | Standard |
|---|---|
| 0 | No relationship |
| 1 | Weak relationship |
| 2 | Partial fit |
| 3 | Acceptable fit |
| 4 | Strong fit |
| 5 | Clear and direct architectural fit |

**Failure indicators:** Unrelated solution; Over-engineering; Under-scoping; Architecture drift.

# 12. Q-07 Evidence Quality

**Question:** Is evidence sufficient and appropriately classified?

**Scoring:**

| Score | Standard |
|---|---|
| 0 | No evidence |
| 1 | Speculative only |
| 2 | Weak evidence |
| 3 | Adequate evidence |
| 4 | Strong evidence |
| 5 | Comprehensive evidence set |

**Failure indicators:** Unsupported assumptions; Speculation as fact; Missing references.

# 13. Q-08 Future Maintainability

**Question:** Can future engineers understand the reasoning?

**Scoring:**

| Score | Standard |
|---|---|
| 0 | Not maintainable |
| 1 | Highly unclear |
| 2 | Partially understandable |
| 3 | Reasonably maintainable |
| 4 | Strong maintainability |
| 5 | Excellent future readability |

**Failure indicators:** Missing rationale; Unexplained terms; Opaque decisions.

# 14. Q-09 Traceability

**Question:** Can the decision be traced?

**Scoring:**

| Score | Standard |
|---|---|
| 0 | No traceability |
| 1 | Minimal |
| 2 | Weak |
| 3 | Adequate |
| 4 | Strong |
| 5 | Fully traceable |

**Trace targets:** Evidence; Requirements; Concerns; Questions; Prior Decisions — as applicable.

# 15. Q-10 Governance Independence

**Question:** Would this still be a good ADR if Fugue disappeared?

**Scoring:**

| Score | Standard |
|---|---|
| 0 | Dependent on Fugue |
| 1 | Mostly dependent |
| 2 | Partially independent |
| 3 | Reasonably independent |
| 4 | Strongly independent |
| 5 | Complete architectural independence |

**Failure indicators:** Process without architecture; Governance references as reasoning; External context required.

# 16. Anti-Pattern Catalogue

The methodology shall explicitly identify:

| # | Anti-Pattern |
|---|---|
| AP-01 | Solution Looking For Problem |
| AP-02 | Single Option ADR |
| AP-03 | No Trade-Off Analysis |
| AP-04 | Benefits Only |
| AP-05 | Appeal To Authority |
| AP-06 | Architectural Vagueness |
| AP-07 | No Consequence Analysis |
| AP-08 | Missing Evidence |
| AP-09 | No Revisit Guidance |
| AP-10 | Governance As Justification |

# 17. Decision Reproducibility Test

Every ADR shall be evaluated against:

## DR-01 Decision Reproducibility

**Question:** Could a competent architect, using only the ADR and its referenced evidence, reasonably reconstruct the same decision?

**Assessment:** PASS / PARTIAL / FAIL

A FAIL result is a major quality concern.

# 18. Overall Assessment

After evaluation:

| Score band | Outcome |
|---|---|
| 40–50 | Strong ADR — Pass Threshold |
| 30–39 | Pass With Concerns — Conditional Pass |
| 20–29 | Requires Revision |
| 0–19 | Unsuitable |

# 19. Outputs

ADR-QUALITY produces:

- Criterion Scores
- Total Score
- Strength Assessment
- Evidence Assessment
- Risk Assessment
- Missing Alternatives Assessment
- Reproducibility Assessment
- Anti-Pattern Register

and one outcome:

- PASS
- PASS WITH CONCERNS
- REQUIRES REVISION
- UNSUITABLE

# 20. Success Criteria Assessment

| Item | Assessment |
|---|---|
| Q-01 through Q-10 | Specified |
| Scoring Model | Specified |
| Evidence Hierarchy | Specified |
| Anti-Pattern Catalogue | Specified |
| Decision Reproducibility | Specified |
| D2 Observation O-2 | Resolved |

The methodology now provides a repeatable mechanism for distinguishing Strong ADRs, Weak ADRs, Incomplete ADRs and Unsupported ADRs — while preserving the principle that architectural quality takes precedence over process compliance.

---

# 21. Executor Observations (informational, non-authoritative)

Recorded under anti-hallucination discipline: observations only; the authority content above is unaltered. Flagged for reconciliation attention (RC-04 determination-fidelity class).

| # | Observation | Basis | Disposition path |
|---|---|---|---|
| O-1 | **D2 §15 observation O-2 is formally resolved.** QUALITY now consumes both ADR Draft and Architecture Analysis Package (§3), with stated reasoning — restoring fidelity with D1 §5 Layer 2 (ANALYSE → QUALITY consumer edge). | D2 §15 O-2 vs D3 §3 | Closed — no reconciliation carry-forward required. |
| O-2 | **D2 §15 observation O-3 (DETERMINE DECOR-absent path) remains open.** D3 does not address DETERMINE's behaviour when DECOR was not run. Expected resolution: AS-T1-D3A (DECOR methodology) — it defines DECOR's optional-supplement position and is the natural place to specify DETERMINE's DECOR-absent handling. If D3A does not resolve it, it must be carried to reconciliation as a fidelity question. | D2 §9 vs D2 §15 O-3 | Resolve in D3A; otherwise carry-forward. |
| O-3 | **Evidence classification extends the originating commission's taxonomy.** ADR-SKILLS-01 (Q-07) specified five classes — Observed, Measured, Referenced, Assumed, Speculative. D3 §4 specifies six, adding **E-4 Experienced** (professional architectural judgement, moderate reliability, requires justification) between Referenced and Assumed. This is a superset refinement, not a contradiction — but it is a deliberate extension of commission-specified content and should be affirmable as intended. | ADR-SKILLS-01 §ADR Quality Framework Q-07 vs D3 §4 | Authority may confirm the six-class hierarchy as intended (recorded here as the D3 position); D2's QUALITY failure modes are unaffected. Informational unless contradicted. |
| O-4 | **Score bands map cleanly to D2 determinations.** §18 bands → PASS (40–50) / PASS WITH CONCERNS (30–39) / REQUIRES REVISION (20–29) / UNSUITABLE (0–19) match D2 §7's determination set exactly; the DR-01 FAIL override ("major quality concern") is consistent with the score being diagnostic, not judgement-replacing (§5). | D3 §5/§17/§18 vs D2 §7 | None — consistency verified. |
| O-5 | **DECOR rulings verified.** R6 (ADR primary; quality over process compliance) is the methodology's core principle (§2); R7 (governance independence) is Q-10 with failure indicators; CR-01/CR-04 hold throughout. No governance model created; methodology renders quality outcomes only, never authority outcomes (§1). | D3 §1/§2/§15–16 vs DECOR-ADR-SKILLS.T1 | None — consistency verified. |

---

End of AS-T1-D3 — ADR Quality Methodology. STATUS = COMPLETE