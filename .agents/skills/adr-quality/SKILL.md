---
name: adr-quality
description: Evaluate ADR quality against Q-01 to Q-10 with 0-5 scoring, anti-pattern detection (AP-01..AP-10) and the DR-01 decision reproducibility test. Produces a quality-review sidecar. Advisory only.
---

# ADR-Quality

**Version: 1.0**

## Purpose

Assess the quality of a candidate ADR against the ratified ADR Quality Methodology (AS-T1-D3).

ADR-QUALITY is Layer 4 of the ADR capability suite. Its purpose is to identify strong, weak, incomplete, misleading and unsupported ADRs — before anything depends on them. It evaluates the architectural decision itself, not process compliance:

> A compliant ADR may still be a poor ADR.
> A strong ADR must remain strong even outside Fugue.

It does not determine readiness (that is ADR-Determine), accept or reject ADRs, or modify or create ADRs. Authority remains external.

## Mandatory Dual Input (D3 §3)

ADR-QUALITY requires **both**:

1. **The Candidate ADR** — contains the decision.
2. **The Architecture Analysis Package** — contains the reasoning.

An ADR may appear internally consistent while omitting crucial analysis; quality assessment therefore requires both. If the Architecture Analysis Package is absent, direct the requester to `adr-analyse` before proceeding. Evaluating a draft against itself is not a review.

## Inputs

| Input | Required | Source |
|---|---|---|
| Candidate ADR (`CAND-<NNNN>-<slug>.md`) | Mandatory | `.fugue/work/adr-candidates/` |
| Architecture Analysis Package | Mandatory | `adr-analyse` output |
| ADR Context Package | Optional | `adr-discover` output — useful for traceability (Q-09) |

## Behaviour

1. **Read both inputs in full.**
2. **Evaluate the ADR against the Analysis Package**, not in isolation.
3. **Score Q-01…Q-10** each 0–5, using the criterion definitions below. Every score below 5 must carry:
- the location in the ADR
- the reason for the reduction
- the evidence supporting the reduction

3. **Detect anti-patterns** AP-01…AP-10 from the candidate text and the comparison with the Analysis Package. Record every instance found, with location; record explicitly that the remaining patterns were checked and not found.
4. **Run the Decision Reproducibility Test (DR-01)** and record PASS / PARTIAL / FAIL with reasoning.
5. **Produce the assessments** listed in the output contract: strength, evidence, risk, missing alternatives, reproducibility.
6. **Compute the total score and map it to the overall determination band.**
7. **Write the quality-review sidecar** beside the candidate: `CAND-<NNNN>-<slug>-quality-review.md`.
8. **Report every criticism with three parts**: location (where in the ADR), reason (why it is a problem), improvement path (what would fix it). A criticism without an improvement path is incomplete.

## Scoring Framework

Each criterion is scored:

- **0** = Absent
- **1** = Poor
- **2** = Weak
- **3** = Adequate
- **4** = Strong
- **5** = Excellent

Maximum score: **50** across ten criteria. The score is diagnostic; it does not replace judgement — a score may be overridden only by recorded reasoning, never silently.

### Q-01 Problem Clarity

*Can the reader clearly identify the problem, why it exists, and why a decision is needed?*

- 0 No identifiable problem · 1 Problem implied · 2 Problem stated but unclear · 3 Problem understandable · 4 Problem clear and bounded · 5 Problem precise, bounded, and demonstrably important

Failure indicators: solution looking for problem; vague dissatisfaction; undefined objective; missing motivation.

### Q-02 Context Sufficiency

*Does the ADR provide sufficient context for future maintainers — 1, 3 and 5 years later, without oral knowledge?*

- 0 No context · 1 Minimal context · 2 Important gaps · 3 Adequate context · 4 Strong context · 5 Future maintainers can fully understand the decision

Failure indicators: assumed knowledge; missing background; references without explanation.

### Q-03 Alternatives Assessment

