AUTHORITY-ECOS-F-15-DG-10-COMMISSION-01
ADDENDUM-03
Failure, Retry and Recovery Rules

Authority: ECOS Authority
 Parent Act: AUTHORITY-ECOS-F-15-DG-10-COMMISSION-01
 Status: ACTIVE ADDENDUM

Purpose

The Understanding Runtime shall define:

Success Behaviour

Failure Behaviour

Retry Behaviour

Recovery Behaviour


for every runtime stage.

A runtime that defines only happy-path execution is considered incomplete.

Additional Deliverable

Produce:

DG10-D13
Failure, Retry and Recovery Matrix

Required Structure
Stage	Failure Modes	Retryable	Recovery Method	Escalation Route
Mandatory Questions
FRR-1
What constitutes failure?

FRR-2
What failures are retryable?

FRR-3
What failures require a new
Understanding Event?

FRR-4
When must execution abort?

FRR-5
When must execution escalate?

Binding Constraints

Runtime failures shall never:

Mutate Knowledge

Mutate Confidence

Mutate Engrams

Mutate Assertions


directly.

Recovery occurs through:

New Events

Replay

Governance


only.

Runtime Failure Classes

At minimum:

Input Failure

Identity Failure

Visibility Failure

Discovery Failure

Lens Failure

Provider Failure

Confidence Failure

Governance Failure

Replay Failure

Construction Failure


shall be analysed.

Authority Intent

The runtime must fail honestly.

It must never:

Invent Results

Skip Stages

Bypass Governance

Bypass Visibility


in order to complete execution.
