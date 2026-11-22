# ECOS-F:6:4 Commissioning Authority Act

*Recorded verbatim from the Authority. Recorded 2026-11-20. Transcription begins below.*

---

COMMISSIONING AUTHORITY ACT
ECOS-F:6:4
Discovery & Query Corpus Expansion, Conformance & CP-3 Preparation

Authority Intent

The Authority records:

ECOS-F:6
OPEN

with:

ECOS-F:6:0 ACCEPTED & CLOSED
ECOS-F:6:1 ACCEPTED & CLOSED
ECOS-F:6:2 ACCEPTED & CLOSED
ECOS-F:6:3 ACCEPTED & CLOSED

The Authority further records that ECOS-F:6 now possesses:

Read-Only Enumeration
Invocation Infrastructure
Discovery Behaviour
Query Behaviour
Provider Equivalence
Restart Equivalence

as accepted executable runtime capabilities.

The purpose of ECOS-F:6:4 is not additional behaviour invention.

The purpose is:

Conformance
Coverage
Traceability
Certification Preparation
Repository Truth

in preparation for:

CP-3
Discovery & Query Certification

This work unit shall prove implemented behaviour.

It shall not merely describe implemented behaviour.

Commission

The Authority hereby commissions:

ECOS-F:6:4
Discovery & Query Corpus Expansion
Conformance & CP-3 Preparation

Status

AUTHORISED FOR EXECUTION

Classification

| Item | Value |
|---|---|
| Programme | ECOS-F |
| Tranche | ECOS-F:6 |
| Work Unit | ECOS-F:6:4 |
| Type | Conformance & Certification Preparation |
| Milestone | M-4 |
| Certification Boundary | CP-3 |

Purpose

Construct the certification-grade corpus and evidence estate necessary for:

CP-3

while demonstrating that:

Discovery Behaviour
+
Query Behaviour

are:

Executable
Traceable
Deterministic
Provider-Equivalent
Restart-Equivalent
Certifiable
Repository-True

Scope
S-1
Discovery Fixture Expansion

Expand the behavioural corpus for:

B-8 Discovery

including:

positive fixtures;
negative fixtures;
boundary fixtures;
fail-closed fixtures;
ambiguity fixtures;
visibility-denial fixtures;
persistence round-trip fixtures.

Every discovery surface shall possess certification-grade coverage.

S-2
Query Fixture Expansion

Expand the behavioural corpus for:

B-9 Query

including:

IA-04 clause coverage;
operator coverage;
validation coverage;
result-shape coverage;
trust-consumption coverage;
visibility-consumption coverage;
provider-equivalence coverage.

Every query surface shall possess certification-grade coverage.

S-3
IA-04 Traceability Certification

Construct and verify complete:

IA-04 Clause
→ Runtime Behaviour
→ Code
→ Test
→ Fixture
→ Expected Outcome
→ CP-3 Component

traceability.

No clause may remain untraced.

No conformance assertion may rely on narrative.

S-4
Dark-Path Coverage

Establish explicit dark-path certification fixtures for:

malformed requests;
unsupported operators;
visibility denial;
trust refusal;
unavailable capabilities;
restart inconsistency;
provider divergence;
ambiguity handling;
fail-closed pathways.

Dark-path execution shall be evidenced.

S-5
Provider-Conformance Expansion

Expand provider evidence to include:

Discovery
Query
Enumeration
Ordering
Restart

as a single certification estate.

Every provider shall participate.

No provider-specific carve-outs are permitted.

S-6
CP-3 Evidence Consolidation

Populate and reconcile evidence for:

CP3-C1
CP3-C2
CP3-C3
CP3-C4
CP3-C5
CP3-C6
CP3-C7
CP3-C8

using actual implementation artefacts.

Evidence destinations shall be explicit.

S-7
Repository-Truth Conformance

Verify that:

Implementation Claims

continue to map to:

Executable Code
Executable Tests
Executable Fixtures
Executable Results

Every certification claim shall possess repository evidence.

Coverage Doctrine
CD-1

Every implemented discovery surface requires:

Positive
Negative
Boundary

coverage.

CD-2

Every implemented query surface requires:

Positive
Negative
Boundary
Dark-Path

coverage.

CD-3

Every fail-closed branch shall be tested.

CD-4

Every visibility-consumption path shall be tested.

CD-5

Every trust-consumption path shall be tested.

CD-6

Coverage percentages alone are not certification evidence.

Traceability is required.

Required Testing
Discovery
T-1

Discovery positive-path tests.

T-2

Discovery denial-path tests.

T-3

Discovery boundary-condition tests.

T-4

Discovery determinism tests.

Query
T-5

