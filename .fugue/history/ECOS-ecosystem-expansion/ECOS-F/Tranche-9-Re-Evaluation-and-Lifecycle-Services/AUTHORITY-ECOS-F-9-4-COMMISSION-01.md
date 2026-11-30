AUTHORITY-ECOS-F-9-4-COMMISSION-01
RE-EVALUATE Engine Realisation
Engine Implementation Commission

Programme: ECOS (ECOS-ecosystem-expansion)
 Tranche: ECOS-F:9 — Re-Evaluation and Lifecycle Services
 Work Unit: ECOS-F:9:4
 Authority: Programme Authority
 Classification: Realisation Commission
 Effect: EFFECTUAL UPON ISSUE

1. Authority Basis

This commission follows:

AUTHORITY-ECOS-F-9-3-REVIEW-01


which established:

ECOS-F:9
SPECIFICATION COMPLETE.


and adopted:

REQ-9-01 .. REQ-9-10
RI-1 .. RI-6
A-1 .. A-7
RO-1 .. RO-5
PO-1 .. PO-10
LC-1 .. LC-6
NSR-1 .. NSR-7


as governing specification artefacts.

The Authority further adopted the implementation sequence:

:9:4
RE-EVALUATE Engine Realisation

:9:5
Lifecycle Machinery and Integration Realisation

:9:6
Certification Assembly

:9:V-01
Independent Validation.


This commission opens the first implementation-stage work unit of ECOS‑F:9.

2. Purpose

The Authority commissions:

ECOS-F:9:4
RE-EVALUATE Engine Realisation


to realise:

S-1
RE-EVALUATE Engine


as an executable capability.

This work unit shall implement the engine itself and its direct contracts.

This work unit shall not implement the broader lifecycle machinery assigned to:

:9:5.

3. Realisation Objectives

The implementation shall realise:

REQ-9-01 .. REQ-9-10


including:

REQ-9-05
Zero Grant Paths

REQ-9-04
Governance Routing

REQ-9-08
Pinned Replay


and all associated input, outcome and admissibility requirements.

The resulting implementation must demonstrate:

Determinism
Replayability
Traceability
Governance Safety
Fail-Closed Behaviour


at executable grade.

4. Required Deliverables
D-1
RE-EVALUATE Engine Implementation

Implement:

REQ-9-01 .. REQ-9-10.


Provide executable engine capability.

D-2
Request Model Realisation

Implement:

REVAL Request


including:

Identity
Pinned Inputs
Replay Context
Provenance Context


and associated validation rules.

D-3
Input Admissibility Implementation

Implement:

RI-1 .. RI-6
A-1 .. A-7.


Invalid inputs shall fail closed.

D-4
Outcome Realisation

Implement:

RO-1 .. RO-5
PO-1 .. PO-10.


The engine shall not emit outcomes outside the accepted closed outcome space.

D-5
Governance Routing Integration

Implement routing required by:

REQ-9-04
REQ-9-05


No outcome may directly grant, determine or enact reconsideration.

D-6
Replay Integration

Implement:

REQ-9-08


using the certified replay estate.

Re-EVALUATE shall consume replay but shall not recreate replay.

D-7
Engine Verification Package

Verification package including:

Golden Tests
Dark Tests
Integration Tests
Determinism Tests


specified below.

D-8
Realisation Validation Report

Executable demonstration of engine behaviour, test results, outcome coverage and compliance with:

SR-1 .. SR-7

5. Namespace Authority

The commission may prepare but shall not self-authorise:

ecos/reeval


registration.

If implementation demonstrates a stable namespace requirement, a registration recommendation shall be included in the submission.

Actual approval remains an Authority act.

6. Test Requirements

The Authority requires all tests to be committed and executable.

T-GOLD-1
Golden Path Corpus

Produce a normative corpus demonstrating:

RI-1 .. RI-6
RO-1 .. RO-5


through valid requests.

Each outcome class shall possess at least:

3 independent examples.

T-GOLD-2
Deterministic Replay Corpus

