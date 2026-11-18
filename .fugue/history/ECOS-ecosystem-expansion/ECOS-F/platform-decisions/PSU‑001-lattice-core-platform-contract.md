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
