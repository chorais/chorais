# ECOS-F:6:1 Commissioning Authority Act

Provenance note (executor): recorded verbatim as issued by the Authority on 2026-11-20. Nothing below is executor-authored; records govern.

---

COMMISSIONING AUTHORITY ACT
ECOS-F:6:1
Discovery Infrastructure & Enumeration Foundation
Authority Intent

The Authority records:

ECOS-F:6
OPEN


with:

M-4 ESTABLISHED
CP-3 ESTABLISHED


and further records:

ECOS-F:6:0
ACCEPTED & CLOSED


with execution readiness verified for implementation activity.

The Authority further records the accepted establishment finding that:

Scoped Read-Path Enumeration


cannot be realised without an additive read-only extension to:

internal/store


and all certified persistence providers.

This finding is now converted from planning output into authorised implementation scope.

Commission

The Authority hereby commissions:

ECOS-F:6:1
Discovery Infrastructure & Enumeration Foundation

Status

AUTHORISED FOR EXECUTION

Classification
Item	ValueProgramme	ECOS-F
Tranche	ECOS-F:6
Work Unit	ECOS-F:6:1
Type	Foundational Implementation
Milestone	M-4
Certification Boundary	CP-3
Purpose

Implement the substrate required for future discovery and query behaviour.

This work unit establishes:

Read-Only Enumeration
Invocation Infrastructure
Provider Support
Verification Foundation


This work unit does not implement:

B-8 Discovery
B-9 Query


Those remain future work.

The objective is to create the enabling infrastructure on which discovery and query execution will later depend.

Authority Basis

Implementation shall conform to:

Approved ECOS-F:6 Charter.
ECOS-F:6:0 Acceptance Determination.
Scoped Runtime Invocation Surface disposition.
Scoped Read-Path Enumeration disposition.
SI-1 through SI-6 reconciliation.
CP3-C1 through CP3-C8 planning.

The following doctrines remain binding:

Schema ≠ Governance

Engines Propose
Governance Decides

Trust Never Cached

Visibility Evaluated At Access

Scope
S-1
Read-Only Enumeration Contract

Implement the authoritative:

Read-Only Enumeration Contract


required by the adopted Scoped Read-Path Enumeration boundary.

The implementation shall:

remain read-only;
preserve deterministic ordering;
support provider equivalence;
support future query execution.

The implementation shall not:

index;
mutate;
update;
delete;
paginate.
S-2
Provider Implementations

Implement the read-only enumeration capability for:

Filesystem
SQLite
PostgreSQL


All providers shall expose equivalent observable behaviour.

No provider may be deferred.

No provider may possess reduced capability.

S-3
Invocation Infrastructure

Implement the substrate underpinning the approved:

Scoped Runtime Invocation Surface


including:

runtime entry infrastructure;
execution routing infrastructure;
discovery/query hosting infrastructure;
runtime integration points.

This infrastructure shall support later behaviour implementation.

It shall not itself implement discovery or query behaviour.

S-4
Canonical Ordering Foundation

Implement deterministic ordering semantics required by:

M4-1
M4-2
M4-4


The implementation shall produce stable ordering outcomes across:

Filesystem
SQLite
PostgreSQL


The resulting rules shall become certification obligations under CP‑3.

S-5
Provider Equivalence Foundation

Implement the verification machinery necessary to prove:

Cross-Provider Equivalence


for future discovery/query operations.

The work unit shall establish the foundation for:

CP3-C6


and future certification activities.

S-6
Restart Foundation

Implement whatever infrastructure is required to support:

SD-1


restart validation for discovery/query surfaces.

The accepted:

R-1 PostgreSQL availability precondition


shall remain explicitly carried.

DI-4 Activation

The Authority records that:

DI-4


is now active.

Because this commission authorises changes within:

internal/store


the following become mandatory.

DI4-A

Direct store tests.

DI4-B

Provider-specific tests.

DI4-C

Negative-path tests.

DI4-D

Restart tests.

DI4-E

Provider-equivalence tests.

Indirect coverage is insufficient.

Explicit Exclusions

ECOS-F:6:1 SHALL NOT:

