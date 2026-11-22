# AUTHORITY ACT
# ECOS-F:6:2 Disposition Review
# Acceptance Determination

## Authority Intent

The Authority has reviewed the submitted execution package for:

ECOS-F:6:2
Discovery Behaviour Implementation

The commissioned purpose of ECOS-F:6:2 was the implementation of:

B-8 Discovery

as executable runtime behaviour operating over the foundations established by:

ECOS-F:6:0
ECOS-F:6:1

The Authority evaluates the submission against:

discovery-behaviour implementation;
runtime execution reality;
invocation-surface integration;
visibility-gated behaviour;
persistence round-trip behaviour;
provider equivalence;
restart equivalence;
CP3-C1, C2 and C4 evidence generation.

The Authority explicitly does not evaluate B‑9 Query implementation, which remains outside the scope of this work unit.

## Findings

### Finding 6:2-F-1
Discovery Behaviour Reality

The Authority reviews the implemented:

internal/discovery

execution surface and the registered:

invocation.KindDiscovery

runtime integration.

The Authority accepts the determination that discovery now exists as:

Executable Runtime Behaviour

rather than:

Specification
Design
Planning Artefact

The Authority further accepts that the behaviour executes through actual runtime pathways rather than test-only pathways.

Determination

Discovery Behaviour — ACCEPTED

### Finding 6:2-F-2
Discovery Pipeline Implementation

The Authority reviews the reported seven-stage discovery pipeline:

Request Parse
Scope Gate
Bounded Enumeration
Retrieval
Visibility Gate
Semantic Evaluation
Canonical Ordering & Round-Trip

The Authority accepts the implementation posture.

The Authority particularly notes the explicit fail‑closed rejection of:

IA-04 Query Shaped Inputs

which correctly preserves tranche boundaries.

Determination

Discovery Pipeline — ACCEPTED

### Finding 6:2-F-3
Visibility-Gated Discovery

The Authority reviews runtime consumption of:

B-7 Visibility Behaviour

The Authority accepts the determination that:

Visibility Evaluated At Access

remains true.

The Authority further accepts evidence that:

Visibility Outcomes
Are Not Cached

and that denials are handled uniformly without disclosure of protected content.

Determination

Visibility-Gated Discovery — ACCEPTED

### Finding 6:2-F-4
Discovery Record Production

The Authority reviews runtime production of:

Discovery Records

The Authority accepts the determination that:

records are runtime generated;
records are deterministic;
records are timestamp-free;
records round-trip successfully;
identities remain stable;
overwrite does not occur.

The Authority accepts collision handling through fail‑closed behaviour.

Determination

Discovery Record Production — ACCEPTED

### Finding 6:2-F-5
Persistence Round-Trip

The Authority reviews:

Discovery Record
→ Persist
→ Retrieve
→ Verify

behaviour across:

Filesystem
SQLite
PostgreSQL

The Authority accepts the determination that all certified providers successfully participate in the round-trip process.

Determination

Persistence Round-Trip — ACCEPTED

### Finding 6:2-F-6
Canonical Ordering

The Authority reviews the use of the accepted:

Canonical Ordering Foundation

from ECOS-F:6:1.

The Authority accepts the determination that ordering authority remains singular and provider-independent.

The Authority adopts the submitted F‑2 handoff posture and records canonical ordering as a future:

CP-3 Certification Obligation

Determination

Canonical Ordering — ACCEPTED

### Finding 6:2-F-7
Provider Equivalence

The Authority reviews the submitted equivalence evidence.

The Authority accepts the determination that discovery behaviour produces equivalent observable outcomes across:

Filesystem
SQLite
PostgreSQL

The Authority finds no provider-specific execution path requiring exception treatment.

Determination

Provider Equivalence — ACCEPTED

### Finding 6:2-F-8
Restart Equivalence

The Authority reviews execution of the discovery restart chain.

The Authority accepts the determination that:

Discovery Restart Equivalence

and:

Enumeration Restart Equivalence

have both been demonstrated across all certified providers using fresh-process execution.

The Authority further accepts continued compliance with:

R-1

during validation.

Determination

Restart Equivalence — ACCEPTED

