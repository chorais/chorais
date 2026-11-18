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
