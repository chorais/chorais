AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03
ADDENDUM-02
Engram Candidate Replay & Equivalence Validation

Authority: ECOS Authority
Parent Act: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03
Status: ACTIVE ADDENDUM

Purpose

The implementation shall determine whether an:

Engram Candidate


contains sufficient information to support:

Replay

Reconstruction

Equivalence Testing

Divergence Testing


using existing runtime structures wherever possible.

The executor shall prefer existing:

Understanding Event

Candidate

Provenance

Replay


metadata before introducing new fields.

Candidate Metadata Review

Review existing candidate structures and classify fields as:

Essential

Useful

Decorative


for:

Replay

Reconstruction

Governance

Lineage


At minimum review whether the candidate already contains enough information for:

Source References

Perspective Set

Lens Chain

Reasoning Goal

Understanding Strategy

Lineage

Governance Handoff

Replay Context


to be reconstructed.

Equivalence Definition

Two candidates are considered:

Equivalent


when:

Source Inputs Equivalent

Conditioning Equivalent

Understanding Equivalent

Governance Context Equivalent


even if:

Identifiers differ

Timestamps differ

Salts differ

Divergence Definition

Two candidates are considered:

Divergent


when:

Source Knowledge Changes

or

Conditioning Changes


and the resulting:

Understanding

Candidate

Governance Context


materially differ.

Replay Fixture A
Equivalence

Scenario:

Run A

↓

Engram Candidate A


Reconstruct:

Run B


from Candidate A metadata and referenced artefacts.

Expected:

Candidate A

≈

Candidate B


excluding:

ID

Timestamp

Salt

Replay Fixture B
Source Mutation

Scenario A:

Bob's favourite colour = Blue

Alice owns a Blue car


↓

Candidate A

Scenario B:

Bob's favourite colour = Red

Alice owns a Blue car


↓

Candidate B

Expected:

Same References

Different Understanding

Different Candidate


with a traceable explanation.

Replay Fixture C
Relationship Mutation

Scenario A:

Bob likes Alice


Scenario B:

Bob likes Alice

Bob distrusts Alice


Expected:

Understanding Divergence

Relationship Influence Visible

Replay Fixture D
Conditioning Mutation

Same assertions.

Different:

Perspective Set

and/or

Lens Chain


Expected:

Understanding Divergence


while source artefacts remain unchanged.

Acceptance Criteria Additions
AC-SYN-29

Equivalent candidate recreation demonstrated.

AC-SYN-30

Divergent candidate recreation demonstrated.

AC-SYN-31

Candidate replay sufficient for reconstruction.

AC-SYN-32

Source-change influence explicitly demonstrated.

AC-SYN-33

Relationship-change influence explicitly demonstrated.

AC-SYN-34

Conditioning-change influence explicitly demonstrated.

AC-SYN-35

Independent reviewer can explain why two candidates are equivalent or divergent.

Deliverables
SYN-EC1

Engram Candidate Sufficiency Matrix

SYN-EC2

Candidate Equivalence Matrix

SYN-EC3

Candidate Divergence Matrix

SYN-EC4

Replay Sufficiency Determination

Authority Intent

The goal is not to require a new candidate schema.

The goal is to determine whether the existing candidate model already contains sufficient information to support:

Replay

Reconstruction

Governance Review

Lineage Inspection


and to identify the minimum additions required if it does not.

The preferred outcome remains:

Existing Model Sufficient.


with any additions justified by evidence rather than assumption.
