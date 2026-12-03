# AUTHORITY-ECOS-F-15-OPENING-COMMISSION-REVIEW-DISPOSITION-01

**Authority:** ECOS Authority
**Parent Act:** AUTHORITY-ECOS-F-15-OPENING-COMMISSION-01
**Disposition:** RETURN FOR AMENDMENT
**Status:** DISPOSITIONED — amendments A-1..A-5 applied in Commission Rev B
**Reviewed against:** AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01, F14-RC-D6, COND-CLOSE-1/2/3, WTW-10 Option A

---

## Findings Acceptance

The Authority accepts findings **F-1, F-2 and F-3** as blocking defects against the commission text.

The Authority accepts findings **F-4 and F-5** as required amendments.

No objection is raised against the tranche structure, sequencing model, dependency analysis, workstream composition, or planning baseline.

The Commission may proceed once the amendments below are incorporated.

---

## Amendment A-1 — Boundary Integrity Restoration

The Authority accepts finding F-1.

The current draft silently drops **Roles** and **Permissions** from the execution scope despite their presence in the adopted F14-RC-D6 boundary. This violates COND-CLOSE-2 and the commission's own Section 2 rule.

**Required Amendment — WS-B scope:**

From:
- Identity
- Attribution
- Understanding Event Materialisation
- Engram Contract Completion
- Confidence Formalisation

To:
- Identity
- Roles
- Permissions
- Attribution
- Understanding Event Materialisation
- Engram Contract Completion
- Confidence Formalisation

**Required Success Criterion Amendment:** SC-15-J replaced with:

> SC-15-J — Identity, Roles, Permissions, Attribution — implemented on interpretive surfaces.

## Amendment A-2 — Understanding Services Evidence Requirement

The Authority accepts finding F-2.

Either SC-15-M (Understanding Services Operational) shall be added, or SC-15-L shall be expanded to explicitly include Understanding Services.

**Authority preference: SC-15-M**, because it preserves traceability.

## Amendment A-3 — Runtime Flow Correction

The Authority accepts finding F-3.

The term "Governed Promotion" is undefined by the governing corpus.

**Required Amendment:** Section 5 runtime flow shall be amended — "Governed Promotion" replaced by language grounded in **IA-05, ADR-0116, ADR-0118** (candidate outputs and owning-system governance). The runtime must not introduce a new undefined governance surface.

## Amendment A-4 — F:13 Sequencing Clarification

The Authority accepts finding F-4.

**WS-A-D8 shall include:** Ratify or correct the Governing Principle's F:13 posture before any F:15 exit criterion may be considered satisfied. **This does not block opening. It does block closure.**

## Amendment A-5 — Scenario Corpus Change Control

The Authority accepts finding F-5.

**WS-E entry criteria shall include:** Any modification to Scenario Corpus behaviour requires an explicit reviewable corpus-change act under COND-DS-C. Interpretive Discovery may not silently alter LS-1..LS-7 or G-1..G-10 without recorded review.

---

## Additional Authority Determination — WS-A-D13 Confirmed Critical

The Authority concurs with the reconciliation assessment. **Confidence Behaviour is promoted to Critical Foundational Determination** because it directly influences: Perspective Execution, Lens Execution, Understanding Generation, Derived Assertions, Engram Production, Engram Maturity, Re-Evaluation, Confidence-Aware Retrieval, Interpretive Discovery.

No implementation of these behaviours shall assume confidence semantics before WS-A-D13 is completed.

---

## Planning Outcome

Subject to amendments A-1 through A-5, AUTHORITY-ECOS-F-15-OPENING-COMMISSION-01 is considered structurally sound and aligned with F14-RC-D6, COND-CLOSE-1, COND-CLOSE-2, COND-CLOSE-3, WTW-10 Option A and AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01. No further planning reconciliation is required before opening.

**Authority position on remaining blocking conceptual questions:**

1. Confidence Behaviour
2. Signal Class & Signal Fidelity
3. Mutability Law
4. Understanding Event Materialisation

Everything else appears sufficiently defined to move into implementation once those determinations are made.
