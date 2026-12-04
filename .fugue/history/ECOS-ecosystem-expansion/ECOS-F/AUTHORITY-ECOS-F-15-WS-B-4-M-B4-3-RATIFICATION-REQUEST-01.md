AUTHORITY-ECOS-F-15-WS-B-4-M-B4-3-RATIFICATION-REQUEST-01
Signal and Confidence Complete Ratification Package

Authority: ECOS Authority
 Workstream: WS-B-4 Understanding Event Materialisation
 Milestone: M-B4-3
 Status: RATIFICATION REQUEST

Purpose

The Authority is requested to ratify the implementation interpretations adopted during M-B4-3 and record future review items arising from IA-06 alignment analysis.

The implementation successfully satisfies:

IMP-D3
Signal Carriage

IMP-D4
Understanding Confidence Carriage


and all:

RAT-B4-3-1
through
RAT-B4-3-21


acceptance tests.

However, several implementation interpretations extend beyond explicit IA-06 language and therefore require visible Authority acknowledgement.

Ratification Request A
Concurrent / Asynchronous / Deterministic Dispatch

The implementation reconciles:

Concurrent

Asynchronous

Deterministic Persistence


as:

Synchronous per envelope

Bounded concurrent handlers

Deterministic event ordering


with:

Per-event generation ordering preserved

Registration-order serial mode supported


and no guarantee of cross-event ordering.

Requested Authority Determination
RAT-A

Approve

Modify

Reject

Ratification Request B
Stimulus Replay Extension

The implementation allows:

Historical Observation

Replay Observation


to coexist as separate sources.

This creates replayable stimulus behaviour which IA-06 does not explicitly provide.

Requested Authority Determination
RAT-B

Approve

Modify

Reject

Ratification Request C
Label-Based Family Model

The implementation adopts:

Family-by-labelling

Type
+
Category


rather than a dedicated type hierarchy.

This satisfies IA-06 through composition rather than inheritance.

Requested Authority Determination
RAT-C

Approve

Modify

Reject

Future Authority Review Register

The following items are not blockers for F:15 execution but are considered future Authority review concerns.

FAR-1
Stimulus Replay Doctrine

Source:

R-2


Current status:

F:15 Extension


Question:

Should replay become
a formal IA-06 capability?


Source evidence:

FAR-2
Stimulus Family Hierarchy Shape

Source:

R-5


Current status:

Composition Model


Question:

Should future event-family growth
remain label-driven,

or require
a formal hierarchy?


Source evidence:

FAR-3
Deterministic Ordering Scope

Source:

R-6


Current status:

Per-event ordering guaranteed

Cross-event ordering unspecified


Question:

Should ordering remain:

Implementation Constraint

or

Authority Doctrine?


Source evidence:

Authority Recommendation

The implementation evidence strongly supports ratification because:

Observation remains separate
from Interpretation.

Interpretation remains separate
from Governance.

Signals remain Observational.

Replay remains Auditable.

Knowledge correctness remains
independent of signal delivery.


which aligns with the core principles of IA-06.