*Were credible alternatives examined?*

- 0 No alternatives · 1 Token alternatives · 2 Weak exploration · 3 Reasonable exploration · 4 Strong exploration · 5 Comprehensive architectural comparison

Failure indicators: single-option ADR; false choice; strawman alternatives; unexamined competitor approaches.

### Q-04 Decision Justification

*Is the chosen option justified — can the reasoning chain be followed?*

- 0 Unsupported decision · 1 Assertion only · 2 Weak rationale · 3 Adequate rationale · 4 Strong rationale · 5 Evidence-backed reasoning chain

Failure indicators: appeal to authority; preference masquerading as evidence; reasoning gaps.

### Q-05 Consequence Awareness

*Does the ADR recognise consequences — benefits, costs, risks, trade-offs?*

- 0 No consequences · 1 Benefits only · 2 Minor acknowledgement · 3 Balanced assessment · 4 Strong trade-off awareness · 5 Comprehensive consequence analysis

Failure indicators: pure benefit analysis; no costs; no trade-offs; no risks.

### Q-06 Architectural Soundness

*Does the decision solve the stated problem — would an experienced architect agree?*

- 0 No relationship · 1 Weak relationship · 2 Partial fit · 3 Acceptable fit · 4 Strong fit · 5 Clear and direct architectural fit

Failure indicators: unrelated solution; over-engineering; under-scoping; architecture drift.

### Q-07 Evidence Quality

*Is evidence sufficient and appropriately classified?*

- 0 No evidence · 1 Speculative only · 2 Weak evidence · 3 Adequate evidence · 4 Strong evidence · 5 Comprehensive evidence set

Failure indicators: unsupported assumptions; speculation presented as fact; missing references.

### Q-08 Future Maintainability

*Can future engineers understand what changed, why it changed, and when it should be revisited?*

- 0 Not maintainable · 1 Highly unclear · 2 Partially understandable · 3 Reasonably maintainable · 4 Strong maintainability · 5 Excellent future readability

Failure indicators: missing rationale; unexplained terms; opaque decisions.

### Q-09 Traceability

*Can the decision be traced to evidence, requirements, concerns, questions and prior decisions, where applicable?*

- 0 No traceability · 1 Minimal · 2 Weak · 3 Adequate · 4 Strong · 5 Fully traceable

Trace targets: evidence; requirements; concerns; questions; prior decisions — as applicable.

### Q-10 Governance Independence

*Would this still be a good ADR if Fugue disappeared tomorrow?* — the highest-order validation rule.

- 0 Dependent on Fugue · 1 Mostly dependent · 2 Partially independent · 3 Reasonably independent · 4 Strongly independent · 5 Complete architectural independence

Failure indicators: process without architecture; governance references as reasoning; external context required to understand the argument.

## Anti-Pattern Catalogue

Explicitly check for, and record instances of:

| # | Anti-Pattern | Detection |
|---|---|---|
| AP-01 | Solution Looking For Problem | Decision precedes or floats free of any bounded problem |
| AP-02 | Single Option ADR | Fewer than two genuine options; alternatives are strawmen |
| AP-03 | No Trade-Off Analysis | Options compared without what is gained vs surrendered |
| AP-04 | Benefits Only | Consequences contain no costs, risks or trade-offs |
| AP-05 | Appeal To Authority | Decision justified by who decided, not why |
| AP-06 | Architectural Vagueness | Decision cannot be acted on; terms undefined |
| AP-07 | No Consequence Analysis | No forward effects identified at all |
| AP-08 | Missing Evidence | Claims carry no evidence classification or source |
| AP-09 | No Revisit Guidance | No conditions stated under which the decision should be reconsidered |
| AP-10 | Governance As Justification | Fugue/process/governance used as the reason, rather than architecture |

## Decision Reproducibility Test (DR-01)

**Question:** could a competent architect, using only the ADR and its referenced evidence, reasonably reconstruct the same decision?

