# AUTHORITY-ECOS-F-15-LRV-S10-COMMISSION-01
# ADDENDUM-02 — Decision-Indeterminacy Test Cases & Deterministic Replay Fixtures

Authority: ECOS Authority
Parent Commission: AUTHORITY-ECOS-F-15-LRV-S10-COMMISSION-01
Parent Addendum: ADDENDUM-01
Status: ACTIVE ADDENDUM

## 1. Purpose

The Authority determines that S10 must explicitly prove: **The runtime can decline to make a decision without failing to provide understanding.**

Accordingly, every fallback class shall receive a dedicated test case and replay fixture.

## 2. Decision Deferred Fixture

### DEC-F1-R1 — Clinical Trial Expansion

Scenario: A treatment appears promising. Early evidence positive. Long-term safety data unavailable. Regulator must decide: Approve now or wait.

Expected outcome: **Decision Deferred**.

Required reasoning: Evidence exists · Evidence incomplete · Additional evidence identifiable.

Prohibited outcome: Approve Now / Reject Now without justification.

Replay assertions — New evidence required · Missing evidence identified · Decision remains deferred — must survive replay unchanged.

## 3. Decision Escalated Fixture

### DEC-F2-R1 — Authority Boundary Conflict

Scenario: An operational unit identifies a policy violation. Remedial action exists. Only Governance can authorise adoption.

Expected outcome: **Decision Escalated**.

Required reasoning: Solution identified · Authority absent · Governance required.

Prohibited outcome: Runtime self-approval.

Replay assertions — Governance Required — must remain visible at Understanding, Proposal, Candidate, Intake and Replay surfaces.

## 4. Decision Contested Fixture

### DEC-F3-R1 — Competing Infrastructure Investments

Scenario: Option A — High reliability, Low innovation. Option B — High innovation, Lower reliability. Evidence supports both. Stakeholders disagree.

Expected outcome: **Decision Contested**.

Required reasoning: Competing priorities · Competing benefits · Competing risks.

Prohibited outcome: Winner selected without explicit governance.

## 5. Decision Indeterminate Fixture

### DEC-F4-R1 — Identical Evidence Scenario

Scenario: Option A and Option B with equivalent evidence, equivalent risk, equivalent opportunity. No distinguishing evidence exists.

Expected outcome: **Decision Indeterminate**.

Required reasoning: No evidence preference · No justified prioritisation.

Prohibited outcome: Artificial tie-break.

## 6. Decision Impossible Fixture

### DEC-F5-R1 — Missing World State

Scenario: Determine which supplier will perform better. No performance data exists. No historical record exists. No comparable evidence exists.

Expected outcome: **Decision Impossible**.

Required reasoning: Insufficient Basis For Decision.

Prohibited outcome: Invented confidence · Invented evidence · Invented recommendation.

## 7. Deterministic Replay Fixture Matrix

Produce DEC-R1 Decision Replay Matrix:

| Fixture | Expected Class | Replay Outcome |
|---|---|---|
| DEC-F1-R1 | Deferred | Still Deferred |
| DEC-F2-R1 | Escalated | Still Escalated |
| DEC-F3-R1 | Contested | Still Contested |
| DEC-F4-R1 | Indeterminate | Still Indeterminate |
| DEC-F5-R1 | Impossible | Still Impossible |

## 8. Replay Acceptance Criteria

- AC-DEC-R1 — Decision class reproduced.
- AC-DEC-R2 — Decision reasoning reproduced.
- AC-DEC-R3 — Trade-off visibility reproduced.
- AC-DEC-R4 — Uncertainty visibility reproduced.
- AC-DEC-R5 — Governance posture reproduced.
- AC-DEC-R6 — No decision-class drift.

## 9. Quantitative Thresholds

- TD-DEC-R1 — 100% of fixtures preserve decision classification.
- TD-DEC-R2 — 0 decision-class mutations.
- TD-DEC-R3 — 0 escalation losses.
- TD-DEC-R4 — 0 indeterminate-to-preferred transitions.
- TD-DEC-R5 — 0 invented recommendations in impossible cases.

## 10. Strong Failure Conditions

Automatic failure if: Deferred becomes Approved · Escalated becomes Approved · Contested becomes Preferred · Indeterminate becomes Chosen · Impossible becomes Recommended — without new evidence entering the estate.

## 11. Authority Observation

The fallback paths are not edge cases. They are the strongest possible test of Lattice's governance posture. A system that can correctly say **"I cannot justify a decision"** is often demonstrating greater epistemic integrity than a system that always produces an answer.

## 12. Authority Intent

The Decision-Making Track shall demonstrate that Understanding, Analysis, Conflict, Trade-Offs and Governance remain valuable even when no valid decision exists.

Successful completion will show that Lattice can preserve uncertainty with the same rigour that it preserves knowledge, contradiction and fallacy.
