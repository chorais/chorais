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
# ECOS-F Platform Shared Understanding

# PSU-004

## Identity, Authentication And Attribution

### Status

```text
Agreed Working Position
```

This document records the current shared understanding regarding:

```text
Identity

Authentication

Attribution

Audit

Access Control
```

within the ECOS-F platform.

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

No technology selection
```

It captures an emerging platform position only.

---

# Purpose

This document defines:

```text
How identities are represented

How identities are authenticated

How actions are attributed

How records are audited

How platform security boundaries operate
```

independent of:

```text
Deployment topology

Authentication technology

Identity provider

Transport protocol
```

---

# Core Principle

Identity and Governance are separate concerns.

The platform shall distinguish between:

```text
Who performed an action

and

Whether they were permitted
to perform that action.
```

The first concern belongs to:

```text
Lattice Core
```

The second concern belongs to:

```text
Governance Services
```

---

# Identity Model

Lattice Core must be able to identify:

```text
Actors

Services

Nodes

Lattices
```

for purposes of:

```text
Authentication

Attribution

Audit

Tracing

Security
```

---

# Identity Categories

## Human Actor Identity

Represents:

```text
People

Operators

Administrators

Reviewers

Authors
```

Examples:

```text
User Accounts

Directory Identities

External Identities
```

The Core does not care how identities are created.

The Core must be able to recognise and attribute actions to them.

---

## Service Identity

Represents:

```text
Applications

Background Processes

Agents

Automation Components
```

Examples:

```text
Discovery Service

Relationship Service

Governance Service

Import Service
```

Every service interacting with Lattice Core shall possess an identity.

---

## Node Identity

Represents:

```text
A deployed runtime instance
```

including:

```text
Embedded Nodes

Server Nodes

Fabric Nodes
```

Node identities exist for:

```text
Tracing

Diagnostics

Replication

Event Provenance
```

---

## Lattice Identity

Represents:

```text
A logical lattice instance
```

regardless of deployment form.

Examples:

```text
Embedded Lattice

Finance Lattice

Stock Lattice

Regional Lattice
```

Every lattice shall possess:

```text
A globally unique
Lattice Identifier.
```

---

# Authentication

## Core Principle

The platform must prevent:

```text
Anonymous mutation

Anonymous administration

Anonymous governance activity
```

Every operation must be attributable to an authenticated identity.

---

## Authentication Responsibility

The Core enforces authentication.

The Core does not prescribe authentication technology.

Examples may include:

```text
Directory Authentication

OAuth

Certificates

API Keys

Mutual TLS

Local Credentials

Future Mechanisms
```

All are implementation concerns.

---

# Authentication Outcome

Following successful authentication the Core receives:

```text
Authenticated Identity
```

and not:

```text
Authentication Mechanism
```

The Core should operate on identity information.

Not authentication technology.

---

# Attribution

## Principle

Every mutation shall be attributable.

The platform shall record:

```text
Who

What

When

Where
```

for every mutation operation.

---

## Attribution Fields

Records may include:

```text
Created By

Modified By

Created At

Modified At
```

or equivalent metadata.

The specific representation remains an implementation concern.

---

# Audit

## Principle

The Core shall provide sufficient information to reconstruct:

```text
Record History

Mutation History

Operational Activity
```

for supported records.

---

## Audit Requirements

The platform shall support:

```text
Mutation Attribution

Version Attribution

Administrative Attribution

Event Attribution
```

---

# Access Control

## Principle

The Core shall protect itself.

The Core is a security boundary.

---

## Core Responsibility

The Core decides:

```text
Can this authenticated
identity execute this operation
against the Core?
```

Examples:

```text
Read

Create

Update

Delete

Administer
```

---

## Governance Responsibility

Governance decides:

```text
Should this record exist?

Should this approval be granted?

Should this delegation occur?

Should this policy be applied?
```

The Core does not evaluate governance meaning.

---

# Security Layers

The platform separates:

## Layer 1

Identity

```text
Who are you?
```

---

## Layer 2

Access Control

```text
Can you invoke
this operation?
```

---

## Layer 3

Governance

```text
Should this activity
be authorised?
```

---

# Governance Separation Principle

The Core shall never infer:

```text
Authority

Delegation

Approval

Policy Intent
```

from authenticated identity alone.

Authentication does not imply authority.

Access does not imply governance approval.

---

# Lattice Identity

## Principle

Every lattice requires identity.

This remains true regardless of deployment form.

Examples:

```text
Embedded

Client-Server

Distributed Mesh
```

all require:

```text
Lattice Identity
```

---

## Purpose

Lattice identity exists to support:

```text
Record Provenance

Event Provenance

Replication

Tracing

Federation

Operational Safety
```

---

# Multi-Lattice Operation

Services may interact with multiple lattices simultaneously.

Examples:

```text
Finance Lattice

Stock Lattice

Operations Lattice
```

A platform consumer must be able to determine:

```text
Which lattice supplied a record

Which lattice owns a record

Which lattice should receive updates
```

---

# Record Identity Versus Lattice Context

The platform separates:

```text
Record Identity
```

from:

```text
Lattice Context
```

---

## Record Identity

Remains:

```text
ContractType

RecordId
```

and remains location-independent.

---

## Lattice Context

Contains:

```text
Origin Lattice

Connection Context

Resolution Context
```

and supports:

```text
Updates

Pagination

Re-query

Refresh

Validation
```

---

# Resolution Context

Retrieved records may carry:

```text
Resolution Context
```

outside of the record identity.

Examples may include:

```text
Lattice Identifier

Connection Identifier

Query Identifier
```

or equivalent implementation-specific metadata.

---

# Mutation Safety

The platform shall prevent accidental cross-lattice mutation.

Example:

```text
Record retrieved
from Finance Lattice

Record accidentally submitted
to Stock Lattice
```

The receiving lattice shall possess sufficient context to:

```text
Reject

Validate

Route
```

the operation safely.

The platform shall not silently create unintended data because lattice origin information was lost.

---

# Event Attribution

## Principle

Every event must be attributable.

This requirement applies regardless of:

```text
Embedded deployment

Client-Server deployment

Distributed deployment

Mesh deployment
```

---

## Event Provenance

Events shall contain sufficient information to identify:

```text
Originating Lattice

Originating Node

Originating Service

Originating Record

Originating Contract Type

Originating Version
```

where applicable.

---

# Event Transport

The Core guarantees:

```text
Event Production

Event Attribution

Event Provenance
```

The Core does not prescribe:

```text
Queues

Streams

Buses

Callbacks

Consumer Groups
```

These remain platform implementation concerns.

---

# Service Identity And Events

Every emitted event must remain traceable to:

```text
The initiating actor

The initiating service

The initiating lattice
```

regardless of how many systems subsequently process that event.

---

# Identity Evolution

Future identity systems may evolve.

Future authentication systems may evolve.

Future federation models may evolve.

The platform shall therefore treat:

```text
Identity

Authentication

Attribution
```

as separate concerns.

This allows authentication mechanisms to change without changing Core behaviour.

---

# Delegated Identity

The platform shall support
delegation chains.

An operation may be executed
by one identity on behalf of
another identity.

Examples include:

User -> Service

Service -> Service

Service -> Agent

The original requesting
identity shall remain
traceable through attribution
and audit records.

---

# System Identity

The platform may execute
operations under a recognised
system identity.

System identities shall remain
distinguishable from human
and service identities.

---

# Identity Lifecycle

Identity retirement shall
not invalidate historical
attribution.

Historical records shall
continue to reference
retired identities.

---

# Trust Domains

Authentication establishes
identity.

Authentication does not
establish trust.

Trust relationships between
lattices, services or external
identities remain separate
platform concerns.

---

# Administrative Recovery

The platform shall support
administrative recovery
mechanisms.

Recovery mechanisms shall
remain attributable and
auditable.

Recovery capabilities shall
not bypass attribution.

---

# Summary

The Identity, Authentication And Attribution position is:

```text
Every actor is identifiable.

Every service is identifiable.

Every node is identifiable.

Every lattice is identifiable.

Every mutation is attributable.

Every event is attributable.

The Core enforces identity.

The Core enforces access.

Governance evaluates authority.

Record identity remains location independent.

Lattice context remains location aware.

Authentication answers:
    Who are you?

Access Control answers:
    Can you do this?

Governance answers:
    Should this happen?
```

These principles form the identity and security foundation of the ECOS-F platform.
# ECOS-F Platform Shared Understanding

# PSU-005

## Governance And Core Boundary

### Status

```text
Agreed Working Position
```

This document records the current shared understanding regarding:

```text
Governance

Authority

Access Control

Decision Making

Core Responsibilities

Governance Service Responsibilities
```

within the ECOS-F platform.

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

No technology selection
```

It captures the current platform position only.

---

# Purpose

This document defines:

```text
What Governance Is

What Governance Is Not

What Lattice Core Owns

What Governance Services Own

Where Security Boundaries Exist

How Governance Interacts With Core
```

independent of:

```text
Deployment Topology

Governance Technology

Workflow Technology

Approval Systems

Federation Models
```

---

# Core Principle

Governance is not a single concern.

The platform separates:

```text
Platform Security

Governance

Business Process
```

into distinct layers.

Each layer possesses different
responsibilities and ownership.

---

# Governance Layers

## Layer 1

Platform Security

Owned by:

```text
Lattice Core
```

Responsibilities include:

```text
Authentication

Access Control

Record Protection

Audit

Attribution

Mutation Enforcement
```

Questions answered:

```text
Who are you?

Can you invoke this operation?

Can you access this record?

Can you mutate this perspective?
```

---

## Layer 2

Governance

Owned by:

```text
Governance Services
```

Responsibilities include:

```text
Authority

Delegation

Approval

Policy Evaluation

Decision Making
```

Questions answered:

```text
Should this happen?

Who may approve?

What delegation applies?

What authority exists?
```

---

## Layer 3

Business Process

Owned by:

```text
External Systems

Workflow Engines

Operational Processes
```

Responsibilities include:

```text
Review

Compliance

Escalation

Coordination

Business Workflow
```

Questions answered:

```text
What organisational process occurred?
```

---

# Principle

```text
Authentication
≠
Authority

Access
≠
Approval

Governance
≠
Workflow
```

These concerns remain intentionally separate.

---

# Lattice Core Responsibilities

Lattice Core owns:

```text
Authentication

Access Control

Record Protection

Audit

Identity Attribution

Validation

Mutation Enforcement

Security Boundaries
```

Core security is considered a Core concern.

---

# Governance Service Responsibilities

Governance Services own:

```text
Delegation

Authority Evaluation

Approval Decisions

Policy Interpretation

Governance Workflows

Organisational Constraints
```

Governance Services interpret governance.

The Core does not.

---

# Core Protection Principle

Lattice Core must remain capable of protecting itself.

The Core shall not depend upon:

```text
Governance Services

Workflow Systems

Approval Engines

External Authorisation Systems
```

in order to remain secure.

---

# Independent Deployment

## Principle

Lattice Core must remain independently deployable.

Examples include:

```text
Embedded

Local Service

Remote Service

Distributed Runtime
```

The absence of Governance Services
shall not prevent:

```text
Authentication

Access Control

Audit

Record Protection
```

from operating correctly.

---

# Governance Records

Governance artefacts may be stored
within Lattice Core.

Examples include:

```text
Policies

Delegations

Authority Records

Approval Records

Governance Decisions
```

The Core stores these records.

Governance Services evaluate them.

---

# Governance Identity

Governance Services shall possess
their own identities.

Examples may include:

```text
governance://*

governance://finance

governance://system
```

or equivalent future models.

Governance actions shall remain:

```text
Attributable

Auditable

Traceable
```

in the same manner as all other mutations.

---

# System Identity

The platform may perform actions
using recognised system identities.

Examples:

```text
Maintenance

Lifecycle Management

Recalculation

Automated Governance Operations
```

System identities shall remain distinguishable from:

```text
User Identities

Service Identities

Governance Identities
```

---

# Delegated Identity

Operations may execute through delegated chains.

Examples:

```text
User
    ↓
Governance Service
    ↓
Core
```

or:

```text
Service
    ↓
Service
    ↓
Core
```

The original initiating identity should remain
traceable through attribution and audit data.

---

# Identity Lifecycle

Identity retirement shall not invalidate history.

Examples:

```text
Removed User

Expired Service

Retired Governance System
```

Historical audit records shall remain attributable.

Historical governance decisions shall remain explainable.

---

# Governance-Managed Artefacts

Some records may be designated:

```text
Governance Managed
```

Examples may include:

```text
Policies

Delegations

Authority Records
```

The specific designation mechanism remains
an implementation concern.

---

# Governance Mutation Principle

The platform should support records whose mutation
is restricted to approved governance identities.

This enables:

```text
Protected Governance Records

Governance-Controlled State

Authority Preservation
```

without requiring Core understanding of governance semantics.

---

# Perspective-Based Access

## Current Position

Record-level permissions are considered possible
but operationally expensive.

The preferred direction currently identified is:

```text
Perspective-Level Access Control
```

---

## Principle

Assertions remain canonical.

Perspectives evaluate assertions.

Permissions should therefore operate primarily at the:

```text
Perspective Boundary
```

rather than the individual assertion level.

---

## Examples

Potential examples include:

```text
finance://*

engineering://*

governance://*

operations://*
```

or equivalent future perspective structures.

---

## Benefits

Perspective-based security naturally supports:

```text
Ownership

Domain Separation

Access Management

Scalable Governance
```

while avoiding excessive record-level permission management.

---

# Perspective Ownership

Perspective ownership and perspective participation
are distinct concerns.

Potential distinctions include:

```text
Perspective Administrators

Perspective Contributors

Perspective Readers

Perspective Evaluators
```

Exact future models remain implementation concerns.

---

# Policy

## Principle

A policy is primarily a:

```text
Governance Record
```

rather than executable logic.

---

## Policy Execution

Policy execution generally occurs within:

```text
Governance Services
```

rather than Lattice Core.

---

## Exception

Core security policies may be enforced by:

```text
Lattice Core
```

where required to protect:

```text
Authentication

Access Control

Platform Integrity
```

---

# Trust Domains

Authentication establishes identity.

Authentication does not establish trust.

Trust relationships remain distinct concerns.

Examples include trust between:

```text
Lattices

Services

Governance Systems

Future Federated Participants
```

---

# Administrative Recovery

The platform should support administrative recovery.

Examples include:

```text
Lost Credentials

Disabled Accounts

Failed Identity Providers

Administrative Lockout
```

Recovery actions shall remain:

```text
Auditable

Attributable

Traceable
```

and shall not bypass attribution.

---

# Registry-Governed Artefacts

The platform recognises the existence of
governed artefacts including:

```text
Contracts

Perspectives

Lenses

Collections
```

and similar first-class definitions.

These artefacts may participate in
governance, versioning and lifecycle management.

---

# Registry Boundary Principle

Governance of registry artefacts remains distinct from:

```text
Knowledge Management

Assertion Lifecycle

Relationship Lifecycle

Core Mutation Rules
```

Registry artefacts influence behaviour.

They are not themselves governance decisions.

---

# Deferred Concerns

The following recognised topics remain outside
the scope of PSU‑005.

---

## ED-29

Registry Family Federation Model

Recorded as:

```text
ED-29
```

This concern covers:

```text
Registry Families

Registry Federation

Registry Advertisement

Registry Locality

Federated Discovery

Registry Family Ownership
```

PSU‑005 acknowledges this concern but does not
attempt to resolve it.

---

## ED-30

Registry Identity, Addressability
And Resolution Semantics

Recorded as:

```text
ED-30
```

This concern covers:

```text
Identity

Addressability

Resolution

Locators

Discovery Expressions

Cross-Family References
```

PSU‑005 acknowledges this concern but does not
attempt to resolve it.

---

## Principle

The existence of:

```text
Registry Federation

Registry Identity

Addressability
```

concerns shall not constrain current governance findings.

Governance findings recorded within PSU‑005
remain valid regardless of future outcomes
within ED‑29 and ED‑30.

---

# Summary

The Governance And Core Boundary position is:

```text
Lattice Core protects itself.

Governance Services evaluate authority.

Workflow Systems manage process.

Authentication is not authority.

Access is not approval.

Core security shall remain deployable
without Governance Services.

Governance records may be stored by Core.

Governance meaning is interpreted by
Governance Services.

Perspective-based access is the preferred
security direction.

Policies are primarily governance records.

Governance identities remain attributable.

Registry concerns exist but remain
outside the scope of this document.

ED-29 and ED-30 preserve those concerns
for future investigation.
```

These principles establish the current
governance boundary for the ECOS-F platform.
# ECOS-F Platform Shared Understanding

# PSU-006

## Persistence, Runtime Registries And Storage Boundaries

### Status

```text
Agreed Working Position
```

This document records the current shared understanding of:

```text
Persistence

Storage Categories

Runtime Registries

Collections

Recovery

Replication

Backup

Cross-Store References

Storage Abstraction
```

within the ECOS-F platform.

This document is:

```text
Advisory

Technology Neutral

Implementation Facing

Non-Authoritative
```

This document creates:

```text
No ADR

No Authority

No Technology Selection

No Implementation Mandate
```

It records the current platform understanding only.

---

# Purpose

This document establishes a shared position regarding:

```text
How Lattice persists information

How runtime registries relate to persistence

How storage categories operate

How recovery and replication operate

How collections participate in persistence

How cross-store references behave
```

while remaining independent of:

```text
Storage Technology

Deployment Topology

Database Selection

Replication Technology

Backup Technology
```

---

# Foundational Principle

Lattice Core is the authoritative persistence platform for ECOS-F.

Lattice Core provides:

```text
Persistence

Lifecycle

Recovery

Backup

Replication
```

over multiple logical storage categories.

---

# Storage Category Model

Lattice shall support multiple logical storage categories.

A storage category represents:

```text
Purpose

Schema

Storage Characteristics

Recovery Characteristics
```

rather than implementation.

---

## PSU-006.1

```text
Knowledge, Registry and Governance
represent logical persistence categories.

They are not independent Core
subsystems.
```

---

## PSU-006.2

```text
Lattice Core exposes unified
Persistence, Lifecycle, Backup and
Replication capabilities across all
storage categories.
```

---

# Required Storage Categories

The following categories are considered mandatory.

---

## Knowledge Store

Responsible for:

```text
Assertions

Relationships

Engrams
```

and related knowledge artefacts.

---

## Registry Store

Responsible for:

```text
Contracts

Perspectives

Lenses

Collections

Registry Artefacts
```

and related definitions.

---

## Governance Store

Responsible for:

```text
Policies

Delegations

Authority Records

Governance Artefacts
```

and related governance information.

---

## PSU-006.11

```text
Knowledge, Registry and Governance
represent the minimum logical storage
categories required by Lattice Core.
```

---

# Storage Category Extension

Additional categories may be introduced in future.

Examples include:

```text
Analytics

Telemetry

Cache

Archive
```

or future platform-specific categories.

---

## Storage Category Requirement

Every storage category shall define:

```text
Purpose

Schema Contract

Permitted Artefacts
```

before use.

---

# Storage Abstraction

Persistence implementation remains independent
of Core semantics.

---

## PSU-006.3

```text
Storage technology is an
implementation concern.

Core semantics remain independent
from persistence technology.
```

---

Potential implementations include:

```text
SQLite

PostgreSQL

Filesystem

Memory Storage

Blob Storage

Distributed Stores
```

or equivalent future technologies.

---

# Storage Adapters

Persistence is performed through:

```text
Storage Adapters
```

Storage adapters determine:

```text
Persistence Behaviour

Read Behaviour

Write Behaviour

Storage Technology Integration
```

---

# Recovery Adapters

Recovery is performed through:

```text
Recovery Adapters
```

Recovery adapters determine:

```text
Backup

Restore

Snapshot

Export

Journal Replay

Replication
```

behaviour.

---

## PSU-006.9

```text
Persistence and Recovery are
independent concerns.

Storage adapters determine
persistence behaviour.

Recovery adapters determine
backup, replication and
restoration behaviour.
```

---

# Lifecycle Influence

Lifecycle shall influence:

```text
Persistence

Recovery

Retention

Replication
```

behaviour where appropriate.

Lifecycle is not merely descriptive metadata.

---

# Collections

Collections participate in persistence
but do not own persisted knowledge.

---

## PSU-006.4

```text
Collections are logical organisation
structures rather than storage
partitions.
```

---

## PSU-006.5

