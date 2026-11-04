---
name: adr-discover
description: Discover architectural context for an ADR and produce an ADR Context Package with Known/Unknown/Assumed classification. Read-only.
---

# ADR-Discover

**Version: 1.0**

## Purpose

Discover the architectural context required for ADR creation and produce an **ADR Context Package**.

ADR-DISCOVER exists to find existing knowledge before any analysis, drafting or determination occurs. It answers the question:

> What is already decided, in flight, constrained, or unknown that bears on this decision?

It is Layer 1 of the ADR capability suite (AS-T1-D1). It may read, analyse, summarise and identify. It does not analyse the problem, draft artefacts, or determine readiness.

## When To Use

Use this skill when:

- A new architectural decision is being considered and its context must be established
- A revision or supersession of an existing ADR is being prepared and its lineage must be located
- The relationships between a proposed decision and prior decisions, concerns, questions or governance records must be identified

## Inputs

- An architectural question or problem statement (from the requesting architect)
- Existing ADRs
- Governance records
- Questions and concerns
- The programme registry (where present)
- Related documentation and evidence

## Behaviour

1. **Search the accepted ADR corpus** at `docs/adr/`. Identify accepted decisions relevant to the question, including any superseded decisions and their supersessors.
2. **Search the candidate ADR corpus** at `.fugue/work/adr-candidates/`. Identify in-flight candidates that may overlap, conflict with, or depend upon the proposed decision.
3. **Identify dependencies**: decisions, systems, components, capabilities or recognised cross-cutting artefacts where such constructs exist.
4. **Identify superseded decisions**: any prior ADR whose replacement or revision would be implied by the proposed decision.
5. **Identify governance references**: questions, concerns, determinations or governance records that constrain or inform the decision. Consume by reference only — cite location, never restate governance as new authority.
6. **Identify related architectural evidence**: measurements, observations, referenced standards, prior studies or experience records that bear on the question.
7. **Classify every discovered item** as Known, Unknown or Assumed (see below).
8. **Produce the ADR Context Package** in the output contract format.

## Output Contract

Produce an **ADR Context Package** containing:

| Field | Content |
|---|---|
| Question | The architectural question being investigated, stated as received or clarified |
| Known | Established facts about the current architecture and its history — each with a path + locator citation |
| Unknown | Gaps that cannot be resolved from available sources — stated explicitly, never filled by invention |
| Assumed | Information that is presumed but not verified — each labelled as an assumption |
| Related ADRs | Accepted ADRs related to the question, with identifiers and relationships (supports / depends / conflicts / supersedes) |
| Dependencies | Decisions, systems or capabilities the proposed decision relies upon or affects |
| Blocked By | Open questions, unresolved concerns, or pending candidates that block a decision |
| Governance References | Questions, concerns, determinations and governance records — by reference with locators |
| Evidence References | Evidence items with their source locations, ready for classification by ADR-Analyse |
| Sources Examined | The list of files or locations searched |


## Constraints

ADR-DISCOVER may:

ADR-DISCOVER may:
- Read
- Inspect
- Correlate
- Classify
- Summarise
- Identify

ADR-DISCOVER may **not**:

- Create ADRs
- Modify ADRs
- Create governance
- Render decisions
- Analyse trade-offs or alternatives (that is ADR-Analyse)
- Score quality or determine readiness (that is ADR-Quality / ADR-Determine)
- Write to any location

This skill is **read-only**.

## Failure Modes

- **Insufficient Context**: the sources available do not establish enough context to proceed. Report the gap in `Unknown`; do not guess.
- **Missing Evidence**: claims in prior records cannot be traced to sources. Record them as `Assumed` with the untraceable origin noted.
- **Conflicting Sources**: two records assert incompatible facts. Report both with locators and mark the conflict; do not resolve it by preference.
- **Traceability Gaps**: relationships between records are implied but not recorded. Report the inferred relationship as `Assumed`.

## Anti-Hallucination Rules

- Never invent ADRs, decisions, concerns, questions or governance records. If a record is not found in the repository, it does not exist for the purposes of this package.
- `Unknown` is always a valid and preferred answer over invention.
- Every `Known` item must carry a citation: file path plus locator (section, heading, identifier, or line reference).
- Assumptions must be visibly labelled as assumptions — never presented as known facts.
- When searching, report what was actually searched and what was not found, so absence is distinguishable from omission.

## Governance Independence

The ADR Context Package must remain useful without Fugue. Governance references are additive context, not required structure. If no governance exists, the package contains only Known / Unknown / Assumed, Related ADRs, Dependencies and Evidence References.

## Relationship To The Suite

ADR-Discover is consumed by:

- **ADR-Analyse** (transforms the Context Package into an Architecture Analysis Package)
- **ADR-Draft** (uses the Context Package for traceability and cross-references)

No capability may bypass discovery when creating an ADR (AS-T1-D2 §12).
