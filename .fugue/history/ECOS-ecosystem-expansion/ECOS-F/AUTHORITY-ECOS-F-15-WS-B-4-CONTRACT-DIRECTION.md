<!-- PROVENANCE: The Authority issued no Act ID for this instrument. Filed
verbatim as the WS-B-4 M-B4-1 contract direction (execution-ordering and
contract-amendment determinations). No identifier invented. -->

WS-B-4 M-B4-1 — Authority Contract Direction

Q1 — Signal Carriage & Understanding Confidence Carriage

Authority Determination

Proceed now.


Do not defer these amendments to M-B4-3.

My reasoning is architectural rather than implementation-driven.

DG-03 already dispositioned:

DP-UE-C
Signal Carriage

DP-UE-D
Understanding Confidence Carriage


Both are now part of the authoritative contract. The contract is therefore currently in a transitional state:

Doctrine
=
requires fields

Contract
=
does not yet carry fields


That is exactly the sort of divergence we have tried very hard to avoid throughout F:15.

I would therefore direct:

M-B4-1
includes

FA-UNDERSTANDING-EVENT
contract amendment


and that the amendment contains:

Signal Carriage

Understanding Confidence


before implementation proceeds further.

In other words:

Contract
→ Generation
→ Code


rather than:

Code
→ Contract catch-up

Q2 — generation: active vs generation deferred

Authority Determination

generation: active
wins


with a reconciliation note.

My reasoning:

The programme has already adopted:

DG-03 CLOSED

Understanding Event
=
first-class persisted artefact

Addressable

Discoverable

Replayable

Auditable


and:

WS-B-4
Understanding Event Materialisation


is now an authorised implementation workstream.

Therefore:

generation deferred


no longer describes programme reality.

The existence of:

DP-UE-A

DP-UE-B

DP-UE-C

DP-UE-D

DP-UE-E

DP-UE-F


effectively supersedes that posture.

I would therefore record:

Generation Status Reconciliation

Resolved:

generation: active

Reason:
DG-03 disposition adopted.
WS-B-4 commissioned.
Materialisation authorised.


without rewriting history.

The deferred posture remains historically true, but no longer current.

Additional Authority Direction

I would add one more instruction before M-B4-1 begins:

The contract amendment
shall be completed first,
and register generation
must be re-run against
the amended contract
before implementation helpers,
builders or persistence code
are introduced.


That preserves the discipline that has worked throughout F:14 and F:15:

Authority
→ Contract
→ Generated Types
→ Implementation
→ Tests


rather than letting implementation get ahead of the contract.

So my direction would be:

M-B4-1 proceeds.

Amend FA-UNDERSTANDING-EVENT now.

Add:
  Signal Carriage
  Understanding Confidence

Reconcile:
  generation: active

Run registergen

Re-baseline generated types

Then implement the construction helpers,
validation and persistence layers.


That will leave WS-B-4 on a much cleaner footing when it reaches M-B4-2 and M-B4-3.