```text
Knowledge may exist independently
of Collection membership.
```

---

Collection membership remains optional.

An artefact does not require
Collection membership to exist.

---

## Collection Principle

Collections provide:

```text
Organisation

Discovery

Navigation

Visibility Context

Governance Context
```

through references.

Collections do not host knowledge.

Collections do not own knowledge.

Collections maintain references to knowledge.

---

# Registry Persistence

Registry artefacts are persisted within
the Registry Store.

Examples include:

```text
Contracts

Perspectives

Lenses

Collections
```

---

## Registry Principle

Registry artefacts are persisted records.

Runtime registries are execution projections.

---

## PSU-006.6

```text
Registry artefacts are persisted
records from which runtime
registry projections may be
constructed.
```

---

## Runtime Registry Pattern

```text
Registry Record
        ↓
Load
        ↓
Runtime Projection
        ↓
Execution
```

---

# Assertions

Assertions remain the canonical
knowledge artefact.

---

## PSU-006.7

```text
Assertions remain canonical and
contain associated perspective
interpretations.
```

---

Candidate conceptual form:

```text
Assertion

├─ Canonical Fact
├─ Perspective Interpretation
├─ Perspective Interpretation
└─ Perspective Interpretation
```

---

# Identity Before Persistence

Object identity must exist before
storage occurs.

---

## PSU-006.19

```text
Object identity is established
prior to persistence and remains
stable throughout the object
lifecycle.
```

---

# Sharding

Sharding must operate deterministically.

Given:

```text
Object Identifier
```

the same shard selection result
must always be produced.

---

## Sharding Principle

```text
Identifier
        ↓
Shard Function
        ↓
Shard Selection
```

Identifier mutation shall not occur as
a consequence of persistence.

---

## PSU-006.20

```text
Sharding shall be deterministic and
identity-preserving.

Persistence implementations shall
not require storage-generated
identifiers.
```

---

# Recovery And Journalling

Different storage categories may
exhibit different mutation profiles.

---

## PSU-006.10

```text
Knowledge, Registry and Governance
may exhibit different mutation and
recovery characteristics.
```

---

Examples:

```text
Knowledge
    High Mutation

Registry
    Moderate Mutation

Governance
    Lower Mutation
```

---

## PSU-006.8

```text
Recovery behaviour is determined by
storage-category requirements rather
than by a single platform-wide
recovery strategy.
```

---

# Knowledge Journalling

Knowledge stores may benefit from:

```text
Journal Replay

Incremental Backup

High Frequency Replication
```

due to mutation volume.

---

# Registry Recovery

Registry stores may benefit from:

```text
Version Preservation

Configuration Backup

Export-Based Recovery
```

due to lower mutation frequency.

---

# Governance Recovery

Governance stores may utilise:

```text
Audit-Aware Recovery

Policy Recovery

Controlled Restoration
```

where appropriate.

---

# Knowledge Authority

Knowledge authority resides within
the active store.

---

## PSU-006.12

```text
The active store remains the
authoritative representation of
persisted knowledge.

Journals, backups, snapshots and
replicas exist to recover or
reconstruct that authoritative
state.
```

---

Journals are recovery artefacts.

Journals are not authoritative knowledge.

---

# Recovery Authority

Recovery may represent a governance event.

---

## PSU-006.13

```text
Recovery execution may require
governance approval.

Recovery should support
non-destructive evaluation and
reporting prior to execution.
```

---

## Recovery Workflow

Candidate example:

```text
Recovery Plan
        ↓
Dry Run
        ↓
Impact Report
        ↓
Approval
        ↓
Execution
```

---

# Import And Export

Import and export behaviour shall be
policy-driven.

---

## PSU-006.14

```text
Identity preservation is determined
by import policy rather than import
mechanics.
```

---

Different import modes may exist.

Examples:

```text
Restore

Replica

Merge
```

---

## Restore

Typically preserves:

```text
Identity

Authority

Lineage
```

---

## Replica

May preserve:

```text
Identity

Lineage

Cross-Lattice Relationship
```

between source and destination.

---

## Merge

May introduce:

```text
Collision Detection

Remapping

Lineage Preservation

Provenance Preservation
```

requirements.

---

# Cross-Store References

Cross-store references are permitted.

Examples include:

```text
Knowledge → Registry

Knowledge → Governance

Governance → Knowledge

Registry → Governance
```

relationships.

---

## Cross-Store Principle

Store ownership remains independent.

References do not transfer ownership.

---

## PSU-006.15

```text
Cross-store references are
resolvable relationships rather
than hard persistence dependencies.
```

---

## PSU-006.16

```text
Failure to resolve a referenced
artefact does not automatically
invalidate the referring artefact.
```

---

## PSU-006.17

```text
Referenced artefact absence may
influence relevance, visibility,
confidence or lifecycle but shall
not necessarily invalidate
knowledge.
```

---

## PSU-006.18

```text
Cross-store references may resolve
through local, federated or future
authorised discovery mechanisms.
```

---

# Perspective References

Examples:

```text
perspective://finance

perspective://stocks
```

may be referenced by assertions.

Illustrative form:

```yaml
Assertion:
  fact: "Revenue increased"

  perspectives:
    finance:
      confidence: 0.8

    stocks:
      confidence: 0.6
```

Perspective resolution remains
independent from assertion authority.

---

# Reference Absence

Referenced artefact removal does not
automatically invalidate knowledge.

Examples include:

```text
Perspective Removal

Temporary Unavailability

Federation Failure

Remote Resolution Failure
```

The platform may instead rely upon:

```text
Decay

Reduced Relevance

Recommendation

Restoration Suggestion
```

behaviour where appropriate.

---

# Summary

The Persistence, Runtime Registries
And Storage Boundaries position is:

```text
Lattice Core provides persistence
through logical storage categories.

Knowledge, Registry and Governance
are the minimum required categories.

Additional categories are permitted.

Storage and recovery are independent
concerns.

Collections organise knowledge but
do not store or own knowledge.

Registry artefacts are persisted
records projected into runtime
registries.

Assertions remain canonical.

Identity exists before persistence.

Sharding is deterministic.

The active store is authoritative.

Recovery may require governance
approval.

Import behaviour is policy-driven.

Cross-store references are allowed.

Cross-store references do not
transfer ownership.

Missing references degrade behaviour
rather than automatically invalidating
knowledge.
```

These principles establish the current
shared understanding of persistence,
runtime registries and storage
boundaries within ECOS-F.

---

# Authority Reconciliation Annotations

*Appended under ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02 Authority Determination), closing ACA-08 condition AC-08-2. Addendum-only: the body of this PSU above is preserved unaltered as historical record.*

## ACA-10 Scoping Annotation — Resolution Doctrine Boundary (ADR-C11 / AR-02 closed; ACA-08 AC-08-2 closed)

PSU-006.16, PSU-006.17 and PSU-006.18 (L870–898) record resolution-degradation behaviour: failure to resolve a referenced artefact does not automatically invalidate the referring artefact; referenced-artefact absence may influence relevance, visibility, confidence or lifecycle without necessarily invalidating knowledge; cross-store references may resolve through local, federated or future authorised discovery mechanisms.

ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02 Authority Determination) establishes the Lattice Resolution Failure Doctrine and resolves the prior finding AR-02 / ADR-C11 recorded by the ACA-08 review — the tension between these degradation postures and the fail-closed doctrine of ADR-0126/0129/0133. The determination scopes, and does not amend, the PSU posture:

- Resolution — reference resolution, address resolution, locator resolution, knowledge resolution and knowledge materialisation — is an availability discipline and MAY degrade according to policy (ACA-10 D-4). PSU-006.16–.18, with PSU-007.15, are affirmed as the recorded expression of that degradation posture.
- The fail-closed side (Discovery, Visibility, Governance — ACA-10 D-1, D-2, D-3) is a distinct protection plane. The two are complementary, not contradictory (ACA-10 D-6): fail-closed governs Authority, Visibility, Discovery Scope, Governance, Access Control and Authorisation; graceful degradation governs Resolution, Retrieval, Location, Materialisation and Availability. Resolution degradation never grants visibility, access or governance approval, and never relaxes a fail-closed discipline.
- Degradation discipline (ACA-10 D-5): implementations must preserve metadata identifying Partial / Fallback / Incomplete / Unresolved / Stale resolution conditions; degraded resolution outcomes remain explicitly identifiable.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-10 (D-4, D-5, D-6, D-7); Review basis ACA-08 execution record §3 (ADR-C11; prior finding AR-02; cited locators PSU-006.16–.18 L870–898 re-verified), ACA-09 execution record §10 (AC-08-2 not discharged); Mutation type: addendum only, zero body-text changes.
# ECOS-F Platform Shared Understanding

# PSU-007

## Reference Resolution And Knowledge Lifecycle

### Status

```text
Agreed Working Position
```

This document records the current shared understanding regarding:

```text
Reference Characteristics

Reference Resolution

Knowledge Lineage

Knowledge Evolution

Relationship Lifecycle

Weak References

Cross-Lattice Resolution

Knowledge Lifecycle Participation
```

within the ECOS-F platform.

This document is:

```text
Advisory

Technology Neutral

Implementation Facing

Non-Authoritative
```

This document creates:

```text
No ADR

No Authority

No Implementation Selection

No Technology Selection
```

It records the current platform understanding only.

---

# Purpose

This document establishes a shared position regarding:

```text
What references are

How references resolve

How knowledge evolves

How lineage is represented

How relationship lifecycle operates

How lifecycle affects resolution
```

while remaining independent of:

```text
Storage Technology

Registry Federation

Addressability Standards

Resolution Technology
```

---

# Foundational Principle

References are knowledge artefacts.

References are not merely storage pointers.

Reference resolution is therefore:

```text
Knowledge Activity

Lifecycle Activity

Traversal Activity
```

rather than a simple persistence lookup.

---

# Reference Characteristics

References should not be treated as a single
fixed class of object.

A reference may exhibit multiple
characteristics simultaneously.

---

## PSU-007.1

```text
References are not a single
concept within Lattice.

Identity references, locator
references, registry references
and discovery references represent
distinct reference classes with
different resolution semantics.
```

---

## PSU-007.5

```text
Reference characteristics are not
necessarily mutually exclusive.

A reference may simultaneously
exhibit multiple characteristics
depending upon the context in which
it is evaluated.
```

---

Examples:

```text
assertion://uuid

    Strong
    Typed
```

```text
assertion://a/x/uuid

    Strong
    Typed
    Located
```

```text
perspective://finance

    Weak
    Typed
    Resolvable
```

---

# Strong References

Strong references identify a specific artefact.

Examples:

```text
assertion://uuid

relationship://uuid

engram://uuid
```

Strong references are identity-oriented.

Resolution is expected to produce a specific
target artefact or a lifecycle-aware result.

---

# Weak References

Weak references identify:

```text
Concepts

Semantic Groups

Equivalence Groups

Candidate Classes
```

rather than a single artefact.

---

## PSU-007.2

```text
Weak references identify a
candidate class or semantic
equivalence group rather than a
specific artefact.
```

---

## PSU-007.11

```text
Weak references may represent
semantic equivalence groups rather
than individual artefacts.
```

---

Illustrative example:

```text
perspective://finance
```

may resolve to:

```text
Finance Perspective A

Finance Perspective B

Finance Perspective C
```

without requiring a globally unique
perspective object.

---

# Weak Reference Resolution

Weak references participate in discovery
before they participate in selection.

---

## PSU-007.3

```text
Resolution of weak references
utilises candidate discovery and
selection processes rather than
direct identity lookup.
```

---

## PSU-007.12

```text
Resolution of weak references
may produce candidate sets
rather than deterministic
targets.
```

---

Illustrative pattern:

```text
Weak Reference
        ↓
Candidate Discovery
        ↓
Candidate Set
        ↓
Selection
        ↓
Resolved Target
```

---

# Candidate Selection

Current discussion suggests significant
conceptual overlap between:

```text
Weak Reference Resolution
```

and:

```text
Candidate Selection
```

already discussed within Scena execution.

---

## PSU-007.4

```text
Reference resolution should
reuse candidate selection
principles rather than introducing
a separate resolution architecture.
```

---

## PSU-007.13

```text
Weak reference resolution appears
conceptually similar to candidate
selection already identified
within Scena execution.
```

---

No implementation dependency is implied.

The observation is recorded as a potential
implementation starting point only.

---

# Resolution Lifecycle

Reference resolution is lifecycle-aware.

Resolution is not limited to:

```text
Found

Not Found
```

responses.

---

## PSU-007.6

```text
Reference resolution is lifecycle-aware.

Reference resolution may return
a lifecycle state rather than
simply success or failure.
```

---

Illustrative outcomes include:

```text
Resolved Record

Retirement Record

Archive Record

Migration Record

Unresolved
```

---

# Retired Artefacts

---

## PSU-007.7

```text
Retired artefacts remain
resolvable.
```

---

Resolution of retired targets should
return retirement records rather than
behaving as though the artefact never
existed.

Retirement therefore represents:

```text
Lifecycle Change
```

rather than:

```text
Deletion
```

---

# Archived Artefacts

---

## PSU-007.8

```text
Archived artefacts remain
resolvable through archival
records.
```

---

Archived artefacts remain potentially:

```text
Discoverable

Recoverable

Rehydratable
```

subject to platform policy.

---

# Missing References

---

## PSU-007.9

```text
Missing references do not
invalidate the referring
artefact.
```

---

Where a target cannot be resolved:

```text
The relationship becomes
non-traversable.
```

The referring artefact remains valid.

A missing reference therefore represents:

```text
Loss Of Traversal
```

rather than:

```text
Loss Of Validity
```

---

# Federated Resolution

Resolution may occur beyond a single
Lattice instance.

---

## PSU-007.10

```text
Federated resolution should be
transparent to identity-based
references.
```

---

Where globally unique identifiers exist:

```text
Identity should remain independent
of location.
```

Location therefore acts as:

```text
Locator Information

Search Optimisation

Traversal Assistance
```

rather than becoming part of identity.

---

## PSU-007.14

```text
Cross-mesh weak references may
resolve through local, federated
or future authorised discovery
mechanisms.
```

---

# Resolution Philosophy

Lattice prefers graceful degradation
over invalidation.

---

## PSU-007.15

```text
Reference resolution should favour
degradation over invalidation.
```

---

Examples include:

```text
Unavailable Artefacts

Retired Artefacts

Archived Artefacts

Federation Failures

Temporary Resolution Failures
```

which may result in:

```text
Reduced Relevance

Reduced Confidence

Loss Of Traversability

Lifecycle Adjustment
```

rather than destruction of knowledge.

---

# Knowledge Evolution

Knowledge evolves through:

```text
New Artefacts

New Relationships

Relationship Evolution
```

rather than exclusively through
replacement of existing artefacts.

---

## PSU-007.16

```text
Knowledge evolution should prefer
creation of new knowledge artefacts
and explicit relationships between
artefacts over destructive replacement
of existing knowledge.
```

---

Knowledge evolution therefore supports:

```text
Historical Context

Alternative Interpretation

Competing Understanding

Lineage
```

without requiring deletion of
previous knowledge.

---

# Lineage

Lineage is represented through relationships.

---

## PSU-007.17

```text
Mutable knowledge and lineage
preservation are complementary
concerns.

Knowledge may evolve while
retaining traces of previous
states, interpretations and
relationships.
```

---

## PSU-007.18

```text
Knowledge lineage is primarily
expressed through relationship
artefacts rather than specialised
lifecycle mechanisms.
```

---

Relationship verbs naturally provide
lineage information.

Examples may include:

```text
supports

clarifies

contradicts

extends

supersedes

derived_from
```

The platform does not require separate
lineage mechanisms where normal
relationship semantics are sufficient.

---

# Relationship Lifecycle

Relationships possess independent lifecycle.

Relationships are not immutable.

Relationship evolution does not require
mutation of the underlying assertions.

Relationship state may:

```text
Strengthen

Weaken

Decay

Contradict

Merge

Split

Be Superseded

Be Archived
```

while the underlying assertions remain unchanged.

---

## Principle

Assertions and Relationships are
independent knowledge artefacts.

An assertion may remain valid while
its relationships evolve.

---

# Deferred Areas

The following areas remain recognised
but unresolved within the current body
of evidence.

---

## Understanding Maturity

Current material establishes:

```text
Engram Lifecycle

Engram Decay

Engram Archive

Engram Rehydration
```

but does not currently establish a
distinct model for:

```text
Understanding Maturity

Understanding Stage Progression
```

---

## Weak Reference Semantics

Current findings establish candidate
selection behaviour and semantic
equivalence groups.

A complete weak-reference model remains
an area for future development.

---

## Migration And Identity Continuity

Knowledge-artefact migration and identity
continuity remain owned by existing
open questions and future concerns.

Relevant artefacts include:

```text
F11-OQ3
Shared Reference Lifecycle

ED-30
Registry Identity, Addressability
And Resolution Semantics
```

PSU-007 acknowledges these concerns
without attempting to resolve them.

---

# Summary

The Reference Resolution And
Knowledge Lifecycle position is:

```text
References possess characteristics.

Characteristics are composable.

Weak references resolve candidate
sets rather than deterministic
targets.

Candidate selection concepts may
apply to weak reference resolution.

Resolution is lifecycle-aware.

Retired and archived artefacts
remain resolvable.

Missing references degrade
traversability rather than
invalidating knowledge.

Identity should remain independent
of location.

Knowledge evolves through new
artefacts and evolving relationships.

Lineage emerges naturally from
relationship semantics.

Relationships possess independent
lifecycle.

Relationship evolution does not
require assertion mutation.

Understanding maturity and
identity continuity remain
deferred concerns.
```

These principles establish the current
shared understanding for reference
resolution and knowledge lifecycle
within ECOS-F.

---

# Authority Reconciliation Annotations

*Appended under ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02 Authority Determination), closing ACA-08 condition AC-08-2. Addendum-only: the body of this PSU above is preserved unaltered as historical record.*

## ACA-10 Scoping Annotation — Resolution Doctrine Boundary (ADR-C11 / AR-02 closed; ACA-08 AC-08-2 closed)

The Resolution Philosophy (L545–548: "Lattice prefers graceful degradation over invalidation") and PSU-007.15 (L552–557: "Reference resolution should favour degradation over invalidation") record resolution-degradation behaviour for reference resolution.

ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02 Authority Determination) establishes the Lattice Resolution Failure Doctrine and resolves the prior finding AR-02 / ADR-C11 recorded by the ACA-08 review — the tension between this degradation posture and the fail-closed doctrine of ADR-0126/0129/0133. The determination scopes, and does not amend, the PSU posture:

- Resolution — reference resolution, address resolution, locator resolution, knowledge resolution and knowledge materialisation — is an availability discipline and MAY degrade according to policy (ACA-10 D-4). The Resolution Philosophy and PSU-007.15, with PSU-006.16–.18, are affirmed as the recorded expression of that degradation posture.
- The fail-closed side (Discovery, Visibility, Governance — ACA-10 D-1, D-2, D-3) is a distinct protection plane. The two are complementary, not contradictory (ACA-10 D-6): fail-closed governs Authority, Visibility, Discovery Scope, Governance, Access Control and Authorisation; graceful degradation governs Resolution, Retrieval, Location, Materialisation and Availability. Resolution degradation never grants visibility, access or governance approval, and never relaxes a fail-closed discipline.
- Degradation discipline (ACA-10 D-5): implementations must preserve metadata identifying Partial / Fallback / Incomplete / Unresolved / Stale resolution conditions — including the Unavailable Artefacts, Retired Artefacts, Archived Artefacts, Federation Failures and Temporary Resolution Failures examples this PSU already enumerates (L561–573); degraded resolution outcomes remain explicitly identifiable.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-10 (D-4, D-5, D-6, D-7); Review basis ACA-08 execution record §3 (ADR-C11; prior finding AR-02; cited locators PSU-007.15 L552–557 re-verified), ACA-09 execution record §10 (AC-08-2 not discharged); Mutation type: addendum only, zero body-text changes.
# ECOS-F Platform Shared Understanding

# PSU-008

## Understanding Lifecycle, Divergence And Maturity

### Status

```text
Agreed Working Position
```

This document records the current shared understanding regarding:

```text
Understanding

Understanding Events

Engrams

Cross-Perspective Understanding

Understanding Divergence

Cognitive Dissonance

Understanding Materialisation

Understanding Maturity
```

within the ECOS-F platform.

This document is:

```text
Advisory

Technology Neutral

Implementation Facing

Non-Authoritative
```

