# ECOS-F Platform Shared Understanding

# PSU-002

## Canonical Lattice Core Contract

### Status

```text
Agreed Working Position
```

This document records the current shared understanding regarding the Canonical Lattice Core Contract.

It is:

```text
Advisory

Non-authoritative

Technology-neutral

Implementation-facing
```

This document creates:

```text
No architecture

No authority

No ownership

No platform selection
```

It captures an emerging platform position only.

---

# Purpose

This document defines:

```text
What Lattice Core exposes

What Lattice Core guarantees

What Lattice Core owns

What Lattice Core does not own
```

independent of:

```text
Deployment model

Storage engine

Messaging technology

Runtime topology
```

---

# Core Contract Principle

Lattice Core provides:

```text
Canonical record management
```

for all ECOS-F capabilities.

The Core is:

```text
Record-centric
```

rather than:

```text
Capability-centric

Service-centric

Storage-centric
```

Services consume Lattice Core.

Services do not replace it.

---

# Core Responsibility Areas

Lattice Core owns:

```text
Contract Registry

Record Management

Validation

Reference Resolution

Relationship Traversal

Lifecycle Management

Versioning

Concurrency Control

Transactions

Identity Attribution

Access Control

Audit Recording

Canonical Serialisation

Query Execution

Event Generation
```

---

# Core Exclusions

Lattice Core does not own:

```text
Governance Decisions

Authority Evaluation

Business Policy

Discovery Ranking

Recommendation

Inference

Reasoning

Relationship Interpretation

Event Distribution
```

These concerns belong to capability services.

---

# Deployment Independence

The Core Contract remains identical regardless of deployment form.

Supported forms may include:

```text
Embedded

Local Service

Remote Service

Distributed Service
```

Topology changes shall not alter:

```text
Record semantics

Reference semantics

Concurrency semantics

Query semantics

Event semantics
```

---

# Record Model

The Core operates on:

```text
Generic Records
```

rather than capability-specific APIs.

The Core shall not require methods such as:

```text
CreateMembership

CreatePolicy

CreatePlacementDecision

CreateAssertion
```

The Core instead exposes generic record operations.

---

# Canonical Record Operations

The Core supports:

```text
CreateRecord

ReadRecord

UpdateRecord

RetireRecord

QueryRecords

ValidateRecord
```

Additional operations may exist, but these form the canonical baseline.

---

# Contract-Driven Behaviour

Contract definitions determine record behaviour.

Examples include:

```text
Mutability

Concurrency Requirements

Lifecycle Rules

Validation Rules

Reference Rules
```

The Core enforces behaviour.

Contracts declare behaviour.

---

# Record Identity

Every record possesses:

```text
RecordId
```

and:

```text
ContractType
```

Record identifiers shall be:

```text
Globally unique

Immutable

Opaque

Stable

Locally generatable
```

The Core Contract shall not require:

```text
Central identifier allocation
```

or any topology-specific id generation mechanism.

---

# Record Versioning

Every record possesses:

```text
RecordVersion
```

metadata.

Record versions:

```text
Increase monotonically

Never decrease

Never reuse prior values
```

Version metadata exists independently of mutability.

---

# Timestamps

Records additionally contain:

```text
Created Timestamp

Modified Timestamp
```

for:

```text
Audit

Diagnostics

Provenance

Presentation
```

Timestamps shall not be relied upon for:

```text
Concurrency Management

Conflict Detection
```

---

# Concurrency Control

## Principle

```text
Concurrency Control
is a Core Capability.

Concurrency Requirements
are a Contract Concern.
```

The Core always understands:

```text
Version comparison

Conflict detection

Version validation
```

Contracts determine when those behaviours are required.

---

## Preferred Model

The preferred concurrency approach is:

```text
Optimistic Concurrency
```

Mutation operations may require:

```text
Expected Version
```

to be supplied.

If:

```text
Expected Version
≠
Current Version
```

the mutation shall fail.

---

# Transactions

The Core supports:

```text
Atomic Transactions
```

A transaction shall:

