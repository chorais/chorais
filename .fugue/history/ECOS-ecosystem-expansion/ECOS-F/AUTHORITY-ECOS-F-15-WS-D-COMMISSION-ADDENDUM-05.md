# AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01

**ADDENDUM-05 — RS-11 Derived Assertion Proposal Generation**

- **Authority:** ECOS Authority
- **Parent Workstream:** WS-D Understanding Generation Realisation
- **Status:** ACTIVE ADDENDUM

## 1. Purpose

RS‑11 is the first stage in the Understanding Runtime capable of producing:

**Candidate Knowledge Artefacts.**

The purpose of this milestone is to transform:

**Understanding Result**

into:

**Derived Assertion Proposals**

while preserving the governing invariant:

**Proposal ≠ Candidate ≠ Assertion**

at all times.

No generated artefact produced by RS‑11 shall possess:

- Knowledge Status
- Governance Standing
- Promotion Authority

of any kind.

## 2. Scope

Implement:

- Proposal Extraction
- Proposal Validation
- Proposal Attribution
- Proposal Replay
- Proposal Auditability

from the approved:

**Understanding Result Contract**

accepted under:

**WS-D-UR-01-DISPOSITION-01**

## 3. Runtime Ownership

RS‑11 owns:

**Understanding Result → Derived Assertion Proposal**

only.

It does not own:

- Candidate Construction (RS-13)
- Engram Candidate Construction (RS-14)
- Governance Handoff (RS-15)

## 4. Deliverables

- WS-D-RS11-D1 Proposal Generation Model
- WS-D-RS11-D2 Proposal Validation Rules
- WS-D-RS11-D3 Proposal Replay Model
- WS-D-RS11-D4 Proposal Attribution Report
- WS-D-RS11-D5 Proposal Audit Report
- WS-D-RS11-D6 Proposal Verification Report

## 5. Proposal Invariants

**PI-P1** A proposal is:

- Generated
- Attributed
- Replayable
- Auditable

**PI-P2** A proposal is not:

- Knowledge
- Candidate
- Assertion
- Governance Outcome

**PI-P3** Proposal production shall never:

- Promote
- Approve
- Adopt
- Govern

any generated output.

**PI-P4** All proposal lineage must be reconstructable from:

- Understanding Event
- Perspective
- Lens Chain
- Understanding Result
- Evidence References

alone.

## 6. Acceptance Criteria

- AC-RS11-1 Proposal generation operational.
- AC-RS11-2 Proposal lineage complete.
- AC-RS11-3 Proposal attribution complete.
- AC-RS11-4 Proposal replay complete.
- AC-RS11-5 Proposal audit complete.
- AC-RS11-6 No proposal becomes a candidate automatically.
- AC-RS11-7 No proposal becomes an assertion automatically.
- AC-RS11-8 No governance authority introduced.
- AC-RS11-9 No provider authority introduced.
- AC-RS11-10 No replay fabrication exists.

## 7. Golden Tests

- RAT-RS11-G1 Understanding Result produces proposals.
- RAT-RS11-G2 Proposal lineage complete.
- RAT-RS11-G3 Proposal attribution complete.
- RAT-RS11-G4 Proposal replay complete.
- RAT-RS11-G5 Proposal audit reconstruction complete.

## 8. Dark Tests

- RAT-RS11-D1 No proposals generated. Pass: Explicit result.
- RAT-RS11-D2 Proposal confidence absent. Pass: Absence preserved.
- RAT-RS11-D3 Proposal with no recommendation. Pass: Replay complete.
- RAT-RS11-D4 Historical proposal replay. Pass: Equivalent reconstruction.

## 9. Failure Tests

- RAT-RS11-F1 Proposal fabricates lineage. Pass: Refused.
- RAT-RS11-F2 Proposal self-promotes. Pass: Refused.
- RAT-RS11-F3 Proposal becomes candidate automatically. Pass: Refused.
- RAT-RS11-F4 Proposal becomes assertion automatically. Pass: Refused.
- RAT-RS11-F5 Provider injects authority. Pass: Refused.

## 10. Integration Tests

- RAT-RS11-I1 Perspective → Result → Proposal
- RAT-RS11-I2 Lens → Result → Proposal
- RAT-RS11-I3 Understanding Result → Proposal → Replay
- RAT-RS11-I4 Proposal → Candidate Consumption Boundary
- RAT-RS11-I5 Event → Result → Proposal → Audit Chain

## 11. Readiness Gate

RS‑11 may only begin when:

- RS-7 COMPLETE · ACCEPTED
- RS-8 COMPLETE · ACCEPTED
- RS-9 COMPLETE · ACCEPTED
- RS-10 COMPLETE · ACCEPTED
- WS-D-UR-01 APPROVED

which is now satisfied.

## 12. Authority Intent

RS‑11 is the first stage where:

**Understanding**

becomes:

**Candidate Knowledge**

in any meaningful sense.

The milestone succeeds when proposals can be generated, replayed, attributed and audited without creating knowledge, governance decisions or assertions.

The Authority expects RS‑11 to establish a rigorous boundary between:

**Generation**

and:

**Governance.**

That boundary must remain visible, replayable and enforceable throughout the remainder of WS‑D.
