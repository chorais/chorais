# ECOS-F Shared Understanding

## F:8 - Collection Model

### Version 1

**Status:** Discovery Draft

**Purpose:** Establish a shared conceptual understanding of Collections, Collection Membership, Collection Discovery, Collection Governance, Collection Lifecycle and how Collections provide navigational, organisational and governance-aware views over the Knowledge Fabric.

---

# 1. Scope

This interview focuses on:

```text
What a Collection is.

What a Collection is not.

What belongs to a Collection.

How Collection membership operates.

How Collections participate in governance.

How Collections participate in discovery.

How Collections relate to the Knowledge Fabric.

How Collections evolve over time.

How Collections interact with:

- Assertions
- Relationships
- Engrams
- Governance
- Discovery
- Understanding
```

The purpose of this document is not to define implementation.

The purpose is to establish a stable conceptual model for Collections within the Knowledge Fabric.

---

# 2. Foundational Principle

Assertions represent:

```text
Knowledge
```

Relationships represent:

```text
Meaning
```

Engrams represent:

```text
Understanding
```

Collections represent:

```text
Scope And Purpose
```

---

## Collection Principle

Collections do not own Knowledge.

Collections do not own Understanding.

Collections organise, expose and govern references to Knowledge and Understanding Artefacts.

---

## Conceptual Model

```text
Assertions
Relationships
Engrams

        ↓

Collection References

        ↓

Collections

        ↓

Discovery
Navigation
Governance
Understanding
```

---

# 3. Collection Definition

## F:8.1

A Collection is a first-class artefact representing a scoped and purpose-driven body of knowledge.

Collections provide:

```text
Organisation

Navigation

Discovery

Governance Context

Visibility Boundaries
```

over the Knowledge Fabric.

---

## Collection Is Not

A Collection is not:

```text
A Database

A Storage Partition

A Knowledge Store

A Physical Container
```

Collections are logical structures.

---

## Collection Purpose

Examples:

```text
Family

Travel

Architecture

Governance

Research

Photography
```

Each Collection exists to organise knowledge around a coherent purpose.

---

# 4. Collections As Reference Sets

Collections contain references rather than authoritative knowledge.

---

## Reference Types

Collections may contain references to:

```text
Assertions

Relationships

Engrams
```

---

## Knowledge Authority

The authoritative artefacts remain within the Knowledge Fabric.

Collections maintain references to those artefacts.

---

## Principle

```text
One Assertion

Many Collections

No Duplication
```

```text
One Engram

Many Collections

No Duplication
```

---

## F:8.2

Collections do not own or store Knowledge Artefacts.

Collections maintain references to Knowledge and Understanding Artefacts while preserving a single authoritative representation within the Knowledge Fabric.

---

# 5. Collection Membership

Artefacts may belong to one or more Collections.

---

## Multiple Membership

Collection membership is many-to-many.

Examples:

```text
Madrid Trip Assertion
```

may belong simultaneously to:

```text
Travel Collection

Family Collection

Photography Collection
```

without duplication.

---

## Membership Independence

Collection membership does not alter the underlying Knowledge Artefact.

Membership is an independent concern.

---

## F:8.3

Artefacts may belong to multiple Collections simultaneously.

Collection membership does not require duplication or replication of artefacts.

---

# 6. Collection Identity

Collections possess independent identity.

Collections exist independently of their members.

---

## Empty Collections

A Collection may exist before any artefacts are assigned to it.

Examples:

```text
Travel Collection

Research Collection

Architecture Collection
```

remain valid Collections even when empty.

---

## Creation Before Attribution

Collections must exist before artefacts may be attributed to them.

---

## Candidate Structure

```text
Collection
├─ System Id
├─ Name
├─ Purpose
├─ Scope
├─ Parent Collection
├─ Governance Policy
├─ Visibility Policy
├─ Behaviour Defaults
├─ Stewardship
├─ Membership Rules
├─ Lifecycle
└─ Metadata
```

---

## System Id

Internal immutable identifier.

Example:

```text
UUID
```

---

## Name

Human-readable identifier.

Examples:

```text
Family

Travel

Architecture
```

Names may participate in query and discovery operations.

---

## Purpose

The purpose for which the Collection exists.

---

## F:8.4

Collections are first-class artefacts possessing independent identity, purpose and lifecycle regardless of current membership.

---

# 7. Collection Defaults

Collections may provide default behaviours.

---

## Behaviour Defaults

Examples:

```text
Governance Defaults

Visibility Defaults

Audit Defaults

Lifecycle Defaults
```

---

## Default Application