This document creates:

```text
No ADR

No Authority

No Governance Act

No Implementation Selection
```

It records the current platform understanding only.

---

# Purpose

This document establishes a shared position regarding:

```text
What Understanding is

What Understanding produces

How Understanding evolves

How multiple Understandings coexist

How Understanding is materialised

How Understanding maturity may emerge
```

while remaining independent of:

```text
Specific Providers

Specific AI Models

Specific Storage Choices

Specific Replay Mechanisms
```

---

# Foundational Principle

The ECOS-F Knowledge Fabric distinguishes between:

```text
Knowledge

Meaning

Understanding
```

---

Conceptually:

```text
Assertions
    represent knowledge

Relationships
    represent meaning

Engrams
    represent understanding
```

Understanding remains a process.

Engrams remain the persistent artefacts
created by Understanding.

---

## PSU-008.1

```text
Understanding is a process rather
than an artefact.

Engrams represent the persistent
outcomes of Understanding rather
than Understanding itself.
```

---

# Understanding Inputs

Understanding may consume:

```text
Assertions

Relationships

Relationship Assertions

Existing Engrams

External Context
```

simultaneously.

The quantity of inputs does not
determine whether Understanding
exists.

---

## PSU-008.2

```text
Understanding may emerge from
one or many knowledge artefacts.

The existence of Understanding is
determined by application of
reasoning rather than by the size
of the contributing knowledge set.
```

---

Illustrative examples:

```text
One Assertion

Many Assertions

Assertions + Relationships

Assertions + Engrams

Engrams + External Context
```

may all participate within valid
Understanding Events.

---

# Discovery And Understanding

Discovery and Understanding remain
separate concerns.

---

## PSU-008.3

```text
Discovery constructs candidate
knowledge states.

Understanding interprets candidate
knowledge states.
```

---

Conceptually:

```text
Discovery
    finds

Understanding
    interprets

Persona
    communicates
```

---

# Understanding Divergence

The platform does not require a
single understanding outcome.

Different Understanding Events may
produce different valid understandings.

---

## PSU-008.4

```text
Multiple Understanding Events may
produce different but valid Engrams
from identical knowledge inputs.
```

---

Divergence may arise through:

```text
Perspective Selection

Lens Selection

Lens Ordering

Reasoning Goal

Understanding Strategy

Provider Behaviour

Provider Determinism Profile
```

---

# Viewpoint Dependence

Understanding is inherently influenced
by viewpoint.

---

## PSU-008.5

```text
Understanding is viewpoint dependent.

The same knowledge may produce
different valid Understandings when
different Perspectives, Lens Chains,
Reasoning Goals or Understanding
Strategies are applied.
```

---

Examples:

```text
Finance Perspective

Engineering Perspective

Governance Perspective

Operations Perspective
```

may all derive different valid
understandings from identical
underlying knowledge.

---

# Cross-Perspective Understanding

Cross-perspective understanding is
distinct from single-perspective
understanding.

---

## PSU-008.6

```text
Cross-perspective understanding
should be considered different
rather than inherently superior.
```

---

Additional perspectives may produce:

```text
Broader Understanding

Alternative Understanding

Contrasting Understanding

Composite Understanding
```

but do not automatically imply
greater truth or correctness.

---

# Coexistence

The Knowledge Fabric supports coexistence
of multiple valid Understanding artefacts.

---

## PSU-008.7

```text
Multiple valid understandings may
coexist over the same underlying
knowledge.
```

---

Different Engrams may legitimately:

```text
Agree

Support

Overlap

Reinforce

Compete

Diverge

Contradict
```

while sharing common source artefacts.

---

# Cognitive Dissonance

Understanding conflict differs from
knowledge conflict.

---

## PSU-008.8

```text
Engram conflict does not necessarily
imply Assertion conflict.
```

---

It remains valid for:

```text
Underlying Assertions
```

to remain accepted while:

```text
Understandings
```

derived from them compete or diverge.

---

## PSU-008.9

```text
Cognitive dissonance is an expected
and natural characteristic of a
knowledge fabric rather than an
error condition.
```

---

The presence of conflicting or
competing understandings should not
automatically trigger resolution,
deletion or forced convergence.

---

# Managed Divergence

The platform favours management of
divergence rather than mandatory
convergence.

---

## PSU-008.10

```text
Understanding divergence is an
expected property of the platform.

Divergent Understandings are not
necessarily contradictory
Understandings.
```

---

## PSU-008.11

```text
The platform should support
managed divergence where multiple
valid Understandings may coexist
over the same underlying knowledge.
```

---

Examples of management activities
may include:

```text
Challenge

Review

Corroboration

Governance

Confidence Adjustment

Relationship Evolution
```

without requiring a single
winning understanding.

---

# Understanding Materialisation

Understanding and Engrams remain
separate concerns.

---

## PSU-008.12

```text
Understanding creates Engrams.

Materialisation concerns the
preservation and reuse of
Understanding outcomes rather than
the Understanding process itself.
```

---

Engrams may operate as:

```text
Understanding Traces

Understanding Artefacts

Reusable Understanding Outputs

Materialised Understanding Caches
```

---

## PSU-008.13

```text
Materialised Understanding should
be considered a reusable outcome of
reasoning rather than knowledge in
its own right.
```

---

# Replay And Reconstitution

Understanding may be replayed.

Engrams may be reconstructed.

These remain distinct concerns.

---

## PSU-008.14

```text
Replay concerns reconstruction of
Understanding Events.

Reconstitution concerns evolution
of Understanding artefacts.
```

---

Neither concept requires mutation
of the underlying knowledge.

---

# Understanding Maturity

Current evidence does not support
a single maturity metric.

---

## PSU-008.15

```text
Understanding Maturity should not
be treated as equivalent to
correctness.
```

---

The existence of multiple valid
Understandings prevents maturity
from being reduced to a singular
truth model.

---

## PSU-008.16

```text
Understanding Maturity appears to
be an emergent characteristic rather
than a directly stored property.
```

---

Potential influences include:

```text
Usage

Challenge

Corroboration

Reinforcement

Governance

Review

Relationship Evolution
```

---

## PSU-008.17

```text
Understanding Maturity is better
represented as a composite profile
than as a single maturity value.
```

---

Illustrative maturity dimensions
may include:

```text
Confidence

Trust

Challenge History

Corroboration

Usage

Governance Acceptance

Decay Risk
```

---

No single dimension is considered
sufficient on its own.

---

# Stimulus Observation

A recurring observation throughout
Understanding lifecycle discussions
is the existence of signals generated
after Understanding creation.

Examples include:

```text
Viewed

Retrieved

Referenced

Corroborated

Challenged

Traversed

Ignored

Reused
```

---

## PSU-008.18

```text
Understanding maturity, confidence,
trust, priority and decay may be
influenced by signals generated
after an Understanding artefact is
created.
```

---

These signals are distinct from:

```text
Knowledge

Registry Artefacts

Governance Artefacts
```

and represent observations about
artefact usage and interaction.

---

## PSU-008.19

```text
The platform may require a
Stimulus Surface through which
usage, challenge, corroboration,
retrieval and similar signals can
be communicated.
```

---

This observation does not imply:

```text
A Stimulus Store

A Stimulus Category

A Persistence Decision
```

and should be interpreted purely as
identification of a behavioural
surface requirement.

---

# Deferred Areas

The following concerns remain
recognised but unresolved.

---

## Composite Perspective Identity

Relevant Existing Concern:

```text
F5-OQ1
Perspective Identity Of
Composite Engrams
```

---

## Engram Reconstitution Strategy

Relevant Existing Concern:

```text
F5-OQ3
Engram Reconstitution Strategy
```

---

## Engram Evolution Governance

Relevant Existing Concern:

```text
F5-OQ4
Engram Evolution Governance
```

---

## Materialisation Policy

Relevant Existing Concern:

```text
F5-OQ5
Engram Materialisation Policies
```

---

## Reinforcement And Consolidation

Relevant Existing Concern:

```text
F5-FC1
Biological Memory Analogues
```

including:

```text
Memory Reinforcement

Memory Consolidation

Memory Decay
```

---

## Engram Conflict Resolution

Relevant Existing Concern:

```text
F5-FC2
Engram Conflict Resolution
```

---

## Cross-Perspective Understanding

Relevant Existing Concern:

```text
F5-FC7
Cross-Perspective Understanding
```

---

## Replay Infrastructure

Relevant Existing Concern:

```text
F6-FC4
Understanding Replay Infrastructure
```

---

# Summary

The Understanding Lifecycle,
Divergence And Maturity position is:

```text
Understanding is a process.

Engrams are persistent
understanding artefacts.

Understanding may emerge from
small or large knowledge sets.

Discovery finds.

Understanding interprets.

Multiple valid understandings may
coexist.

Understanding divergence is
expected.

Cross-perspective understanding
is different rather than
necessarily superior.

Cognitive dissonance is a natural
knowledge-fabric behaviour.

Engrams may act as reusable
understanding artefacts and
materialised understanding caches.

Understanding Maturity is an
emergent characteristic rather
than a correctness measure.

Maturity is likely represented as
a composite profile.

Usage, challenge, corroboration,
retrieval and related signals may
influence Understanding over time.

A future Stimulus Surface may be
required for signal capture and
processing.
```

These principles establish the
current shared understanding of
Understanding Lifecycle,
Divergence And Maturity within
ECOS-F.
ECOS-F Platform Shared Understanding
PSU-001
Lattice Core Platform Contract
Status
Agreed Working Position


Source:

Platform Architecture Readiness Interview

Copilot / Zed / Authority discussion

Purpose

This record captures the emerging shared understanding of:

Lattice Core


as the foundational implementation platform of:

ECOS-F-Lattice-Implementation


It is:

A platform position

Not an ADR

Not an authority act

Not a technology decision

Position

The platform shall be built around:

Lattice Core


as a deployable platform component.

Lattice Core is:

The authoritative record platform
for ECOS-F.


It provides the canonical substrate used by all future capability services.

Core Principle

The system is:

Record-centric


rather than:

Service-centric.


Capability services consume the substrate.

They do not own their own record models.

Deployment Principle

The platform contract remains identical regardless of deployment form.

Supported forms include:

Embedded

Local Service

Remote Service

Distributed Service


Examples:

Application
    ↓
Embedded Lattice Core
    ↓
SQLite

Application
    ↓
Remote Lattice Core
    ↓
PostgreSQL

Application
    ↓
Distributed Lattice Core
    ↓
Fabric Participation


Deployment topology shall not alter platform semantics.

Contract Principle

Applications interact through:

One canonical
Lattice Core contract.


Applications shall not require:

Different APIs

Different Semantics

Different Behaviours


for:

Embedded

Remote

Distributed


forms.

Adapter implementations may vary.

The contract remains the same.

Lattice Core Responsibilities

Lattice Core owns:

Contract Registry

Record Management

Validation

Reference Resolution

Lifecycle Management

Provenance Management

Identity Attribution

Access Control

Audit Recording

Canonical Serialisation

Lattice Core Security Position

Lattice Core must be secure.

The platform must prevent:

Unauthenticated access

Unauthorised modification

Direct record manipulation

Anonymous mutation


of the substrate.

Every mutation must be attributable.

Identity Position

Lattice Core understands:

Caller Identity

Actor Identity

Service Identity

Node Identity


for provenance and auditing.

Lattice Core records identity.

Authorisation Position

Lattice Core may enforce:

Access Permissions

Service Permissions

Administrative Boundaries


required to protect the substrate.

These protections exist to secure the platform.

Governance Position

Lattice Core stores:

Governance Records

Policy Records

Delegation Records

Execution Records

Authority Records


as canonical records.

However:

Lattice Core
does not perform governance.

Governance Boundary

Governance responsibility belongs to:

Governance Services


which remain consumers of the substrate.

Governance services determine:

Authority

Delegation

Approval

Policy Meaning

Governance Decisions


Lattice Core stores outcomes.

It does not determine them.

Service Relationship

Future services are consumers of Lattice Core.

Examples include:

Governance

Discovery

Membership

Placement

Understanding

Recovery

Exchange


These services:

Consume records

Create records

Query records

Validate records


through the platform contract.

They do not replace it.

Storage Position

The physical persistence mechanism is an implementation concern.

Examples may include:

PostgreSQL

SQLite

Key-Value Stores

File-based Stores

Other suitable substrates


The persistence technology is not part of this position.

Lattice Core remains authoritative regardless of storage implementation.

Testing Position

Lattice Core shall be independently testable.

Testing shall exist at:

Unit level

Contract level

Integration level

CLI level

Service-consumer level


Capability services shall be testable against the platform contract.

Rationale

This position was adopted because it:

Supports topology independence

Supports embedded deployment

Supports remote deployment

Supports future fabric deployment

Centralises validation

Centralises integrity rules

Centralises provenance

Improves testing

Improves security

Reduces duplicated logic


while preserving the distinction between:

Record Platform

and

Capability Services.

Open Questions

Outstanding platform decisions remain:

Core Interface Definition

Core Error Model

Authentication Model

Access-Control Model

Storage Abstraction Model

Service Contract Model


These will be addressed by subsequent platform decision records.

Outcome
Lattice Core

Accepted as the emerging
authoritative record platform
for ECOS-F implementation.


---

Lattice Core is a trusted boundary.

Unauthenticated access
must never modify records.

Anonymous mutation
must never occur.

Every mutation must be
attributable to an identity.

Authentication and access
control are core concerns.

Governance authority remains
a service concern.
# Externally Sourced Competing And Aligned Concepts Analysis — ECOS-F Part 1 Architecture Impact Assessment

## ECOS-F Platform Decisions Artefact

---

# Status

```text
External Concepts Impact Assessment (recorded analysis)

NOT an ADR
NOT an Authority Act
NOT a Future Concern Registration
NOT a Design Note (it recommends Design Notes; it is not one)
NOT an implementation or technology selection
NOT a design change to ECOS-F
```

Recorded at the direction of the Programme Owner, 2026-11-18,
following the platform-decisions analysis-placement precedent
(registry-families, registry-identity-addressability,
registryhub-topology, nested-lattice-registry-hierarchy).

Recording context: this assessment was produced during implementation
planning discussions for Lattice (ECOS-F Part 2). External concepts
from knowledge systems, agent memory, semantic web, and
argumentation literature were reviewed against the ECOS-F Part 1
architecture to determine whether equivalent capabilities already
exist, whether existing hooks are sufficient, and whether future
extension points or blind spots should be documented.

The goal of this exercise was explicitly NOT to introduce new scope.
No design changes are made or assumed by this record.

---

# Inputs Consumed

## Recorded Programme Material (authoritative)

Corpus root: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`

```text
shared-understanding/knowledge-ontology.md
shared-understanding/knowledge-foundations.md
shared-understanding/synaptic-model.md
shared-understanding/engram-model.md
shared-understanding/perspective-model.md
shared-understanding/understanding-model.md

platform-decisions/PSU-004-identity-authentication-attribution.md
platform-decisions/PSU-005-governance-and-core-boundary.md
platform-decisions/PSU-007-reference-resolution-knowledge-lifecycle.md
platform-decisions/PSU-008-understanding-lifecycle-divergence-maturity.md

