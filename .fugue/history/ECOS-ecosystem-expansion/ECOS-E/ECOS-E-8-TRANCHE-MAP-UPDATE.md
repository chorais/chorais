# ECOS-E — Tranche Map Update Directive: ECOS-E:8 Refactor

TRANCHE MAP UPDATE

Authority:
figurativelycthulhu

Date:
2026-11-05

Update:
Refactor ECOS-E:8 into a multi-stage validation tranche.

Status:
APPROVED FOR RECORDING

## Context

ECOS-E:8 was originally defined as:

Reference Memory Providers

≥1 stdlib memory provider
operational through:

Discovery

Admission

Selection

Execution


This definition was produced before:

ECOS-E:7

FC-003A

FC-003B

FC-004

FC-004B


completed.

Subsequent work established:

Memory Provider Object Model

Provider Configuration Consumption

Provider Configuration Governance

Provider Documentation Standards

Provider Templates

Engine Templates


as accepted baseline assets.

The original ECOS-E:8 definition is therefore considered necessary but insufficient.

## Programme Determination

Authority determines that ECOS-E:8 shall validate:

Real Memory Providers

inside

The Accepted Memory Model


rather than merely validating provider registration.

Provider implementation alone is not sufficient.

Memory topology, scope, lifecycle and operational behaviours must also be assessed.

## Updated ECOS-E Structure

### ECOS-E:8A
Reference Memory Provider Foundation

Stream:

B


Purpose:

Validate reference
memory provider
implementations.


Minimum targets:

SQLite

Redis

Qdrant


Questions:

Can providers register?

Can providers admit?

Can providers hydrate?

Can providers execute?

Can providers operate
through the FC-003
consumption pathway?

Can providers operate
through the FC-004
governance pathway?


Outputs:

Provider Validation Report

Provider Comparisons

Provider Capability Matrix

### ECOS-E:8B
Memory Scope & Segmentation

Streams:

B
C


Purpose:

Determine memory
isolation boundaries.


Assessment areas:

Execution Memory

Scena Memory

Shared Memory

Global Memory

Namespace Boundaries


Candidate hypotheses:

H1
Execution memory
is isolated.

H2
Memory sharing
is explicit.

H3
Shared memory spaces
are valid.

H4
Global memory spaces
are valid.


Questions:

Can executions share memory?

Should executions
share memory?

What is the smallest
safe isolation boundary?

How do memory namespaces
relate to memory spaces?


Outputs:

Memory Scope Report

Namespace Findings

Isolation Findings

### ECOS-E:8C
Memory Composition & Sharing

Streams:

B
C


Purpose:

Validate memory
composition behaviour.


Assessment areas:

Inter-execution sharing

Inter-scena sharing

Shared lanes

Memory composition

Memory visibility


Questions:

Can memory spaces
be composed?

Can memory spaces
be inherited?

Can memory be shared
across provider boundaries?


Outputs:

Composition Findings

Sharing Findings

Space Topology Findings

### ECOS-E:8D
Memory Lifecycle & Persistence

Streams:

B
D


Purpose:

Validate lifecycle
semantics using
real providers.


Assessment areas:

Persistence

Retention

Replay

Mutation

Hibernate

Recovery

Cold/Warm/Hot memory


Questions:

How is memory reclaimed?

How is memory retained?

How is memory archived?

How should replay
interact with memory?


Outputs:

Lifecycle Assessment

Persistence Assessment

Replay Findings

### ECOS-E:8E
Operational Memory Behaviour

Streams:

B
D
E


Purpose:

Validate operational
memory semantics under
real execution conditions.


Assessment areas:

Mutation

Replay

Recovery

Eviction

TTL

Visibility

Operational correctness


Questions:

Do accepted memory
semantics survive
real execution?

Do providers behave
consistently?

Do AE-7 pressures
reappear under
operational conditions?


Outputs:

Operational Findings

Memory Behaviour Report

AE-7 Review Inputs

E:9 Inputs

E:10 Inputs

## Tranche Dependency Update

Replace:

ECOS-E:8
B
Reference Memory Providers


with:

ECOS-E:8A
B
Reference Memory Provider Foundation

↓

ECOS-E:8B
B/C
Memory Scope & Segmentation

↓

ECOS-E:8C
B/C
Memory Composition & Sharing

↓

ECOS-E:8D
B/D
Memory Lifecycle & Persistence

↓

ECOS-E:8E
B/D/E
Operational Memory Behaviour

## Updated ECOS-E Sequence

ECOS-E:7
B/C
Memory Provider Engine Assessment
✓ CLOSED

↓

FC-003A
Provider Configuration
Consumption Assessment
✓ CLOSED

↓

FC-003B
Provider Configuration
Consumption Implementation
✓ CLOSED

↓

FC-004
Provider Configuration
Governance
✓ CLOSED

↓

FC-004B
Provider Configuration
Governance Implementation
✓ CLOSED

↓

ECOS-E:8A
Reference Memory Provider Foundation

↓

ECOS-E:8B
Memory Scope & Segmentation

↓

ECOS-E:8C
Memory Composition & Sharing

↓

ECOS-E:8D
Memory Lifecycle & Persistence

↓

ECOS-E:8E
Operational Memory Behaviour

↓

ECOS-E:9
Capability Negotiation

↓

ECOS-E:10
Substrate Consumption &
Versioning / Evolution

## Authority Intent

E:8 is no longer merely
a provider validation unit.

E:8 is the first
full-scale validation
of the accepted
Memory Object Model
using real providers.

SQLite

Redis

Qdrant

and future providers

shall act as validation
substrates for:

Scope

Isolation

Composition

Lifecycle

Persistence

Operational behaviour.


The expanded ECOS-E:8 structure is therefore adopted as the authoritative tranche map going forward and shall be consumed before commissioning the opening of ECOS-E:8A.
