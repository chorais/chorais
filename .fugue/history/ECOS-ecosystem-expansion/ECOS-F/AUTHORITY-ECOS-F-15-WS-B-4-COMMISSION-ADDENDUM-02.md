AUTHORITY-ECOS-F-15-WS-B-4-COMMISSION-01
ADDENDUM-02
M-B4-2 Persistence Complete

Authority: ECOS Authority
 Parent Workstream: WS-B-4 Understanding Event Materialisation
 Milestone: M-B4-2 Persistence Complete
 Status: ACTIVE ADDENDUM

1. Purpose

M-B4-2 exists to transform the completed Understanding Event contract into a fully persisted runtime artefact.

The objective is:

Contract
→ Persistence
→ Resolution
→ Replay Readiness


The milestone shall not introduce:

New semantics

New event fields

New lifecycle rules


All semantics are fixed by:

DG-03

DG-08

DG-10

2. Implementation Checklist
Persistence Layer
□ Persist FA-UNDERSTANDING-EVENT

□ Resolve FA-UNDERSTANDING-EVENT

□ Query FA-UNDERSTANDING-EVENT

□ Enumerate FA-UNDERSTANDING-EVENT

□ Reload FA-UNDERSTANDING-EVENT

Provider Coverage
□ Filesystem persistence

□ SQLite persistence

□ PostgreSQL persistence


All providers must produce:

Equivalent Event Behaviour

Signal Carriage
□ Signal carriage persisted

□ Signal carriage reloaded

□ Signal carriage replayable

□ Signal lineage intact

Understanding Confidence
□ Event confidence persisted

□ Event confidence reloadable

□ Candidate confidence derivable

□ Event remains authoritative copy

Attribution
□ Requested By persisted

□ Executed By persisted

□ Reviewed By persisted

□ Approved By persisted

□ Provider Identity persisted

□ Determinism Profile persisted

Replay Inputs
□ Perspective persisted

□ Perspective Contributors persisted

□ Lens Chain persisted

□ Lens Versions persisted

□ Ordering persisted

□ Flow Type persisted

□ Signals persisted

□ Confidence persisted

□ Conflict Record persisted

Replay Readiness
□ Event load sufficient for replay

□ No external reconstruction required

□ Event acts as replay anchor

Placeholder Retirement
□ Placeholder prohibited

□ Runtime assertions enforce prohibition

□ Regression tests enforce prohibition

3. Explicit Absence Model
Understanding Confidence

Authority clarification expanding DP-UE-D.

ACM-1

Understanding Confidence is represented as:

Present
Absent


before any future maturity models exist.

ACM-2

The canonical persistence model shall support:

Confidence Present

Confidence Absent


without coercion.

ACM-3

The following are prohibited:

Null replacement by 0.0

Null replacement by 1.0

Null replacement by defaults

Silent confidence fabrication

ACM-4

Interpretation:

0.0
=
Confidence exists
and is extremely low

Absent
=
No confidence judgement exists


These are distinct states.

ACM-5

Replay preserves:

Present

Absent


exactly.

Replay must never infer confidence.

ACM-6

Any event created through:

Provider Failure

Partial Understanding

Confidence Failure


may legitimately contain:

Understanding Confidence
=
Absent


provided all DG-10 provenance remains complete.

4. Acceptance Tests
RAT-B4-2-1
Persist Event
Create Event

Persist Event

Resolve Event


Pass:

Same Event Id returned.

RAT-B4-2-2
Reload Event
Create Event

Persist Event

Reload Event


Pass:

All mandatory fields preserved.

RAT-B4-2-3
Signal Persistence
Persist Signal Carriage

Reload Event


Pass:

Signals unchanged.

RAT-B4-2-4
Confidence Persistence
Persist Event
with confidence

Reload Event


Pass:

Confidence unchanged.

RAT-B4-2-5
Confidence Absence Persistence
Persist Event
without confidence

Reload Event


Pass:

Confidence remains absent.

RAT-B4-2-6
Provider Equivalence

Run:

Filesystem

SQLite

Postgres


Pass:

Equivalent Event behaviour.

RAT-B4-2-7
Replay Input Completeness

Load Event.

Pass:

All replay inputs present.

RAT-B4-2-8
Placeholder Refusal

Attempt:

fa-understanding-event-000


Pass:

Typed refusal.

No persistence.

RAT-B4-2-9
Attribution Completeness

Persist Event.

Pass:

All mandatory attribution fields present.

RAT-B4-2-10
Round-Trip Fidelity
Create

Persist

Reload

Replay-Prepare


Pass:

No contract information lost.

5. Milestone Sign-Off Criteria
Technical
□ All persistence tests pass

□ All replay-load tests pass

□ Provider parity demonstrated

□ Placeholder retired

□ Confidence absence preserved

Runtime
□ RS-2 operational

□ RS-12 operational

□ Replay inputs complete

□ DP-UE-D satisfied

Governance
□ No semantic drift

□ DG-03 honoured

□ DG-08 honoured

□ DG-10 honoured

6. Authority Acceptance Gate

M-B4-2 may only be marked:

COMPLETE · ACCEPTED


when:

All checklist items complete

All RAT-B4-2-* tests pass

All sign-off criteria pass


and no unresolved persistence fidelity gaps remain unreviewed.

7. Authority Intent

The Understanding Event is now the canonical execution record of the Understanding Layer.

M-B4-2 shall prove:

Understanding Events
can survive persistence
without loss of identity,
provenance,
confidence,
signals,
or replayability.


Only after that proof is established should the programme proceed toward full replay execution, Engram construction and Understanding generation.
