# Shared Understanding
## Memory Provider Model

```text
Status:
Shared Understanding

Programme:
ECOS

Primary Consumer:
ECOS-E

Secondary Consumers:
ECOS-F
ECOS-G
ECOS-H
ECOS-I

Authority:
Programme Shared Understanding

Purpose:
Memory Provider Classification

Memory Provider Metadata

Memory Provider Capability Discovery

Memory Provider Engine Inputs

Not:
Architecture Ratification

Not:
ADR

Not:
Storage Implementation Selection
```

---

# Purpose

This document establishes a shared understanding of:

```text
Memory Providers
```

within the ECOS ecosystem.

Its purpose is to define:

```text
What a Memory Provider is

What information a Memory Provider
should expose

How Memory Providers participate
in discovery,
governance,
admission,
selection,
replay,
and execution
```

This document intentionally avoids:

```text
Selecting storage technologies

Mandating storage products

Defining final contracts

Mandating implementation decisions
```

These remain ECOS-E discovery concerns.

---

# Definition

A Memory Provider is a registry object family responsible for supplying:

```text
State Retention

State Retrieval

State Persistence

Replay Support

Context Storage
```

to the wider system.

A Memory Provider is not:

```text
A Database

A Vector Store

A Filesystem

An Object Store

A Cache
```

These may be implementations of a Memory Provider.

They are not the definition of Memory itself.

---

# Fundamental Principle

Memory should be treated as:

```text
A Behavioural Concept
```

rather than:

```text
A Storage Technology
```

Multiple storage technologies may satisfy the same memory behaviour.

One storage technology may satisfy multiple memory behaviours.

---

# Relationship To EBA-P

Memory Provider Engines should make reasonable effort to remain compliant with:

```text
ADR-0093

Engine Boundary Architecture
and Protocol (EBA-P)
```

Engine specialisation should favour:

```text
Discovery

Filtering

Capability Evaluation

Trait Evaluation

Governance Evaluation

Selection
```

over replacement of accepted engine responsibilities.

Where memory-provider requirements cannot be satisfied through EBA-P:

```text
The limitation should be recorded.

The limitation should be surfaced.

The limitation should become
programme evidence.
```

Architectural deficiencies discovered through implementation are inputs to future architectural review.

---

# Memory Provider Responsibilities

Memory Providers are expected to own:

```text
Storage Behaviour

Persistence Behaviour

State Retrieval

State Mutation

Replay Behaviour

Implementation-Specific Behaviour
```

Examples:

```text
Filesystem Storage

S3 Storage

Azure Blob Storage

Redis Storage

SQLite Storage

Vector Storage
```

are provider concerns.

These are not engine concerns.

---

# Memory Provider Engine Responsibilities

The Memory Provider Engine is expected to own:

```text
Discovery

Capability Evaluation

Trait Evaluation

Governance Evaluation

Admissibility

Selection

Resolution
```

The Memory Provider Engine is not expected to perform storage itself.

---

# Memory Operations

The following operations are recognised as candidate memory capabilities.

This list is illustrative rather than final.

---

## Core Operations

```text
read

write

append

delete

exists

list
```

These operations are intentionally similar to traditional IO operations.

---

## Optional Operations

```text
update

replace

search

query

enumerate
```

Support may vary by provider.

---

# Data Model Principle

Memory Providers should not assume a single data representation.

Examples:

```text
Text

Structured Objects

Documents

Binary Data

Embeddings

Provider-Specific Objects
```

may all be valid memory payloads.

The final memory contract remains an ECOS-E discovery concern.

---

# Persistence Traits

The following persistence traits are recognised.

---

## Ephemeral

```text
Exists only during execution.

Loss is expected.
```

Examples:

```text
In-Memory Buffers

Temporary Runtime State
```

---

## Restart-Persistent

```text
Survives process restart.

Not necessarily durable.
```

Examples:

```text
Local Files

SQLite

Local Service Storage
```

---

## Durable

```text
Expected to survive
system lifecycle events.
```

Examples:

```text
S3

Azure Blob

Persistent Databases
```

---

# Visibility Traits

The following visibility traits are recognised.

---

## Local

```text
Available to a single runtime
or host.
```

---

## Shared