Defaults apply when artefacts first enter a Collection.

Collection defaults do not automatically override existing artefact-specific behaviour.

---

## Principle

```text
Artefact Behaviour

overrides

Collection Defaults
```

where conflicts occur.

---

# 8. Collections As Knowledge Domains

Collections primarily represent:

```text
Scope

Purpose
```

rather than storage.

---

## Knowledge Domains

Examples:

```text
Family

Travel

Architecture

Governance
```

represent knowledge domains.

---

## Human Navigation Layer

Collections provide a human-friendly organisational structure over an underlying knowledge network.

---

## F:8.5

Collections provide hierarchical, purpose-driven and governance-aware views over the Knowledge Fabric without altering the underlying knowledge relationships.

---

# 9. Collection Visibility

Collections participate directly in visibility control.

---

## Visibility Filtering

Collection visibility affects what artefacts a user may discover and traverse.

---

## Visibility Behaviour

A user may only access artefacts visible through Collections to which they possess access.

---

## Relationship Visibility

Relationship traversal is constrained by Collection visibility.

Visible artefacts may expose visible relationships.

Non-visible Collections act as visibility boundaries.

---

## Principle

Collection visibility operates before Understanding, Discovery and Traversal.

---

## F:8.6

Collection visibility acts as a pre-understanding filter on the Knowledge Fabric and directly influences discoverability and traversability.

---

# 10. Collection Hierarchies

Collections may participate in hierarchy.

---

## Parent And Child Collections

Example:

```text
Architecture
    ├─ ADRs
    ├─ Governance
    └─ Providers
```

---

## Hierarchy Rule

Collections may possess:

```text
One Parent
```

and:

```text
Many Children
```

to maintain manageable hierarchy semantics.

---

## Aggregation

Queries against parent Collections may aggregate results from child Collections.

---

# 11. Collection Discovery

Collections are discoverable artefacts.

---

## Discovery Methods

Examples:

```text
Search

Discovery

Recommendation

Subscription

Navigation
```

---

## Discovery Governance

Collection discovery remains subject to governance and visibility constraints.

Users may only discover Collections they are permitted to discover.

---

## Principle

Collection Discovery is primarily a Registry concern rather than a Knowledge concern.

---

## F:8.7

Collections provide domain-oriented entry points into the Knowledge Fabric.

---

# 12. Collection Subscription

Collections may support subscription.

---

## Subscription Purpose

Subscription represents interest in a Collection.

Subscription is not membership.

---

## Candidate Subscribers

Examples:

```text
Users

Personas

Scenas

Understanding Services

Discovery Services

External Systems
```

---

## Subscription Events

Collection subscriptions may observe:

```text
Membership Changes

New Assertions

New Engrams

Lifecycle Changes

Governance Events
```

subject to visibility constraints.

---

## Principle

Subscribers consume Collection activity.

Subscribers do not automatically receive stewardship, membership or governance authority.

---

## F:8.8

Collection subscriptions represent interest in a Collection rather than membership of a Collection.

---

# 13. Collection Relationships

Collections may participate in relationship modelling.

---

## Examples

```text
Family Collection
    related_to
Travel Collection
```

```text
Architecture Collection
    depends_on
Governance Collection
```

---

## Synaptic Participation

Collection relationships may be discovered, maintained and traversed through Synaptic.

---

## F:8.9

Collections are first-class artefacts and may participate directly in relationship modelling.

---

# 14. Collection Lifecycle

Collection lifecycle is independent of artefact lifecycle.

---

## Candidate Lifecycle

```text
Draft

Active

Restricted

Archived

Retired
```

---

## Lifecycle Independence

Archiving a Collection does not automatically archive referenced artefacts.

Removing a Collection does not invalidate referenced artefacts.

---

## Principle

Collections and referenced artefacts evolve independently.

---

## F:8.10

Collection lifecycle and artefact lifecycle are separate concerns.

---

# 15. Collection Split

Collections may be partitioned.

---

## Example

```text
Travel
```

may become:

```text
Travel Europe

Travel Asia
```

---

## Split Behaviour

Splitting operates primarily upon membership references.

Knowledge artefacts remain unchanged.

---

## Collection Definition

Split operations may utilise:

```text
Purpose

Scope

Membership Rules

Classification Rules
```

to determine resulting memberships.

---

## F:8.11

Collection splitting operates upon membership references rather than underlying Knowledge Artefacts.

---

# 16. Collection Merge

Collections may be merged.

---

## Example

```text
Travel Europe

Travel Asia
```

may become:

```text
Travel
```

---

## Merge Behaviour