```text
Fully Commit

or

Fully Roll Back
```

No partial completion shall be observable.

Implementation mechanisms remain implementation concerns.

---

# Mutability

Record classes may be:

```text
Mutable

Immutable

Retirable
```

as determined by contract definitions.

The Core does not assume:

```text
Event Sourcing

Append-only Storage

Universal Immutability
```

---

# Reference Model

References are first-class Core concepts.

References shall not be represented as arbitrary identifiers.

---

## Reference Structure

A reference contains:

```text
ContractType

RecordId
```

Conceptually:

```text
Reference
{
    ContractType
    RecordId
}
```

---

## Reference Responsibilities

The Core supports:

```text
Reference Validation

Reference Resolution

Batch Resolution

Reference Traversal
```

---

## Reference Principle

References provide:

```text
Identity
```

only.

References do not provide:

```text
Meaning

Confidence

Ranking

Importance

Relationship Semantics
```

---

# Relationship Traversal

The Core may traverse relationships in order to:

```text
Locate Records

Resolve References

Retrieve Related Records
```

The Core shall not:

```text
Interpret Relationships

Rank Relationships

Infer Meaning
```

from those relationships.

---

# Query Model

The Core owns retrieval.

The Core does not own interpretation.

---

## Core Query Responsibilities

The Core supports:

```text
Filtering

Sorting

Pagination

Batch Retrieval

Reference Resolution

Relationship Traversal
```

---

### Valid Examples

```text
confidence > 0.75

ORDER BY confidence DESC

ORDER BY createdDate ASC

LIMIT 100
```

These operations act on record structure only.

---

## Query Principle

The Core may perform any operation required to:

```text
Efficiently retrieve records.
```

The Core shall not perform operations that:

```text
Infer

Rank

Score

Recommend

Reason
```

over records.

---

# Resolution Context

Records may be retrieved from multiple lattices.

Record identity remains location independent.

Retrieved records therefore possess:

```text
Resolution Context
```

separate from record identity.

---

## Resolution Context Purpose

Resolution context exists to support:

```text
Refresh

Pagination

Update Validation

Re-query Operations

Multi-Lattice Safety
```

---

## Example Context

Resolution context may include:

```text
Lattice Identifier

Connection Identifier

Query Identifier
```

or equivalent information.

---

## Principle

Record identity remains:

```text
Location Independent
```

while retrieved records remain:

```text
Location Aware
```

for operational purposes.

---

# Event Model

## Principle

```text
The Core generates events.

The Platform distributes events.
```

---

## Event Generation

Record changes shall produce observable events.

Examples may include:

```text
Record Created

Record Updated

Record Retired
```

and similar change notifications.

---

## Event Distribution

The Core does not define:

```text
Message Buses

Queues

Streams

Callbacks

Consumer Groups
```

These remain platform concerns.

---

## Event Provenance

Every event shall be attributable.

Events shall contain sufficient information to identify:

```text
Originating Lattice

Originating Node

Originating Service

Originating Record

Originating Contract Type

Originating Record Version
```

where applicable.

---

## Event Principle

Event propagation mechanisms may vary.

Event provenance may not.

---

# Identity And Security

The Core enforces:

```text
Authentication

Access Control

Audit

Identity Attribution
```

The Core does not perform:

```text
Governance Decisions

Authority Evaluation

Policy Interpretation
```

---

# Governance Boundary

Lattice Core stores governance records.

Examples include:

```text
Policy Records

Delegation Records

Authority Records

Execution Records
```

The Core stores these records.

The Governance Service interprets them.

---

# Summary

The Canonical Lattice Core Contract is:

```text
Generic

Record-Centric

Contract-Driven

Topology Independent

Version Aware

Reference Aware

Query Capable

Event Producing

Security Enforcing
```

The Core provides:

```text
Structure

Integrity

Retrieval

Validation
```

Capability services provide:

```text
Meaning

Reasoning

Ranking

Governance

Interpretation
```

This distinction forms the foundation of ECOS-F platform implementation.