implementation-architecture/IA-01-persistence-contract.md
implementation-architecture/IA-02-reference-contract.md
implementation-architecture/IA-03-addressability-and-resolution-contract.md
implementation-architecture/IA-04-query-discovery-contract.md
implementation-architecture/IA-05-understanding-and-evaluation-contract.md
implementation-architecture/IA-06-stimulus-surface-contract.md
implementation-architecture/IA-07-knowledge-evolution-contract.md
implementation-architecture/IA-08- engram-lifecycle-and-maturity-contract.md
implementation-architecture/IA-09-registry-federation-and-mesh-resolution-contract.md
```

Programme-level concern material (outside the history root):

```text
.fugue/future/ED-31-stimulus-surface-reinforcement-and-memory-telemetry.md
.fugue/future/future-concern-register.md
```

## External Concept Material (context only, not evidence)

The eight concepts under review originate in external literature
(perspective and lens reasoning, computational argumentation,
agent-memory reinforcement models, RDF reification, RDF Named
Graphs, Wikidata qualifiers and provenance). External system names
are used purely as naming context for the concepts. No external
source was treated as evidence for any claim about ECOS-F; every
architectural claim below cites the corpus only.

## Corpus State Note

A previous observation that several IA artefacts and PSU-007 were
zero-byte on disk is now resolved: `IA-01` through `IA-09` and
`PSU-007` are all populated at recording time and were consumed in
full or in part as cited.

---

# Evidence Discipline

- Every architectural claim is cited as `<path> <locator>`.
- Corpus-verified statements are stated as fact; judgements and
  interpretations are labelled as such.
- Where the assessment corrects an earlier session observation
  (e.g. the location of the Engram `Validity` field), the correction
  is recorded inline.

---

# Concept 1 — Perspective Topology

## Summary

External pattern: relationships between Perspectives made first-class
(e.g. Finance `supports` Commercial; Legal `constrains` Commercial;
Customer `challenges` Sales).

## Existing Architectural Hook(s)

- `shared-understanding/perspective-model.md` F:4.1 — a Perspective
  influences how Knowledge is interpreted; F:4.17 is recorded as the
  complete Perspective Data Model and Understanding Topology
  (perspective-model.md L111-112, F:4.17 at L3083).
- Cross-perspective understanding is already a registered future
  concern: `shared-understanding/engram-model.md` Future Concerns
  Register, `F5-FC7 - Cross-Perspective Understanding`
  (engram-model.md L1786).
- Perspective-register concerns F4-FC2 and F4-FC3 are preserved in
  the perspective model (perspective-model.md L3946, L3954).
- Engram-level relationships already support `Engram ↔ Engram`
  abstraction (engram-model.md F:5.8, L869), and Engrams carry
  Perspective Identity (perspective-model.md F:4.13, L1970), so
  perspective-relative understanding artefacts can already be
  related without a new artefact class.

## Architectural Fit Score

3 / 5.

## Blast Radius Assessment

Low-to-moderate. Perspective-to-Perspective relationships are not
first-class in the current model (inference, based on F:4.17's data
model scope and the absence of a perspective-relationship vocabulary
in the corpus). Adding them would touch the Perspective Data Model
(F:4.17), potentially the Understanding Event context, and
governance of a new relationship vocabulary — but the Engram-level
route (F:5.8, F5-FC7) already provides an evolutionary path without
schema change.

## New Capability or Existing Capability?

Existing capability at Engram grade; not-yet-existing at
Perspective-artefact grade.

## Recommended Action

**No Action.** F5-FC7 and F4-FC2/FC3 are the recorded homes. The
topology is available as an emergent pattern via Engram
relationships. If Part 2 planning later wants first-class
perspective relationships, that is a Future PSU / Future ED
conversation, not a Part 1 change.

---

# Concept 2 — Lens Relationship Modelling

## Summary

External pattern: relationships between Lenses (e.g. Strategic
`broadens` Operational; Security `overrides` Convenience).

## Existing Architectural Hook(s)

- `shared-understanding/perspective-model.md` F:4.4 Lens
  Composition — a Lens may be composed from multiple Lenses;
  composition defines the order in which significance, vocabulary,
  thresholds and relationship preferences are applied (L195-201).
- F:4.6 Compound Lens Composition — ordered compositions of Lenses
  with explicit composition modes (Merge etc.) and recorded
  conflict-resolution expectations (L336-443, Finding F:4.6 at
  L480-483).
- F:4.10 Lens Conflict Resolution and Constraint Accumulation —
  lens conflict is modelled as distinct from knowledge conflict,
  with candidate conflict categories including Vocabulary Conflict
  (L957-1036).

## Architectural Fit Score

4 / 5.

## Blast Radius Assessment

Low. Composition ordering and conflict machinery already express
the two example semantics: `overrides` is composition-order plus
conflict resolution (F:4.6/F:4.10); `broadens` is composition
combining lenses. A named lens-to-lens relationship vocabulary would
be additive, not structural.

## New Capability or Existing Capability?

Existing capability. Named lens-relationship semantics would be a
vocabulary increment within existing machinery.

## Recommended Action

**No Action.** Understanding Event behaviour is already defined
against composed lens stacks, not lens-pair relationships; a Lens
Network layer would alter that behaviour for little gain.

---

# Concept 3 — Argumentation Networks

## Summary

External pattern (computational argumentation): richer relationship
semantics beyond derivation — Supports, Challenges, Contradicts,
Qualifies, Weakens, Strengthens, Invalidates.

## Existing Architectural Hook(s)

- `shared-understanding/synaptic-model.md` §9 Relationship
  Vocabulary with a Core Vocabulary (synaptic-model.md L384-391)
  and A.3 Relationship Vocabulary Governance as the recorded
  open governance question for vocabulary extension (L1006-1007).
- §11 Contradiction — Synaptic models contradiction but does not
  necessarily resolve it; uncertainty and contradiction are distinct
  (synaptic-model.md L528-583, F:3.7 at L844-845).
- A.4 Relationship Contradiction with open questions including
  whether contradiction itself can become Knowledge (L1052-1070).
- Relationship data model carries Confidence, Contradictions, and
  Metadata fields (synaptic-model.md Addendum B, L1356; candidate
  structure L1402; Contradictions L1657; Metadata "Reserved for
  future evolution" L1673-1674).
- Confidence evolves through evidence accumulation at relationship
  grade (synaptic-model.md §6), corroborated by `corroborates`
  vocabulary (knowledge-ontology.md F:1.9/F:1.10, per ED-31 §6.1).

## Architectural Fit Score

4 / 5.

## Blast Radius Assessment

Low, provided the verbs are introduced as relationship vocabulary
rather than as a new mechanism. Challenges/Contradicts map onto
existing contradiction modelling (§11, A.4); Strengthens/Weakens
map onto evidence-accumulated confidence (§6); Qualifies overlaps
the qualifier gap recorded under Concept 8; Invalidates maps onto
supersession semantics. Governance impact flows through A.3
(vocabulary governance) rather than through Assertion or Engram
schema change.

## New Capability or Existing Capability?

Existing capability with a vocabulary extension point. The verbs are
relationship types, not new structures.

## Recommended Action

**Design Note.** Map the argumentation verb set onto the Core /
Extended relationship vocabulary (synaptic-model.md §9), the
contradiction model (§11, A.4), and relationship Confidence
evidence accumulation; route vocabulary admission through open
question A.3. No mechanism change proposed. Note explicitly that
`Qualifies` touches the Concept 8 qualifier gap and should not be
resolved by baking qualifiers into relationship statements.

---

# Concept 4 — Emergent Confidence

## Summary

External pattern: confidence partially emergent from network
structure — supporting/contradicting assertions, authority
weighting, usage signals, validation history.

## Existing Architectural Hook(s)

- Canonical vs Perspective confidence already separated:
  `shared-understanding/knowledge-foundations.md` Addendum B
  Assertion Data Model — Canonical Confidence and Perspective
  Confidence Profiles (L614-615).
- Relationship confidence evolves through evidence accumulation
  (synaptic-model.md §6).
- Understanding Events produce Confidence Adjustment Candidates as
  outputs (understanding-model.md §10, per ED-31 §6.1 row 8).
- Engram Trust metadata exists but trust is Governance-determined
  (perspective-model.md F:4.13 L1980; F:7 §7 per ED-31 §6.2).
- `shared-understanding/engram-model.md` F:5.9 Challenge / Review /
  Reconstitution (L990, L1110) and F:5.10 Decay and Dormancy
  (L1118, L1218) supply validation and usage lifecycle signals.
- `platform-decisions/PSU-008-understanding-lifecycle-divergence-maturity.md`
  PSU-008.16 and PSU-008.17 record the emergent-maturity position
  (L586, L616) — maturity emerges from lifecycle participation
  rather than being a stored property.

## Architectural Fit Score

4 / 5.

## Blast Radius Assessment

Low when read as confirmation of existing direction. The corpus
already treats confidence as multi-source and perspective-relative;
network-derived signals (support/contradiction counts, usage,
validation) are precisely the inputs ED-31 classifies per grade.
The hazard is any single global confidence computation absorbing
signal plumbing — that would cross ED-31's recorded boundaries.

## New Capability or Existing Capability?

Existing capability, partially emergent already. Fully emergent
confidence computation would be new, and its home is ED-31.

## Recommended Action

**No Action.** Aligns with ED-31 §5/§6.2 partial answers (stimuli
can influence Confidence at relationship grade; mechanism is
grade-local) and with the PSU-008.16/.17 emergent-maturity posture.
Confidence computation extensibility is exercised under ED-31's
stimulus doctrine, with ADR-0128 (no-tenth-surface) and
ADR-0131/0138 (source-anchoring) as standing boundaries
(ED-31 §4, L214-219).

---

# Concept 5 — Stimulus-Driven Knowledge Evolution

## Summary

External pattern (agent memory systems): recency, frequency,
reinforcement, validation, challenge, usage as drivers of knowledge
evolution.

## Existing Architectural Hook(s)

- ED-31 — Stimulus Surface, Reinforcement And Memory Telemetry is
  the designated home for this entire concept family
  (.fugue/future/ED-31-stimulus-surface-reinforcement-and-memory-telemetry.md).
  Its §6.1 artefact classification (L274-288) maps usage signals to
  existing corpus artefacts, its §7 ownership analysis (L315-324)
  assigns every signal grade an existing home, and its §7
  anti-pattern boundary (L333-337) pre-records what a future
  Stimulus Surface must not become.
- Decay indicators already exist: `Last Used`, `Last Referenced`,
  `Last Traversed`, `Review Age` (operational-model.md F:12.2, per
  ED-31 §5 influence table); `Frequently Used → Archived` decay
  states (engram-model.md F:5.10).
- Challenge semantics exist at Engram grade (engram-model.md F:5.9
  — Challenged/Superseded/Removed outcomes).
- IA-06 Stimulus Surface Contract and IA-07 Knowledge Evolution
  Contract are the implementation-architecture counterparts.

## Architectural Fit Score

5 / 5.

## Blast Radius Assessment

None from this assessment. ED-31 already enumerates the follow-on
investigation areas, including the ADR-0128 no-tenth-surface
boundary, the ADR-0131/0138 source-anchoring constraint on stimulus
persistence, and the maturity-prerequisite sequencing note
(ED-31 §8, L362-373).

## New Capability or Existing Capability?

Existing capability (registered future concern). The concept adds
no requirement beyond what ED-31 already owns.

## Recommended Action

**No Action.** ED-31 is sufficient as the future-evolution home.
No additional architecture contracts are required now; ED-31 §8
already identifies that stimulus persistence composing with
source-anchoring would itself require new contract-grade authority
if pursued.

---

# Concept 6 — Assertion-as-Statement Pattern (Reification)

## Summary

External pattern (semantic-web reification): store a statement with
metadata — Statement, Source, Context, Authority, Confidence,
Lineage — rather than a bare fact.

## Existing Architectural Hook(s)

- `shared-understanding/knowledge-foundations.md` Addendum B
  Assertion Data Model is a direct embodiment: Id, Statement,
  Fact Status, Canonical Confidence, Perspective Confidence
  Profiles, Evidence, Provenance, Authority, Behaviour,
  Perspective Interpretations, Derived From, Supersedes,
  Contradictions, Metadata (L606-624).
- Lineage at Engram grade: Engram Data Model carries Provenance,
  Attribution, Trust, Lineage (perspective-model.md F:4.13,
  L1978-1986).
- Identity and reference discipline: IA-02 Reference Contract;
  persistence: IA-01 Persistence Contract.

## Architectural Fit Score

5 / 5.

## Blast Radius Assessment

None. The pattern is already embodied; nothing to reconcile.

## New Capability or Existing Capability?

Existing capability. The comparison confirms the architecture
rather than extending it.

## Recommended Action

**No Action.** Already covered. Any lesson from semantic-web
provenance approaches would enter only via the existing
"reserved for future evolution" metadata surfaces if ever needed.

---

# Concept 7 — Contextual Knowledge Spaces (Named Graphs)

## Summary

External pattern (RDF Named Graphs): multiple contextual
interpretations of the same underlying knowledge (Finance View,
Customer View, Operations View).

## Existing Architectural Hook(s)

- Perspectives fulfil the interpretation role: F:4.1 — a
  Perspective influences how Knowledge is interpreted
  (perspective-model.md L111-112); F:4.17 Perspective Model and
  Understanding Topology (L3083).
- Assertion-level contextual interpretation exists: Assertion Data
  Model carries Perspective Interpretations and Perspective
  Confidence Profiles (knowledge-foundations.md Addendum B,
  L615, L620).
- Engrams fulfil the contextual-artefact role: Engrams carry
  Perspective Identity and Perspective Contributors
  (perspective-model.md F:4.13, L1970-1971) and are the persistent
  record of understanding derived from Knowledge, explicitly "not
  Knowledge" (F:4.13 Principle, L1945-1959).

## Architectural Fit Score

4 / 5.

## Blast Radius Assessment

None. The distinction the external pattern blurs — graph-as-context
vs interpretation-of-shared-statements — is already cleanly drawn in
the corpus: Perspectives interpret shared Assertions; Engrams
materialise perspective-stamped understanding traces.

## New Capability or Existing Capability?

Existing capability. Perspectives + Perspective Interpretations +
Engrams jointly cover the named-graph role without any
named-graph-like second store of truth.

## Recommended Action

**No Action.** Already covered.

---

# Concept 8 — Provenance & Qualifiers (Wikidata Pattern)

## Summary

External pattern (Wikidata): assertions carry first-class qualifiers
— e.g. `Revenue = £100M` with `As of 2026`, `Source = Finance`,
`Method = Audited` — separate from the statement value.

## Existing Architectural Hook(s)

- Provenance is fully covered: Assertion Data Model carries
  Evidence, Provenance, Authority (knowledge-foundations.md
  Addendum B, L616-618); Engram Data Model carries Provenance,
  Attribution, Trust (perspective-model.md F:4.13, L1978-1980);
  PSU-004 governs identity/authentication/attribution.
- Qualifier support is a genuine gap. A corpus-wide search across
  the ECOS-F history root for `qualifier`, `temporal`, and
  `as-of/as of` returns no concept-level match. The only adjacent
  hit is `Temporal` as a Lens Family in the Lens Data Model's
  Relationship Preferences (perspective-model.md F:4.12,
  L1766-1775) — a lens categorisation, not assertion-level
  qualifier semantics.
- Temporal metadata exists only as lifecycle timestamps: Engram
  `Generated At` (perspective-model.md F:4.13, L1987). The Engram
  `Validity` field (L1984; note: recorded in the F:4.13 Engram
  Data Model in perspective-model.md, not in engram-model.md —
  this corrects an earlier session observation) is a
  validity/lifecycle state, not an "as of" qualifier.
- The designated extension points exist: Assertion `Metadata`
  (knowledge-foundations.md Addendum B, L624) and Relationship
  `Metadata` ("Reserved for future evolution", synaptic-model.md
  L1673-1674).

## Architectural Fit Score

3 / 5.

## Blast Radius Assessment

Low-to-moderate, depending on placement. Adding qualifiers via the
Assertion `Metadata` extension surface is additive. The principal
risk is atomicity: baking qualifiers into `Statement` text would
make qualification unqueryable and would contaminate derivation,
contradiction detection, and supersession semantics that operate on
statements (synaptic-model.md §11; Assertion `Contradictions`,
`Supersedes` fields). IA-01 (Persistence) and IA-02 (Reference &
Identity) would need review if qualifiers became first-class
addressable components rather than metadata.

## New Capability or Existing Capability?

Provenance: existing capability. Qualifiers: not-yet-existing
capability with a reserved extension point.

## Recommended Action

**Design Note.** Record the qualifier extension point on Assertion
`Metadata` (knowledge-foundations.md Addendum B); document the
atomicity risk of qualifier-baking into Statement text; note that
provenance is already fully covered and is out of scope of the
gap. This is the only genuine gap identified by the assessment.

---

# Consolidated Findings

## Concepts already present in ECOS-F but named differently

- **Assertion-as-Statement (reification)** — the ECOS-F Assertion
  model is a statement-plus-metadata design already
  (knowledge-foundations.md Addendum B).
- **Contextual Knowledge Spaces (Named Graphs)** — Perspectives +
  Perspective Interpretations + Engrams already provide contextual
  interpretation of shared knowledge.
- **Stimulus-Driven Knowledge Evolution (memory-system signals)** —
  owned end-to-end by ED-31 with existing decay/challenge/usage
  hooks (F:12.2, F:5.9, F:5.10, F9-FC5).

## Concepts that strengthen existing directions

- **Emergent Confidence** — confirms the direction already taken by
  relationship evidence accumulation (synaptic §6), Understanding
  Confidence Adjustment Candidates (F:6 §10), and the PSU-008.16/
  .17 emergent-maturity posture.
- **Lens Relationship Modelling** — confirms that composition
  ordering plus conflict machinery (F:4.4, F:4.6, F:4.10) already
  supply the practical semantics the external pattern names.

## Concepts exposing genuine gaps

- **Provenance & Qualifiers** — the qualifier half only. No
  first-class, queryable qualifier or "as of" temporal semantics
  exists anywhere in the corpus; the only temporal artefacts are a
  Lens Family categorisation (F:4.12) and lifecycle timestamps.
  The extension point (Assertion `Metadata`) is reserved and
  documented.
- **Argumentation Networks** — a partial gap at vocabulary level
  only (`Qualifies`, `Weakens`, `Strengthens`, `Invalidates` are
  not in the Core vocabulary); the mechanism slots exist and A.3
  already owns vocabulary governance.

## Concepts likely to create unnecessary complexity

- **Perspective Topology as a first-class capability** — a
  perspective-to-perspective relationship layer would duplicate
  what Engram-level relationships and the cross-perspective
  concerns (F5-FC7, F4-FC2/FC3) are positioned to provide, and
  would require a new relationship vocabulary over an artefact
  class that is currently a viewer, not a participant.
- **Lens Networks** — a lens-to-lens relationship graph would
  alter Understanding Event behaviour that is already well-defined
  over ordered composition.
- **A single global emergent-confidence computation** — would
  concentrate signal plumbing that ED-31 deliberately assigns
  per-grade, and risks crossing the ADR-0128 / ADR-0131 / ADR-0138
  boundaries.

## Reconciliation notes recorded

- Earlier session observations corrected at recording time: IA-01
  through IA-09 and PSU-007 are populated and were used as
  evidence; the Engram `Validity` field is located in the F:4.13
  Engram Data Model (perspective-model.md), not in
  engram-model.md.
- Minor textual tension: ED-31 §5/§6.2 records "no maturity concept
  exists in the corpus (PSU-008 Area A)" while PSU-008.16/.17
  record an emergent-maturity position. Reconciled as: ED-31
  refers to the absence of a stored maturity property/mechanism;
  PSU-008.16/.17 position maturity as emergent from lifecycle
  participation. No conflict of substance; no action.

---

# Recommendations

## Adopt Conceptually

- **Argumentation relationship verbs** as vocabulary candidates
  routed through synaptic A.3 governance, when Part 2 planning
  needs richer epistemic stances. Mechanism-free.
- **Emergent confidence signals** as confirmation of the ED-31 and
  PSU-008 direction; no new capability.
- **Stimulus-driven evolution** — already adopted via ED-31;
  external memory-system concepts validate its scope.

## Defer

- **Perspective Topology** as a first-class capability — defer to
  the F5-FC7 / F4-FC2 / F4-FC3 concern register path; revisit only
  if Part 2 demonstrates a concrete need.
- **Lens Networks** — defer indefinitely; composition machinery is
  sufficient.
- **First-class qualifiers** — defer beyond the Design Note; the
  `Metadata` extension point is reserved and the atomicity risk is
  documented. Placement decisions belong to a future PSU or
  implementation concern if ever exercised.

## Reject

- **A global emergent-confidence engine** as a single computation —
  contradicts ED-31's per-grade ownership analysis and risks the
  pre-recorded anti-pattern boundaries.
- **Named-graph-style second stores of contextual truth** —
  Perspectives and Engrams already prevent any duplicated truth
  store; introducing one would be redundant architecture.
- **Any Part 1 design change arising from this assessment** — the
  exercise was an impact assessment; no design change is made or
  assumed.

## Already Covered

- **Assertion-as-Statement (reification)** — fully embodied by the
  Assertion Data Model.
- **Contextual Knowledge Spaces** — fully covered by Perspectives,
  Perspective Interpretations, and Engrams.
- **Provenance** (the provenance half of Concept 8) — fully
  covered at Assertion and Engram grades and governed by PSU-004.
- **Stimulus-driven knowledge evolution** — fully owned by ED-31
  with IA-06/IA-07 implementation counterparts.

---

# Disposition Summary

| # | Concept | Fit | Blast Radius | Verdict | Action |
|---|---------|-----|--------------|---------|--------|
| 1 | Perspective Topology | 3 | Low-moderate | Emergent pattern available | No Action |
| 2 | Lens Relationship Modelling | 4 | Low | Existing capability | No Action |
| 3 | Argumentation Networks | 4 | Low (vocabulary-gated) | Vocabulary extension point | **Design Note** |
| 4 | Emergent Confidence | 4 | Low | Confirms existing direction | No Action |
| 5 | Stimulus-Driven Knowledge Evolution | 5 | None | ED-31 owned | No Action |
| 6 | Assertion-as-Statement | 5 | None | Already covered | No Action |
| 7 | Contextual Knowledge Spaces | 4 | None | Already covered | No Action |
| 8 | Provenance & Qualifiers | 3 | Low-moderate | Provenance covered; qualifier gap | **Design Note** |

Actions within this record are recommendations only. No Design Note
document is created by this record; no Authority Act, ED, or PSU is
proposed as a current act. Any future Design Note, Future ED, or
Future PSU remains a separate, authority-gated step.

---

# Record Provenance

```text
Produced during:  ECOS-F Part 2 (Lattice) implementation planning
Assessment type:  Impact assessment — alignment review only
Recorded:         2026-11-18
Recorded by:      Advisory session at Programme Owner direction
                  (not a Fugue skill run; no lifecycle state mutated)
Placement:        ECOS-F/platform-decisions/, following the
                  analysis-placement precedent of the four
                  2026-11 pre-concern and topology analysis records
Mutability:       Analysis record; appended to the platform-decisions
                  set. Body preserved unaltered once ratified.
```
# Pre-Future Concern Analysis — Follow-On

## Nested Lattice Composition
### Lattice Core → Lattice A → Sub-Lattices X And Y
## Under The Hierarchical Registry Directory Approach

---

# Status

```text
Pre-Registration Analysis — Follow-On

Follows:
  registry-families-pre-concern-analysis-2026-11.md
  registryhub-topology-node-vs-implementation-analysis-2026-11.md

NOT a Future Concern Registration
NOT an ADR
NOT an Authority Act
NOT an implementation or technology selection
NOT an architecture change proposal
```

Question posed by the Authority: assuming a Lattice Core that
contains two separate sub-Lattices — i.e. Lattice A contains
sub-Lattice X and sub-Lattice Y — can the exploratory hierarchical
registry directory approach support that?

Short answer: **yes, with conditions.** The node vocabulary of the
approach is recursive. What determines whether a nesting is sound is
not depth but what each level *is*: an ownership domain, a runtime
boundary, or a category. Locality-only partitions do not belong in
the registry hierarchy at any depth.

---

# Grounding: What Is Recorded About Lattice Core

PSU-001 (Lattice Core Platform Contract — Agreed Working Position)
records, among others:

```text
Lattice Core is the authoritative record platform for ECOS-F.

Lattice Core owns:
  Contract Registry
  Record Management
  Validation
  Reference Resolution
  Lifecycle Management
  Provenance Management
  ...

Deployment forms:
  Embedded / Local Service / Remote Service /
  Distributed Service

"Deployment topology shall not alter platform semantics."

Capability services consume the substrate.
They do not own their own record models.

Lattice Core stores delegation records.
It does not perform governance.
```

PSU-001 is a platform position — evidence for this analysis, not
authority. Two of its positions bear directly on the question:

```text
B-1  Deployment independence. If sub-Lattices are a
     DEPLOYMENT shape of one Lattice Core (e.g. a
     distributed Core spanning X and Y), PSU-001 says
     deployment topology shall not alter platform
     semantics — which implies sub-Lattices of that kind
     are locality/deployment facts, not registry
     hierarchy structure.

B-2  Core-owned registries. PSU-001 assigns the Contract
     Registry to Lattice Core. A sub-Lattice consuming the
     Core substrate does not thereby own its own contract
     registry — capability services do not own their own
     record models.