E-1

Implement B-8 Discovery behaviour.

E-2

Implement B-9 Query behaviour.

E-3

Implement IA-04 execution semantics.

E-4

Implement search ranking.

E-5

Implement indexing.

E-6

Implement pagination.

E-7

Modify Register Revision 11.

E-8

Modify layer‑1 contracts.

E-9

Create governance authority.

E-10

Expand scope into ECOS-F:11 capability.

Required Testing
Unit
T-1

Enumeration contract tests.

T-2

Ordering tests.

T-3

Negative enumeration tests.

T-4

Boundary-condition tests.

Direct Store Tests
T-5

Filesystem direct tests.

T-6

SQLite direct tests.

T-7

PostgreSQL direct tests.

T-8

Store-contract direct tests.

Provider Tests
T-9

Provider equivalence tests.

T-10

Cross-provider determinism tests.

T-11

Canonical ordering tests.

Restart Tests
T-12

Filesystem restart verification.

T-13

SQLite restart verification.

T-14

PostgreSQL restart verification.

T-15

Three-way restart equivalence verification.

Regression
T-16

CP‑1 regression verification.

T-17

CP‑2 regression verification.

T-18

Behaviour corpus verification.

T-19

Register verification.

Deliverables
D-1

Enumeration Contract Report

D-2

Provider Implementation Report

D-3

Invocation Infrastructure Report

D-4

Canonical Ordering Report

D-5

Provider Equivalence Report

D-6

Restart Validation Report

D-7

Test & Verification Report

D-8

Execution Record & Recommendations

Strong Acceptance Criteria
Implementation
AC-1

Read-only enumeration implemented.

AC-2

Filesystem implementation complete.

AC-3

SQLite implementation complete.

AC-4

PostgreSQL implementation complete.

AC-5

Invocation infrastructure implemented.

AC-6

Canonical ordering implemented.

Constraints
AC-7

Read-only semantics preserved.

AC-8

No indexing implemented.

AC-9

No pagination implemented.

AC-10

No mutation capability introduced.

AC-11

No governance authority introduced.

Testing
AC-12

All unit tests implemented and passing.

AC-13

All direct store tests implemented and passing.

AC-14

All provider tests implemented and passing.

AC-15

All restart tests implemented and passing.

AC-16

Negative-path tests implemented and passing.

AC-17

Boundary-condition tests implemented and passing.

Equivalence
AC-18

Provider equivalence demonstrated.

AC-19

Canonical ordering equivalence demonstrated.

AC-20

Restart equivalence demonstrated.

Preservation
AC-21

CP‑1 remains passing.

AC-22

CP‑2 remains passing.

AC-23

Register Revision 11 unchanged.

AC-24

Layer‑1 unchanged.

AC-25

Behaviour corpus remains valid.

Completion
AC-26

Completion statement demonstrably true.

Completion Statement

ECOS-F:6:1 shall not be considered complete unless the following statement is demonstrably true:

Read-only enumeration infrastructure and invocation infrastructure exist as executable runtime capabilities; all certified providers implement equivalent behaviour; deterministic canonical ordering is established; DI‑4 direct-test obligations are satisfied; SD‑1 restart obligations are satisfied; provider equivalence and restart equivalence are demonstrated; CP‑1 and CP‑2 remain preserved; no discovery or query behaviour has been prematurely implemented; and sufficient evidence exists to commence ECOS-F:6:2.

Constraints
C-1

Register Revision 11 remains authoritative.

C-2

CP‑1 remains the certification floor.

C-3

CP‑2 remains the behavioural floor.

C-4

CP‑3 remains the certification target.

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

Discovery and query behaviour remain out of scope.

Final Determination

ECOS-F:6:1 Discovery Infrastructure & Enumeration Foundation — COMMISSIONED.

Status: AUTHORISED FOR EXECUTION.

Character: Foundational Infrastructure Implementation.

DI‑4: ACTIVE.

SD‑1: MANDATORY.

Provider Equivalence: MANDATORY.

Read-Only Semantics: MANDATORY.

Next Authority Activity: ECOS-F:6:1 Disposition Review upon submission.