Membership references are combined.

Knowledge artefacts remain unchanged.

---

## Lineage Preservation

Collection lineage should be preserved where practical.

Examples:

```text
Merged From

Supersedes

Derived From
```

---

## F:8.12

Collection merging operates upon Collection membership rather than underlying Knowledge Artefacts.

Collection lineage should be preserved where practical.

---

# 17. Collection Population

Collections may be populated manually or automatically.

---

## Manual Membership

Examples:

```text
Add Assertion

Add Engram

Add Relationship
```

---

## Query-Derived Membership

Results from Knowledge Fabric queries may be added to Collections.

---

## Important Principle

Queries do not need to persist.

Membership references may persist independently of the query that produced them.

---

## F:8.13

Collection membership may be established manually or through query-derived result sets.

---

# 18. Current Collection Model

Current conceptual model:

```text
Assertions
Relationships
Engrams

        ↓

Membership References

        ↓

Collections

        ↓

Visibility

Discovery

Navigation

Governance

Understanding
```

---

# Findings Register

## F:8.1

Collections represent scoped and purpose-driven bodies of knowledge.

---

## F:8.2

Collections maintain references to Knowledge and Understanding artefacts rather than owning or duplicating them.

---

## F:8.3

Artefacts may belong to multiple Collections simultaneously without duplication.

---

## F:8.4

Collections are first-class artefacts possessing independent identity and lifecycle.

---

## F:8.5

Collections provide hierarchical, purpose-driven and governance-aware views over the Knowledge Fabric.

---

## F:8.6

Collection visibility acts as a pre-understanding filter on the Knowledge Fabric.

---

## F:8.7

Collections provide domain-oriented entry points into the Knowledge Fabric.

---

## F:8.8

Collection subscriptions represent interest in a Collection rather than membership of a Collection.

---

## F:8.9

Collections are first-class relationship participants within Synaptic.

---

## F:8.10

Collection lifecycle and artefact lifecycle are independent concerns.

---

## F:8.11

Collection splitting operates on memberships rather than Knowledge artefacts.

---

## F:8.12

Collection merging operates on memberships rather than Knowledge artefacts and should preserve lineage.

---

## F:8.13

Collection membership may be established manually or through query-derived result sets.

# Addendum A - Collection Data Model

## Status

Working Model

Not Final

---

# Collection

A Collection represents a scoped and purpose-driven body of knowledge.

Collections do not store Knowledge Artefacts directly.

Collections maintain references to Knowledge and Understanding Artefacts while providing:

```text
Organisation

Discovery

Navigation

Visibility

Governance Context
```

over the Knowledge Fabric.

---

## Candidate Structure

```text
Collection
├─ System Id
├─ Name
├─ Description
├─ Purpose
├─ Scope
├─ Parent Collection
├─ Governance Policy
├─ Visibility Policy
├─ Behaviour Defaults
├─ Stewardship
├─ Membership Rules
├─ Lifecycle
├─ Relationships
└─ Metadata
```

---

## System Id

Immutable internal identifier.

Example:

```text
UUID
```

Used for:

```text
Identity

Referencing

Persistence

Lineage
```

---

## Name

Human-readable Collection identifier.

Examples:

```text
Family

Travel

Architecture

Research
```

Names may participate in:

```text
Queries

Search

Discovery
```

---

## Description

Human-readable explanation of the Collection.

---

## Purpose

Explains why the Collection exists.

Examples:

```text
Family Information

Travel Knowledge

Architecture Decisions

Governance Records
```

---

## Scope

Defines the intended domain of the Collection.

Examples:

```text
Personal

Project

Organisation

Mesh
```

---

## Parent Collection

Optional parent Collection.

Collections may possess:

```text
One Parent

Many Children
```

to support hierarchical navigation.

---

## Governance Policy

The Governance Policy applied to the Collection.

Examples:

```text
Private

Shared

Governed

Regulated
```

---

## Visibility Policy

Defines Collection visibility behaviour.

Examples:

```text
Owner Only

Collection Members

Organisation

Mesh Wide

Public
```

---

## Behaviour Defaults

Default behaviour assigned to newly attributed artefacts.

Examples:

```text
Governed

Deterministic

Adaptive

Experiential
```

Behaviour defaults are applied at attribution time.

Artefact-level behaviour remains authoritative after assignment.

---

## Stewardship

Responsible maintenance authority.

Examples:

```text
Collection Owner

Collection Curator

Knowledge Steward
```

Stewardship and Governance are separate concerns.

---

## Membership Rules

Determines how Collection membership may be established.

Examples:

```text
Manual

Query Derived

Rule Derived

Hybrid
```

---

## Lifecycle

Current Collection lifecycle state.

Examples:

```text
Draft

Active

Restricted

Archived

Retired
```

---

## Relationships

Relationships to other Collections.

Examples:

```text
related_to

depends_on

contains

extends
```

---

## Metadata

Implementation-specific extension area.

Reserved for future growth.

---

# Collection Membership

Collection membership is independent from Collection definition.

---

## Candidate Structure

```text
Collection Membership
├─ Collection Id
├─ Artefact Id
├─ Artefact Type
├─ Membership Type
├─ Attribution Source
├─ Created By
├─ Created On
└─ Metadata
```

---

## Artefact Type

Examples:

```text
Assertion

Relationship

Engram
```

---

## Membership Type

Examples:

```text
Manual

Rule Derived

Query Derived

Imported
```

---

## Attribution Source

Explains how membership was established.

Examples:

```text
User

Understanding

Search Result

Governance Process

Import
```

---

## Principle

Membership references are authoritative.

Knowledge Artefacts remain authoritative within the Knowledge Fabric itself.

---

# Open Questions Register

## F8-OQ1 - Collection Default Resolution

When an artefact belongs to multiple Collections:

```text
Collection A

Collection B

Collection C
```

how should conflicting defaults be resolved?

Current Position:

```text
Artefact Behaviour
        overrides
Collection Defaults
```

Further resolution remains open.

---

## F8-OQ2 - Collection Recommendation Model

Collections are discoverable artefacts.

The mechanisms for:

```text
Recommendation

Ranking

Suggestion

Popularity
```

remain undefined.

---

## F8-OQ3 - Subscription Semantics

Subscription has been established as:

```text
Interest Registration
```

The full eventing model for subscriptions remains undefined.

Examples:

```text
Notifications

Triggers

Understanding Activation

Persona Updates
```

---

## F8-OQ4 - Collection Relationship Vocabulary

Collections may participate in Relationships.

The standard relationship vocabulary for Collections remains unresolved.

Examples:

```text
contains

related_to

depends_on

extends
```

---

## F8-OQ5 - Collection Hierarchy Constraints

Current preference:

```text
One Parent

Many Children
```

Alternative hierarchy models remain unexplored.

---

# Decisions Register

## F8-D1

Collections are first-class artefacts.

Accepted.

---

## F8-D2

Collections represent Scope and Purpose rather than storage.

Accepted.

---

## F8-D3

Collections maintain references rather than authoritative Knowledge Artefacts.

Accepted.

---

## F8-D4

Artefacts may belong to multiple Collections simultaneously.

Accepted.

---

## F8-D5

Collections may contain Assertions, Relationships and Engrams through membership references.

Accepted.

---

## F8-D6

Collections provide hierarchical and navigational views over the Knowledge Fabric.

Accepted.

---

## F8-D7

Collection visibility acts as a pre-understanding filter during discovery and traversal.

Accepted.

---

## F8-D8

Collection lifecycle is independent from the lifecycle of referenced artefacts.

Accepted.

---

## F8-D9

Collection discovery is primarily a Registry concern.

Accepted.

---

## F8-D10

Subscription represents interest rather than membership.

Accepted.

---

# Future Concerns Register

## F8-FC1

Multiple Lattice Support

The current model assumes:

```text
One Logical Lattice
```

Future support for:

```text
Multiple Lattices

Cross-Lattice Collections

Federated Collections
```

requires further investigation.

---

## F8-FC2

Collection Recommendation Services

Automated recommendation of Collections based upon:

```text
Usage

Perspective

Understanding

Relationships
```

remains unexplored.

---

## F8-FC3

Collection Provider Model

The implementation model for Collection Providers remains undefined.

Potential implementations include:

```text
Local

Distributed

Mesh Managed
```

providers.

---

## F8-FC4

Dynamic Collection Membership

The possibility of continuously evaluated memberships driven by:

```text
Rules

Policies

Understanding

Synaptic Correlation
```

requires future exploration.

---

## F8-FC5

Governance-Aware Collection Discovery

The interaction between:

```text
Collections

Governance

Discovery

Visibility

Recommendation
```

requires further investigation.

---

## F8-FC6

Collection Analytics

Future support for:

```text
Membership Analytics

Growth Analytics

Usage Analytics

Understanding Analytics
```

remains outside the scope of the current Collection Model.

---

## F8-FC7

Collection Federation

Cross-Mesh Collection relationships, synchronisation and discoverability remain deferred pending Distributed Fabric discussions.
