Provenance note (executor): the following ECOS-F:6:0 Commissioning
Authority Act was recorded verbatim as issued by the Authority on
2026-11-20. Nothing below is executor-authored; records govern. The
commission's classification table first row ("Item	ValueProgramme	ECOS-F")
is transcribed as-issued.

---

COMMISSIONING AUTHORITY ACT
ECOS-F:6:0
Discovery & Query Establishment

Authority Intent

The Authority records:

ECOS-F:6
OPEN


with:

M-4 ESTABLISHED
CP-3 ESTABLISHED


under the approved ECOS-F:6 charter.

The Authority further records that:

ECOS-F:5
CLOSED


and constitutes the authoritative inherited baseline:

CP-1 ACHIEVED
CP-2 ACHIEVED
M-3 ACHIEVED
Independent Validation PASSED


The purpose of ECOS-F:6:0 is not implementation.

The purpose is establishment.

Specifically:

Discovery Inventory
Query Inventory
IA-04 Mapping
Invocation Surface Definition
Read-Path Enumeration Definition
CP-3 Planning


This work unit prepares execution.

It does not perform execution.

Commission

The Authority hereby commissions:

ECOS-F:6:0
Discovery & Query Establishment

Status

AUTHORISED FOR EXECUTION

Classification

Item	Value
Programme	ECOS-F
Tranche	ECOS-F:6
Work Unit	ECOS-F:6:0
Type	Establishment
Milestone	M-4
Certification Boundary	CP-3

Purpose

Transform the approved charter into an executable tranche baseline.

The result shall be:

An Authoritative Execution Blueprint


for discovery and query implementation.

The result shall not be:

Discovery Implementation
Query Implementation
Runtime Surface Construction
Provider Modification

Scope

S-1
Discovery Behaviour Inventory

Produce the authoritative inventory for:

B-8 Discovery


including:

discovery records;
discovery pipeline stages;
runtime consumers;
visibility interactions;
persistence interactions;
certification obligations.

Every discovery behaviour shall possess:

Owner
Runtime Surface
Evidence Destination
Acceptance Destination

S-2
Query Behaviour Inventory

Produce the authoritative implementation inventory for:

B-9 Query


including:

IA-04 clauses;
validation semantics;
sorting semantics;
filtering semantics;
result-shape semantics;
failure semantics;
canonical-ordering obligations.

Every query surface shall possess:

Owner
Runtime Surface
Evidence Destination
Acceptance Destination

S-3
IA-04 Conformance Matrix

Construct a complete:

IA-04
→ Behaviour
→ Runtime Surface
→ Test Obligation
→ Certification Obligation


mapping.

No IA-04 clause may remain unallocated.

No implementation inference may be required later.

S-4
Invocation Surface Definition

Establish the execution boundaries for the approved:

Scoped Runtime Invocation Surface


including:

owned entry points;
consumed behaviours;
invocation paths;
runtime responsibilities;
excluded areas.

Explicitly confirm:

ECOS-F:7 Ownership Preserved
ECOS-F:8 Ownership Preserved
ECOS-F:10 Ownership Preserved

S-5
Read-Path Enumeration Definition

Establish the execution boundaries for:

Scoped Read-Path Enumeration


including:

ownership;
provider implications;
ordering requirements;
read-only constraints;
SD-1 implications.

Explicitly confirm:

OP-1 Excluded
OP-2 Excluded
OP-4 Excluded
OP-5 Excluded


and remain routed to:

ECOS-F:11

S-6
Successor Input Reconciliation

Reconcile:

SI-1
SI-2
SI-3
SI-4
SI-5
SI-6


against the execution model.

Nothing may remain implicit.

Every inherited obligation shall receive a destination.

S-7
CP-3 Planning

Produce the authoritative execution plan for:

CP3-C1
CP3-C2
CP3-C3
CP3-C4
CP3-C5
CP3-C6
CP3-C7
CP3-C8


including:

Producer
Consumer
Evidence Source
Verification Method
Acceptance Destination

Explicit Exclusions

This work unit SHALL NOT:

E-1

Implement B-8.

E-2

Implement B-9.

E-3

Construct production invocation surfaces.

E-4

Construct read-path enumeration capability.

E-5

Modify providers.

E-6

Modify persistence contracts.

E-7

Modify Register Revision 11.

E-8

Modify layer-1.

E-9

Create governance authority.

E-10

Discharge future work units.

Design Input Obligations

The following are carried and mandatory.

DI-1
OBS-V-01-A


Invocation-surface inheritance.

Must be positioned.

Must not be silently resolved.

DI-2
OBS-V-01-B


Kind-complete corpus opportunity.

Must be dispositioned.

Must not be silently omitted.

DI-3
OBS-V-01-C


Operational behaviour inheritance.

Must be recorded.

DI-4
OBS-V-01-F


Generator/store direct-test rule.

Must remain binding.

Deliverables

D-1

Discovery Inventory Report

D-2

Query Inventory Report

D-3

IA-04 Conformance Matrix

D-4

Invocation Surface Definition

D-5

Read-Path Enumeration Definition

D-6

Successor Input Reconciliation

D-7

CP-3 Planning Matrix

D-8

Execution Readiness & Recommendations

Acceptance Criteria

Inventory

AC-1

Discovery inventory complete.

AC-2

Query inventory complete.

AC-3

All runtime surfaces identified.

AC-4

All acceptance destinations identified.

Conformance

AC-5

IA-04 coverage complete.

AC-6

No IA-04 clause unallocated.

AC-7

Certification obligations identified.

Boundaries

AC-8

Invocation boundaries defined.

AC-9

Enumeration boundaries defined.

AC-10

Successor ownership preserved.

AC-11

ECOS-F:11 routing preserved.

Inheritance

AC-12

SI-1 dispositioned.

AC-13

SI-2 dispositioned.

AC-14

SI-3 dispositioned.

AC-15

SI-4 dispositioned.

AC-16

SI-5 dispositioned.

AC-17

SI-6 dispositioned.

Certification Preparation

AC-18

CP3-C1 planned.

AC-19

CP3-C2 planned.

AC-20

CP3-C3 planned.

AC-21

CP3-C4 planned.

AC-22

CP3-C5 planned.

AC-23

CP3-C6 planned.

AC-24

CP3-C7 planned.

AC-25

CP3-C8 planned.

Governance

AC-26

No implementation performed.

AC-27

No authority boundary violated.

AC-28

Register Revision 11 unchanged.

AC-29

Layer-1 unchanged.

AC-30

All thirteen pauses remain unlifted.

Completion

AC-31

Completion statement demonstrably true.

Completion Statement

ECOS-F:6:0 shall not be considered complete unless the following statement is demonstrably true:

Discovery and query execution scope has been fully inventoried; IA-04 obligations have been completely mapped; invocation and enumeration boundaries have been explicitly defined; successor inputs and inherited obligations have been reconciled; CP-3 execution planning has been completed; no implementation has occurred; authority boundaries remain intact; and the Authority possesses sufficient evidence to commence ECOS-F:6:1.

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

No implementation authority exists.

Final Determination

ECOS-F:6:0 Discovery & Query Establishment — COMMISSIONED.

Status: AUTHORISED FOR EXECUTION.

Character: Foundational.

Implementation Authority: NONE.

Objective: Convert the approved charter into an executable tranche baseline.

Next Authority Activity: ECOS-F:6:0 Disposition Review upon submission.