### Finding 6:2-F-9
Verification Battery

The Authority accepts the reported verification posture:

Build PASS
Vet PASS

1108 / 1108 Test Executions PASS

registergen -verify PASS

behaviourgen -verify PASS

CP-1 Certification PASS

The Authority finds no evidence of regression to:

CP-1
CP-2
Register Revision 11
Layer-1

Determination

Verification Posture — ACCEPTED

### Finding 6:2-F-10
Scope Discipline

The Authority reviews the exclusion posture.

The Authority accepts the determination that:

B-9 Query

remains unimplemented.

The Authority further accepts that:

IA-04 Runtime Query Semantics

remain unrealised.

The tranche boundary between:

Discovery

and:

Query

has therefore been preserved.

Determination

Scope Discipline — ACCEPTED

### Finding 6:2-F-11
Trust Consumption Observation

The Authority reviews the submitted observation that:

B-6 Trust Behaviour

is not yet consumed within discovery execution.

The Authority accepts the determination that this is expected because no computed-field or query-evaluation surface exists within ECOS-F:6:2 scope.

The observation is recorded for future tranche work and is not considered a deficiency.

Determination

Observation Recorded — NON-BLOCKING

## Acceptance Criteria Review

The Authority determines:

AC-1 through AC-31

satisfied.

No acceptance criterion has been identified as unmet.

Determination

AC-1..AC-31 — PASS

## Exclusion Review

The Authority reviews:

E-1 through E-12

The Authority finds no evidence that:

query behaviour was implemented;
IA-04 execution was implemented;
indexing capability was introduced;
pagination capability was introduced;
governance authority was created;
Register Revision 11 was modified.

Determination

Exclusions E‑1..E-12 — HELD

## Completion Statement Review

The Authority reviews the commissioned completion statement.

The evidence supports the determination that:

discovery behaviour exists as executable runtime capability;
invocation integration exists;
enumeration integration exists;
visibility is evaluated at access;
visibility is not cached;
provider and restart equivalence exist;
CP‑1 and CP‑2 remain preserved;
query capability remains unimplemented.

Determination

Completion Statement — TRUE

## Work Unit Disposition

The Authority determines:

ECOS-F:6:2
Discovery Behaviour Implementation

is:

ACCEPTED
CLOSED

## Authority Assessment

ECOS-F:6:2 represents the first realised:

M-4 Behaviour

within the programme.

The tranche now possesses:

Enumeration Foundation
Invocation Foundation
Discovery Behaviour
Provider Equivalence
Restart Equivalence

while preserving the separation between:

Discovery

and:

Query

required by the approved charter.

The Authority finds that the tranche has transitioned from:

Discovery Planned

to:

Discovery Operational

and remains on a credible path toward:

M-4
Discoverable & Queryable

## Final Determination

ECOS-F:6:2 — ACCEPTED & CLOSED.

Discovery Behaviour — ACCEPTED.

Visibility-Gated Discovery — ACCEPTED.

Persistence Round-Trip — ACCEPTED.

Provider Equivalence — ACCEPTED.

Restart Equivalence — ACCEPTED.

Verification Posture — ACCEPTED.

Scope Discipline — ACCEPTED.

Execution Readiness For ECOS-F:6:3 — VERIFIED.

## Programme Position

ECOS-F OPEN · ACTIVE-TRANCHE

Active Tranche:
ECOS-F:6
Discovery & Query

ECOS-F:6:0
ACCEPTED & CLOSED

ECOS-F:6:1
ACCEPTED & CLOSED

ECOS-F:6:2
ACCEPTED & CLOSED

## Next Authority Activity

ECOS-F:6:3 Commissioning Authority Act

for:

Query Behaviour Implementation

including:

IA-04 Runtime Execution
Filter Algebra
Operator Semantics
Result Shapes
Validation Semantics
Canonical Query Ordering

together with:

Trust Consumption
Computed Field Evaluation
Visibility-Constrained Query Execution

while preserving:

Read-Only Enumeration
Discovery Behaviour
Provider Equivalence
Restart Equivalence
Trust Never Cached
Visibility Evaluated At Access
Schema ≠ Governance
Engines Propose, Governance Decides

throughout execution.
