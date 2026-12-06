# AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01

**ADDENDUM-01 — WS-D Verification Matrix**

- **Authority:** ECOS Authority
- **Parent Workstream:** WS-D Understanding Generation Realisation
- **Status:** ACTIVE ADDENDUM

## 1. Purpose

WS‑D introduces the first execution path which can generate:

- **Understanding Results**
- **Derived Assertion Proposals**
- **Derived Assertion Candidates**
- **Engram Candidates**

The verification burden is therefore substantially higher than:

- **WS-B** (Foundation)
- **WS-C** (Behaviour)

because WS‑D is the first workstream capable of producing candidate knowledge artefacts.

Every milestone shall therefore include:

**Golden · Dark · Failure · Integration** verification.

## 2. Verification Categories

The following categories are mandatory for all WS‑D milestones.

- **Golden** — Verify intended generation behaviour.
- **Dark** — Verify disclosed-but-valid runtime postures.
- **Failure** — Verify fail-closed semantics.
- **Integration** — Verify end-to-end runtime chains.

## 3. Runtime Stage Verification Matrix

| Stage | Verification Requirement |
|---|---|
| **RS-7** | Reasoning Goal Replayability |
| **RS-8** | Understanding Strategy Replayability |
| **RS-9** | Provider Determinism & Attribution |
| **RS-10** | Understanding Result Integrity |
| **RS-11** | Proposal Generation Integrity |
| **RS-13** | Candidate Construction Integrity |
| **RS-14** | Engram Candidate Integrity |
| **RS-15** | Governance Handoff Integrity |

All stages must be demonstrably:

**Replayable · Attributable · Auditable**

## 4. Golden Test Matrix

**RAT-D-G1 — Reasoning Goal Resolution**

Verify: Working Set → Reasoning Goal. Pass: Reasoning Goal explainable.

**RAT-D-G2 — Strategy Resolution**

Verify: Reasoning Goal → Strategy. Pass: Strategy attributable.

**RAT-D-G3 — Provider Execution**

Verify: Strategy → Provider → Result. Pass: Provider provenance preserved.

**RAT-D-G4 — Proposal Production**

Verify: Understanding Result → Proposal. Pass: Proposal lineage complete.

**RAT-D-G5 — Candidate Construction**

Verify: Proposal → Candidate. Pass: Candidate attributable.

**RAT-D-G6 — Engram Candidate Construction**

Verify: Candidate → Engram Candidate. Pass: Engram lineage complete.

**RAT-D-G7 — Governance Handoff**

Verify: Engram Candidate → Governance. Pass: Handoff attributable.

**RAT-D-G8 — Replay**

Verify: Full Generation Chain Replay. Pass: Equivalent outcome.

## 5. Dark-Path Matrix

- **RAT-D-D1** — Missing Reasoning Goal. Pass: Disclosed failure.
- **RAT-D-D2** — Missing Strategy. Pass: Disclosed failure.
- **RAT-D-D3** — Provider Result = Empty. Pass: No fabricated proposal.
- **RAT-D-D4** — No Candidate Produced. Pass: Explicit result.
- **RAT-D-D5** — Generated Proposal With Confidence Absent. Pass: Absent remains absent.
- **RAT-D-D6** — Historical Replay. Pass: Historical chain reproduces.

## 6. Failure Matrix

- **RAT-D-F1** — Provider Creates Authority. Pass: Refused.
- **RAT-D-F2** — Proposal Self-Promotes. Pass: Refused.
- **RAT-D-F3** — Candidate Self-Promotes. Pass: Refused.
- **RAT-D-F4** — Confidence Governs Outcome. Pass: Refused.
- **RAT-D-F5** — Replay Fabrication. Pass: Refused.
- **RAT-D-F6** — Replay Mutation. Pass: Refused.
- **RAT-D-F7** — Visibility Bypass. Pass: Refused.
- **RAT-D-F8** — Governance Bypass. Pass: Refused.

## 7. Integration Matrix

- **RAT-D-I1** — Perspective → Working Set → Lens → Synthesis → Goal
- **RAT-D-I2** — Goal → Strategy → Provider → Result
- **RAT-D-I3** — Result → Proposal → Candidate
- **RAT-D-I4** — Candidate → Engram Candidate → Governance Handoff
- **RAT-D-I5** — Complete Replay Chain RS-3 through RS-15
- **RAT-D-I6** — Identity & Attribution Preservation across every stage
- **RAT-D-I7** — Confidence Preservation across every stage
- **RAT-D-I8** — Lineage Preservation across every stage

## 8. Verification Traceability Matrix

Produce:

**WS-D-VTM-01**

mapping:

**DG-04 · DG-10 · D13 · WS-B · WS-C**

requirements to executable tests.

Every acceptance criterion must map to at least one executable test.

## 9. Acceptance Thresholds

- **Golden** — 100% PASS. No exceptions.
- **Dark** — 100% PASS. All disclosed postures must remain replayable and attributable.
- **Failure** — 100% PASS. Any successful: Self promotion · Governance bypass · Replay fabrication · Confidence governance · Provider authority is automatic milestone failure.
- **Integration** — 100% PASS. No partial acceptance.

## 10. Workstream Success Criteria

WS‑D may only be recommended:

**COMPLETE · ACCEPTED**

when the runtime can answer:

- **What happened?**
- **Why did it happen?**
- **Who generated it?**
- **What confidence existed?**
- **What lineage existed?**
- **Why did governance receive it?**

through replay and audit alone.

## 11. Authority Intent

WS‑D is where:

**Interpretation**

becomes:

**Candidate Understanding.**

The verification matrix is therefore designed to ensure that every generated outcome remains:

**Attributable · Replayable · Explainable · Governable**

before ECOS‑F:15 proceeds into the maturity, re-evaluation and service layers.
