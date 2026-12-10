AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-02
ADDENDUM-01
Coverage Matrix Assumptions, Evidence Standards & Pass/Fail Criteria

Authority: ECOS Authority
Parent Act: AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-02
Status: ACTIVE ADDENDUM

1. Purpose

The Authority determines that:

Coverage

≠

Confidence.


A lens may appear in a matrix but still lack sufficient evidence.

Accordingly every row in the lens coverage matrix shall carry:

Assumptions

Evidence Standard

Pass Criteria

Fail Criteria


making implicit confidence visible.

2. Evidence Levels
E0

No Evidence

Not Executed

Not Demonstrated

Not Traceable


Status:

FAIL

E1

Structural Evidence

Schema

Descriptor

Configuration

Registration


Status:

Partial

E2

Deterministic Evidence

Echo

Replay

Controlled Harness


Status:

Partial

E3

Operational Evidence

Runtime Influence

Traceability

Replay


Status:

PASS Candidate

E4

Live Operational Evidence

Real Provider

Operational Understanding

Replay

Governance


Status:

PASS

E5

Canonical Evidence

Operational

Replayed

Documented

Canonical


Status:

STRONG PASS

3. Coverage Matrix Assumptions

The following assumptions shall appear as columns in the matrix.

Column	Meaning
Assumption	What must be true for the test to be meaningful
Evidence Level	E0–E5
Pass Criteria	Objective success condition
Fail Criteria	Objective failure condition
4. Revised Lens Coverage Matrix
Architectural Lens Set
Lens	Assumption	Evidence Level Required	Pass Condition	Fail Condition
Governance	Governance concepts are present in the corpus	E4	Different understanding and reasoning emphasis	Same understanding as no lens
Operational	Operational concerns exist in corpus	E4	Operational understanding differs measurably	Only wording differs
Preservation	Preservation concerns exist in corpus	E4	Preservation changes understanding priorities	No observable influence
Discovery	Discovery concepts present	E4	Discovery changes exploration behaviour	Behaviour identical
Synaptic	Relationships exist	E4	Relationship-centric understanding emerges	Relationship focus absent
Registry	Registry concepts present	E4	Registry-centric interpretation emerges	Registry influence missing
Lattice	Runtime concepts present	E4	Runtime-centric understanding emerges	No runtime influence visible
5. Real-World Lens Matrix
LEN-R1 City

Assumption:

Different understandings
of a city are meaningful.


Pass:

Governance

Economic

Historical

Cultural


all produce materially different understandings.

Fail:

Only terminology changes.

LEN-R2 Forest

Assumption:

Resource

Habitat

Ancestral Territory

Public Space


are distinguishable views.

Pass:

4+ distinct interpretations.


Fail:

Interpretations collapse.

LEN-R3 River

Pass:

Infrastructure

Ecology

Risk

Economics

Culture


produce different understanding paths.

LEN-R4 Hospital

Special pass condition:

Competing priorities visible.


Must expose:

Clinical

Financial

Governance

Patient


tension.

LEN-R5 Climate

Special pass condition:

Scientific

Economic

Policy

Infrastructure

Insurance


all remain visible.

Fail:

Single worldview dominates.

6. Composition Matrix
LEN-C1 Governance + Preservation

Assumption:

Governance and Preservation
are distinguishable concerns.


Pass:

Combined understanding differs
from both parents.


Fail:

Equivalent to Governance

or

Equivalent to Preservation.

LEN-C2 Discovery + Synaptic

Pass:

Relationship-aware
discovery emerges.


Fail:

Output identical to a parent lens.

7. Ordering Matrix

For every ordered pair:

A → B

B → A


Pass:

Ordering difference explainable.


Fail:

Order ignored.

8. Conflict Matrix

Governance vs Operational

Preservation vs Evolution

Safety vs Performance

Pass:

Conflict remains visible.


Fail:

Conflict silently resolved.

9. Quantitative Thresholds
TD-LENS-1
100%


of canonical lenses exercised.

TD-LENS-2
100%


of real-world examples exercised.

TD-LENS-3
≥ 80%


of composition examples produce materially different understanding.

TD-LENS-4
≥ 80%


of ordering examples produce explainable differences.

TD-LENS-5
100%


of conflict examples expose conflicts.

TD-LENS-6
0


untraceable lens influences.

TD-LENS-7
0


lens effects confined solely to cmd/lrv.

10. Final Lens Verdict

Each lens family receives exactly one final classification:

UNEXERCISED

STRUCTURALLY EXERCISED

OPERATIONALLY EXERCISED

CANONICALLY VALIDATED


No lens may remain:

"Present"


without evidence.

11. Authority Observation

The most important output of the matrix is not coverage.

It is confidence.

After execution, the Authority should be able to answer:

Do lenses matter?

How much?

Where?

Why?


with evidence rather than assumptions.

12. Authority Intent

The final lens determination should be evidence-led.

A lens that changes:

Meaning

Understanding

Reasoning

Proposal Formation

Candidate Formation


and does so:

Traceably

Replayably

Operationally

Canonically


has earned the designation:

Fully Exercised.


Anything less should be recorded honestly in the coverage review before resuming the held:

LRV2 Assessment.
