# AUTHORITY ACT
# ECOS-F:6:3 Disposition Review
# Acceptance Determination

## Authority Intent

The Authority has reviewed the submitted execution package for:

ECOS-F:6:3
Query Behaviour Implementation

The commissioned purpose of ECOS-F:6:3 was the implementation of:

B-9 Query

including:

IA-04 Runtime Execution
Filter Algebra
Operator Semantics
Validation
Result Shapes
Trust Consumption
Visibility-Constrained Query

as executable runtime behaviour.

The Authority evaluates the submission against the approved ECOS-F:6 charter, the accepted IA-04 conformance matrix, and the ECOS-F:6:3 commission.

## Findings

### Finding 6:3-F-1
Query Behaviour Reality

The Authority reviews the implemented:

`internal/query`

runtime surface.

The Authority accepts the determination that query now exists as:

Executable Runtime Behaviour

operating through actual runtime pathways.

The Authority further accepts that:

INV-1

has been realised through the query command surface and that the prior:

NOT REALISED

placeholder has been retired.

**Determination**

Query Behaviour — ACCEPTED

### Finding 6:3-F-2
IA-04 Runtime Realisation

The Authority reviews the submitted IA-04 conformance evidence.

The Authority accepts the determination that:

IA-04 §1–18

have been explicitly dispositioned and realised in accordance with the approved conformance mapping.

The Authority further accepts the implementation posture that:

§11
§12

are realised through explicit, evidenced no-op dispositions rather than silent omission.

No clause remains unallocated.

**Determination**

IA-04 Runtime Realisation — ACCEPTED

### Finding 6:3-F-3
Validation & Failure Semantics

The Authority reviews the validation surface.

The Authority accepts the determination that malformed, unsafe and unsupported queries fail closed through explicit runtime enforcement, including:

E-BOOLEAN-OPERATOR
E-REGISTRY-SURFACE
E-EVALUATION-CONTEXT
E-UNKNOWN-FIELD

and equivalent invalid-construction paths.

The Authority finds that failure semantics are executable rather than documentary.

**Determination**

Validation & Failure Semantics — ACCEPTED

### Finding 6:3-F-4
Visibility-Constrained Query

The Authority reviews runtime consumption of:

B-7 Visibility Behaviour

within query execution.

The Authority accepts the determination that:

Visibility Evaluated At Access

remains true under query execution.

The Authority further accepts the evidence that visibility outcomes are evaluated dynamically and not reused through cached state.

**Determination**

Visibility-Constrained Query — ACCEPTED

### Finding 6:3-F-5
Trust Consumption

The Authority reviews runtime consumption of:

B-6 Trust Behaviour

within query execution.

The Authority notes that ECOS-F:6:2 recorded trust consumption as a future observation.

The Authority accepts the determination that this observation has now been dispositioned through executable implementation and evidentiary testing.

The Authority further accepts the determination that:

Trust Never Cached

remains true during query execution.

**Determination**

Trust Consumption — ACCEPTED

**Effect**

OBS-6:2-A
CLOSED

### Finding 6:3-F-6
Result Shapes & Canonical Ordering

The Authority reviews implementation of:

IA-04 §15

and associated result-shape behaviour.

The Authority accepts the determination that:

all approved result shapes are executable;
outcomes remain deterministic;
ordering authority remains singular;
ordering remains provider independent.

The Authority further accepts the continuation of:

Canonical Ordering Foundation

as the sole ordering authority.

**Determination**

Result Shapes & Ordering — ACCEPTED

### Finding 6:3-F-7
Provider Equivalence

The Authority reviews the submitted cross-provider validation.

The Authority accepts the determination that:

Filesystem
SQLite
PostgreSQL

produce equivalent query outcomes and equivalent error surfaces.

The Authority finds no provider-specific semantic divergence requiring exception treatment.

**Determination**

Provider Equivalence — ACCEPTED

### Finding 6:3-F-8
Restart Validation

The Authority reviews execution of:

SD-1

restart obligations.

The Authority accepts the determination that query behaviour reproduces byte-identically across restart boundaries and that cross-provider restart equivalence has been demonstrated.

The Authority further accepts continued compliance with:

R-1

availability obligations.

**Determination**

Restart Validation — ACCEPTED

### Finding 6:3-F-9
Verification Battery

The Authority accepts the reported verification posture:

Build PASS
Vet PASS

1192 Test Executions PASS

registergen -verify PASS

