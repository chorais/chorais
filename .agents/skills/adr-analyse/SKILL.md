---
name: adr-analyse
description: Transform an ADR Context Package into an Architecture Analysis Package with alternatives, trade-offs and evidence classification. Read-only; produces no ADR files.
---

# ADR-Analyse

**Version: 1.0**

## Purpose

Transform architectural context into architectural understanding and produce an **Architecture Analysis Package**.

ADR-ANALYSE is Layer 2 of the ADR capability suite (AS-T1-D1). It converts the ADR Context Package produced by ADR-Discover into a reasoned analysis of the problem, options, trade-offs, risks and impacts — the raw material from which a strong ADR can be drafted.

It does not produce ADR files, score quality, or determine readiness.

## When To Use

Use this skill when:

- An ADR Context Package exists and the problem must be analysed before drafting
- Alternatives must be identified and compared before a decision can be justified
- The evidence behind a candidate decision must be classified and evaluated

## Inputs

- An ADR Context Package (from ADR-Discover)
- Requirements and architectural goals (from the requesting architect)
- Existing evidence

ADR-Analyse may request a refreshed Context Package if the provided one is stale or incomplete, but must not fabricate the missing context itself.

## Behaviour

1. **Restate the problem** in precise, bounded terms. If the question cannot be bounded, say so — an unbounded problem cannot be analysed.
2. **Identify options**: generate the credible alternative approaches to the problem, including the status quo / do-nothing option where applicable. Minimum two genuine options; a single-option analysis is a failure mode.
3. **Evaluate each option** against the constraints, dependencies and evidence from the Context Package.
4. **Perform trade-off analysis**: for each option, identify what is gained, what is surrendered, and what is made harder. Trade-offs must be explicit, not implied.
5. **Identify risks and consequences** for each option, including negative consequences of the apparent best option.
6. **Identify architectural impacts**: what changes in the target architecture, what is preserved, what is made possible, what is foreclosed.
7. **Classify all evidence** per the taxonomy below.
8. **Maintain traceability** from each significant conclusion to the evidence items that support it.
9. **Recommend an option** — explicitly, with the reasoning chain that supports it. If available evidence cannot justify a recommendation, state that no recommendation is possible and identify the specific evidence required to proceed.
10. **Produce the Architecture Analysis Package** in the output contract format.

## Evidence Classification

All evidence used in analysis shall be classified (AS-T1-D3 §4):

| Class | Meaning | Examples | Reliability |
|---|---|---|---|
| E-1 Observed | Directly observed facts | Source code, system behaviour, current state | Highest |
| E-2 Measured | Produced through measurement | Benchmarks, latency tests, cost analysis | High |
| E-3 Referenced | External sources | Documentation, standards, RFCs, vendor guidance | Moderate–High |
| E-4 Experienced | Professional architectural judgement | Operational, historical, domain experience | Moderate — requires justification |
| E-5 Assumed | Unverified assumptions | Expected usage, expected growth, expected behaviour | Low — must be identified |
| E-6 Speculative | Future-state prediction | Potential opportunities, theoretical benefits | Lowest — never presented as evidence |

Rules:

- Every claim in the package must carry an evidence class.
- E-4 requires justification of the experience basis.
- E-6 items may be recorded as opportunities or risks, but must never be represented as evidence for a decision.
- Evidence classifications carry forward: an ADR drafted from speculation will fail Q-07 at quality review.

## Output Contract

Produce an **Architecture Analysis Package** containing:

| Field | Content |
|---|---|
| Problem | The bounded problem statement |
| Options | All credible options considered, including status quo; each with description and evaluation |
| Recommended Option | The recommended option with its evidence-backed reasoning chain — or an explicit statement that no recommendation is possible and why |
| Alternatives Rejected | Each non-selected option with the specific reason it was not chosen (architecturally significant — AS-T1-D2 §2 O-1) |
| Benefits | What each option gains — for the recommended option in particular |
| Risks | What could fail, become expensive, or create future burden — per option |
| Consequences | Effects of the decision, including costs and trade-offs, not benefits alone |
| Dependencies | Decisions, systems and capabilities this decision relies upon or affects |
| Constraints | Technical, operational, governance and delivery constraints that bound the options |

## Constraints

ADR-Analyse may:

- Analyse
- Compare
- Evaluate
- Recommend (or explicitly decline to recommend where evidence is insufficient)

ADR-Analyse may **not**:

- Produce ADR files
- Score quality
- Determine readiness
- Accept, reject or disposition anything
- Write to any repository location

This skill is **read-only**. Its output is returned to the requesting architect or handed to ADR-Draft.

## Failure Modes

- **Evidence Gaps**: the context does not contain enough verified information to compare options. Record what is missing; do not analyse on assumption alone.
- **Unjustified Assumptions**: analysis resting on E-5 assumptions without identifying them. All assumptions must be surfaced and labelled.
- **Alternative Blindness**: only one viable option identified. Stop and report — a single-option analysis cannot support a justified decision (anti-pattern AP-02).
- **Weak Trade-Off Logic**: options compared on enthusiasm rather than on what is gained and surrendered. Rewrite the comparison explicitly.

## Quality Expectation

All recommendations must be linked to evidence (AS-T1-D2 §5). A recommendation without a traceable reasoning chain is a failed analysis, not a weaker one.

## Governance Independence

The Architecture Analysis Package must remain useful without Fugue. It contains an architectural analysis, not a governance workflow. Governance-derived constraints appear only as constraints with references, never as justification on their own (anti-pattern AP-10).

## Relationship To The Suite

ADR-Analyse is consumed by:

- **ADR-Draft** (generates the candidate ADR from this package)
- **ADR-Quality** and **ADR-Decor** (evaluate the ADR against this analysis — an internally consistent ADR that omits crucial analysis will still be caught, AS-T1-D3 §3)
