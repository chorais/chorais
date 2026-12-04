AUTHORITY-ECOS-F-15-WS-B-4-CORRECTION-PLAN-01
F-MB42-A Contract Fidelity Correction

Authority: ECOS Authority
 Workstream: WS-B-4 Understanding Event Materialisation
 Finding: F-MB42-A
 Status: AUTHORISED CORRECTION PLAN

Purpose

F-MB42-A is classified as a:

Contract Fidelity Correction


and not:

Semantic Discovery

Authority Determination

Architecture Change


The objective is to align implementation behaviour with already-ratified contract behaviour.

No new doctrine is introduced.

Scope
Included
registergen/model.go

Generated type derivation

Understanding Event construction layer

Understanding Event validation layer

Understanding Event tests

Replay preparation tests

Excluded
REQ-9-08 semantics

Lifecycle semantics

Governance semantics

Digest algorithms

Identity model

Signal model

Confidence model


These are fixed inputs.

Correction Sequence
CP-1
Cardinality-Aware RecordReference Support

Implement:

Singular RecordReference

AND

Cardinality != ExactlyOne

→ *RecordReference


while preserving:

ExactlyOne
→ Existing canonical carriage


unchanged.

Success Condition
Driving Perspective

Output Engram

Perspective Identity


support explicit null representations.

CP-2
Explicit Absence Validation

Implement:

Null allowed


for:

Non-ExactlyOne Scalar

Zero-or-One StructuredRecord


while preserving:

ExactlyOne
→ Null rejected


behaviour.

Success Condition

The validator matches:

ACM-1

ACM-2

ACM-3

ACM-4

ACM-5

ACM-6


exactly.

CP-3
Regeneration

Execute:

registergen

registergen -verify

Success Condition
Generation succeeds

Verify gate passes

Fixture integrity preserved

CP-4
Understanding Event Alignment

Implement:

*RecordReference


support for:

Driving Perspective

Output Engram


construction paths.

Success Condition
Explicit None


becomes a valid contract state.

CP-5
Positive Fidelity Tests

Replace:

TestDisclosedFidelityGapPinned


with:

Round-trip validity


tests.

Required cases:

Reference Present

Reference Absent

Confidence Present

Confidence Absent

Typed Refusal

CP-6
Replay Integrity Verification

Verify:

Replay Inputs

Identity

Attribution

Confidence

Signals


survive:

Persist

Reload

ReplayPrepare


without coercion.

Acceptance Criteria
FCA-1
No contract drift introduced.

FCA-2
No digest drift introduced.

FCA-3
No REQ-9-08 behaviour changes.

FCA-4
Absent
remains distinct from
0.0

FCA-5
Explicit None
round-trips correctly.

FCA-6
All generated fixtures remain valid.

FCA-7
registergen -verify passes.

FCA-8
go test ./...
passes.

Milestone Receipt Correction Note

The following note should be appended to the next milestone evidence package.

F-MB42-A Resolution Note

F-MB42-A was identified during M-B4-2 prerequisite review as a contract fidelity issue affecting:

Singular RecordReference derivation

Explicit absence handling


for non-ExactlyOne fields.

The Authority classified the issue as:

Contract Fidelity Correction


rather than a semantic or architectural concern.

Resolution adopted:

Option B


Cardinality-aware derivation:

Non-ExactlyOne RecordReference
→ *RecordReference

ExactlyOne RecordReference
→ Existing canonical carriage


and validator support for:

Present

Absent


states on non-ExactlyOne scalar and structured values.

The correction:

Introduced no doctrinal change

Introduced no identity change

Introduced no replay-model change

Introduced no governance change


and exists solely to align generated implementation behaviour with previously ratified contract semantics.

The finding is therefore considered:

RESOLVED


upon successful completion of:

CP-1 through CP-6

and

FCA-1 through FCA-8.

Authority Determination
F-MB42-A

RESOLUTION AUTHORISED

Implementation may proceed.
