---
name: adr-draft
description: Generate a candidate ADR from an Architecture Analysis Package into .fugue/work/adr-candidates/ using the 11-section canonical structure with mandatory provenance. Never writes docs/adr/.
---

# ADR-Draft

**Version: 1.0**

## Purpose

Produce ADR artefacts — candidate ADRs and their revisions.

ADR-DRAFT is Layer 3 of the ADR capability suite (AS-T1-D1). It generates a **Candidate ADR** from an Architecture Analysis Package, writes it **only** to `.fugue/work/adr-candidates/`, and never touches the accepted corpus.

The ADR is the primary artefact. Every generated ADR must conform to the canonical structure and remain valuable if removed entirely from Fugue (AS-T1-D2 §2, CR-03).

## When To Use

Use this skill when:

- An Architecture Analysis Package exists and a candidate ADR must be generated
- An existing candidate ADR must be revised, refined or re-drafted
- ADR content must be restructured or consolidated

## Inputs

- An Architecture Analysis Package (from ADR-Analyse) — **required**
- Architect direction (status, priorities, emphasis)
- Existing ADRs, for cross-references and supersession

**Pipeline discipline (AS-T1-D2 §12):** no capability may bypass discovery, analysis and drafting when creating an ADR. If an Architecture Analysis Package is not available, direct the requester to `adr-discover` and `adr-analyse` first. Do not draft directly from a raw idea.

## Behaviour

### Creation

1. **Reserve a candidate number** per CM-1: read `docs/adr/` to find the highest existing ADR number; the next free number is `highest + 1`. Record it as the reserved corpus number. Then **verify uniqueness against existing candidates**: scan `.fugue/work/adr-candidates/` for any `CAND-` file already carrying that number; if a collision exists, increment and re-check — duplicate numbering is prevented, not reconciled (D4 V-4 incident discipline, consolidated AS-T2-D6).
2. **Derive the slug** from the decision's subject: lowercase, hyphenated, short (`CAND-0107-plugin-capability-registry`).
3. **Generate the candidate** into `.fugue/work/adr-candidates/CAND-<NNNN>-<slug>.md` with:
   - The **mandatory provenance block** (CM-5) — see below
   - The **11-section canonical structure** — see below
4. **Self-check** against the canonical structure before presenting the draft:
  - Every required section present
  - No section left as a placeholder or stub
  - Every significant claim traceable to the Analysis Package, Context Package or explicitly marked as an assumption
  - Alternatives Rejected completed and distinct from Options Considered
  - Consequences include costs, trade-offs and risks as well as benefits

### Revision, Refinement, Re-drafting

- **Revision**: amend an existing candidate in place within `.fugue/work/adr-candidates/`, preserving the candidate number and appending to the provenance block.
- **Refinement**: improve language, structure and completeness without changing the decision.
- **Re-drafting**: restructure substantially (e.g. after a REQUIRES REVISION determination from ADR-Quality). Preserve the decision history in the provenance block; superseded draft positions are recorded, not erased.

## Output Contract

The candidate ADR must contain the **11-section canonical structure** (AS-T1-D2 §2):

1. **Title**
2. **Status**
3. **Context**
4. **Problem Statement**
5. **Decision Drivers**
6. **Options Considered**
7. **Decision**
8. **Consequences**
9. **Risks**
10. **Alternatives Rejected**
11. **Follow-On Considerations**

Plus the header metadata fields below.

### Provenance Block (CM-5 — mandatory)

Every candidate ADR begins with:

```
**Candidate Number:** CAND-<NNNN>
**Status:** Candidate
**Created:** <date>
**Provenance:**
  Origin: <programme | authority-act | strategic-work | unaffiliated>
  Source Refs: <references to analysis package, context package, commissions, prior ADRs — by reference>
  Disposition Authority: <external — recorded when dispositioned>
```

Optional fields, when applicable:

```
  Supersedes: <ADR identifier or CAND identifier>
  Disposition: <Accepted | Deferred | Rejected | Superseded — recorded only by external authority>
```

Rules:

- `Origin` records what initiated or produced the candidate. A candidate spanning multiple programmes or originating outside any programme is `unaffiliated` or `strategic-work` — no artificial programme ownership is invented (AS-T1-D4 §8).
- `Source Refs` are **by reference only** — cite paths and locators; do not copy content.
- `Disposition` is filled **only** by external authority. ADR-Draft never writes a disposition (AC-06 / T2-R6).

### Content Rules

- **Alternatives Rejected is a first-class section** (AS-T1-D2 O-1). `Options Considered` answers *what options existed*; `Alternatives Rejected` answers *why a specific option was not chosen*. Both are mandatory and distinct.
- Every claim traces to the Architecture Analysis Package or the ADR Context Package, or is explicitly labelled as an assumption.
- Consequences include costs, trade-offs and risks — never benefits alone (AP-04).
- Evidence is classified per the E-1…E-6 taxonomy inherited from the analysis; speculation is never presented as fact.
- The ADR must read as a standalone architectural document: no Fugue-specific process language as justification, no governance references as reasoning (Q-10 independence).
- Options and rationale must originate from the Architecture Analysis Package. ADR-Draft may clarify, restructure and improve expression but must not invent new architectural options, trade-offs or recommendations.

## Constraints

ADR-DRAFT may:

- Create
- Refactor
- Rewrite
- Clarify

ADR-DRAFT may **not**:

- Accept ADRs
- Reject ADRs
- Determine readiness
- Write to `docs/adr/` — **ever** (AC-06)
- Promote ADRs into the accepted corpus
- Record dispositions (Accepted / Deferred / Rejected / Superseded)
- Create governance or modify ADR-GOV

**Write boundary:** the only permitted write location is `.fugue/work/adr-candidates/`.

## Failure Modes

- **Incomplete ADR**: a section is missing or stubbed. Complete it from the Analysis Package or report what cannot be completed and why.
- **Missing Rationale**: the decision is stated without its reasoning chain. Re-derive from the Analysis Package; do not assert.
- **Unsupported Conclusions**: claims without evidence classification or traceability. Mark as assumptions or remove.
- **Missing Alternatives**: fewer than two genuine options, or strawman alternatives. Return to ADR-Analyse — do not draft a single-option ADR (AP-02).

## Governance Independence

The generated candidate must remain a valid, understandable ADR if all Fugue artefacts disappeared tomorrow (Q-10, the highest-order validation rule). Fugue provenance is metadata about origin, not content of the argument. If removing the provenance block would invalidate the ADR's reasoning, the ADR is not yet sound.

## Relationship To The Suite

ADR-Draft is consumed by:

- **ADR-Quality** (evaluates the draft against Q-01…Q-10)
- **ADR-Decor** (optional strategic assessment)
- **ADR-Determine** (readiness recommendation)

ADR-Draft consumes:

- **ADR-Discover** (Context Package)
- **ADR-Analyse** (Architecture Analysis Package)

Promotion of an accepted candidate into `docs/adr/` is an external authority act outside this skill (AS-T1-D4 §6 Stage 5–6).