Equivalent requests with identical pinned inputs must produce:

byte-identical outcomes.

T-GOLD-3
Governance Safety Corpus

Demonstrate:

zero direct grant paths
zero direct reconsideration paths
zero authority mutation paths.

T-DARK-1
Invalid Input Corpus

Exercise all:

A-1 .. A-7


failure paths.

Every invalid request must fail closed.

T-DARK-2
Replay Corruption Corpus

Exercise:

invalid replay context
missing replay context
inconsistent pinned inputs


using typed failures.

T-DARK-3
Trust Violation Corpus

Attempt:

trust caching
trust persistence
trust propagation
scheduler-driven trust.


All attempts must fail.

T-DARK-4
Boundary Violation Corpus

Attempt outcomes violating:

SR-1
SR-3
SR-4
SR-5.


Demonstrate engine refusal.

T-DARK-5
Undefined Outcome Corpus

Attempt generation of outcomes outside:

RO-1 .. RO-5.


Demonstrate refusal.

T-INT-1
Understanding Integration Corpus

Exercise:

RI-1
Understanding Artefacts


using accepted F:8 artefacts.

Demonstrate contract compliance.

T-INT-2
Determination Integration Corpus

Exercise interaction with:

Execution Outcomes
Determinations


through certified interfaces.

T-INT-3
Governance Routing Corpus

Demonstrate:

proposal generation
routing generation
review generation


without governance execution.

T-INT-4
Provenance Integration Corpus

Demonstrate:

CR-5
AppendOnlyLineage


preservation.

T-INT-5
Replay Compatibility Corpus

Demonstrate compatibility with certified replay behaviour.

7. Acceptance Criteria
AC-9-4-1

REQ-9-01 .. REQ-9-10 implemented.

AC-9-4-2

RI-1 .. RI-6 implemented.

AC-9-4-3

RO-1 .. RO-5 implemented.

AC-9-4-4

PO-1 .. PO-10 prohibited.

AC-9-4-5

REQ-9-05 demonstrably enforced.

AC-9-4-6

REQ-9-08 demonstrably enforced.

AC-9-4-7

All Golden tests pass.

AC-9-4-8

All Dark tests pass.

AC-9-4-9

All Integration tests pass.

AC-9-4-10

Determinism demonstrated.

AC-9-4-11

No direct grant path exists.

AC-9-4-12

No reconsideration path exists.

AC-9-4-13

No trust persistence exists.

AC-9-4-14

No BX-9 violation exists.

AC-9-4-15

No SR violation exists.

AC-9-4-16

Implementation is executable through automated tests.

AC-9-4-17

Implementation is buildable in the certified repository.

AC-9-4-18

No doctrine changes required.

8. Success Conditions
SC-1

A functioning RE‑EVALUATE engine exists.

SC-2

The engine satisfies:

REQ-9-01 .. REQ-9-10.

SC-3

The engine demonstrates deterministic behaviour.

SC-4

The engine preserves all ratified boundaries.

SC-5

The tranche may proceed to:

ECOS-F:9:5
Lifecycle Machinery and Integration Realisation.

Explicit Non-Objectives

This commission shall not:

Implement lifecycle machinery (S-2)
Implement Understanding lifecycle machinery (S-3)
Modify M-7
Modify BX-9
Modify SR requirements
Open paused capabilities
Create distributed execution machinery
Modify SI-1
Create CP-5

Successor Direction

Successful completion of this work unit shall permit Authority consideration of:

AUTHORITY-ECOS-F-9-5-COMMISSION-01


for Lifecycle Machinery and Integration Realisation.

No certification activity is opened by this commission.

Determination

The Authority commissions:

ECOS-F:9:4
RE-EVALUATE Engine Realisation


to create the first executable implementation of the RE‑EVALUATE capability and provide demonstrable evidence that:

M-7


is technically achievable within the certified architecture.

ECOS-F:9:4
OPEN FOR EXECUTION


AUTHORITY-ECOS-F-9-4-COMMISSION-01 ISSUED.