Query positive-path tests.

T-6

Query negative-path tests.

T-7

Query boundary-condition tests.

T-8

Query dark-path tests.

IA-04
T-9

Clause-by-clause IA-04 verification.

T-10

Conformance-matrix verification.

T-11

Unallocated-clause verification.

Consumption
T-12

Visibility-consumption tests.

T-13

Trust-consumption tests.

T-14

No-cache verification tests.

Provider
T-15

Filesystem conformance tests.

T-16

SQLite conformance tests.

T-17

PostgreSQL conformance tests.

T-18

Provider-equivalence tests.

T-19

Ordering-equivalence tests.

Restart
T-20

Filesystem restart verification.

T-21

SQLite restart verification.

T-22

PostgreSQL restart verification.

T-23

Restart-equivalence verification.

Regression
T-24

CP-1 verification.

T-25

CP-2 verification.

T-26

Register verification.

T-27

Behaviour corpus verification.

T-28

Discovery-regression verification.

T-29

Query-regression verification.

Deliverables
D-1

Discovery Corpus Expansion Report

D-2

Query Corpus Expansion Report

D-3

IA-04 Traceability Report

D-4

Dark-Path Coverage Report

D-5

Provider Conformance Report

D-6

CP-3 Evidence Consolidation Report

D-7

Repository Truth & Verification Report

D-8

Execution Record & Recommendations

Strong Acceptance Criteria
Corpus
AC-1

Discovery corpus expanded.

AC-2

Query corpus expanded.

AC-3

No discovery surface omitted.

AC-4

No query surface omitted.

AC-5

No fixture orphan exists.

Traceability
AC-6

IA-04 traceability complete.

AC-7

Discovery traceability complete.

AC-8

Query traceability complete.

AC-9

No certification claim untraced.

Coverage
AC-10

Positive coverage complete.

AC-11

Negative coverage complete.

AC-12

Boundary coverage complete.

AC-13

Dark-path coverage complete.

AC-14

Fail-closed coverage complete.

AC-15

Trust-consumption coverage complete.

AC-16

Visibility-consumption coverage complete.

Provider & Restart
AC-17

Filesystem conformance certified.

AC-18

SQLite conformance certified.

AC-19

PostgreSQL conformance certified.

AC-20

Provider equivalence demonstrated.

AC-21

Ordering equivalence demonstrated.

AC-22

Restart equivalence demonstrated.

Certification Preparation
AC-23

CP3-C1 evidence consolidated.

AC-24

CP3-C2 evidence consolidated.

AC-25

CP3-C3 evidence consolidated.

AC-26

CP3-C4 evidence consolidated.

AC-27

CP3-C5 evidence planned and evidenced.

AC-28

CP3-C6 evidence consolidated.

AC-29

CP3-C7 evidence consolidated.

AC-30

CP3-C8 evidence prepared.

Preservation
AC-31

CP-1 remains passing.

AC-32

CP-2 remains passing.

AC-33

Register Revision 11 unchanged.

AC-34

Layer-1 unchanged.

AC-35

All thirteen pauses remain unlifted.

Completion
AC-36

Completion statement demonstrably true.

Completion Statement

ECOS-F:6:4 shall not be considered complete unless the following statement is demonstrably true:

Discovery and query behaviours possess certification-grade corpus coverage; IA-04 traceability is complete; trust and visibility consumption are fully evidenced; provider, ordering and restart equivalence remain demonstrated; CP-3 evidence has been consolidated across C-1 through C-8; repository-truth inspection confirms implementation claims; CP-1 and CP-2 remain preserved; and the Authority possesses sufficient evidence to commence ECOS-F:6:5 CP-3 Certification & Closing Truth Inspection.

Constraints
C-1

Register Revision 11 remains authoritative.

C-2

CP-1 remains the certification floor.

C-3

CP-2 remains the behavioural floor.

C-4

CP-3 remains the certification target.

C-5

All thirteen standing pauses remain unlifted.

C-6

Schema ≠ Governance remains binding.

C-7

Engines Propose, Governance Decides remains binding.

C-8

Trust Never Cached remains binding.

C-9

Visibility Evaluated At Access remains binding.

C-10

No new behaviour scope may be invented.

Final Determination

ECOS-F:6:4 Discovery & Query Corpus Expansion, Conformance & CP-3 Preparation — COMMISSIONED.

Status: AUTHORISED FOR EXECUTION.

Character: Certification Preparation.

Discovery & Query Behaviours: Already Implemented.

Primary Objective: Certification-Grade Coverage, Traceability and CP-3 Readiness.

Next Authority Activity: ECOS-F:6:4 Disposition Review upon submission.
