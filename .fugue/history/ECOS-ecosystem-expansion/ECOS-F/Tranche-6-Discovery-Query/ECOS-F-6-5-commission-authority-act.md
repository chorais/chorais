# AUTHORITY ACT — ECOS-F:6:5 Commissioning (recorded verbatim 2026-11-20)

COMMISSIONING AUTHORITY ACT
ECOS-F:6:5
CP-3 Certification & Closing Truth Inspection
Authority Intent

The Authority records:

ECOS-F:6
OPEN


with:

ECOS-F:6:0 ACCEPTED & CLOSED
ECOS-F:6:1 ACCEPTED & CLOSED
ECOS-F:6:2 ACCEPTED & CLOSED
ECOS-F:6:3 ACCEPTED & CLOSED
ECOS-F:6:4 ACCEPTED & CLOSED


The Authority further records that ECOS-F:6 now possesses:

Discovery Infrastructure
Enumeration Infrastructure
Invocation Infrastructure
Discovery Behaviour
Query Behaviour
Certification Corpus
Traceability Estate
Provider Conformance Estate
CP-3 Evidence Estate


as accepted artefacts.

The Authority therefore determines that implementation activity is complete and that the tranche shall now enter certification.

The purpose of this work unit is:

Certification
Verification
Validation
Repository Truth Inspection
Milestone Verification
Closure Readiness Assessment


The purpose is not:

Implementation
Remediation
Feature Expansion
Scope Growth


Findings are to be surfaced, not repaired.

Commission

The Authority hereby commissions:

ECOS-F:6:5
CP-3 Certification & Closing Truth Inspection

Status

AUTHORISED FOR EXECUTION

Classification
Item	ValueProgramme	ECOS-F
Tranche	ECOS-F:6
Work Unit	ECOS-F:6:5
Type	Certification
Milestone	M-4
Certification Boundary	CP-3
Authority Mode	Discovery & Verification
Purpose

Execute:

CP-3


in full.

Verify:

M-4
Discoverable & Queryable


against the approved charter.

Establish:

Repository Truth


for the complete tranche estate.

Prepare the Authority to determine:

Closure


or:

Further Work Required


based solely on evidence.

Scope
S-1
CP3-C1
Discovery & Query Realisation Completeness

Verify:

B-8 Discovery
B-9 Query


exist as executable runtime capability.

Reconcile implementation against:

Approved Charter
IA-04
Invocation Surface
Enumeration Surface


No capability may be accepted by assumption.

S-2
CP3-C2
Semantic Correctness

Verify:

discovery outcomes;
query outcomes;
validation outcomes;
fail‑closed outcomes;
visibility outcomes;
trust-consumption outcomes.

Certification shall verify behaviour, not merely implementation presence.

S-3
CP3-C3
Corpus & Traceability Certification

Verify:

fixture completeness;
traceability completeness;
IA‑04 coverage;
orphan absence;
coverage doctrine compliance.

The certification corpus prepared by ECOS-F:6:4 shall be certified.

S-4
CP3-C4
Layer Boundary Integrity

Verify:

Schema ≠ Governance


remains true.

Verify:

Engines Propose
Governance Decides


remains true.

Verify:

Trust Never Cached
Visibility Evaluated At Access


remain true.

No governance authority may exist within runtime execution.

S-5
CP3-C5
Structural & Behavioural Floor Revalidation

Re-execute:

CP-1


and:

CP-2


in full.

A regression in either floor shall fail certification.

No exception exists.

S-6
CP3-C6
Provider & Restart Certification

Execute certification across:

Filesystem
SQLite
PostgreSQL


including:

Discovery
Query
Enumeration
Ordering
Restart


Verification.

Execute:

SD-1


certification.

Execute:

R-1


availability verification.

No provider may be excluded.

S-7
CP3-C7
Runtime-Governance Verification

Verify:

Discovery Never Grants
Query Never Grants


Verify:

Trust Consumption


does not create governance outcomes.

Verify:

Visibility Evaluation


does not create governance outcomes.

No grant path may exist.

S-8
CP3-C8
Closing Repository Truth Inspection

Perform complete non-sampled inspection of:

Implementation
Tests
Fixtures
Evidence
Traceability
Certification Claims


Verify:

Claim
→ Code
→ Test
→ Evidence


for every certification assertion.

Documentation shall never count as implementation.

S-9
M-4 Verification

Determine whether:

M-4
Discoverable & Queryable


has been achieved.

Evaluate:

