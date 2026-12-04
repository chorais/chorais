AUTHORITY-ECOS-F-15-WS-B-4-PREREQUISITE-DISPOSITION-01
F-MB41-A / F-MB41-B Resolution

Authority: ECOS Authority
 Act ID: AUTHORITY-ECOS-F-15-WS-B-4-PREREQUISITE-DISPOSITION-01
 Workstream: WS-B-4 Understanding Event Materialisation
 Milestone: M-B4-2 Persistence Complete
 Status: DISPOSITION ISSUED

1. Disposition
OPTION B
APPROVED


The Authority approves the:

Cardinality-Scoped Repair


path and explicitly rejects execution of the broader Option A alignment as part of WS-B-4.

The programme objective is:

Correct the contract/implementation mismatch

without destabilising
already-functioning replay,
lifecycle
and re-evaluation infrastructure.

2. F-MB41-A
RecordReference Derivation Gap
Determination

Approved:

Singular RecordReference
→ *RecordReference

ONLY

for non-ExactlyOne cardinalities.


Retained:

ExactlyOne
→ Existing canonical string carriage


for all currently operational replay, lifecycle and re-evaluation paths.

Rationale

The review demonstrates:

Zero-or-one references


are the actual fidelity failure surface.

The evidence does not justify a tranche-wide redesign of:

REQ-9-08

Lifecycle

Replay

Idempotency


behaviour merely to achieve derivation uniformity.

The Authority therefore adopts:

Minimal Corrective Change


rather than:

Global Alignment Change.

Additional Direction

The full Option A alignment shall be recorded as:

F15-FC-REF-01
Full Reference-Carriage Alignment


for future consideration.

No work toward that alignment is authorised during WS-B-4.

3. F-MB41-B
Explicit Absence Model
Determination

Approved exactly as proposed.

Understanding Confidence

The Authority formally records:

Present


and

Absent


as valid states.

The following shall be treated as distinct:

0.0


and

Absent


Meaning
0.0
=
Confidence exists
and is extremely low

Absent
=
No confidence judgement exists


Implementations shall never collapse them together.

Validator Rule

Approved:

Non-ExactlyOne Scalar
+
Explicit Null
=
Valid


Approved:

Non-ExactlyOne StructuredRecord
+
Explicit Null
=
Valid


Retained:

ExactlyOne
+
Null
=
Invalid

Replay Rule

Approved:

Absent
must replay as
Absent


No replay path may:

Invent confidence

Coerce confidence

Default confidence


during reconstruction.

4. Implementation Sequence Approval

The Authority approves the following sequence:

1.
registergen/model.go
cardinality-scoped RecordReference repair

2.
validator generator
explicit absence correction

3.
registergen

4.
verify gate

5.
understandingevent constructor updates

6.
positive round-trip tests

7.
M-B4-2 persistence implementation


No deviation is authorised.

5. Additional Constraint

The Authority adds:

PR-1
Reference-Carriage Preservation

Any implementation change must preserve:

Canonical Digest Input

Replay Identity

REQ-9-08 obligations

Idempotency semantics


for all:

ExactlyOne


reference fields.

No optimisation may weaken replay guarantees.

6. Gate Impact

The Authority determines:

F-MB41-A
RESOLVED

F-MB41-B
RESOLVED


The findings remain historically recorded but are no longer blocking M-B4-2 execution.

7. Authorisation

The Authority authorises:

M-B4-2
Persistence Complete


implementation to proceed immediately using the approved Option B approach.

No further semantic review is required before execution begins.

The next expected output is:

WS-B-4
M-B4-2 Milestone Receipt


with persistence, replay-input integrity and absence-model verification evidence.