```

The sub-Lattice composition itself (Core → A → X, Y) is recorded
nowhere in the repository; the Authority's description is the
authoritative statement of it. The analysis therefore treats
"sub-Lattice" as **undetermined between three readings**, and
evaluates each.

---

# The Three Readings Of A Sub-Lattice

## Reading 1 — Sub-Lattices As Runtime Boundaries

X and Y are boundaries *within* Lattice A's runtime: places where
A's registry role is realised, resolution and lifecycle actually
execute, and availability is evaluated. A owns its meaning; X and
Y are where it lives and runs.

```text
Node kind:  runtime boundary
Hierarchy:  Lattice → Lattice A → X / Y → categories
Supported:  YES — directly.

This is exactly the boundary pattern already
established in the previous analysis (Lattice A
beneath the Lattice domain), applied one level
deeper. The pattern is uniform at any depth.

RegistryHub remains hidden: each boundary may
realise A's registry role with its own
implementation — or share one — and the topology
is unchanged either way.
```

## Reading 2 — Sub-Lattices As Sub-Ownership Domains

X and Y own their own registry categories — their own meaning. A is
then a *grouping* ownership domain above them, not the owner of
their categories.

```text
Node kind:  nested ownership domain
Hierarchy:  Lattice → A → X / Y (owners) → own categories
Supported:  YES — with two conditions (below).

The hierarchy can represent this, because the node
vocabulary is recursive: ownership domains may nest.

The conditions are what keep it sound.
```

```text
Condition 2a — Single ownership per category.

Every registry entry has exactly ONE owning
registry (ADR-0140 D-6, Registry Owns Meaning,
absolute). If a category (say Perspectives)
appears at both A and X, one of the following
must be true and explicit:

  - the entries are DIFFERENT entries and each
    level owns its own distinct set
    (partitioned scope), or

  - one level is authoritative and the other
    mirrors or caches it — which is replication
    or caching (the ADR-0144 acquisition trio),
    an operational choice, NOT a hierarchy
    structure.

Split ownership — two registries both owning
the same meaning — is the one shape this
reading cannot support, and the approach is
right to refuse it.

Condition 2b — Explicit ownership delegation.

Nesting of ownership domains is an ownership
decision. Whether X and Y own their categories
or hold them on A's behalf is a matter for
governance and authority records — consistent
with PSU-001's position that Core stores
delegation records and does not perform
governance. The topology PRESENTS the nesting;
it must not INVENT authority by nesting.
```

## Reading 3 — Sub-Lattices As Locality/Deployment Partitions

X and Y are deployment or locality partitions of one Lattice Core —
the distributed form PSU-001 already names.

```text
Node kind:  none — locality/deployment fact
Hierarchy:  Lattice → A → categories
            (X and Y do not appear)
Supported:  YES — by exclusion.

Per PSU-001 B-1, deployment topology shall not
alter platform semantics. Per the node test of
the previous analysis (a node belongs in the
topology only if it would survive any reasonable
implementation change), a locality partition is
a placement-evaluation fact (ADR-0144 D-3), held
by locators — not a hierarchy node.

This does not mean X and Y are invisible:
they are discoverable as where-facts, and they
matter intensely to placement, traversal
budgeting, and availability. They are simply
not REGISTRY HIERARCHY structure.
```

---

# Which Reading Applies Is Itself An Architectural Fact

```text
The same words — "Lattice Core contains two
sub-Lattices" — describe three materially
different architectures:

  Runtime boundaries  → A's registries run at X and Y.

  Ownership domains   → X and Y own meaning A does not.

  Locality partitions → one Core, two places.

The hierarchical registry directory approach supports
all three — but they must not be conflated, and a
single real system must CHOOSE per relationship.

The discipline for choosing is already recorded:

  Does the sub-Lattice own meaning?
    → ownership domain (Reading 2).

  Does it run the owner's registries without
  owning meaning?
    → runtime boundary (Reading 1).

  Is it only a place the owner's registries live?
    → locality fact, excluded from the hierarchy
      (Reading 3).
```

---

# Diagrams

## Reading 1 — Sub-Lattices As Runtime Boundaries

```mermaid
flowchart TD
    subgraph LAT[Lattice Ownership Domain]
        subgraph A[Lattice A Runtime Domain]
            subgraph X[Sub-Lattice X Runtime Boundary]
                CX[A Categories Resident At X]
            end
            subgraph Y[Sub-Lattice Y Runtime Boundary]
                CY[A Categories Resident At Y]
            end
        end
    end
    FED[Federated Registry]
    FED --> LAT
```

```text
One owner (A). Two boundaries. Categories owned
by A, resident and executable at X and Y.
RegistryHub hidden at each boundary.
```

## Reading 2 — Sub-Lattices As Sub-Ownership Domains

```mermaid
flowchart TD
    subgraph LAT[Lattice Ownership Domain]
        subgraph A[Lattice A Ownership Domain]
            subgraph X[X Ownership Domain]
                PX[X Categories]
            end
            subgraph Y[Y Ownership Domain]
                PY[Y Categories]
            end
        end
    end
    FED[Federated Registry]
    FED --> LAT
```

```text
Three ownership levels. Each category has exactly
one owning registry. A owns no categories of its
own unless declared — it is a grouping domain.
X and Y never both own the same meaning.
```

## Reading 3 — Sub-Lattices As Locality Partitions (excluded from hierarchy)

```mermaid
flowchart TD
    subgraph LAT[Lattice Ownership Domain]
        subgraph A[Lattice A]
            C1[Contract Registry]
            C2[Record Management]
            C3[Validation]
            C4[Reference Resolution]
        end
    end
    FED[Federated Registry]
    FED --> LAT
    XLOC[Sub-Lattice X - locality fact]
    YLOC[Sub-Lattice Y - locality fact]
    A -.resident at.-> XLOC
    A -.resident at.-> YLOC
```

```text
The hierarchy shows A and its Core-owned
responsibilities. X and Y appear only as
where-facts via locators — dashed, outside the
registry hierarchy. Placement and traversal
consume them; the registry topology does not
display them.
```

---

# Consequences And Watch-Items

```text
W-1  Addressability depth.

     Each ownership level adds a namespace segment.
     Reading 2 makes identifiers three-to-four
     segments deep (lattice → a → x → category).
     This extends the commitment recorded in the
     first pre-concern analysis (T-4): every
     segment is an addressability decision that
     propagates into locators, exchange records
     and contracts, and becomes a breaking
     identity migration if the nesting is later
     reorganised. Depth should reflect genuine
     ownership structure — never organisational
     or locality convenience.

W-2  Reference resolution.

     PSU-001 assigns Reference Resolution to
     Lattice Core. Nested sub-ownership domains
     mean references may cross ownership levels
     (an X-owned record referencing an A-owned
     record, or a Y-owned one). Cross-level
     reference semantics — version pinning across
     levels, resolution when a referenced level
     reorganises — are unrecorded and would be
     part of the same future concern space as
     cross-family references (N-1 of the first
     analysis).

W-3  Traversal cost is real but bounded by
     doctrine.

     Deeper hierarchies mean more hops for
     discovery and resolution. ADR-0144's
     traversal-budget doctrine (F9-FC10 resolved;
     degrade-or-suspend, never silent truncation)
     already governs exactly this; nesting does
     not require new doctrine, it exercises
     existing doctrine more.

W-4  Failure modes compose, not compound.

     Locator discipline (ADR-0143 D-4) holds at
     every level: each level's locator holds
     where; resolution is fail-closed at each
     hop. A two-level "where" resolution is two
     fail-closed hops, not one ambiguous one.

W-5  Governance nesting must be explicit.

     If X and Y are sub-ownership domains, who
     owns what — and whether A may reassign or
     dissolve X's ownership — is a governance/
     authority matter requiring records. The
     hierarchy presents structure; it confers
     nothing (consistent with ADR-0143 D-4:
     discovery confers nothing).

W-6  Core-owned registries do not nest by default.

     The Contract Registry is Core-owned (PSU-001).
     A sub-Lattice does not own its own contract
     registry merely by being a sub-Lattice. If X
     or Y ever needed scoped contract registries,
     that would be an explicit ownership decision
     under Condition 2b — not a default of
     nesting.
```

---

# Ratified Corpus Alignment

## ADR-0140 — Registry Owns Meaning

```text
ALIGNED, with Condition 2a as the load-bearing
requirement. Nesting is sound exactly insofar as
each category entry retains exactly one owning
registry. Readings 1 and 3 never threaten D-6.
Reading 2 threatens it only under split
ownership, which the approach refuses.
```

## ADR-0142 — Distributed Fabric Foundations

```text
ALIGNED. Nesting adds no advertisement-class
distortion: families/domains advertise scope as
before. Sub-Lattice locality facts feed
placement evaluation as locality dimensions
(ADR-0144 D-3), not as new advertisement
constructs. Identity issuance remains reserved
(F10-OQ1/F10-FC8); W-1 addressability depth
interacts with that reservation and must
respect it.
```

## ADR-0143 — Locator Discipline And Membership

```text
ALIGNED at every level. Each nesting level that
appears in the hierarchy is an ownership or
boundary fact — the locator side still holds
where, never who/what/authority. Discovery
confers nothing regardless of depth. Fail-closed
resolution composes across levels (W-4).
```

## ADR-0144 — Placement Policy Framework

```text
ALIGNED. Sub-Lattice locality is a placement
input consumed under D-3's four locality
dimensions. Reading-3 partitions are precisely
the shape locality doctrine expects: real,
evaluable, and absent from ownership topology.
Traversal nesting exercises the ratified budget
doctrine (W-3). No placement boundary is
touched.
```

---

# Verdict

```text
YES — the hierarchical registry directory
approach supports Lattice Core containing
sub-Lattices, under three conditions:

  C-1  Each hierarchy level must be an
       ownership domain, a runtime boundary, or
       a category. Locality/deployment
       partitions (Reading 3) are locator and
       placement facts — they never become
       registry hierarchy nodes, consistent
       with PSU-001's deployment-independence
       position.

  C-2  Exactly one owning registry per category
       entry, at every level. Mirrored or cached
       entries across levels are replication or
       caching — operational choices under
       ADR-0144 — never dual ownership.

  C-3  Ownership nesting (Reading 2) is an
       explicit governance/authority decision,
       recorded — the topology presents it and
       confers nothing.
```

```text
What the approach does NOT resolve — and should
ride with the same recommended future concern
as the first pre-concern analysis:

  The addressability/namespace commitment of
  nested ownership (W-1, extending N-1).

  Cross-level reference resolution semantics
  (W-2).

  Whether any sub-Lattice composition in the
  real system is Reading 1, 2 or 3 — that is a
  per-relationship architectural determination
  for the owning authority, not something the
  directory approach decides.
```

---

# Constraints Confirmation

```text
Created no ADR.
Created no authority.
Selected no implementation.
Selected no technology.
Proposed no architecture change.
Registered no concern.
Dispositioned no preserved concern.
Modified no doctrine.
Determined nothing about which reading applies
  to any real sub-Lattice — that remains the
  owning authority's determination.
```

The registration decision remains the Authority's.
# Pre-Future Concern Analysis — Registry Families, Federation, Locality And Mesh Discovery

## ECOS-F Platform Decisions Artefact

---

# Status

```text
Pre-Registration Analysis

NOT a Future Concern Registration
NOT an ADR
NOT an Authority Act
NOT an implementation or technology selection
```

Commissioned by the ECOS-F Architecture Authority under the
Pre-Future Concern Analysis Request.

Deliverable location note: the commissioning act records the path
`ECOS-ecosysytem-expansion` (with a doubled "s"). The real programme
directory is `ECOS-ecosystem-expansion`; this report is stored there,
in `platform-decisions/`, as directed in substance.

---

# Inputs Consumed

## Recorded Programme Material

```text
ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md
(ECOS-C successor charter; O3 and O8 recordings, §2–3)

ECOS-C/ECOS-C-1-REGISTRY-FAMILY-CENSUS.md
(F1–F11 registry-family census; §5 C-R2; §7 census observations)

ECOS-C/ECOS-C-1-B-RESOLUTION-CONVERGENCE-REGISTRYHUB-PARTICIPATION-ASSESSMENT.md
(RC-1 entry-surface census; RC-2 convergence map; RC-5 hub
classification; RC-6 binding points)

ECOS-F-01 Concern Register
(F10-OQ1, F10-FC8 — deferred preserved concerns)
```

## Platform Shared Understanding Material

Evidence, not authority:

```text
.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/
distributed-fabric-model.md
(RegistryHub sections; RegistryHub Integration Note; F10-OQ1)

knowledge-exchange-model.md
(F11-FC12 — Registry Synchronisation, Registry Federation,
Registry Exchange, Cross-Lattice Registry Governance)

collection-model.md
(F8-D9 — Collection discovery is primarily a Registry concern)
```

## Ratified Corpus

```text
ADR-0140 — Canonical Lattice Object Schema
(D-6: Registry Owns Meaning precedence)

ADR-0142 — Distributed Fabric Foundations
(D-4: identity issuance not ratified; D-9)

ADR-0143 — Node And Mesh Membership Model
(D-4: registry-anchored discovery)

ADR-0144 — Placement Policy Framework
(D-2: placement inputs; D-3: locality doctrine)
```

## Caveat On The Emerging Observation

The emerging Registry Family model (Chorais / Lattice / Synaptic
registry families, first-class systems owning their own runtime
registries) was **not located in any repository artefact**. No
recorded material describes that specific model. This report therefore
treats the commissioning act's description of the emerging model as
the authoritative statement of it, and analyses that stated model
against the recorded and ratified corpus.

---

# Terminology Disambiguation

The phrase "registry family" carries **two distinct senses** in the
programme record. Conflating them is the primary accuracy hazard of
this analysis, and this report separates them throughout.

## Sense 1 — Intra-Instance Registry Family (ECOS-C sense)

The family of registries **inside one Chorais instance**:

```text
Canonical Registry

Runtime Registry

Federation Registry

Provider Registry

Capability Registry
```

This is the sense used by the ECOS programme O3 recording
("unify the registry family … under a single resolution model") and by
the ECOS-C registry-family census. Its scope is a singular Chorais
instance.

## Sense 2 — Cross-System Registry Families (Emerging sense)

Families owned by **first-class systems across the ecosystem**:

```text
Chorais Registry Family

Lattice Registry Family

Synaptic Registry Family

Future Registry Families
```

each owning its own runtime registries — for example:

```text
Perspective Registry

Lens Registry

Collection Registry

Contract Registry
```

This is the sense of the emerging Platform Shared Understanding
observation under analysis. Every use of "Registry Families" (plural,
capitalised, system-named) in this report means Sense 2.

---

# RA-01 — Current RegistryHub Model

## Narrative

### What is recorded

The recorded programme posture for RegistryHub is scoped to a
**singular Chorais instance**. ECOS programme outcome O3 records:

```text
One deterministic registry hub —
registry family unified;
semantic (capability-aware) resolution;
RegistryHub as the definitive local registry
entrypoint for a singular chorais instance;
canonical registry layer serving blueprints,
providers, capabilities, extensions
```

(`ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §3, quoting
`programme-completion-model.md` §2). The programme map records
RegistryHub (Registry of Registries) as "the definitive local Registry
entrypoint for a singular chorais instance".

ECOS-C executed this posture on evidence:

```text
Entry-surface census (RC-1): twelve evidenced resolution entry
surfaces (E1–E12), all accounted; the package-wide get_entry and
get_backend greps closed.

Resolution convergence (RC-2): runtime resolution is hub-funnelled.
All hub accessors converge into the single get_entry pipeline.
Legacy surfaces enter via governed coercion terminating in hub
construction. The CLI loader composes stdlib and hub sources. The
chord stdlib domain participates via governed handoff only — no
structural convergence.

Hub classification (RC-5): RegistryHub is a composite responsibility
surface — category-registry composition, resolution-enforcement
pipeline host, X.9 enforcement choke point, termination/unwrap
surface, convergence target. Explicitly NOT classified as a
registry-of-registries, NOT as a discovery surface, and NOT as
the authority.
```

Distributed and federation surfaces were recorded by the census as
**FENCED / CONTRACT-ONLY** — no distributed registry absorption
behaviour is evidenced doctrine.

### What is assumed (the act's stated prior assumption)

The commissioning act records the prior mesh assumption:

```text
RegistryHub becomes a flattened mirror of the mesh.

As participants joined a mesh,
personas, interpolators, providers, capabilities
and other registry entries
became visible through RegistryHub.
```

This flattened-mirror-across-mesh model provides:

```text
Location-independent discovery

Simplified candidate selection

Simplified Scena execution

Simplified provider selection
```

with the consumer interacting largely with RegistryHub rather than
with individual mesh participants.

### Precision finding

The flattened-mirror-across-mesh assumption is **broader than the
recorded posture**. The recorded doctrine scopes RegistryHub as the
definitive local entrypoint for one instance, with distributed and
federation surfaces fenced/contract-only. The "remote registry
absorption" behaviour described in the act is an assumption about a
future mesh posture, not evidenced behaviour. This distinction matters
for the verdict: the comparison below is between an *assumed future
flattened mesh topology* and the *emerging Registry Family topology* —
neither is ratified doctrine.

## Current-State Diagram

Flattened RegistryHub topology (as assumed in the act):

```mermaid
flowchart TD
    subgraph Mesh[Mesh]
        A[Chorais Participant A]
        B[Chorais Participant B]
        L[Lattice Participant]
    end
    subgraph RegA[Participant A Local Registries]
        RA1[Personas]
        RA2[Providers]
        RA3[Capabilities]
    end
    subgraph RegB[Participant B Local Registries]
        RB1[Personas]
        RB2[Providers]
        RB3[Capabilities]
    end
    subgraph RegL[Participant L Local Registries]
        RL1[Perspectives]
        RL2[Collections]
        RL3[Capabilities]
    end
    subgraph Hub[RegistryHub]
        ABS[Remote Registry Absorption]
        FLAT[Flattened Registry Mirror]
        RES[Resolution Pipeline]
    end
    CON[Consumer]
    A --> RA1
    A --> RA2
    A --> RA3
    B --> RB1
    B --> RB2
    B --> RB3
    L --> RL1
    L --> RL2
    L --> RL3
    RA1 --> ABS
    RA2 --> ABS
    RA3 --> ABS
    RB1 --> ABS
    RB2 --> ABS
    RB3 --> ABS
    RL1 --> ABS
    RL2 --> ABS
    RL3 --> ABS
    ABS --> FLAT
    FLAT --> RES
    CON --> RES
```

Candidate-selection flow under this model: the consumer queries
RegistryHub alone; the flattened mirror makes every participant's
entries appear location-independent; candidate selection, Scena
execution and provider selection all resolve through the hub's single
resolution pipeline.

---

# RA-02 — Registry Family Model

## Narrative

The emerging model, as stated in the act, replaces a single
absorbing hub with **federated ownership**:

```text
First-class systems own their own runtime registries.

Registry Families exist for:

Chorais
Lattice
Synaptic
future first-class systems

A Federated Registry stands above the families.
```

Under this model:

```text
Perspectives and Lenses are owned by the Chorais Registry Family.

Collections and Contracts are owned by the Lattice Registry Family.

Each family's runtime registries remain first-class and owned.

Consumers discover across families through the
Federated Registry rather than through absorption.
```

The defining shift is from **absorption** (entries are copied or
mirrored into a single hub view) to **federation** (entries remain
owned where they live; discovery reaches across ownership
boundaries).

## Future-State Diagram

```mermaid
flowchart TD
    subgraph ChoraisFamily[Chorais Registry Family]
        CP[Perspective Registry]
        CL[Lens Registry]
        CS[Scena Registry]
    end
    subgraph LatticeFamily[Lattice Registry Family]
        LP[Collection Registry]
        LC[Contract Registry]
    end
    subgraph SynapticFamily[Synaptic Registry Family]
        SR[Synaptic Runtime Registries]
    end
    subgraph FutureFamily[Future Registry Families]
        FF[Unowned Today]
    end
    FED[Federated Registry]
    CON[Consumer]
    FED --> CP
    FED --> CL
    FED --> CS
    FED --> LP
    FED --> LC
    FED --> SR
    FED --> FF
    CON --> FED
```

Candidate-selection flow under this model: the consumer queries the
Federated Registry; the Federated Registry locates which family holds
candidate entries; resolution occurs against the owning family's
registry; the consumer may interact with the family directly for
execution.

---

# RA-03 — Topology Comparison

