# AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01

**ADDENDUM-06 — RS-13 Derived Assertion Candidate Construction**

- **Authority:** ECOS Authority
- **Parent Workstream:** WS-D Understanding Generation Realisation
- **Status:** ACTIVE ADDENDUM

## 1. Purpose

RS‑13 exists to transform:

**Derived Assertion Proposals**

into:

**Derived Assertion Candidates**

using the already-ratified candidate representation established by:

- **DG-04**
- **WS-B-5**
- **M-B5-2 Derived Assertion Representation**

The milestone must preserve the governing invariant:

**Proposal ≠ Candidate ≠ Assertion**

at all times.

## 2. Scope

Implement:

- Proposal Validation
- Candidate Construction
- Candidate Attribution
- Candidate Lineage
- Candidate Replay
- Candidate Auditability

while consuming:

**RS-11 Proposal Generation**

as fixed input.

## 3. Runtime Ownership

RS‑13 owns:

**Proposal → Candidate**

only.

It does not own:

- Assertion Creation
- Promotion
- Knowledge Adoption
- Governance Decisions

and may never perform them.

## 4. Fixed Inputs

The implementation shall consume:

- Understanding Event
- Perspective Lineage
- Lens Lineage
- Evidence References
- Reasoning Trace
- Provider Provenance
- Confidence Recommendations

exactly as produced by prior runtime stages. No new derivation mechanism is authorised.

## 5. Deliverables

- WS-D-RS13-D1 Candidate Construction Model
- WS-D-RS13-D2 Candidate Validation Rules
- WS-D-RS13-D3 Candidate Replay Model
- WS-D-RS13-D4 Candidate Lineage Matrix
- WS-D-RS13-D5 Candidate Audit Report
- WS-D-RS13-D6 Candidate Verification Report

## 6. Candidate Invariants

**CI-1** A candidate shall contain: Content · Status · Lineage · Attribution · Evidence References — as defined by the ratified candidate shape.

**CI-2** Candidate lineage must reconstruct: Understanding Event · Produced By · Evidence References — at minimum.

**CI-3** A candidate is: Replayable · Attributable · Auditable.

**CI-4** A candidate is not: Knowledge · Assertion · Governance Outcome.

**CI-5** No candidate may self-promote.

## 7. Acceptance Criteria

- AC-RS13-1 Candidate construction operational.
- AC-RS13-2 Candidate lineage complete.
- AC-RS13-3 Candidate attribution complete.
- AC-RS13-4 Candidate replay complete.
- AC-RS13-5 Candidate audit complete.
- AC-RS13-6 Proposal → Candidate transformation reproducible.
- AC-RS13-7 Proposal ≠ Candidate preserved.
- AC-RS13-8 Candidate ≠ Assertion preserved.
- AC-RS13-9 No governance authority introduced.
- AC-RS13-10 No replay fabrication exists.

## 8. Golden Acceptance Tests

- RAT-RS13-G1 Proposal produces candidate.
- RAT-RS13-G2 Candidate lineage complete.
- RAT-RS13-G3 Candidate attribution complete.
- RAT-RS13-G4 Candidate replay complete.
- RAT-RS13-G5 Candidate audit reconstruction complete.
- RAT-RS13-G6 Proposal → Candidate mapping complete.

## 9. Dark-Path Tests

- RAT-RS13-D1 Proposal without confidence recommendation. Pass: Candidate valid.
- RAT-RS13-D2 Proposal with confidence absent. Pass: Absence preserved.
- RAT-RS13-D3 Historical Candidate replay. Pass: Equivalent reconstruction.
- RAT-RS13-D4 Candidate with minimal lawful lineage. Pass: Replay and audit succeed.

## 10. Failure Tests

- RAT-RS13-F1 Candidate fabricates lineage. Pass: Refused.
- RAT-RS13-F2 Candidate self-promotes. Pass: Refused.
- RAT-RS13-F3 Candidate becomes assertion automatically. Pass: Refused.
- RAT-RS13-F4 Governance information injected. Pass: Refused.
- RAT-RS13-F5 Replay fabricates candidate data. Pass: Refused.

## 11. Integration Tests

- RAT-RS13-I1 Result → Proposal → Candidate
- RAT-RS13-I2 Perspective → Proposal → Candidate
- RAT-RS13-I3 Lens → Proposal → Candidate
- RAT-RS13-I4 Event → Proposal → Candidate
- RAT-RS13-I5 Replay → Proposal → Candidate
- RAT-RS13-I6 Candidate → Future Engram Candidate Consumption (boundary verification only)

## 12. Verification Checklist

**Candidate**
- □ Candidate operational
- □ Candidate attributable
- □ Candidate replayable
- □ Candidate auditable

**Lineage**
- □ Event lineage present
- □ Provider lineage present
- □ Evidence lineage present
- □ Confidence lineage preserved

**Governance**
- □ No authority leakage
- □ No promotion path
- □ No assertion path

**Replay**
- □ Replay complete
- □ Replay deterministic
- □ No replay fabrication

## 13. Readiness Gate

RS‑13 may begin when:

- **RS-11 COMPLETE · ACCEPTED**
- **RS-9 COMPLETE · ACCEPTED**
- **RS-10 COMPLETE · ACCEPTED**

are recorded.

## 14. Authority Intent

RS‑11 answered: **What candidate knowledge might exist?**

RS‑13 answers: **How is that candidate knowledge represented, carried, replayed and audited?**

The milestone succeeds when candidates become first-class runtime artefacts while remaining clearly distinct from both proposals and assertions.

This preserves the programme's most important generation boundary:

**Understanding Proposes — Governance Decides.**
