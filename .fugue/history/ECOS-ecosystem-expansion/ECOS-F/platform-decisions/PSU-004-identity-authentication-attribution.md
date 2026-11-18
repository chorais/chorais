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