| Dimension | Flattened RegistryHub | Registry Families | Assessment |
|---|---|---|---|
| **Complexity** | Low at the consumer seam; high at the hub (absorption, deduplication, precedence across absorbed entries) | Distributed: each family owns its own resolution; federation adds a discovery layer | Families trade hub complexity for federation complexity; hub complexity currently has no evidenced distributed design at all |
| **Ownership** | Ambiguous — absorbed entries carry their origin but resolve under the hub; ECOS-C explicitly withheld authority designation | Crisp — each family owns its registries; ownership is visible in the topology | Families are a clear improvement; the flattened model sits uneasily with Registry Owns Meaning (ADR-0140 D-6) |
| **Autonomy** | Participants surrender registry autonomy to the hub view | Families remain sovereign; federation is their choice | Families improve autonomy |
| **Discoverability** | Maximal apparent simplicity — one entrypoint, location-independent | Requires traversal across families; complexity depends on federation boundary design (RA-06) | Flattened wins on apparent simplicity; families win on truthfulness of what is discovered |
| **Scalability** | Hub becomes a scaling bottleneck and single point of divergence; absorption cost grows with mesh size | Families scale independently; federation load grows with families, not with entries | Families improve scalability |
| **Governance** | Hub risks becoming de facto governance surface — Registry-Becoming-Authority anti-pattern | Governance stays with owning systems; federation conveys location, not authority | Families align with ratified doctrine |
| **Mesh alignment** | Conflicts with ADR-0143 D-4 posture (registry holds where, never who/what/authority); absorption pulls who/what into the hub | Aligns — families hold who/what; federation holds where | Families are mesh-aligned; the flattened model drifts against ADR-0143 |

## Candidate Selection Assessment

```text
Flattened model:
  Candidate selection is trivially simple
  but silently transcribes ownership:
  the consumer cannot tell whether a candidate
  is authoritative, mirrored, or stale.

Registry Families model:
  Candidate selection is ownership-explicit:
  every candidate resolves through its owning family.
  Consumer simplicity depends on the quality of the
  Federated Registry interface, not on absorption.
```

The flattened model's simplicity is real but paid for by transcription
risk; ECOS-C's convergence evidence showed how much governance
machinery (security gate, precedence arbitration, enforcement hooks)
is needed to make hub-funnelled resolution safe *within one instance*.
No equivalent machinery has ever been designed for cross-mesh
absorption.

## Overall Classification

```text
Registry Families relative to the flattened
RegistryHub assumption:

Improvement    — ownership, autonomy, scalability,
                 governance alignment, mesh alignment
Refinement     — discoverability remains simple in
                 principle; location transparency is
                 preserved through federation rather
                 than absorption
Deviation      — from the act's stated prior assumption,
                 yes; but the assumption itself was never
                 evidenced doctrine and sits against
                 ADR-0140 D-6 and ADR-0143 D-4
Regression     — none identified
Incompatibility — none identified; alignment with the
                 ratified corpus is strong (RA-09)
```

---

# RA-04 — Replication Model

Implications only. No solution is prescribed.

| Model | Description | Flattened Model Implication | Families Model Implication |
|---|---|---|---|
| **Mirror replication** | Full copy of remote registry state | The default posture — the hub *is* a mirror. Divergence between origin and mirror is structural: every update needs propagation, and precedence arbitration must resolve origin-vs-mirror conflicts. Version staleness is invisible to consumers. | Unnecessary as a default. Each family holds authoritative state; the Federated Registry needs only location and reachability, not content. If mirror replication were adopted between families, it would recreate the flattened model's divergence problem inside the federation. |
| **Partial replication** | Selected entries replicated (e.g. frequently used capabilities) | Selection criteria become an undeclared policy layer — who chooses what replicates, and by what precedence? This is placement policy arriving through the back door (ADR-0144 D-2 input discipline would apply). | Natural fit for hot-path optimisation: a family may cache a remote family's entries while the origin remains authoritative. Selection criteria remain the *consuming* family's operational concern, consistent with locality-as-optimisation doctrine. |
| **Cache replication** | Entries cached at point of use with expiry | The hub's cache would need eviction semantics for absorbed entries; staleness windows become part of the consumer contract implicitly. | Cleanest fit. Caching is already a distinct acquisition concern separated from hydration and replication by ADR-0144 (F10-OQ4 ratification). Cache replication preserves authority at the origin by construction. |
| **Full mesh replication** | Every participant holds every registry | Maximises availability, maximises divergence risk, and makes every update a mesh-wide event. This is the flattened model taken to its limit. | Would dissolve the family model — if everything replicates everywhere, ownership becomes nominal. Full mesh replication is the one posture that families and flattening converge on, and both inherit the same divergence problem. |

```text
Key implication:

Replication pressure is what makes the flattened
model expensive. The flattened model converts a
discovery question ("where does this live?") into
a data-movement question ("copy this everywhere").

Registry Families keep discovery a location question
and make replication an opt-in operational optimisation.
```

---

# RA-05 — Delegation Model

Implications only.

| Model | Description | Complexity | Consumer Impact | Failure Modes |
|---|---|---|---|---|
| **RegistryHub delegates** | Hub forwards lookups to participant registries at query time | Hub must track participant reachability, timeouts, and fallback precedence — effectively a distributed resolution pipeline with no recorded design | Consumer experience preserved (single entrypoint) but latency and availability now depend on remote participants | Participant unreachable → hub must choose between fail, degrade, or serve stale mirror. Each choice is a semantic decision the flattened model never authored. |
| **Federated Registry delegates** | Federation layer routes to the owning family | Same tracking problem, but bounded: delegation is family-to-family, not entry-to-entry. Ownership makes routing deterministic. | Consumer queries the federation, resolves through the owning family. One more hop than the flattened model, but the hop is ownership-honest. | Family unreachable → federation reports location with unavailable status. Fail-closed is natural and matches ADR-0143 D-4's fail-closed discovery posture. |
| **Registry Family delegates** | A family forwards to another family for specific entry classes | Deepest coupling — cross-family delegation chains can form; cycles need prevention | Consumer may not know which family ultimately resolved | Delegation chains blur ownership again, recreating the flattened model's opacity problem inside a family topology. |

```text
Key implication:

Delegation under the flattened model must invent
fallback semantics, because absorption and delegation
compete (is the mirror or the origin authoritative
when they disagree?).

Delegation under Registry Families composes with
ownership: the origin is authoritative by construction,
so failure semantics are fail-closed with a location
report, matching ratified discovery doctrine.
```

---

# RA-06 — Federation Boundaries

Candidate boundaries for both approaches. Explicitly indicative.

## Flattened Model Boundary

```text
Local:      nothing beyond the hub's own administration.
            All registry content becomes federated
            by absorption.

Federated:  everything — personas, providers,
            capabilities, perspectives, collections,
            contracts.

Authoritative: structurally ambiguous.
            The origin registers; the hub resolves.
            Authority is implicit in precedence
            configuration rather than visible in
            topology.

Discoverable: everything the hub has absorbed,
            regardless of origin freshness.
```

```mermaid
flowchart TD
    subgraph Flattened[Flattened Boundary]
        HUB[RegistryHub]
        ORIGIN[Origin Participant Registries]
        EVERYTHING[All Registry Content]
        ORIGIN --> HUB
        HUB --- EVERYTHING
        NOTE1[Authoritative at origin]
        NOTE2[Resolvable at hub]
    end
```

## Registry Families Boundary (candidate)

```text
Local:      each family's runtime registries —
            authoritative state, resolution semantics,
            lifecycle, and versioning stay with the
            owning system.

Federated:  location and reachability of families;
            family-level advertisement of what each
            holds. Entry content stays local.

Authoritative: always the owning family.
            The Federated Registry holds where,
            never who/what/authority — the same
            discipline ADR-0143 D-4 ratified for
            locator registries.

Discoverable: family existence, family scope,
            and entry locators. Resolution depth
            is the consumer's choice.
```

```mermaid
flowchart TD
    subgraph Families[Federated Families Boundary]
        FED[Federated Registry]
        LOCAL1[Family A Authoritative State]
        LOCAL2[Family B Authoritative State]
        LOC1[Location of A]
        LOC2[Location of B]
        FED --> LOC1
        FED --> LOC2
        LOC1 -.stays local.-> LOCAL1
        LOC2 -.stays local.-> LOCAL2
        NOTE3[Federation holds where only]
    end
```

```text
Key implication:

The Registry Family boundary is a strict
improvement in boundary honesty:

what is federated is exactly "where",
what is local is exactly "meaning and authority".

The flattened boundary federates meaning itself,
which is precisely the transcription risk
that Registry Owns Meaning (ADR-0140 D-6)
exists to prevent.
```

---

# RA-07 — Registry Locality

Whether locality should be hidden, visible, or partially visible,
per consumption context:

| Context | Recommendation | Rationale |
|---|---|---|
| **Provider discovery** | **Hidden** at the consumer seam, **visible** to the Federated Registry | The consumer asks "who provides this capability?"; the federation resolves which family. Locality is a routing detail. Hidden locality preserves the flattened model's genuine benefit without absorption. |
| **Candidate selection** | **Partially visible** | Ownership family should be visible (it is provenance, not location). Physical/network placement of the candidate should not be, unless the consumer is itself a placement policy consumer (ADR-0144 D-2 permits capability advertisement as a placement input; placement policy may legitimately consume locality dimensions per D-3). |
| **Scena execution** | **Visible** at the execution boundary | Execution is where locality becomes operational reality — latency, availability, and traversal cost are real. A Scena executing against a remote family's registry participates in a different locality envelope than a local one. Execution-context visibility is consistent with ADR-0144 D-3's treatment of locality as an evaluation dimension, not hidden doctrine. |
| **Registry traversal** | **Visible** | Traversal budget (F9-FC10, resolved by ADR-0144) exists precisely because cross-node/cross-family traversal costs are real. Budget accounting is meaningless if locality is hidden from the traversing agent. |

```text
Consistency check against ratified doctrine:

Hidden-at-discovery / visible-at-execution matches
ADR-0143 D-4 (discovery confers nothing, holds where
not who/what) and ADR-0144 D-3 (locality is an
evaluation dimension, operational optimisation
encouraged, semantic optimisation prohibited).

Locality visible to traversal budgeting matches
ADR-0144's traversal-budget doctrine.

Nothing in this table requires doctrine change.
```

---

# RA-08 — Identity And Addressability

Implications only. No standards are defined.

The act offers candidate addressability shapes:

```text
persona://planner
chorais://planner
chorais://local/persona/planner
lattice://finance/perspective/security
```

## Implications Under The Flattened Model

```text
Absorption erases namespace: a persona absorbed from
participant B and a persona registered locally cannot
be distinguished by identifier alone unless the hub
invents origin-qualifying names — which is
namespace-fragmentation through the back door.

The flattened model must either accept ambiguity
(two persona://planner entries from two participants)
or mutate identifiers during absorption —
a transcription act on identity itself.
```

## Implications Under Registry Families

```text
Family-scoped namespaces (chorais://, lattice://,
synaptic://) make ownership part of identity.
Identity becomes honest: an identifier states which
first-class system owns the referent.

Path-qualified forms (chorais://local/persona/planner,
lattice://finance/perspective/security) introduce
scope-hierarchy within a family — local vs federated
scope, and partition scoping.

Each additional path segment is an addressability
decision that will propagate into every registry,
locator, exchange record, and contract that carries
identifiers.
```

## Tensions To Record

```text
T-1  Identity issuance remains unratified.
     F10-OQ1 and F10-FC8 preserve the registry venue
     and bootstrap questions, and ADR-0142 D-4
     explicitly declined to ratify identity issuance.
     Namespace schemes under Registry Families are
     identity-issuance-adjacent. Any future concern
     must respect that boundary.

T-2  ADR-0140 D-6 Registry Owns Meaning is absolute.
     Family-scoped namespaces *reinforce* this
     precedence (the identifier names the owner),
     which is a point of alignment, not tension.

T-3  Cross-family references create a new identity
     relationship: a Lattice artefact referencing a
     Chorais-owned persona. Today's record model has
     no recorded semantics for cross-system
     identifier resolution, version pinning across
     families, or what happens when a referenced
     family's entry version-forks.

T-4  Addressability stability: family namespaces
     entrench first-class system names into
     identifiers. Renaming, splitting, or merging
     families later becomes a breaking identity
     migration. The flattened model has the same
     problem with the hub's own identity; families
     multiply the instances of it.
```

```text
Key implication:

Identity/addressability is the dimension where
Registry Families create genuinely new
architecture-facing questions that no preserved
concern's recorded scope currently names.
```

---

# RA-09 — Mesh Compatibility Assessment

Compatibility against the ratified distributed-fabric doctrine,
without proposing architecture changes:

## ADR-0142 — Distributed Fabric Foundations

```text
COMPATIBLE.

Registry Families do not touch fabric identity,
capability advertisement, routing discipline, or
fabric invariants. Family advertisement of scope
("this family holds perspectives and lenses") is
a capability-advertisement-shaped concern and composes
with ADR-0142 D-2/D-3 advertisement doctrine.

No doctrine of ADR-0142 is challenged. Identity
issuance remains reserved (T-1 above), consistent
with ADR-0142's deliberate deferral.
```

## ADR-0143 — Node And Mesh Membership Model

```text
COMPATIBLE — and load-bearing.

ADR-0143 D-4 ratified registry-anchored discovery:
the locator registry holds WHERE, never who/what or
authority; discovery confers nothing; fail-closed;
no exclusive dependence on broadcast.

Registry Families instantiate exactly this shape at
ecosystem scale: the Federated Registry is a locator
surface holding where; the families hold who/what and
authority. Membership, participation, availability and
lifecycle doctrine are consumed unchanged.

The flattened model, by contrast, pulls who/what INTO
the resolving surface — a drift against D-4's
holding discipline.
```

## ADR-0144 — Placement Policy Framework

```text
COMPATIBLE.

Registry Families consume placement doctrine rather
than altering it: family locality (which envelope a
registry occupies) is a legitimate placement input
dimension under D-3's four locality dimensions, and
registry-replication/cache placement decisions are
exactly the acquisition-trio doctrine (hydration /
caching / replication) ratified under F10-OQ4.

Placement policy would consume family advertisement
as capability advertisement; no new authority, trust,
membership, or visibility construct is created by
the family model itself.

Caveat: if locality visibility policy (RA-07) were
later treated as governance rather than as
placement-evaluation posture, it would collide with
ADR-0144's Placement ≠ Visibility boundary. The
family model does not require that collision; the
analysis records it as a watch-item.
```

## Anti-Pattern Screen

```text
Registry-Becoming-Authority:
  The flattened model is the exposure — an absorbing
  hub is structurally positioned to become a
  de facto authority over all registry meaning.
  Registry Families structurally foreclose this by
  keeping authority with owning systems.

Contract Authority Duplication:
  Registry Families create no contract class and no
  contract authority. ADR-0140 remains sole contract
  authority. Family registry entries that ARE contract
  artefacts (e.g. Lattice Contract Registry) remain
  schema-governed by ADR-0140 unchanged.

Silent Concern Closure:
  Nothing here closes F10-OQ1, F10-FC8, or any
  preserved concern. This analysis registers nothing
  and dispositions nothing.
```

## Mesh Compatibility Verdict

```text
Registry Families are compatible with the ratified
corpus — ADR-0142, ADR-0143, ADR-0144 — without
doctrine amendment, and are structurally MORE aligned
with ADR-0140 D-6 and ADR-0143 D-4 than the flattened
model is.

The flattened-mirror mesh assumption is the posture
that sits in tension with ratified doctrine, not the
family model.
```

---

# Coverage Against The Preserved Concern Record

Before the verdict: how much of the emerging model's space is
already owned by preserved concerns?

```text
F10-OQ1  RegistryHub Ownership Model
         (RegistryHub as Chorais Capability vs
         Shared Ecosystem Capability — deferred,
         preserved)
         Registry Families are effectively a third
         answer that dissolves the binary: no single
         hub owns the ecosystem's registries; each
         first-class system owns its own, and the
         federation is a locator surface. Directly
         relevant to how this concern is eventually
         dispositioned.

F10-FC8  Bootstrap Registry Dependency
         (RegistryHub Shared Ecosystem Fabric
         candidate — deferred, preserved; trigger
         now satisfied)
         Registry Families reshape this candidate:
         the shared-ecosystem-fabric role moves from
         "one hub absorbing everything" to
         "federation of owned families". Directly
         relevant.

F11-FC12 Registry Synchronisation / Federation /
         Exchange / Cross-Lattice Registry Governance
         (preserved in the F:11 knowledge-exchange
         shared-understanding register — evidence,
         not authority)
         Directly covers registry federation and
         cross-system registry governance dimensions.

F10-FC3  Knowledge Distribution Networks
         (preserved)
         Adjacent: registry replication across
         families is a distribution-network-shaped
         concern.
```

```text
Coverage conclusion:

The ownership, bootstrap-dependency, federation and
exchange dimensions of the Registry Family model
are already owned by preserved concerns.

The dimensions NOT named by any preserved concern's
recorded scope:

  N-1  Family-scoped identity/addressability
       namespaces and cross-family reference
       semantics (RA-08, T-1 through T-4).

  N-2  Family advertisement as a first-class
       advertisement class in the fabric model —
       what a Registry Family advertises, and how
       family advertisement composes with
       ADR-0142 capability advertisement.

  N-3  Registry-locality visibility policy across
       discovery / selection / execution / traversal
       (RA-07), as distinct from knowledge-locality
       doctrine already ratified in ADR-0144 D-3.
```

---

# Final Recommendation

```text
FUTURE CONCERN RECOMMENDED
```

## Justification Against The Act's Axis

```text
Improvement     Registry Families improve ownership,
                autonomy, scalability, and governance
                alignment relative to the flattened
                assumption.

Refinement      Location-independent discovery — the
                flattened model's genuine benefit — is
                preserved under families through a
                locator-style federation rather than
                absorption. This is a refinement of the
                intent, not a loss of it.

Deviation       The model deviates from the act's
                stated prior assumption. But the
                assumption was never evidenced doctrine:
                the recorded posture (ECOS O3, ECOS-C
                census) scopes RegistryHub to a singular
                Chorais instance with distributed surfaces
                fenced/contract-only. The deviation is
                from an assumption, not from doctrine —
                and the direction of deviation is TOWARD
                ratified doctrine (Registry Owns Meaning;
                registry-holds-where).

Regression      None identified.

Incompatibility None identified. Registry Families are
                compatible with ADR-0142, ADR-0143 and
                ADR-0144 without doctrine amendment, and
                resolve toward the anti-pattern screen
                rather than against it.
```

## Why "Future Concern" And Not "Significant Future Concern"

```text
1. The significant architecture-facing substance —
   registry ownership venue (F10-OQ1), bootstrap
   registry dependency (F10-FC8), registry
   federation/exchange (F11-FC12), distribution
   (F10-FC3) — is already owned by preserved
   concerns. A new concern would partially duplicate
   owned space.

2. The ratified corpus bounds the emerging model well:
   it is compatible with ADR-0142/0143/0144 as
   recorded, and its risky directions (absorption-as-
   authority, semantic federation) are already
   foreclosed by ratified doctrine and the recorded
   anti-pattern set.

3. What remains genuinely NEW and unowned is narrow:
   family identity/addressability namespaces (N-1),
   family advertisement class (N-2), and
   registry-locality visibility policy (N-3). These
   are real, architecture-facing, and currently named
   by no preserved concern — but they are bounded
   questions, not open-ended ones.
```

## Recommended Shape Of The Future Concern

Advisory only — the registration decision is the Authority's:

```text
A single future concern scoped to the three unowned
dimensions (N-1, N-2, N-3), explicitly consuming
F10-OQ1 and F10-FC8 as adjacent preserved concerns
rather than superseding them, and explicitly bound by:

  ADR-0140 D-6 (Registry Owns Meaning)
  ADR-0142 D-4 (identity issuance reserved)
  ADR-0143 D-4 (locator holds where, never who/what)
  ADR-0144 D-2/D-3 (placement inputs; locality
                    as evaluation dimension)
```

---

# Constraints Confirmation

This analysis has:

```text
Created no ADR.
Created no authority.
Selected no implementation.
Selected no technology.
Registered no concern.
Dispositioned no preserved concern.
Modified no doctrine.
```

Its sole output is the determination that the Registry Family model
represents **improvement and refinement, with deviation from an
unratified assumption but no regression and no incompatibility** —
and that the unowned residue of that model is worth a future concern.

