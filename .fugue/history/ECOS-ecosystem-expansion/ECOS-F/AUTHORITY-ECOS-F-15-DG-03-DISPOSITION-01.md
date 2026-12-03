AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01
Understanding Event Determination

Authority: ECOS Authority
 Act ID: AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01
 Parent Pack: DG-03-understanding-event-determination-pack.md
 Gate: DG-03 Understanding Event Gate
 Status: DISPOSITION ISSUED

1. Disposition
DG-03
CLOSED


The Authority accepts the DG-03 determination pack and adopts the dispositions below.

2. DP-UE-A
Event Structure Baseline

Disposition:

OPTION A


Adopted.

The Authority adopts the existing 19-field Understanding Event contract as the authoritative baseline.

No structural redesign is authorised.

Future additions must enter through explicit contract amendments.

3. DP-UE-B
Discoverability

Disposition:

OPTION A


Adopted.

Understanding Events shall be:

Addressable
Discoverable
Replayable
Auditable


first-class records.

Visibility remains governed separately under DG-09.

4. DP-UE-C
Signal Carriage

Disposition:

OPTION A


Adopted.

The Authority determines that:

Understanding Signals


shall be explicitly carried by the Understanding Event contract.

Signal information shall not be hidden inside:

Metadata
Provenance


structures.

A contract amendment shall be produced under WS-B-4.

This implements:

SIG-12


without reopening signal taxonomy.

5. DP-UE-D
Understanding Confidence Carriage

Disposition:

OPTION C


Adopted.

The Authority determines:

Understanding Confidence


shall exist on:

Understanding Event


and

Engram Candidate


simultaneously.

The Event copy is authoritative.

The Engram Candidate copy exists for downstream production and retrieval functions.

This disposition operationalises:

D13 DP-5=B


without introducing an additional confidence class.

6. DP-UE-E
Placeholder Retirement

Disposition:

OPTION A


Adopted.

The placeholder:

fa-understanding-event-000


shall be retired from active execution paths.

Requirements:

No new persisted Engram
may reference the placeholder.

All newly created Engrams
must reference
a materialised Understanding Event.


Historical records remain unchanged.

No history rewriting is authorised.

7. DP-UE-F
Engram Creation Dependency

Disposition:

OPTION A


Adopted.

Following WS-B-4 completion:

No Understanding Event

=
No Engram Creation


The previous placeholder-based behaviour is permanently retired.

8. DP-UE-G
Generation Status Reconciliation

Disposition:

OPTION A


Adopted.

The Authority directs reconciliation of the:

generation: active

vs

generation deferred


tension identified in the register.

Resolution shall be:

Recorded
Auditable
Non-destructive


and performed through the appropriate register-maintenance pathway.

No silent correction is permitted.

9. Understanding Event Determination

The Authority formally determines:

Understanding Event
=
The authoritative execution record
of an understanding process.


An Understanding Event is:

Persisted
Addressable
Replayable
Auditable
Immutable once completed


Corrections occur through:

New Understanding Events


and never through modification of completed records.

10. Gate Closure

The Authority determines:

DG-03
CLOSED


Remaining actions are implementation obligations under:

WS-B-4
Understanding Event Materialisation
