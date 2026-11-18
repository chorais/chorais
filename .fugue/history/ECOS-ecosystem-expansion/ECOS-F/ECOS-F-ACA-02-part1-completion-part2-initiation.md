# Authority Act

## ACA-02

# ECOS-F Part 1 Completion
# And Part 2 Initiation

### Status

```text
Authority Act
```

### Purpose

This Act records the completion of the ECOS-F Part 1
Knowledge Substrate architecture programme.

This Act:

```text
Records

Clarifies

Reconciles

Transitions
```

existing doctrine.

This Act does not:

```text
Create New Architecture

Create New ADRs

Create New Findings

Create New Ownership

Create New Registry Models

Create URI Standards

Create Implementation Decisions
```

---

# Context

ECOS-F Part 1 has completed:

```text
Platform Shared Understanding

Authority Review

Architecture Review

Consistency Review

Authority Reconciliation
```

including:

```text
PSU-001
Core Platform Contract

PSU-002
Concurrency, Versioning,
Record Mutation

PSU-004
Identity, Authentication,
Attribution

PSU-005
Governance And Core Boundary

PSU-006
Persistence, Runtime Registries
And Storage

PSU-007
Reference Resolution And
Knowledge Lifecycle

PSU-008
Understanding Lifecycle,
Divergence And Maturity
```

together with associated Shared
Understanding, ADR, Future Concern
and Exploration Document reviews.

---

# Determination

## ACA-02.1

```text
ECOS-F Part 1

Knowledge Substrate

is considered:

Authority Complete

and

Design Complete
```

subject to the clarifications
recorded within this Act.

---

## ACA-02.2

```text
ECOS-F Part 1

is NOT considered
Implementation Complete.
```

Implementation remains the purpose
of Part 2.

---

## ACA-02.3

```text
Part 1 exits Authority Review.

Part 2 may enter
Implementation Planning.
```

---

# Knowledge Substrate Authority Position

The following architectural domains
are considered sufficiently established
for implementation planning:

```text
Knowledge

Relationships

Discovery

Understanding

Identity

Governance

Persistence

Collections

Distributed Fabric

Placement

Reference Resolution

Knowledge Lifecycle
```

These domains shall be treated as:

```text
Architecturally Established

Authority Reviewed

Implementation Ready
```

unless future implementation evidence
demonstrates a material defect.

---

# RegistryHub Clarification

## ACA-02.4

RegistryHub shall be interpreted as:

```text
A Behavioural Contract

A Registry Access Surface

A Registry Resolution Surface

A Registry Projection Surface
```

rather than as a storage technology
or persistence implementation.

---

## ACA-02.5

RegistryHub ownership shall be
understood through three distinct
concerns.

### Meaning Ownership

```text
RegistryHub
```

owns:

```text
Canonical Definitions

Registry Semantics

Registry Meaning

Registry Stewardship
```

consistent with existing authority.

---

### Persistence Custody

```text
Storage systems
```

persist registry artefacts.

Examples may include:

```text
Lattice Registry Storage

Future Registry Storage

Alternative Persistence Systems
```

Persistence custody does not imply:

```text
Semantic Ownership

Definition Ownership

Registry Authority
```

---

### Runtime Projection

Runtime RegistryHub implementations
may expose registry artefacts as:

```text
Runtime Projections

Runtime Views

Registry Access Surfaces
```

without becoming canonical owners.

---

## ACA-02.6

RegistryHub shall be considered:

```text
Storage Agnostic

Hydration Agnostic

Runtime Agnostic

Language Agnostic
```

provided behavioural obligations
remain satisfied.

---

Examples include:

```text
Chorais

Lattice

Future Registry Families

Future Runtime Platforms

Future Programming Languages
```

all implementing compatible
RegistryHub surfaces.

---

# Hydration Clarification

## ACA-02.7

Registry storage and registry
hydration remain independent concerns.

RegistryHub itself does not imply:

```text
Storage Location

Persistence Technology

Hydration Strategy

Federation Topology
```

---

Examples:

```text
Chorais may hydrate
registries from:

    Package Registration

    Runtime Discovery

    Configuration

    Entrypoints
```

while:

```text
Lattice may hydrate
registries from:

    Registry Artefacts

    Persisted Records

    Knowledge Substrate Stores
```