The registration decision remains the Authority's.
# Pre-Future Concern Analysis — Registry Identity, Addressability And Resolution Semantics

## ECOS-F Platform Decisions Artefact

---

# Status

```text
Pre-Registration Analysis

NOT a Future Concern Registration
NOT an ADR
NOT an Authority Act
NOT an Architecture Change
NOT a Technology Selection
```

Commissioned by the ECOS-F Architecture Authority under the
Pre-Future Concern Analysis Request.

Objective: determine whether Registry Identity And Addressability is

```text
An existing concern already covered

A subset of ED-29

A distinct future concern

A significant future concern
```

The registration decision remains the Authority's.

---

# Inputs Consumed

## Registered And Preserved Concerns

```text
ED-29 — Registry Family Federation Model
(.fugue/future/ED-29-registry-family-federation-model.md,
 including its Explicit Non-Scope)

F10-OQ1 — RegistryHub Ownership Model
F10-FC8 — Bootstrap Registry Dependency
(Future Concerns Register,
 shared-understanding/distributed-fabric-model.md)

F11-FC12 — Registry Synchronisation / Federation /
           Registry Exchange / Cross-Lattice Registry
           Governance
(Future Concerns Register,
 shared-understanding/knowledge-exchange-model.md)
```

## Ratified Corpus (verified anchors)

```text
ADR-0140 — Canonical Lattice Object Schema
  D-3   nine contract elements; identity semantics owned
        by the Architecture Layer (semantic ADRs), per
        the identifier grade each owning ADR ratifies
  D-4   Identity And Reference Discipline (IR-1…IR-8),
        including IR-2: identifier semantics are owned by
        the semantic ADRs; the schema records presence,
        type and uniqueness — never minting, scoping or
        resolution semantics
  IR-3  references never embeddings
  IR-4  every cross reference typed by the contract of
        its target class
  IR-5  reference integrity is a schema-grade structural
        check
  IR-6  canonical records always win
  IR-7  serialisation never mints identity

ADR-0143 — Node And Mesh Membership Model
  D-4   mesh discovery is a locator process: the
        registry surface "holds where the mesh may be
        found, never who may join, never what any
        participant means and never any authority";
        discovery confers nothing; fail-closed

ADR-0119 — Relationship Vocabulary
  Registry Owns Meaning; one canonical entry per
  meaning; the vocabulary is an open enumeration
  resolved by registry reference

ADR-0126 — Discovery Model
  Discovery = Candidate Knowledge Construction;
  monotonic narrowing; fail-closed

ADR-0144 — Placement Policy Framework
  traversal budgets are placement-policy constructs;
  degrade-or-suspend, never silent truncation
  (F9-FC10 resolved)
```

## Programme Evidence

```text
ECOS-C-1-B resolution-convergence assessment
  (intra-instance identity machinery: registration-time
  identity contracts with computed identity hashes;
  namespace grammar namespace.Name@version; namespace
  reservation; registration namespace default
  "workspace"; precedence layering)

Prior platform-decision analyses:
  registry-families-pre-concern-analysis-2026-11.md
  registryhub-topology-node-vs-implementation-analysis-2026-11.md
  nested-lattice-registry-hierarchy-analysis-2026-11.md

PSU-001 — Lattice Core Platform Contract
  (Core owns Identity Attribution; contract principle)

ED-29 registration record and register entry
```

---

# Framing — Three Concepts Against Four Ratified Seams

The request observes that federation work keeps surfacing three
potentially distinct concepts:

```text
Identifier

Locator

Discovery Expression
```

The ratified corpus already owns a seam for each — but has never
ratified the boundary *between* them for registry addressing:

```text
Identifier  — who/what, and whose meaning it carries.
              Owned: Registry Owns Meaning (ADR-0119); the
              identifier grade of every contracted object is
              owned by its semantic ADR (ADR-0140 D-3/D-4,
              IR-1/IR-2). Per-class identifier semantics are
              RATIFIED.

Locator     — where.
              Owned: ADR-0143 D-4 fixes the locator
              discipline for mesh discovery surfaces —
              holds where, never who/what/authority,
              confers nothing, fail-closed. Locator
              discipline for MESH DISCOVERY is RATIFIED;
              locator discipline for REGISTRY OBJECT
              ADDRESSING is not.

Discovery Expression — how consumers search.
              Owned: discovery is candidate knowledge
              construction, monotonic narrowing, fail-closed
              (ADR-0126); traversal cost is budget-governed
              (ADR-0144, F9-FC10 resolved). Discovery
              doctrine is RATIFIED.
```

```text
Core finding:

The examples the request cites — persona://planner,
chorais://persona/planner, lattice://a/x/perspective/finance,
lattice://a/*/perspective/finance — each conflate
different subsets of the three concepts.

The platform's instability is not that the concepts
are unowned; it is that the BOUNDARY between the
owned concepts is unowned for registry addressing.

Whoever resolves "what is persona://planner?" must
decide, for one expression, which ratified seam
applies — and no record currently owns that
decision.
```

---

# RIA-01 — Identifier vs Query

What `persona://planner` may represent, and implications:

```text
A unique identifier
  Implies: exactly-one-object semantics, matching the
  IR-1 posture (exactly one canonical identifier per
  contracted object). Stable, but then the expression
  must be globally unambiguous — which immediately
  raises the cross-family collision question (RIA-02)
  and the scoping question (RIA-05).

A query alias
  Implies: the expression names a resolution process
  whose outcome may vary by context — in tension with
  Registry Owns Meaning honesty (the same expression
  would carry different meaning depending on who
  resolves it) and with cross-family reference
  integrity (a reference minted under one alias
  policy may not survive another node's policy).

A shorthand locator
  Implies: the expression is a where-form — in tension
  with the locator discipline if it also carries
  who/what (persona is a taxonomy claim).

A discovery expression
  Implies: the expression narrows candidates — the
  ADR-0126 posture — but discovery confers nothing,
  so a discovery expression cannot be load-bearing
  as a stored reference (IR-3/IR-4 references must
  resolve deterministically).
```

```text
Assessment:

persona://planner is most honestly described as an
UNRATIFIED COMPOSITE: it reads as an identifier,
behaves as a shorthand, and would be consumed by
some consumers as a discovery expression.

Whether the platform should bless the composite,
split it, or layer it is precisely the unowned
decision. Implications only; no standard selected.
```

---

# RIA-02 — Taxonomy Ownership

Whether registry taxonomies belong to specific families:

```text
Persona    → Chorais
Perspective → Lattice
Lens       → Lattice
Interpolator → Chorais
```

```text
Alignment with ratified doctrine:

Registry Owns Meaning (ADR-0119) plus "one canonical
entry per meaning" points strongly toward
SINGLE-OWNERSHIP per taxonomy: a taxonomy is registry
meaning, and meaning has exactly one owning entry.

The registry categories exposed in the ED-29 candidate
topology are family-declared scope — each family
declares the categories it holds.

Implications of multiple families implementing the
same taxonomy:

  - category collision: two families each holding
    "Perspective" makes every cross-family reference
    to "a Perspective" ambiguous at the reference-typing
    seam (IR-4 types references by the target class's
    contract — with two candidate contracts, typing
    becomes family-relative);

  - silent duplication: two entries for one meaning
    violates the one-canonical-entry-per-meaning
    posture unless the families' meanings genuinely
    differ — which is an authority determination,
    not a federation default;

  - a shared-taxonomy venue: if the ecosystem ever
    needs a taxonomy implemented across families, that
    is an explicit authority act creating an owned
    shared registry surface — not something identity
    semantics can grant by convenience.

Assessment: taxonomy ownership is single-ownership by
default under ratified doctrine; multi-family taxonomies
are possible only by explicit authority. This is a
bounded, well-shaped question — implications recorded,
nothing selected.
```

---

# RIA-03 — Addressability Hierarchy

Implications of ownership-aware hierarchical addresses:

```text
chorais://persona/planner
lattice://a/perspective/finance
lattice://a/x/perspective/finance
```

```text
What hierarchy levels imply:

  family segment     — which Registry Family owns the
                       referent (ownership honesty; aligns
                       with Registry Owns Meaning by
                       making the owner visible in the
                       address)

  domain segment     — which ownership domain within the
                       family (Lattice A)

  sub-domain segment — nested ownership or runtime
                       boundary (sub-Lattice X)

  taxonomy segment   — the category within the owner's
                       declared scope

  local segment      — the owner's local entry name

Ownership implications:

  - the address states ownership, which is honest —
    but it also ENTRENCHES ownership structure into
    identity: every ownership reorganisation becomes
    an identity migration (RIA-10);

  - each additional segment is an addressability
    decision that propagates into every locator,
    exchange record and cross reference (the W-1
    commitment recorded in the nested-lattice
    analysis).

Address stability implications:

  - the deeper the ownership nesting expressed in the
    address, the more reorganisations break addresses;

  - the shallowest stable form (family + taxonomy +
    local name) survives sub-Lattice reorganisation;
    the deepest form does not. This gradient is an
    architectural fact worth recording, whichever
    standard is eventually chosen.
```

---

# RIA-04 — Nested Ownership Domains

Interaction of addressability with nested lattices, sub-lattices,
ownership domains and runtime boundaries:

```text
Continuity with recorded analysis:

The nested-lattice analysis (W-1, W-2) already
recorded the two governing facts:

  - address depth must reflect genuine ownership
    structure, never organisational or locality
    convenience; and

  - cross-level references (an X-owned record
    referencing an A-owned record) have no recorded
    semantics — version pinning across levels,
    resolution when a referenced level reorganises.

Identity-specific addition:

  - runtime boundaries must NOT appear in
    identifiers. A sub-Lattice that is a runtime
    boundary (the nested-lattice analysis Reading 1)
    is a where-fact; baking it into identity would
    make identity track deployment topology,
    contradicting PSU-001's deployment-independence
    position and the locator discipline's separation
    of what from where.

  - ownership domains MAY appear in identifiers
    (Reading 2), at the recorded addressability
    cost.

Assessment: the addressability/ownership interaction
is a real, bounded design space already half-shaped by
recorded analysis; it belongs with the identity
concern, not with federation.
```

---

# RIA-05 — Canonical Addressing

Three candidate postures, implications only:

```text
Always contain ownership:

  + ownership-honest (Registry Owns Meaning visible
    in every address)
  + deterministic cross-family references
  - entrenches family/domain names into identity
    (RIA-10 migration exposure)
  - deepest addresses; most churn on reorganisation

Optionally contain ownership:

  + ergonomic locally; matches the recorded
    intra-instance precedent (chord namespace
    grammar with reservation; registration namespace
    default "workspace"; contextual fallback inside
    the single resolver path)
  - context-dependent resolution: the same
    expression carries different meaning by
    resolution context — in tension with Registry
    Owns Meaning honesty and with cross-family
    reference integrity (RIA-06, RIA-09)
  - requires an unowned precedence/policy layer to
    define what "unprefixed" means mesh-wide

Resolve ownership through discovery:

  + aligns with the locator discipline — registry
    surfaces hold where, identifiers stay
    family-agnostic, discovery resolves ownership
  + most stable under reorganisation
  - every resolution becomes a lookup (cost, and
    traversal-budget exposure per ADR-0144)
  - unqualified identifiers colliding across
    families push ambiguity into discovery — and
    discovery confers nothing, so ambiguous
    candidates must fail closed rather than
    silently resolve

Assessment: the three postures map cleanly onto the
three ratified seams (identifier / context machinery /
locator). That mapping is itself evidence that the
space is bounded and ratifiable. No posture selected.
```

---

# RIA-06 — Cross-Family References

Implications of references spanning Registry Families:

```text
Persona references Perspective
Perspective references Persona
Lens references Collection
```

```text
What is already ratified:

  IR-3/IR-4: references never embeddings; every
  cross reference typed by the target class's
  contract. Within the ratified corpus — where
  classes and their owning ADRs are known — this
  is complete.

What is unowned:

  - cross-FAMILY typing: IR-4 typing assumes one
    contract per target class. Across families,
    "the target class's contract" is
    family-relative (RIA-02) unless taxonomy
    ownership is single-valued;

  - cross-family integrity: IR-5's referential
    existence check assumes the target is
    reachable and resolvable. Across families,
    existence checks acquire availability,
    reachability and trust-adjacent semantics —
    each of which has an owning doctrine (ADR-0143
    D-4, ADR-0134) that the reference semantics
    must consume, never redefine;

  - cross-family version pinning: whether a
    reference binds to a version, a family, or a
    canonical entry — unrecorded;

  - authority characteristics: an intra-family
    reference and a cross-family reference cross
    different governance boundaries. Whether
    identity semantics make that visible (typed
    reference classes) or hide it (uniform
    references) is an unowned decision with
    governance implications.

Assessment: identity semantics DO become different
when ownership spans families — not in the identifier
itself, but in typing, integrity, and authority
visibility of references. This is genuinely new
concern space; no preserved concern owns it.
```

---

# RIA-07 — Wildcards And Discovery

```text
lattice://a/*/perspective/finance
```

```text
Assessment:

A wildcard form cannot be an address in the IR-1
sense: it does not identify exactly one object, and
IR-1/IR-4 require stored references to resolve
deterministically.

It is a discovery expression: candidate construction
over a scope, exactly the ADR-0126 posture
(candidate knowledge construction, monotonic
narrowing). Its cost is traversal, which is already
budget-governed by ratified doctrine (ADR-0144;
degrade-or-suspend, never silent truncation).

The useful boundary the request asks about:

  the presence of a wildcard (or any
  non-identifying segment) marks the expression
  as DISCOVERY, not ADDRESSABILITY. That boundary
  is clean, matches ratified doctrine on both
  sides, and needs no new doctrine — it needs
  ratification and enforcement discipline.

Implication: a grammar boundary between
identifying forms and discovering forms is
load-bearing (references must never be accepted
where discovery expressions were intended — an
IR-4-grade structural check). Whether that
boundary is syntactic or semantic is unowned.
```

---

# RIA-08 — Resolution Responsibility

Where identity resolution belongs — implications per candidate:

```text
Federated Registry
  - matches the locator discipline (holds where);
    but identity resolution is who/what — the
    federated registry resolving identity would
    concentrate who/what outside the owning
    family, drifting against Registry Owns
    Meaning unless it resolves only to the owning
    family (a locator act).

Registry Family
  - matches Registry Owns Meaning and IR-2
    (identifier semantics owned by the meaning
    owner). Identity resolution terminating at
    the owning family is the posture most
    consistent with ratified doctrine.

Registry Entrypoint
  - the entrypoint role (per the topology-node
    analysis) is the family's local resolution
    surface — a realisation detail; resolution
    RESPONSIBILITY is the family's regardless of
    the entrypoint implementation.

Discovery Layer
  - discovery narrows candidates (ADR-0126); it
    does not resolve identity deterministically;
    discovery confers nothing. Discovery cannot
    own resolution without violating its own
    ratified doctrine.

Candidate Selection
  - a downstream consumption act; even further
    from resolution than discovery.

Assessment: ratified doctrine already points to a
layered answer — identity resolution belongs to the
owner; location resolution to locators; candidate
narrowing to discovery. The unowned question is the
FORMAL BOUNDARY and hand-off between those layers
for registry addressing — not the location of
resolution itself.
```

---

# RIA-09 — Local vs Mesh Resolution

```text
persona://planner resolving locally / mesh-wide /
federated / contextually, without ownership prefixes.
```

```text
Recorded precedent:

Intra-instance contextual resolution already exists
on evidence — namespace reservation, registration
namespace defaults, and documented fallback inside
the single resolver path when the hub does not
carry the requested actor (ECOS-C-1-B C4).

Implications of extending contextual resolution
mesh-wide or federated:

  - the same expression resolves differently at
    different nodes — a reference minted locally
    may silently bind to a different object
    elsewhere, breaking cross-family reference
    integrity (RIA-06) and Registry Owns Meaning
    honesty (the meaning becomes context-relative);

  - the fail-closed doctrine (ADR-0126, ADR-0143
    D-4) suggests unqualified identifiers should
    fail closed when context cannot disambiguate
    — rather than silently resolve contextually.
    Whether the platform wants that strictness is
    an unowned policy decision;

  - contextual resolution and canonical addressing
    (RIA-05) are the same question seen from the
    consumer side; the concern should treat them
    as one decision surface.

Assessment: contextual resolution is viable
INTRA-instance (recorded, bounded, governed by
precedence machinery that exists); mesh-wide or
federated contextual resolution is where the
integrity hazards concentrate. Implications only.
```

---

# RIA-10 — Addressability Stability

Long-term implications of reorganisation, renaming and nesting
changes:

```text
Continuity with recorded analysis (T-4, W-1):

  - every ownership segment in an address is an
    identity migration exposure; family renaming,
    sub-Lattice reorganisation and nested ownership
    changes compound segment by segment;

  - the mitigation DIRECTION consistent with
    ratified doctrine is identity/location
    decoupling: identifiers own meaning-stable
    naming; locators carry where; reorganisation
    touches locators, not identity (the ADR-0143
    D-4 shape). Whether the platform adopts that
    direction is an unowned decision — recorded
    here as an implication, not a selection.

New identity-specific implication:

  - references embed addresses. Address churn is
    therefore reference churn (IR-3/IR-4): every
    stored reference to a reorganised object must
    be migrated or re-resolved. IR-6 (canonical
    records win) bounds the damage intra-family,
    but cross-family reference churn has no
    recorded repair doctrine — a genuine gap the
    identity concern should own.
```

---

# Required Deliverables

## Concern Summary

```text
Registry identity, addressability and resolution
semantics: the boundary between identifier, locator
and discovery expression for registry addressing;
ownership-aware addressability and its stability
cost; cross-family reference semantics (typing,
integrity, version pinning, authority visibility);
cross-family taxonomy ownership; the resolution
responsibility boundary across federation layers;
the scope of contextual resolution; and reference
churn under ownership reorganisation.

Per-class identifier semantics are already owned
(semantic ADRs, ADR-0140 D-3/D-4) and are NOT part
of this concern. Locator discipline for mesh
discovery is already owned (ADR-0143 D-4) and is
NOT part of this concern. Discovery semantics are
already owned (ADR-0126) and are NOT part of this
concern.

The concern is the BOUNDARY and the CROSS-FAMILY
and CROSS-LEVEL residue between the owned seams.
```

## Concern Classification

```text
A DISTINCT FUTURE CONCERN.
```

## Relationship To ED-29

```text
Sibling, not subset. Neither contains the other.

ED-29's Explicit Non-Scope states that Identifier
Formats, URI Schemes, Addressability Rules and
Canonical References "belong to separate future
work" — this concern IS that separate future work.

They intersect at two points:

  FFM-03 (Family Advertisement): advertisement
  expressions are discovery-shaped and consume
  identifier/locator semantics.

  FFM-04 (Federated Registry Responsibilities):
  "Location" in the federated registry's owned
  set is a locator-semantics question.

ED-29 cannot be fully resolved without identity
semantics; identity semantics do not need ED-29.
Identity/addressability is the LOWER LAYER.
```

## Relationship To F10-OQ1

```text
Adjacent, not overlapping. F10-OQ1 owns the
RegistryHub VENUE question (Chorais capability vs
shared ecosystem capability). The identity concern
CONSUMES its outcome (which venue holds which
registries) but owns none of it. Registration of
the identity concern must not pre-empt or
re-scope F10-OQ1.
```

## Relationship To F10-FC8

```text
Adjacent. F10-FC8 owns the bootstrap registry
dependency. Identity bootstrapping (the first
identifiers issued before any registry exists;
bootstrap identity anchoring) touches its
territory but is a distinct semantic question.
Consume F10-FC8's outcome; do not absorb it.
```

## Relationship To F11-FC12

```text
Adjacent consumer. F11-FC12 owns registry
synchronisation, federation, exchange and
cross-lattice registry governance. Exchange
records will carry cross-family references —
F11-FC12's eventual work CONSUMES the reference
semantics this concern would define. Order of
resolution matters: reference semantics before
exchange semantics.
```

## Ownership Assessment