behaviourgen -verify PASS

CP-1 PASS

The Authority finds no evidence of regression to:

CP-1
CP-2
Discovery Behaviour
Enumeration Foundation
Register Revision 11
Layer-1

**Determination**

Verification Posture — ACCEPTED

### Finding 6:3-F-10
Registry Surface Disposition

The Authority reviews:

OBS-6:3-A

The Authority accepts the implementation determination that:

§16 Registry Mode

fails closed and remains intentionally unrealised within ECOS-F:6 authority boundaries.

The Authority finds this consistent with the approved charter and existing routing posture.

**Determination**

OBS-6:3-A — RECORDED

### Finding 6:3-F-11
Proposal-Detected Trust Resolution

The Authority reviews:

OBS-6:3-C

The Authority accepts the determination that positive trust resolution is identified exclusively through proposal outcomes and not through any governance grant path.

The finding is therefore consistent with:

Schema ≠ Governance

and:

Engines Propose
Governance Decides

**Determination**

OBS-6:3-C — ADOPTED

## Acceptance Criteria Review

The Authority determines:

AC-1 through AC-36

satisfied.

No acceptance criterion has been identified as unmet.

**Determination**

AC-1..AC-36 — PASS

## Exclusion Review

The Authority reviews:

E-1 through E-12

The Authority finds no evidence that:

indexing capability was introduced;
pagination capability was introduced;
mutation capability was introduced;
governance authority was introduced;
Register Revision 11 was modified;
layer-1 was modified;
ECOS-F:11 scope was absorbed.

**Determination**

Exclusions E-1..E-12 — HELD

## Certification Evidence Review

The Authority accepts production of executable evidence supporting:

CP3-C1
CP3-C2
CP3-C3
CP3-C4
CP3-C7

and determines that CP-3 execution readiness has materially advanced through this work unit.

**Determination**

Certification Evidence — ACCEPTED

## Completion Statement Review

The Authority reviews the commissioned completion statement.

The evidence supports the determination that:

query behaviour exists as executable runtime capability;
IA-04 runtime execution exists;
visibility is evaluated at access;
trust is consumed and not cached;
provider, ordering and restart equivalence exist;
discovery remains operational;
CP-1 and CP-2 remain preserved;
no mutation capability has been introduced.

**Determination**

Completion Statement — TRUE

## Work Unit Disposition

The Authority determines:

ECOS-F:6:3
Query Behaviour Implementation

is:

ACCEPTED
CLOSED

## Authority Assessment

ECOS-F:6 now possesses both pillars required by the tranche charter:

Discovery

and:

Query

as executable runtime capabilities.

The Authority notes that the programme has progressed from:

Discoverable

to:

Discoverable & Queryable

in substantive implementation terms.

The Authority further notes that:

OBS-6:2-A

has been successfully dispositioned through implementation and that trust and visibility doctrines remain intact under live runtime execution.

This represents the second realised:

M-4 Behaviour

within the tranche.

## Final Determination

ECOS-F:6:3 — ACCEPTED & CLOSED.

Query Behaviour — ACCEPTED.

IA-04 Runtime Realisation — ACCEPTED.

Visibility-Constrained Query — ACCEPTED.

Trust Consumption — ACCEPTED.

Provider Equivalence — ACCEPTED.

Restart Validation — ACCEPTED.

Verification Posture — ACCEPTED.

Execution Readiness For ECOS-F:6:4 — VERIFIED.

## Programme Position

ECOS-F OPEN · ACTIVE-TRANCHE

Active Tranche:
ECOS-F:6
Discovery & Query

ECOS-F:6:0 ACCEPTED & CLOSED
ECOS-F:6:1 ACCEPTED & CLOSED
ECOS-F:6:2 ACCEPTED & CLOSED
ECOS-F:6:3 ACCEPTED & CLOSED

## Next Authority Activity

ECOS-F:6:4 Commissioning Authority Act

for:

Discovery & Query Corpus Expansion
Conformance
Traceability
CP-3 Preparation

including:

Discovery Fixture Estate
Query Fixture Estate
IA-04 Traceability
Dark-Path Coverage
Provider-Conformance Expansion
Certification-Evidence Consolidation

while preserving:

Discovery Behaviour
Query Behaviour
Provider Equivalence
Restart Equivalence
CP-1
CP-2
Trust Never Cached
Visibility Evaluated At Access
Schema ≠ Governance
Engines Propose, Governance Decides

throughout execution.
