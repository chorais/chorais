AUTHORITY-ECOS-F-15-WS-E-3-COMMISSION-01
Review Candidate Generation

Authority: ECOS Authority
 Act ID: AUTHORITY-ECOS-F-15-WS-E-3-COMMISSION-01
 Programme: ECOS-F:15 Behaviour Realisation
 Status: COMMISSIONED
 Classification: Core WS‑E Behaviour Implementation

1. Purpose

WS‑E‑1 established:

Behaviour Contracts


WS‑E‑2 established:

Behaviour Contract Enforcement


WS‑E‑3 is the first behavioural milestone that produces:

Candidate Outcomes


under the revised behavioural architecture.

This milestone realises the first instance of the specialised branch:

Stimulus
→ Signal
→ Handler
→ Candidate
→ Governance
→ Evolution


while preserving the newly adopted universal model:

Stimulus
→ Signal
→ Handler
→ Classified Outcome


as the governing behavioural law.

2. Scope

Implement:

Review Candidate Production

Candidate Eligibility

Candidate De-duplication

Candidate Replay

Candidate Auditability

Candidate Governance Intake


for:

F-4
Review


family behaviour.

3. Explicit Limitation

This milestone does not implement:

Maturity Advancement

Knowledge Evolution

Trust Evolution

Discovery Evolution

Replay Execution


Those remain future WS‑E concerns.

4. Family Ownership

The Authority records:

F-4
Review


as the first family where:

Candidate Production


is required rather than optional.

The milestone therefore focuses exclusively on Review-family candidate generation.

5. Deliverables
WS-E-3-D1

Review Candidate Production Model

WS-E-3-D2

Candidate Eligibility Rules

WS-E-3-D3

Candidate Governance Intake Rules

WS-E-3-D4

Candidate Replay Model

WS-E-3-D5

Review Candidate Audit Report

WS-E-3-D6

Review Candidate Verification Report

6. Candidate Production Rules
RC-1

Every candidate must originate from:

A lawful stimulus

A lawful signal

A lawful handler

RC-2

Candidate generation must preserve:

RL-1
Durable Witness


requirements.

RC-3

Review candidacy is:

Governance-Eligible


but not:

Governance-Approved.

RC-4

Candidate production may never:

Approve

Promote

Adopt

Assert


anything.

7. Acceptance Criteria
AC-E3-1

Review Candidate generation operational.

AC-E3-2

Candidate eligibility operational.

AC-E3-3

Candidate lineage complete.

AC-E3-4

Candidate attribution complete.

AC-E3-5

Candidate replay complete.

AC-E3-6

Candidate audit complete.

AC-E3-7

Candidate governance intake operational.

AC-E3-8

Governance boundary preserved.

AC-E3-9

No duplicate-candidate ambiguity exists.

AC-E3-10

No silent candidate loss exists.

AC-E3-11

RL‑1 preserved.

AC-E3-12

RL‑2 preserved.

8. Golden Acceptance Tests
RAT-E3-G1

Stimulus produces Review Candidate.

RAT-E3-G2

Candidate lineage preserved.

RAT-E3-G3

Candidate attribution preserved.

RAT-E3-G4

Candidate governance intake produced.

RAT-E3-G5

Candidate replay reproduces outcome.

RAT-E3-G6

Candidate audit reconstruction succeeds.

9. Dark-Path Tests
RAT-E3-D1

Duplicate stimulus.

Pass:

Recorded de-duplication.

RAT-E3-D2

Historical candidate replay.

Pass:

Equivalent reconstruction.

RAT-E3-D3

Minimal lawful lineage.

Pass:

Candidate valid.

RAT-E3-D4

Candidate already under review.

Pass:

Recorded operational outcome.

10. Failure Tests
RAT-E3-F1

Candidate without lineage.

Pass:

Refused.

RAT-E3-F2

Candidate without attribution.

Pass:

Refused.

RAT-E3-F3

Review candidate self-promotes.

Pass:

Refused.

RAT-E3-F4

Review candidate becomes assertion.

Pass:

Refused.

RAT-E3-F5

Governance metadata injected.

Pass:

Refused.

RAT-E3-F6

Replay fabricates candidate.

Pass:

Refused.

11. Integration Tests
RAT-E3-I1

Stimulus → Signal → Handler → Candidate

RAT-E3-I2

Candidate → Governance Intake

RAT-E3-I3

Candidate → Replay

RAT-E3-I4

Candidate → Audit

RAT-E3-I5

Candidate → Future Evolution Consumption

(boundary verification only)

12. Acceptance Gates
Gate A
Candidate Production

Question:

Can Review Signals
produce valid Candidates?

Gate B
Candidate Integrity

Question:

Are lineage,
attribution
and replay preserved?

Gate C
Governance Intake

Question:

Can Governance
receive the candidate?

Gate D
Replay

Question:

Can the candidate replay?

Gate E
Governance Boundary

Question:

Has Governance
remained outside the runtime?

13. Automatic Failure Conditions

WS‑E‑3 automatically fails if:

Candidate becomes Assertion

Candidate becomes Governance Outcome

Replay fabricates lineage

Replay fabricates attribution

Governance metadata accepted

RL-1 violated

RL-2 violated


regardless of all other results.

14. Authority Intent

WS‑E‑3 is the first milestone where the revised behavioural architecture produces governance-bound artefacts.

The Authority expects the runtime to demonstrate:

Behaviour
→ Candidate


without collapsing into:

Behaviour
→ Governance


The milestone succeeds when Review-family signals become capable of producing replayable, attributable and auditable candidates while remaining fully subordinate to governance decision-making.

This is the first operational implementation of the specialised branch:

Candidate
→ Governance
→ Evolution


identified by the architecture review and assumption challenge.
