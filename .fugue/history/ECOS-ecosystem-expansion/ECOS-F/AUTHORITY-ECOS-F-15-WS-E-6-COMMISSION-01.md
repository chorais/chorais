AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01
Governance Decision Execution

Authority: ECOS Authority
 Act ID: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01
 Programme: ECOS-F:15 Behaviour Realisation
 Status: COMMISSIONED
 Classification: Evolution Execution Layer

1. Purpose

The Authority determines that a major architectural gap remains.

The runtime can now produce:

Review Candidates

Re-Evaluation Candidates

Maturity Candidates


and can deliver them to governance.

What is not yet realised is:

What happens
after governance decides?


WS‑E‑6 therefore exists to realise:

Governance Decision Execution


while preserving:

Runtime
≠
Governance

Candidate
≠
Decision

Decision
≠
Execution


as distinct concerns.

2. Core Review Question

The milestone must answer:

How are governance-approved
recommendations executed?


without collapsing governance into runtime behaviour.

3. Scope

Implement:

Decision Intake

Decision Classification

Decision Consequence Mapping

Decision Execution Candidates

Evolution Execution

Execution Replay

Execution Audit


after governance has already reached a decision.

4. Candidate Types Review

The Authority directs production of a definitive:

Candidate Type Matrix


covering all currently realised candidate-producing branches.

Minimum scope:

Review Candidate

Re-Evaluation Candidate

Maturity Candidate


and any others discovered in the estate.

5. Candidate → Consequence Mapping

Produce:

WS-E-6-D1

Candidate Consequence Matrix

For every candidate type identify:

Candidate Type

Possible Governance Decisions

Possible Consequences

Execution Mechanism

Replay Requirements

6. Governance Decision Model

The review shall explicitly define:

GD-1

Accepted

GD-2

Rejected

GD-3

Deferred

GD-4

Superseded

GD-5

Expired

as first-class governance dispositions.

7. Promotion Policy Review

The Authority requires explicit evaluation of:

Automatic Promotion

Manual Promotion

Human Review Promotion


before implementation proceeds.

PP-1

Automatic Promotion

Question:

Can any candidate type
be safely promoted automatically?

PP-2

Manual Promotion

Question:

Which outcomes require
operator execution?

PP-3

Human Review

Question:

Which outcomes require
deliberate governance review?

8. Promotion Classification Matrix

Produce:

WS-E-6-D2

Promotion Policy Matrix

For every candidate class:

Candidate	Automatic	Manual	Governance Review	Reason

The matrix must explicitly justify every automatic path.

9. Default Safety Rule

Until positively justified otherwise:

Human Review Required


shall be the default classification.

Automatic pathways must be justified.

They shall never be assumed.

10. Execution Consequence Classes

Evaluate and classify:

Knowledge Consequences

Lifecycle Consequences

Maturity Consequences

Confidence Consequences

Relationship Consequences

Trust Consequences


where applicable.

11. Deliverables
WS-E-6-D1

Candidate Consequence Matrix

WS-E-6-D2

Promotion Policy Matrix

WS-E-6-D3

Governance Decision Model

WS-E-6-D4

Decision Execution Model

WS-E-6-D5

Execution Replay Model

WS-E-6-D6

Execution Audit Report

WS-E-6-D7

Decision Execution Verification Report

12. Acceptance Criteria
AC-E6-1

Governance decisions classified.

AC-E6-2

Decision consequences classified.

AC-E6-3

Execution model operational.

AC-E6-4

Replay operational.

AC-E6-5

Audit operational.

AC-E6-6

Candidate → Consequence mapping complete.

AC-E6-7

Promotion classifications complete.

AC-E6-8

Governance remains external.

AC-E6-9

No execution path bypasses governance.

AC-E6-10

No automatic promotion exists without explicit justification.

AC-E6-11

Execution lineage complete.

AC-E6-12

The model supports future Replay and Discovery behaviours.

13. Explicit Review Requirement

The Authority does not assume:

Every candidate
requires governance review.


Nor does it assume:

Any candidate
may be promoted automatically.


The implementation must prove either position.

14. Failure Conditions

WS‑E‑6 automatically fails if:

Governance decisions appear
inside the runtime

Execution bypasses governance

Promotion occurs without policy

