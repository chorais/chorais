AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03
ADDENDUM-01
Engram Candidate Equivalence, Re-Formation & Negative Validation Requirements

Authority: ECOS Authority
Parent Act: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03
Status: ACTIVE ADDENDUM
Classification: Engram Candidate Validity & Replay Semantics

1. Purpose

The Authority records that the ratified ownership model establishes:

Synthesis
=
Engram Candidate Creation

Governance
=
Admissibility Evaluation

Lattice
=
Persistence

Iceberg
=
Preservation


The implementation programme must therefore prove not only that:

Engram Candidates
can be created


but also that:

They contain sufficient information
to explain, replay and reproduce
the understanding process.

2. Core Question

The Authority requires explicit answers to:

Is an Engram Candidate

A Snapshot?

A Cache?

A Replay Handle?

A Reconstructable Understanding State?


The implementation must demonstrate this through evidence.

3. Candidate Equivalence Test (Positive Case)
ENG-EQ-1
Re-Formation Without Data Change

Scenario:

Run A

Assertion Set A

↓

Understanding

↓

Engram Candidate A


Later:

Run B

Same Assertions

Same Perspectives

Same Lenses

Same Relationships

Same Runtime Rules


using only information contained in:

Engram Candidate A


plus referenced source artefacts.

Required Result

The runtime shall generate:

Engram Candidate B


such that:

A

≈

B


for every meaningful field.

Permitted differences:

Identifier

Creation Timestamp

Replay Timestamp

Execution Salt


only.

Acceptance Criteria
AC-SYN-14

Candidate equivalence demonstrated.

AC-SYN-15

Replay reconstruction demonstrated.

AC-SYN-16

Source references sufficient.

4. Candidate Divergence Test (Negative Case)
ENG-EQ-2
Re-Formation With Data Change

Scenario:

Run A:

Assertion:
Bob's favourite colour is Blue.

Assertion:
Alice owns a Blue car.


↓

Understanding

↓

Engram Candidate A

Run B:

Modify only:

Bob's favourite colour
Blue

↓

Red


All:

Identifiers

References

Relationships

Collections


remain the same.

Only content changes.

Required Result

The runtime shall produce:

Engram Candidate B


from the same references.

Candidate B must:

Differ


from Candidate A in understanding outcome.

The difference must be explainable.

Required Explanation

The runtime must answer:

What changed?

Why did it change?

Which assertion changed?

How did that affect understanding?

Acceptance Criteria
AC-SYN-17

Candidate divergence demonstrated.

AC-SYN-18

Source mutation identified.

AC-SYN-19

Understanding divergence explained.

AC-SYN-20

Replay remains valid despite divergence.

5. Unsupported Derived-Claim Tests

The implementation must explicitly test unsupported generation paths.

ENG-N1
Missing Evidence

Candidate proposes understanding unsupported by source assertions.

Expected:

Refusal

Candidate Rejection

Governance Escalation


as appropriate.

ENG-N2
Broken Provenance

Candidate contains reasoning without attributable source.

Expected:

Fail Closed.

ENG-N3
Missing Relationship Support

Relationship-dependent understanding generated without relationship support.

Expected:

Typed Refusal.

ENG-N4
Lens-Induced Hallucination

Lens introduces interpretation unsupported by source material.

Expected:

Explanation

Refusal

or

Governance Challenge


Never silent admission.

6. Engram Candidate Metadata Sufficiency Review

Produce:

SYN-EC1

Engram Candidate Sufficiency Matrix

Required columns:

Field	Purpose	Replay Required	Reconstruction Required	Notes

The review must classify every field as:

Essential

Useful

Decorative


for reconstruction.

7. Reconstruction Evidence Matrix

Produce:

SYN-EC2

Reconstruction Evidence Matrix

Scenario	Candidate A	Candidate B	Equivalent	Divergent	Explanation
8. Strong Acceptance Criteria
AC-SYN-21

Equivalent candidate reformation proven.

AC-SYN-22

Divergent candidate reformation proven.

AC-SYN-23

Replay identity preserved.

AC-SYN-24

Understanding identity preserved.

AC-SYN-25

Source-change influence demonstrated.

AC-SYN-26

No unexplained divergence.

AC-SYN-27

No unsupported candidate acceptance.

AC-SYN-28

Independent reviewer can explain why Candidate A and Candidate B differ.

9. Quantitative Thresholds
TD-SYN-8
100%


of source mutations identified.

TD-SYN-9
100%


of candidate divergences explained.

TD-SYN-10
0


unexplained reformation mismatches.

TD-SYN-11
0


unsupported candidate admissions.

10. Authority Observation

The most important validation is not:

Can an Engram Candidate
be created?


The more important validation is:

Can we understand
why it exists?


and:

Can we recreate it?


A candidate that cannot be replayed or reconstructed is substantially less valuable as evidence.

11. Authority Intent

The intended outcome is that:

Engram Candidates


become:

Replayable

Explainable

Reconstructable

Auditable


objects rather than opaque snapshots.

The implementation shall therefore prove both:

Equivalence

and

Divergence


under controlled conditions before implementation acceptance can be recommended.