```text
Available across multiple
runtime participants.
```

---

## Mesh-Available

```text
Available to a distributed
mesh of participants.
```

---

# Scope Traits

Memory may exist at differing scopes.

This list is illustrative rather than final.

---

## Invocation

```text
Single execution only.
```

---

## Session

```text
Single session lifespan.
```

---

## Persona

```text
Associated with a persona.
```

---

## Workflow

```text
Associated with a workflow
or execution chain.
```

---

## System

```text
Shared system-wide memory.
```

---

# Replay Principle

Replay is considered a first-class concern of memory.

Memory providers should expose sufficient information to support:

```text
Determinism

Replay

Audit

Investigation
```

where practical.

---

# Reconstruction Traits

Not all memory must be stored.

Some memory may be reconstructed.

---

## Reconstructable

Definition:

```text
The value can be recreated
from known deterministic inputs.
```

Examples:

```text
Generated Embeddings

Derived Transformations

Replayable Computations
```

Storage may be optional.

Reconstruction may be sufficient.

---

## Requires Persistence

Definition:

```text
The value cannot be reliably
recreated.
```

Examples:

```text
User Input

External API Results

Human Decisions

External Events
```

Persistence is expected.

---

# Caching Principle

Memory and caching are related but distinct concerns.

A cache is:

```text
An optimisation.
```

Memory is:

```text
A behavioural capability.
```

Providers may support:

```text
always-read

cacheable

cache-preferred

cache-required
```

or equivalent future traits.

These remain discovery concerns.

---

# Example Memory Providers

The following implementations are recognised as relevant ECOS-E discovery targets.

```text
Ephemeral Memory

Filesystem Memory

SQLite Memory

Redis Memory

S3 Memory

Azure Blob Memory

GCP Object Storage Memory

Vector Memory
```

Their inclusion does not imply implementation commitment.

They are evidence sources for memory modelling.

---

# Relationship To Knowledge And Content

Memory is not intended to solve:

```text
Knowledge

Retrieval

Content Management
```

Those concerns are expected to expand in future tranches.

However:

```text
Embeddings

Vector Storage

Retrieval Support
```

are expected areas of interaction.

ECOS-E should therefore investigate these relationships even where implementation remains outside tranche scope.

---

# Selection Principle

A Memory Provider should be selected based upon:

```text
Capabilities

Traits

Scope

Visibility

Persistence

Replay Characteristics

Governance

Resources
```

not merely:

```text
Storage Technology
```

The preferred model is:

```text
Capability Driven Selection
```

rather than:

```text
Implementation Driven Selection
```

---

# Implementation Multiplicity Principle

A single implementation may satisfy
multiple registry-object families.

Examples:

    Redis
        Memory Provider
        Database Provider

    SQLite
        Memory Provider
        Database Provider

    Vector Stores
        Memory Provider
        Knowledge Provider (future)

The family classification is determined by exposed capabilities and behaviour, not by implementation technology.

---

# Discovery Position

The following questions remain intentionally open.

---

## Capability Model

```text
Which operations are mandatory?

Which operations are optional?

How should operations be declared?
```

---

## Data Model

```text
What payload types are supported?

How should schemas be represented?

How should binary data be represented?
```

---

## Replay

```text
When should memory be persisted?

When is reconstruction sufficient?

How should replay metadata be represented?
```

---

## Scope

```text
What scopes are required?

How should scope inheritance behave?

Can memory span scopes?
```

---

## Persistence

```text
How should durability be represented?

How should availability be represented?

How should storage costs be represented?
```

---

## Embeddings

```text
How should embeddings be stored?

Should embeddings be first-class memory?

How should vector-based memory
participate in selection?
```

---

# Relationship To Future Tranches

Memory is expected to influence:

```text
ECOS-F
Knowledge & Content

ECOS-G
Data & Flow

ECOS-H
Identity & Trust
```

This document intentionally establishes shared terminology rather than final architecture.

---

# Success Condition

This document is successful if ECOS-E can answer:

```text
What is a Memory Provider?
```

before answering:

```text
Which Memory Providers should we build?
```

Memory behaviour should be defined before storage implementations are chosen.

Discovery should precede standardisation.

Evidence should precede architectural change.
```
