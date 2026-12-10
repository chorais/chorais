AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01
ADDENDUM-01
Runtime Placement, Non-LRV Validation & Perspective Boundary Review

Authority: ECOS Authority
Parent Act: AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-RL1
Status: ACTIVE ADDENDUM

1. Purpose

The Authority records a second concern beyond lens behaviour.

The programme must determine:

Where Lens Behaviour Lives

and

Where Perspective Behaviour Lives.


The objective is to ensure:

Core Understanding Logic


is not accidentally trapped within:

cmd/lrv


instead of the operational runtime.

2. Explicit Runtime Placement Review

RL‑1 shall not merely implement lens behaviour.

RL‑1 shall first determine:

Which behaviours belong in:

cmd/lrv

internal/lens

generation.Conditioning

understanding generation

runtime services


and justify the placement.

3. Perspective Boundary Review

The Authority directs a formal review of:

Perspective Execution

Perspective Conditioning

Perspective Influence


to determine whether they currently exist as:

Runtime Capabilities


or:

LRV Harness Capabilities.


The review shall explicitly answer:

Is Perspective merely carried by LRV

or

Does LRV simply load it
and hand it to
core runtime machinery?

4. Required Perspective Trace

Produce:

RL1-P1

Perspective Trace Report

Minimum path:

Descriptor

↓

cmd/lrv

↓

Perspective Types

↓

generation.Conditioning

↓

Understanding

↓

Proposal

↓

Candidate

↓

Governance


for at least one accepted evidence chain.

5. Lens Trace Report

Produce:

RL1-L1

Lens Trace Report

Minimum path:

Descriptor

↓

craftLens

↓

internal/lens

↓

generation.Conditioning

↓

Understanding

↓

Proposal

↓

Candidate

↓

Governance


and identify:

Structural Only

Operational

Operationally Influential


boundaries.

6. Non-LRV Validation Requirement

The Authority explicitly prohibits validating RL‑1 solely through:

cmd/lrv.


At least one validation path must execute through:

Operational Runtime Surface

or

Operational Command Surface

or

Operational Service Surface


outside the pure clean-room harness.

7. Operational Surface Test

Produce:

RL1-O1

Operational Surface Validation

Question:

If cmd/lrv disappeared,

would lens behaviour survive?


The answer must be evidenced.

8. Acceptance Criteria Additions
AC-RL-8

Lens influence demonstrated outside cmd/lrv.

AC-RL-9

Perspective influence demonstrated outside cmd/lrv.

AC-RL-10

Lens semantics not trapped in harness code.

AC-RL-11

Perspective semantics not trapped in harness code.

AC-RL-12

Runtime placement justified.

AC-RL-13

Independent reviewer can explain where lens behaviour actually lives.

AC-RL-14

Independent reviewer can explain where perspective behaviour actually lives.

9. Failure Conditions

RL‑1 fails if:

Lens influence exists
only inside cmd/lrv

or

Perspective influence exists
only inside cmd/lrv


because that would indicate:

Harness Behaviour

not

Runtime Behaviour.

10. Coverage Expansion Requirement

The resulting corpus shall demonstrate:

Architectural Lens Behaviour

Real-World Lens Behaviour

Operational Lens Behaviour


and not merely structural lens execution.

11. Canonical Corpus Requirement

The real-world examples:

City

Forest

River

Hospital

Climate


shall be retained as first-class canonical lens examples.

They are expected to demonstrate:

Lens Changes Meaning.


while the stewardship-aligned lenses demonstrate:

Lens Changes Runtime Behaviour.


Both dimensions are required.

12. Authority Intent

The Authority's concern is no longer:

Do lenses exist?


The concern is:

Where do lenses live?

What do they influence?

Can that influence survive
outside the validation harness?


RL‑1 shall therefore prove both:

Lens Influence

and

Lens Placement.


before lens behaviour may be considered operationally validated.