M4-1
M4-2
M4-3
M4-4
M4-5


individually.

No achievement may be presumed.

S-10
Closure Readiness Assessment

Determine whether ECOS-F:6 possesses:

Closure Readiness


or requires:

Corrective Commissioning


following certification.

This work unit shall not close the tranche.

It shall inform closure.

Mandatory Verification Battery

The following shall be executed fresh.

VB-1

Build verification.

VB-2

Vet verification.

VB-3

Complete unit battery.

VB-4

Discovery verification.

VB-5

Query verification.

VB-6

Corpus verification.

VB-7

Register verification.

VB-8

CP‑1 certification battery.

VB-9

CP‑2 certification battery.

VB-10

Provider certification battery.

VB-11

Restart certification battery.

VB-12

Repository truth inspection.

No prior result may be reused without re-verification.

Strong Acceptance Criteria
Certification Execution
AC-1

CP3-C1 executed.

AC-2

CP3-C2 executed.

AC-3

CP3-C3 executed.

AC-4

CP3-C4 executed.

AC-5

CP3-C5 executed.

AC-6

CP3-C6 executed.

AC-7

CP3-C7 executed.

AC-8

CP3-C8 executed.

Verification
AC-9

Fresh verification battery executed.

AC-10

Discovery certification recorded.

AC-11

Query certification recorded.

AC-12

Provider certification recorded.

AC-13

Restart certification recorded.

Truth Inspection
AC-14

Repository-truth inspection completed.

AC-15

Certification claims verified.

AC-16

Documentation-only claims identified.

AC-17

Shadow implementation search completed.

AC-18

Non-sampled inspection completed.

Milestone
AC-19

M4-1 dispositioned.

AC-20

M4-2 dispositioned.

AC-21

M4-3 dispositioned.

AC-22

M4-4 dispositioned.

AC-23

M4-5 dispositioned.

AC-24

M-4 determination produced.

Boundaries
AC-25

Register Revision 11 unchanged.

AC-26

Layer‑1 unchanged.

AC-27

Schema ≠ Governance preserved.

AC-28

Engines Propose, Governance Decides preserved.

AC-29

Trust Never Cached preserved.

AC-30

Visibility Evaluated At Access preserved.

AC-31

All thirteen standing pauses remain unlifted.

Closure Readiness
AC-32

Closure-readiness recommendation produced.

AC-33

Remaining risks identified.

AC-34

Remaining findings identified.

AC-35

Authority possesses sufficient closure evidence.

Completion
AC-36

Completion statement demonstrably true.

Deliverables
D-1

CP‑3 Certification Report

D-2

Discovery & Query Certification Report

D-3

Corpus & Traceability Certification Report

D-4

Provider & Restart Certification Report

D-5

Runtime-Governance Verification Report

D-6

Repository Truth Inspection Report

D-7

M‑4 Verification & Closure Readiness Report

D-8

Execution Record & Recommendations

Completion Statement

ECOS-F:6:5 shall not be considered complete unless the following statement is demonstrably true:

CP‑3 has been executed in full across C‑1 through C‑8; discovery and query behaviours have been certified; corpus and traceability certification have been completed; provider and restart certification have been completed; repository truth has been established through non-sampled inspection; M‑4 has been individually assessed and dispositioned; governance and runtime-boundary doctrines remain intact; all certification findings have been surfaced; and the Authority possesses sufficient evidence to determine whether ECOS-F:6 should be closed.

Constraints
C-1

No implementation authority exists.

C-2

No remediation authority exists.

C-3

No self-acceptance authority exists.

C-4

CP‑1 remains the structural floor.

C-5

CP‑2 remains the behavioural floor.

C-6

CP‑3 remains the certification target.

C-7

All thirteen standing pauses remain unlifted.

C-8

Schema ≠ Governance remains binding.

C-9

Engines Propose, Governance Decides remains binding.

C-10

Repository Truth supersedes implementation narrative.

Final Determination

ECOS-F:6:5 CP‑3 Certification & Closing Truth Inspection — COMMISSIONED.

Status: AUTHORISED FOR EXECUTION.**

Authority Mode: Discovery & Verification Only.

Implementation Authority: NONE.

Remediation Authority: NONE.

Certification Target: CP‑3.

Milestone Under Review: M‑4 Discoverable & Queryable.

Closure Readiness Assessment: REQUIRED.

Next Authority Activity: ECOS-F:6:5 Disposition Review upon submission, followed, if supported by evidence, by an ECOS-F:6 Validation Review and Closure Determination.