Lineage is lost

Replay cannot reconstruct execution


regardless of all other results.

15. Relationship To WS-E-7

The Authority records:

WS-E-6
answers:

What happens
after governance decides?

WS-E-7
answers:

What should be discovered next?


and therefore WS‑E‑6 must precede WS‑E‑7.

16. Authority Intent

Until now WS‑E has realised:

Contracts

Enforcement

Review

Re-Evaluation

Maturity


all of which produce governance-bound candidates.

WS‑E‑6 realises:

Decision Execution.


The milestone succeeds when the platform can answer:

A governance decision was made.

What changes now?


through replayable, auditable and attributable execution paths while preserving the governing doctrine:

Understanding Proposes

Governance Decides

Execution Realises.

---

AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01
ADDENDUM-01
Replay Sequencing, Decision Execution Safeguards & Verification Matrix

Authority: ECOS Authority
 Parent Workstream: WS-E-6 Governance Decision Execution
 Status: ACTIVE ADDENDUM

1. Purpose

WS‑E‑6 is the first milestone that may cause:

A Governance Decision

to produce

A Runtime Consequence.


Accordingly, this milestone carries the highest governance burden of any WS‑E implementation completed to date.

The Authority therefore requires:

Replay Sequencing

Decision Safeguards

Promotion Controls

Execution Verification


to be explicitly defined before implementation.

2. Replay Sequencing Rationale

The Authority records:

Replay
must explain execution.

Execution
must never explain replay.


The execution path therefore becomes:

Candidate
    ↓
Governance Decision
    ↓
Decision Execution Package
    ↓
Evolution Consequence


and replay shall always reconstruct in that order.

3. Sequencing Requirements
RSQ-1

Replay must reconstruct:

Candidate

Decision

Execution

Outcome


in that order.

RSQ-2

No replay may begin from:

Outcome Only


or:

Execution Only.


A replay must always demonstrate:

Why the Consequence Exists.

RSQ-3

Execution consequences must carry:

Decision Reference

Decision Identity

Decision Timestamp

Decision Provenance


sufficient for full replay.

4. Decision Classes

The review shall define and implement:

GD-1

Accepted

GD-2

Rejected

GD-3

Deferred

GD-4

Superseded

GD-5

Expired

The runtime shall not create additional governance states.

5. Promotion Policy Framework

The Authority determines that:

Promotion


cannot be treated as a single action.

The review must therefore classify every promoted outcome into exactly one category.

PP-A
Automatic Promotion

Candidate class may execute automatically.

PP-B
Managed Promotion

Candidate class may execute automatically only when:

Pre-Declared Policy


permits execution.

PP-C
Human Review Promotion

Candidate class requires explicit governance review and approval.

6. Default Rule

Every candidate class shall default to:

PP-C
Human Review Required


until justification is provided.

No candidate class may begin as:

PP-A


by default.

7. Candidate Promotion Matrix

Produce:

WS-E6-D8

Promotion Classification Matrix

For every candidate type define:

Candidate Type	PP-A	PP-B	PP-C	Justification

No row may be left blank.

8. Automatic Promotion Safeguards

For any candidate proposed as:

PP-A


the review must demonstrate:

APS-1
Replay Complete

APS-2
Audit Complete

APS-3
No Governance Ambiguity

APS-4
Reversible Consequence


or explicit justification for irreversibility.

APS-5
No Knowledge Mutation


without governance approval.

Failure of any safeguard forbids PP‑A classification.

9. Strong Acceptance Criteria
AC-E6-1

Governance decision classes operational.

AC-E6-2

Candidate → Consequence mapping complete.

AC-E6-3

Decision execution operational.

AC-E6-4

Execution replay operational.

AC-E6-5

Execution audit operational.

AC-E6-6

Promotion classifications complete.

AC-E6-7

Automatic promotion safeguards verified.

AC-E6-8

All execution lineage complete.

AC-E6-9

No execution path bypasses governance.

AC-E6-10

No decision may execute without a recorded decision source.

AC-E6-11

Replay can reconstruct:

Candidate
→ Decision
→ Execution
→ Outcome


for every execution.

AC-E6-12

Runtime remains non-governative.

AC-E6-13

Execution remains attributable.

AC-E6-14

Execution remains auditable.