without affecting RegistryHub
behaviour.

---

## ACA-02.8

Hydration mechanisms remain outside
the RegistryHub contract.

RegistryHub consumers interact
through the registry surface rather
than through hydration internals.

---

# Reference Clarification

## ACA-02.9

References remain first-class
platform constructs.

References shall not be interpreted
as arbitrary identifiers.

---

## ACA-02.10

The apparent conflict between:

```text
References provide Identity only
```

and:

```text
References are Knowledge Artefacts
```

is considered reconciled.

---

The two statements operate at
different architectural layers.

### Reference Payload

References provide:

```text
Identity
```

and do not inherently provide:

```text
Meaning

Confidence

Trust

Importance

Relationship Semantics
```

---

### Reference Status

References participate in:

```text
Lifecycle

Resolution

Traversal

Substrate Behaviour
```

and therefore remain first-class
platform artefacts.

---

# Resolution Clarification

## ACA-02.11

Reference resolution and candidate
construction remain separate concerns.

---

Deterministic resolution:

```text
Reference

↓

Identity

↓

Artefact
```

remains distinct from:

```text
Candidate Discovery

Candidate Construction

Candidate Selection

Candidate Ranking
```

activities.

---

## ACA-02.12

The apparent conflict regarding
resolution ownership is considered
reconciled.

Identity-oriented resolution:

```text
Core Responsibility
```

Discovery-oriented resolution:

```text
Discovery Responsibility
```

Both responsibilities may coexist
without contradiction.

---

# Identity, Locator And Discovery

## ACA-02.13

Current evidence supports the
interpretation that:

```text
Identity

Locator

Discovery Expression
```

represent distinct concerns.

---

Illustratively:

```text
Identity

    What is this?
```

```text
Locator

    Where is this currently
    reachable?
```

```text
Discovery Expression

    How can matching artefacts
    be found?
```

---

## ACA-02.14

This Act does not define:

```text
Identity Semantics

Locator Semantics

Discovery Expression Semantics

URI Standards

Addressing Standards
```

which remain active exploration areas.

---

# Degradation Clarification

## ACA-02.15

Knowledge degradation and discovery
degradation shall be interpreted as
separate concerns.

---

Knowledge degradation concerns:

```text
Validity

Confidence

Lifecycle

Knowledge State
```

---

Discovery degradation concerns:

```text
Availability

Resolution

Lookup

Discovery Operations
```

---

These concerns may coexist without
conflict.

---

# Exploration Ownership

## ACA-02.16

The following Exploration Documents
remain active.

### ED-29

```text
Registry Family Federation
```

Owns:

```text
Registry Families

Federation Topology

Registry Flattening

Registry Family Behaviour
```

---

### ED-30

```text
Registry Identity,
Addressability And
Resolution Semantics
```

Owns:

```text
Identity

Locator

Discovery Expression

Addressability

Resolution Semantics
```

---

### ED-31

```text
Stimulus Surface,
Reinforcement And
Memory Telemetry
```

Owns:

```text
Stimulus Signals

Reinforcement

Usage Signals

Memory Telemetry

Maturity Inputs

Confidence Inputs
```

---

## ACA-02.17

None of:

```text
ED-29

ED-30

ED-31
```

shall be considered blockers to
Part 2 implementation planning.

---

# Part 2 Initiation

## ACA-02.18

ECOS-F Part 2 is hereby identified as:

```text
Lattice Implementation
```

---

Part 2 shall concern:

```text
Implementation

Delivery Planning

Technology Selection

Operational Design

Storage Realisation

Runtime Behaviour

Deployment Architecture

Execution Architecture
```

using Part 1 doctrine as the
authoritative architectural baseline.

---

## ACA-02.19

Part 2 shall not reopen:

```text
PSU-001 through PSU-008

Ratified ADRs

Resolved Reconciliation Findings
```

except where implementation evidence
demonstrates a material architectural
defect.

---

# Future Programme Structure

## ACA-02.20

Subject to Part 2 completion,
subsequent programme work may include:

```text
Part 3

Content Provider Architecture
```

including:

```text
Provider Models

Provider Federation

Provider Trust

Provider Lifecycle

Knowledge Acquisition

Provider Governance
```

---

This Act creates no implementation
decisions and no technology selections.