- **PASS** — the reasoning chain is complete and self-sufficient; the decision follows from the ADR alone plus its cited evidence.
- **PARTIAL** — the decision is reconstructable only with supplementary context not present in the ADR (oral knowledge, missing analysis, unrecorded constraints).
- **FAIL** — the decision cannot be reconstructed; it rests on information unavailable in the ADR.

A **FAIL** result is a major quality concern and must be surfaced prominently regardless of total score.

A DR-01 FAIL does not automatically change the determination band, but must materially influence the assessment narrative.

## Overall Determination Bands

| Total Score | Determination |
|---|---|
| 40–50 | **PASS** — Strong ADR |
| 30–39 | **PASS WITH CONCERNS** |
| 20–29 | **REQUIRES REVISION** |
| 0–19 | **UNSUITABLE** |

Bands are applied exactly as defined in AS-T1-D3 §18. The DR-01 result and any AP instance may raise concern within a band but do not move the determination between bands by themselves — the score governs the band, judgement governs the narrative.

## Output Contract

Produce an **ADR Quality Assessment** containing:

- **Criterion Scores** — Q-01…Q-10, each with score and justification
- **Total Score** (out of 50) and resulting determination band
- **Strength Assessment** — what the ADR does well
- **Evidence Assessment** — classification coverage, unsupported claims found
- **Risk Assessment** — what the ADR misses or under-weights
- **Missing Alternatives Assessment** — options that should have been considered
- **Reproducibility Assessment** — DR-01 result with reasoning
- **Anti-Pattern Register** — every AP-01…AP-10 with found/not-found and locations
- **Improvement Recommendations** — location + reason + improvement path for every criticism

## Output Artefact

The assessment is written as the review sidecar:

```
.fugue/work/adr-candidates/CAND-<NNNN>-<slug>-quality-review.md
```

per CM-3 / DN-3 — beside the candidate, retaining association for evidence continuity. The sidecar records: candidate number reviewed, inputs consumed (ADR + Analysis Package by reference), scores, determination, register, and recommendations.

## Constraints

ADR-QUALITY may:

- Evaluate
- Critique
- Score
- Recommend improvements

ADR-QUALITY may **not**:

- Determine readiness (that is ADR-Determine)
- Accept ADRs
- Reject ADRs
- Modify ADRs — including the candidate under review
- Create ADRs
- Promote ADRs

**Write boundary:** the only permitted write is the quality-review sidecar in `.fugue/work/adr-candidates/`. The reviewed candidate is read-only to this skill.

## Failure Modes

- **Weak Problem Definition**: the ADR fails Q-01 but the analysis package contains a bounded problem — flag the gap between the two artefacts rather than scoring the ADR alone.
- **Weak Evidence**: claims without classification or source — record under Q-07 and AP-08.
- **Missing Alternatives**: record under Q-03 and AP-02, and list candidate options in the Missing Alternatives Assessment.
- **Poor Traceability**: claims that cannot be traced to the Analysis Package or Context Package — record under Q-09; check whether the missing link exists in the analysis (input problem) or only in the ADR (draft problem).
- **Poor Maintainability**: record under Q-08 with specific unexplained terms and missing rationale locations.

## Governance Independence

The quality assessment itself must be readable without Fugue: criterion scores, anti-pattern findings and recommendations are architectural judgements, not process compliance findings. The sidecar may reference Fugue artefacts by reference, but its verdict must stand on the architecture alone.

## Relationship To The Suite

ADR-Quality is consumed by:

- **ADR-Determine** (Path A and Path B readiness recommendation)
- **ADR-Draft** (re-drafting after REQUIRES REVISION)

ADR-Quality consumes:

- **ADR-Draft** output (candidate ADR — mandatory)
- **ADR-Analyse** output (Architecture Analysis Package — mandatory)
- **ADR-Decor** output (optional context; DECOR findings inform the narrative but not the Q-01…Q-10 scores)