```text
OWNED — not part of the new concern:

  per-class identifier grades and semantics
    (semantic ADRs; ADR-0140 D-3, IR-1, IR-2)

  meaning of registry entries; one canonical
    entry per meaning (ADR-0119)

  locator discipline for mesh discovery
    (ADR-0143 D-4)

  discovery semantics (ADR-0126); traversal
    budgets (ADR-0144)

  references never embeddings; typed references;
    canonical records win; serialisation never
    mints identity (ADR-0140 IR-3, IR-4, IR-6,
    IR-7)

UNOWNED — the residue this concern would own:

  the identifier/locator/discovery-expression
    boundary for registry addressing

  ownership-aware addressability and its
    stability policy

  cross-family reference semantics (typing,
    integrity, version pinning, authority
    visibility)

  cross-family taxonomy ownership postures

  the resolution responsibility boundary across
    federation layers

  contextual-resolution scope beyond a single
    instance

  reference churn and repair doctrine under
    ownership reorganisation
```

## Addressability Assessment

```text
Summarised from RIA-03/04/05/10:

Ownership-aware hierarchical addresses are
doctrine-aligned (they make Registry Owns Meaning
visible) but entrench ownership structure into
identity with compounding migration cost. Depth
should reflect genuine ownership only; runtime
boundaries and locality must stay out of identity.
The identity/location decoupling direction is the
ratified-doctrine-consistent stability posture,
unselected. Contextual resolution is viable
intra-instance and hazardous mesh-wide.
```

## Discovery Assessment

```text
Summarised from RIA-01/07:

Wildcard and non-identifying forms are discovery
expressions — candidate construction under ADR-0126,
traversal-budget-governed under ADR-0144 — never
addresses, and never load-bearing as stored
references (IR-3/IR-4). The identifying-vs-
discovering grammar boundary is clean against
ratified doctrine on both sides; its enforcement
discipline is unowned and load-bearing.
```

## Resolution Assessment

```text
Summarised from RIA-08/09:

Ratified doctrine already points to a layered
resolution model — identity resolution to the
owner, location resolution to locators, candidate
narrowing to discovery, fail-closed throughout.
The unowned residue is the formal boundary and
hand-off between layers for registry addressing,
and the scope of contextual resolution beyond a
single instance.
```

---

# Key Question

```text
Has the platform reached a point where Registry
Federation and Registry Identity & Addressability
are separate architectural concern spaces?
```

```text
YES — and the platform has already said so itself.

ED-29's Explicit Non-Scope carves identity,
addressability and canonical references out of the
federation concern as "separate future work". That
is a recorded separation, made by the same process
that registered ED-29.

They are separate spaces with a defined interface:

  federation consumes identity semantics at
  FFM-03/FFM-04 and through every cross-family
  exchange;

  identity semantics do not consume federation.

They are NOT merely different views of one concern:
federation is about how independently owned
registry surfaces connect; identity is about what
names refer to and how references bind. The first
is topology-shaped; the second is meaning-shaped.
```

---

# Verdict

```text
A DISTINCT FUTURE CONCERN
```

## Justification

```text
1. Not already covered. No preserved concern owns
   identity/addressability/resolution semantics.
   F10-OQ1 and F10-FC8 own venue and bootstrap,
   not semantics. F11-FC12 owns sync/federation/
   exchange, not reference semantics. ADR-0140 owns
   per-class identifier grades and explicitly
   excludes resolution semantics (IR-2). The residue
   is genuinely unowned.

2. Not a subset of ED-29. ED-29's own Explicit
   Non-Scope declares the separation; the two
   concerns are siblings with a defined interface,
   identity being the lower layer.

3. Distinct rather than significant. The space is
   strongly bounded by ratified doctrine at every
   seam (IR discipline, locator discipline, Registry
   Owns Meaning, discovery doctrine, traversal
   budgets), the residue is well-shaped, and ED-29
   already anticipated it. No ratified record is
   strained and no doctrine requires amendment.
   That places it at "distinct future concern" —
   not "significant" — by the same calibration used
   in the registry-families analysis.

   Priority observation (non-binding): the concern
   is foundational. ED-29's FFM-03/FFM-04, any
   future exchange work under F11-FC12, and
   platform implementation record identity (PSU-001)
   all consume it. The Authority may reasonably
   consider resolving it BEFORE or alongside ED-29's
   federation questions — identity semantics before
   exchange semantics — without this analysis
   creating any obligation.
```

## Recommended Shape Of The Future Concern

Advisory only:

```text
A single future concern scoped to the unowned
residue (the concept boundary, ownership-aware
addressability, cross-family references and
taxonomy ownership, resolution responsibility
boundary, contextual-resolution scope, reference
churn), explicitly consuming:

  ADR-0140 IR discipline (never amended)
  ADR-0143 D-4 locator discipline (never amended)
  ADR-0119 Registry Owns Meaning (never amended)
  ADR-0126 discovery doctrine (never amended)
  ADR-0144 traversal budgets (never amended)

and explicitly supplementing — never absorbing —
ED-29, F10-OQ1, F10-FC8 and F11-FC12.
```

---

# Constraints Confirmation

```text
Created no ADR.
Created no authority.
Chose no URI standards.
Chose no identifier formats.
Chose no addressing schemes.
Chose no technology.
Registered no concern.
Dispositioned no preserved concern.
Modified no doctrine.
```

The registration decision remains the Authority's.
# Pre-Future Concern Analysis — Follow-On

## RegistryHub As Topology Node
### vs
## RegistryHub As Registry Implementation

---

# Status

```text
Pre-Registration Analysis — Follow-On

Follows: registry-families-pre-concern-analysis-2026-11.md

NOT a Future Concern Registration
NOT an ADR
NOT an Authority Act
NOT an implementation or technology selection
NOT an architecture change proposal
```

Subject: whether RegistryHub belongs in the federation hierarchy as a
visible topology node, or whether it is the implementation realising
an ownership domain's registry role and should be hidden from the
topology.

The registration decision remains the Authority's.

---

# The Structural Asymmetry

The illustrative topology that prompted this analysis:

```text
Federated Registry

├─ Chorais
│   └─ RegistryHub
│       ├─ Personas
│       ├─ Providers
│       └─ Interpolators
│
├─ Lattice
│   ├─ Lattice A
│   │   └─ RegistryHub
│   │       ├─ Perspectives
│   │       ├─ Lenses
│   │       └─ Collections
```

The asymmetry is itself evidence:

```text
Chorais shows ONE RegistryHub per family.
Lattice shows ONE RegistryHub per Lattice instance.

If RegistryHub were a topology entity — a peer of
ownership domains and runtime boundaries — it would
occupy a consistent position in the hierarchy.

It does not. It sits wherever an implementation
happens to sit: once per runtime boundary in Lattice,
and (in the illustration) once per family in Chorais.

A construct whose position in a hierarchy varies with
the shape of the system realising it is behaving like
an implementation detail, not a topology node.
```

---

# Required Analysis 1 — Topology Comparison

## Topology A — RegistryHub As Visible Node

```text
Properties:

  The federation hierarchy exposes the component
  used to realise each domain's registry.

  Registry categories appear as children of
  RegistryHub rather than of the ownership domain.

  The hierarchy conflates three different kinds of
  thing: ownership domain (Chorais), runtime boundary
  (Lattice A), and implementation component
  (RegistryHub).
```

Consequences:

```text
  Consumers of the topology picture must understand
  RegistryHub to navigate it.

  A change of registry implementation inside any
  domain rewrites the topology.

  The topology inherits RegistryHub's internal
  complexity by reference.
```

## Topology B — RegistryHub As Hidden Implementation

```text
Properties:

  The federation hierarchy exposes ownership
  domains and registry categories only.

  RegistryHub exists as the realisation of each
  domain's registry role, documented in
  implementation material rather than in the
  federation topology.

  The hierarchy contains one kind of thing at each
  level: federation (discovery), ownership domains
  (meaning and authority), runtime boundaries where
  they differ from the domain, and categories
  (declared scope).
```

Consequences:

```text
  Topology stability: implementations can be
  replaced, refactored, or duplicated without
  touching the federation picture.

  Honesty: the topology says who owns what and
  where boundaries run — nothing more.

  Implementation freedom: a domain could realise
  its registry role with RegistryHub, with a
  simpler substrate, or with a family of registries
  without a hub at all, and the federation topology
  would be unchanged.
```

---

# Required Analysis 2 — Architectural Or Implementation?

The programme record already answers this, on evidence.

## ECOS-C evidence

The registry-family census records `RuntimeRegistryHub` as:

```text
"Unified runtime registry facade.
 Holds one registry per category.
 Immutable after construction."

Core 9 categories: providers, memory, safety,
personas, clusters, pipes, pipe_chains, workspace,
scenas; optional ingress, governors; extensible via
extra_registries.
```

The resolution-convergence assessment (RC-5) classified
RegistryHub as a **composite responsibility surface**:

```text
Category-registry composition

Resolution-enforcement pipeline host

X.9 enforcement choke point

Termination/unwrap surface

Convergence target
```

and explicitly declined to classify it as:

```text
A registry-of-registries

A discovery surface

The authority
```

The intra-instance precedence layering recorded by the census —

```text
runtime_hub > workspace_overlay > scena_overlay >
plugin_override > loader_discovery > stdlib_default
```

— is resolution *mechanics*. It is exactly the kind of
detail the ADR-0142/ADR-0143 invariant/mechanics split
would place on the mechanics side.

## The distinction that matters

```text
The ENTRYPOINT ROLE is architectural.

  "A definitive local registry entrypoint for a
   singular Chorais instance" (ECOS O3) is a role
   consumers depend on: one addressable place to
   resolve a domain's registry entries, with
   governed resolution semantics.

The HUB COMPONENT is implementation.

  RegistryHub — the facade class, its category
  composition, its evaluator pipeline, its
  precedence layers, its coercion machinery — is
  one realisation of that role, evidenced within
  a single Chorais codebase.
```

```text
Conclusion:

RegistryHub is an implementation pattern realising
an architectural role.

The role may appear in architecture and topology.
The component should not appear in the federation
hierarchy.
```

This also resolves the naming trap: "RegistryHub" names the
component. The topology, if it represents anything here, should
name the role — a registry entrypoint of the domain — or simply
expose the domain's categories directly, which makes the role
implicit.

---

# Required Analysis 3 — Governance Implications

```text
G-1  Registry-Becoming-Authority exposure.

     A RegistryHub that appears as a federation
     topology node is visually positioned as a
     peer of ownership domains. Constructs placed
     at topology level acquire governance weight:
     they look like things that can own, decide,
     and govern.

     The recorded anti-pattern set (commissions and
     ratified corpus) repeatedly flags
     Registry-Becoming-Authority. Hiding the hub
     behind the ownership domain structurally
     forecloses that drift: authority remains
     visibly with the domain, not with the
     mechanism.

G-2  Governance truthfulness.

     Under Topology B, governance questions route
     to the owner of the registry — the family's
     system. Under Topology A, the picture invites
     governance questions to route to the hub,
     which ECOS-C established is not the authority
     and was never classified as such.

G-3  Precedence-layer leakage.

     If RegistryHub appears in the topology, the
     natural next question is "which RegistryHub
     wins?" — pulling the intra-instance precedence
     layer model into the federation discussion.
     That model is per-instance resolution
     mechanics; its leakage into federation
     topology would manufacture a cross-system
     precedence question that no ratified doctrine
     poses.

G-4  Topology churn.

     Implementation components change far more
     often than ownership. Placing a component in
     the hierarchy makes every implementation
     refactor a topology event, and topology
     artefacts are consumed by governance and
     authority processes.
```

---

# Required Analysis 4 — Locality And Ownership Implications

```text
O-1  Ownership.

     Registry categories are family-owned meaning.
     Under ADR-0140 D-6 (Registry Owns Meaning,
     absolute), the meaningful association is
     category-to-owner. Topology A inserts an
     intermediary between owner and meaning; the
     association remains true but is visually
     mediated by a mechanism.

O-2  Locality.

     RegistryHub is a local, per-runtime construct
     — "definitive local registry entrypoint for a
     singular chorais instance". Locality of a
     registry is a placement-evaluation fact
     (ADR-0144 D-3: physical, network, knowledge,
     service locality), not a hierarchy position.

     If locality matters to a consumer, it is
     resolved through discovery and placement
     evaluation — the locator holds where
     (ADR-0143 D-4) — not read off a topology
     diagram that names the implementation.

O-3  Asymmetry explained.

     The Chorais/Lattice asymmetry (one hub per
     family vs one hub per instance) is a
     statement about how each system's runtime is
     shaped — i.e. about runtime boundaries and
     implementation — not about the federation.
     A topology that hides RegistryHub absorbs the
     asymmetry naturally: Chorais's domain exposes
     its categories; each Lattice instance exposes
     its categories. No hierarchy distortion
     is required.

O-4  What the topology loses by hiding the hub:
     nothing that the federation needs. What the
     topology keeps: ownership, scope, and
     boundary truth.
```

---

# Required Analysis 5 — What Topology Nodes Should Represent

```text
Should topology nodes represent:

Ownership ............. YES.
  Ownership domains are the federation's primary
  citizens. Registry Families, if they become
  first-class, are ownership constructs.

Location .............. ONLY AS LOCATOR.
  Where a registry lives is discoverable via the
  locator discipline (ADR-0143 D-4: holds where,
  never who/what/authority). Topology may name
  runtime boundaries whose identity carries
  location meaning (e.g. "Lattice A"); it should
  not encode placement policy or locality
  evaluation into the hierarchy.

Runtime boundaries .... YES.
  Where a runtime boundary differs from the
  ownership domain (Lattice A within Lattice),
  the boundary is topology-worthy: it is where
  resolution, lifecycle, and availability
  actually happen, and it is a stable
  architectural fact, not a mechanism choice.

Implementation types .. NO.
  Which facade, substrate, or registry
  implementation realises a domain's registry is
  realisation. It belongs to implementation
  material. Placing it in the hierarchy leaks
  mechanics into architecture and creates
  topology churn (G-4).
```

```text
Rule of thumb:

A node belongs in the federation topology if it
would still exist after any reasonable change of
implementation.

RegistryHub fails that test; the entrypoint ROLE
passes it. Ownership domains, runtime boundaries,
and registry categories pass it.
```

---

# Required Analysis 6 — Revised Diagrams

## Revised Federation Topology (Topology B — hub hidden)

```mermaid
flowchart TD
    FED[Federated Registry]
    subgraph CHOR[Chorais Ownership Domain]
        P1[Personas]
        PR1[Providers]
        IN1[Interpolators]
    end
    subgraph LAT[Lattice Ownership Domain]
        subgraph LATA[Lattice A Runtime Boundary]
            PE[Perspectives]
            LE[Lenses]
            CO[Collections]
        end
    end
    FED --> CHOR
    FED --> LAT
```

Note: Chorais's categories hang directly from its domain. If
Chorais were ever split into multiple runtime boundaries the way
Lattice is, the same sub-boundary pattern applies — the topology
pattern is uniform, and the asymmetry in the original illustration
dissolves.

## Implementation View (separate material — not federation topology)

```mermaid
flowchart TD
    subgraph IMPL[Implementation View - per Runtime Boundary]
        ROLE[Domain Registry Entrypoint Role]
        HUB[RegistryHub]
        CAT[Category Registries]
        RES[Resolution Pipeline]
        ROLE -.realised today by.-> HUB
        HUB --> CAT
        HUB --> RES
    end
    DOM[Ownership Domain]
    DOM -.carries role.-> ROLE
```

```text
Reading:

The ownership domain CARRIES an entrypoint role.
The role is REALISED TODAY BY RegistryHub.
RegistryHub composes category registries and a
resolution pipeline.

The dashed relationships are implementation
substitution points. Swapping the realisation
changes nothing in the federation topology.
```

## Contrast — Original Topology A (for the record)

```mermaid
flowchart TD
    FED[Federated Registry]
    FED --> CH[Chorais]
    CH --> HUBC[RegistryHub]
    HUBC --> P1[Personas]
    HUBC --> PR1[Providers]
    HUBC --> IN1[Interpolators]
    FED --> LAT[Lattice]
    LAT --> LA[Lattice A]
    LA --> HUBL[RegistryHub]
    HUBL --> PE[Perspectives]
    HUBL --> LE[Lenses]
    HUBL --> CO[Collections]
```

---

# Required Analysis 7 — Alignment With The Ratified Corpus

## ADR-0140 — Canonical Lattice Object Schema

```text
ALIGNED.

Registry Owns Meaning (D-6) is absolute. Topology B
exposes the owner-to-category association directly,
with no implementation intermediary. RegistryHub as
a hidden realisation preserves D-6's precedence: the
hub interprets nothing and owns nothing; it
facilitates resolution of entries whose meaning is
owned by the registry.

Topology A's owner-to-hub-to-category chain visually
mediates meaning through a mechanism — compatible in
substance, weaker in expression.
```

## ADR-0142 — Distributed Fabric Foundations

```text
ALIGNED.

Fabric advertisement doctrine concerns capabilities,
not registry implementations. RegistryHub appearing
in a federation hierarchy would risk advertising an
implementation as a fabric-level fact — an
advertisement-class distortion. Under Topology B,
families advertise scope (what categories they hold)
exactly as capability-advertisement-shaped concerns.

The invariant/mechanics split supports the same
conclusion: hub composition and precedence layering
are mechanics; ownership domains and categories are
invariant-shaped.

Identity issuance remains reserved (F10-OQ1/F10-FC8);
nothing here touches it.
```

## ADR-0143 — Node And Mesh Membership Model

```text
ALIGNED — and directly load-bearing.

ADR-0143 D-4 ratified locator-registry discipline:
the registry holds WHERE, never who/what/authority;
discovery confers nothing; fail-closed.

The federation hierarchy in Topology B is exactly
this shape: the Federated Registry locates
ownership domains and runtime boundaries (where);
the domains hold meaning and authority (who/what).
RegistryHub does not belong at locator level because
it is not a location and not an authority — it is
how a domain resolves entries locally.

Topology A promotes a local resolution mechanism to
locator-level visibility — a small drift against
D-4's holding discipline.
```

## ADR-0144 — Placement Policy Framework

```text
ALIGNED.

Registry locality is a placement-evaluation fact
under D-3's four locality dimensions; it is
consumed by placement policy, not expressed by
federation hierarchy naming. Hiding RegistryHub
keeps placement inputs clean: placement would
consume family/domain advertisement (capability
advertisement) and locality dimensions — not
implementation component names.

No placement boundary (Placement ≠ Authority /
Trust / Membership / Visibility / Governance) is
touched by either topology; Topology B simply
presents fewer opportunities for those boundaries
to erode.
```

## Anti-Pattern Screen

```text
Registry-Becoming-Authority:
  Topology A is the exposure; Topology B forecloses
  it structurally (G-1).

Contract Authority Duplication:
  Neither topology creates contract classes or
  authority. ADR-0140 remains sole contract
  authority.

Silent Concern Closure:
  This analysis closes nothing. F10-OQ1, F10-FC8,
  and the pre-concern analysis of the previous
  report remain exactly where they were.
```

---

# Key Question Verdict

```text
Should RegistryHub appear in the federation
hierarchy at all?

NO — not as a topology node.

RegistryHub is the implementation realising an
ownership domain's registry-entrypoint role.

Federation topologies should expose:

  ownership domains
  runtime boundaries
  registry categories

and hide the registry implementation used to
realise them.

The entrypoint ROLE remains architecturally
meaningful and may be described in architecture
material — as a role, never as the named
component.
```

## Justification Summary

```text
1. Evidence — ECOS-C RC-5 classifies RegistryHub as a
   composite implementation surface; the census records
   it as a facade with intra-instance precedence
   mechanics. It was explicitly not classified as
   registry-of-registries, discovery surface, or
   authority.

2. Structure — the Chorais/Lattice asymmetry shows the
   hub's hierarchy position varying with runtime shape,
   the behaviour of an implementation, not a topology
   entity.

3. Governance — a visible hub node invites
   authority drift and precedence-layer leakage into
   federation questions no doctrine poses.

4. Doctrine — Topology B aligns more tightly with
   ADR-0140 D-6, ADR-0142 advertisement discipline,
   ADR-0143 D-4 locator discipline, and ADR-0144
   placement-input cleanliness.

5. Stability — implementation churn stops being
   topology churn.
```

---

# Constraints Confirmation

This analysis has:

```text
Created no ADR.
Created no authority.
Selected no implementation.
Selected no technology.
Proposed no architecture change.
Registered no concern.
Dispositioned no preserved concern.
Modified no doctrine.
```

It refines the previous pre-concern analysis on one point: the
future-state federation topology should depict ownership domains
and registry categories directly, with RegistryHub recorded — as
it is in the programme evidence — as the implementation realising
each domain's registry role, documented separately from the
federation hierarchy.

The registration decision remains the Authority's.