AC-E6-15

Execution remains replayable.

10. Golden Acceptance Tests
RAT-E6-G1

Accepted Review Candidate → lawful consequence.

RAT-E6-G2

Accepted Re-Evaluation Candidate → lawful consequence.

RAT-E6-G3

Accepted Maturity Candidate → lawful consequence.

RAT-E6-G4

Decision replay reproduces execution.

RAT-E6-G5

Execution audit reconstructs candidate history.

RAT-E6-G6

Candidate → Decision → Execution lineage complete.

RAT-E6-G7

Promotion classification matrix complete.

11. Dark Tests
RAT-E6-D1

Deferred decision.

Pass:

No execution.

RAT-E6-D2

Expired decision.

Pass:

No execution.

RAT-E6-D3

Superseded decision.

Pass:

Only successor active.

RAT-E6-D4

Historical execution replay.

Pass:

Equivalent reconstruction.

RAT-E6-D5

Policy-managed execution unavailable.

Pass:

Decision retained.

Execution absent.

12. Failure Tests
RAT-E6-F1

Execution without decision.

Pass:

Refused.

RAT-E6-F2

Execution without lineage.

Pass:

Refused.

RAT-E6-F3

Execution bypasses governance.

Pass:

Refused.

RAT-E6-F4

Automatic promotion without safeguards.

Pass:

Refused.

RAT-E6-F5

Execution fabricates authority.

Pass:

Refused.

RAT-E6-F6

Replay fabricates execution outcome.

Pass:

Refused.

13. Integration Tests
RAT-E6-I1

Candidate → Governance Decision → Execution

RAT-E6-I2

Decision → Execution → Replay

RAT-E6-I3

Decision → Execution → Audit

RAT-E6-I4

Review Candidate → Decision Execution

RAT-E6-I5

Re-Evaluation Candidate → Decision Execution

RAT-E6-I6

Maturity Candidate → Decision Execution

RAT-E6-I7

Execution → Future Discovery Consumption

(boundary verification only)

14. Authority Decision Threshold

The Authority may not issue:

PASS


unless:

100% Golden Tests PASS

100% Dark Tests PASS

100% Failure Tests PASS

100% Integration Tests PASS


and every:

AC-E6-1
through
AC-E6-15


is explicitly evidenced.

15. Authority Intent

WS‑E‑3 demonstrated:

Review Candidates


WS‑E‑4 demonstrated:

Re-Evaluation Candidates


WS‑E‑5 demonstrated:

Maturity Candidates


WS‑E‑6 must demonstrate:

What happens
after Governance decides.


The milestone succeeds only when:

Candidate
→ Decision
→ Execution
→ Outcome


becomes replayable, attributable, auditable and governance-bound, while preserving the governing doctrine:

Understanding Proposes

Governance Decides

Execution Realises.

---

AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01
ADDENDUM-02
Rollback, Compensation, Concurrency, Execution Safety & Evidence Requirements

Authority: ECOS Authority
 Parent Workstream: WS-E-6 Governance Decision Execution
 Status: ACTIVE ADDENDUM

1. Purpose

The Authority determines that WS‑E‑6 is the first workstream capable of causing:

Governance Decision
        ↓
Execution Consequence


and is therefore the highest-risk behavioural milestone implemented to date.

Accordingly, WS‑E‑6 must explicitly address:

Rollback

Compensation

Duplicate Execution

Concurrency

Idempotency

Execution Evidence


before implementation proceeds.

2. Execution Safety Principle

The Authority adopts:

Every execution
must be replayable.

Every replay
must be explainable.

Every consequence
must be attributable.


and:

No consequence
may execute twice
without explicit policy.

3. Rollback vs Compensation

The Authority differentiates:

RB-1
Rollback

Definition:

The achieved state
is removed
and restored.


Examples:

Transient Runtime State

Dispatch State

Execution Scheduling State

RB-2
Compensation

Definition:

A new action
counteracts
a previous action.


Examples:

Maturity Advanced
→ Maturity Reversal Candidate

Relationship Established
→ Relationship Correction Candidate

Trust Raised
→ Trust Reduction Candidate

4. Governing Rule

The Authority determines:

Durable Knowledge
must use Compensation.

Transient Execution State
may use Rollback.


No direct rollback of durable knowledge is authorised.

This remains consistent with:

MUT-1..8


and:

Understanding Proposes

Governance Decides

Execution Realises.

5. Concurrency Model Review

All execution consequences shall be classified as:

CM-1
Single Execution


One decision may produce one execution.

CM-2
Idempotent Execution


Repeated execution produces the same outcome.

CM-3
Exclusive Execution


Mutually exclusive with another execution.

CM-4
Competing Execution


Multiple executions may exist simultaneously and must be resolved.

6. Duplicate Execution Safeguards

For every execution type define:

Execution Identity

Execution Source

Execution Digest

Execution Status


and prove:

Duplicate Detection

Duplicate Suppression

Duplicate Replay


behaviour.

7. Compensation Catalogue

Produce:

WS-E6-D9

Compensation Matrix

For every execution consequence identify:

Rollback Allowed?

Compensation Required?

Compensation Type?

Replay Consequences?

8. Concurrency Catalogue

Produce:

WS-E6-D10

Execution Concurrency Matrix

For every execution type identify:

CM-1

CM-2

CM-3

CM-4


classification.

9. Acceptance Criteria
AC-E6-16

Execution identity operational.

AC-E6-17

Duplicate execution detection operational.

AC-E6-18

Duplicate execution suppression operational.

AC-E6-19

Rollback policy defined.

AC-E6-20

Compensation policy defined.

AC-E6-21

Durable-knowledge compensation model operational.

AC-E6-22

Execution concurrency model operational.

AC-E6-23

Execution idempotency verified.

AC-E6-24

Execution replay remains correct under duplicate attempts.

AC-E6-25

No durable rollback path exists.

10. Golden Tests
RAT-E6-G8

Single approved decision executes once.

RAT-E6-G9

Idempotent replay of execution.

RAT-E6-G10

Duplicate execution suppressed.

RAT-E6-G11

Compensation candidate generated correctly.

RAT-E6-G12

Execution identity replayable.

11. Dark Tests
RAT-E6-D6

Execution already completed.

Pass:

Recorded operational outcome.

RAT-E6-D7

Duplicate decision replay.

Pass:

Original execution preserved.

RAT-E6-D8

Compensation candidate already pending.

Pass:

No duplicate compensation.

RAT-E6-D9

Concurrency conflict.

Pass:

Explicitly classified.

12. Failure Tests
RAT-E6-F7

Duplicate execution succeeds twice.

Pass:

Refused.

RAT-E6-F8

Durable rollback attempted.

Pass:

Refused.

RAT-E6-F9

Compensation bypassed.

Pass:

Refused.

RAT-E6-F10

Execution identity fabricated.

Pass:

Refused.

RAT-E6-F11

Replay accepts divergent execution identity.

Pass:

Refused.

13. Strong Evidence Requirements

Every acceptance criterion must produce:

Executable Test

Implementation Surface

Replay Evidence

Audit Evidence


simultaneously.

No criterion may be satisfied by narrative explanation alone.

14. Evidence Traceability Matrix

Produce:

WS-E6-TM-01

Acceptance Traceability Matrix

For every:

AC-E6-1
through
AC-E6-25


map:

Test

Implementation Surface

Audit Surface

Replay Surface


with no omissions.

15. Decision Thresholds
PASS

Requires:

All AC-E6-1..25 SATISFIED

All Gates PASS

All Golden Tests PASS

All Dark Tests PASS

All Failure Tests PASS

All Integration Tests PASS


and:

Execution Consequences
fully reconstructable.

PASS WITH CONDITIONS

Requires:

No execution-risk defect

Explicit remediation path

No replay defect

RETURN FOR AMENDMENT

Required if:

Execution identity ambiguous

Compensation undefined

Concurrency undefined

Traceability incomplete

REJECT

Required if:

Governance bypass exists

Execution duplicates succeed

Durable rollback exists

Replay cannot reconstruct execution

16. Authority Intent

WS‑E‑6 is no longer about:

Should Governance Decide?


That question has already been answered.

WS‑E‑6 is about:

Governance Decided.

What actually happens now?


The Authority expects the implementation to make execution:

Replayable

Auditable

Idempotent

Compensatable

Governance-Bound


and to prove those properties through executable evidence rather than architectural argument.
