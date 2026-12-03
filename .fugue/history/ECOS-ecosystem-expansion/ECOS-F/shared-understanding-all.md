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
# ECOS-F Shared Understanding

## F:9 - Discovery Model

### Version 1

**Status:** Discovery Draft

**Purpose:** Establish a shared conceptual understanding of Discovery, Discovery Requests, Discovery Results, Discovery Sessions, Activation State Chains, Discovery Trees, Ranking Strategies and the interaction between Discovery and Understanding within the Knowledge Fabric.

---

# 1. Scope

This interview focuses on:

```text
What Discovery is.

What Discovery is not.

How Discovery operates.

How Discovery interacts with:

- Assertions
- Relationships
- Engrams
- Collections
- Governance
- Understanding

How Discovery constructs candidate
knowledge sets.

How Discovery accumulates context.

How Discovery supports traversal,
branching and materialisation.
```

The purpose of this document is not to define implementation.

The purpose is to establish a stable conceptual model for Discovery throughout the Knowledge Fabric.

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

Discovery represents:

```text
Candidate Knowledge Construction
```

---

## Discovery Is Not

Discovery is not:

```text
Search

Understanding

Storage

Explanation

Interpretation
```

although it may participate in all of them.

---

## Discovery Purpose

Discovery exists to:

```text
Locate Knowledge

Traverse Meaning

Construct Context

Assemble Candidate Sets

Prepare Understanding Inputs
```

---

# 3. Discovery Definition

## F:9.1

Discovery is the progressive construction of contextual knowledge states through query, traversal, activation and context accumulation.

Discovery creates candidate knowledge sets.

Discovery does not create Understanding.

---

## Principle

```text
Discovery
    finds

Understanding
    interprets

Persona
    communicates
```

---

## Discovery Model

```text
Discovery Request

        ↓

Governance Filter

        ↓

Collection Filter

        ↓

Discovery

        ↓

Candidate Set

        ↓

Understanding

        ↓

Response
```

---

# 4. Discovery Requests

Discovery begins with a Discovery Request.

---

## Purpose

A Discovery Request defines:

```text
What Knowledge
is being sought.
```

---

## Candidate Structure

```text
Discovery Request
├─ Id
├─ Query
├─ Requester
├─ Discovery Goal
├─ Discovery Scope
├─ Collections
├─ Perspectives
├─ Ranking Strategy
├─ Pagination
├─ Materialisation Policy
├─ Visibility Context
└─ Metadata
```

---

## Requester

Examples:

```text
User

Persona

Scena

Understanding Process

External System
```

---

## Query

Examples:

```text
Spain

Madrid

Family Travel

ADR-0114
```

---

## Principle

Discovery Requests establish intent.

They do not perform Understanding.

---

# 5. Discovery Scope

Discovery Scope limits which artefacts participate in Discovery.

---

## Candidate Scopes

```text
Assertions

Relationships

Engrams

Collections

Knowledge

Understanding

Everything
```

---

## Purpose

Discovery Scope exists to improve:

```text
Efficiency

Relevance

Traversal Precision
```

---

## F:9.2

Discovery Scope is a first-class Discovery concern.

Discovery does not require all artefact types to participate in every query.

---

# 6. Discovery Goals

Discovery Goals describe the objective of Discovery.

Discovery Goals are distinct from Understanding Goals.

---

## Discovery Goal

Defines:

```text
What should be found.
```

---

## Examples

```text
Find

Explore

Traverse

Recommend

Recall

Subscribe

Investigate

Expand
```

---

## Relationship To Understanding

```text
Discovery Goal
    =
What should be found

Understanding Goal
    =
What should be explained
```

---

## Candidate Structure

```text
Discovery Goal
├─ Id
├─ Name
├─ Description
├─ Goal Type
├─ Discovery Behaviour
└─ Metadata
```

---

# 7. Ranking Strategies

Discovery results may be ranked.

Ranking is strategy-driven.

---

## Principle

Discovery does not possess a single ranking model.

Different Discovery Requests may apply different Ranking Strategies.

---

## Candidate Structure

```text
Ranking Strategy
├─ Id
├─ Name
├─ Description
├─ Ranking Type
├─ Inputs
├─ Weighting Rules
├─ Tie Breaking Rules
└─ Metadata
```

---

## Candidate Ranking Types

```text
Confidence

Recency

Authority

Relationship Strength

Collection Affinity

Engram Priority

Novelty

Popularity

Hybrid
```

---

## F:9.3

Discovery Ranking is strategy-driven and may vary between Discovery Requests operating over identical candidate sets.

---

# 8. Discovery Results

Discovery produces candidate knowledge sets.

---

## Candidate Structure

```text
Discovery Result
├─ Id
├─ Request Id
├─ Result References
├─ Ranking Strategy
├─ Visibility Context
├─ Materialisation Policy
├─ Expiry
└─ Metadata
```

---

## Result References

May include:

```text
Assertions

Relationships

Engrams

Collections
```

---

## Principle

Discovery Results are candidate sets rather than Understanding outputs.

---

# 9. Materialisation

Discovery Results may be materialised.

---

## Candidate Policies

```text
Transient

Session

Persisted

Collection
```

---

## Transient

Exists only during request execution.

---

## Session

Exists for the lifetime of a Discovery Session.

---

## Persisted

Stored for future reuse.

---

## Collection

Result references are attributed into a Collection.

---

## Principle

The query does not need to persist.

The Discovery Result may persist independently.

---

# 10. Discovery Sessions

Discovery is not stateless.

Discovery operates within Discovery Sessions.

---

## Purpose

A Discovery Session represents the evolving context of Discovery over time.

---

## Candidate Structure

```text
Discovery Session
├─ Id
├─ Root Request
├─ Discovery States
├─ Discovery Branches
├─ Snapshots
├─ Materialisations
└─ Metadata
```

---

## Principle

A Discovery Session represents a contextual knowledge journey rather than an isolated query.

---

# 11. Activation States

The fundamental unit of Discovery Context.

---

## Purpose

An Activation State captures current Discovery Context.

---

## Candidate Structure

```text
Activation State
├─ Id
├─ Parent State
├─ Discovery Request
├─ Activated Assertions
├─ Activated Relationships
├─ Activated Engrams
├─ Activated Collections
├─ Candidate Set
├─ Context
├─ Ranking Strategy
└─ Metadata
```

---

## Principle

Discovery operates over Activation States rather than isolated queries.

---

# 12. Activation State Chains

Activation States form chains.

---

## Example

```text
Spain

        ↓

Spain + Madrid

        ↓

Spain + Madrid + Football

        ↓

Spain + Madrid + Football
+ Real Madrid
```

---

## Accumulation

Context accumulates through the chain.

Each state may inherit context from previous states.

---

## Principle

Discovery is context accumulative rather than purely reductive.

---

## F:9.4

Each Discovery Step may utilise prior Discovery Context when constructing subsequent candidate sets.

---

# 13. Discovery Trees

Activation Chains may branch.

---

## Example

```text
Spain
        ↓
      Madrid
      /    \
Football   Tourism
```

---

## Purpose

Discovery Trees support multiple exploratory pathways from a shared context.

---

## Candidate Structure

```text
Discovery Tree
├─ Id
├─ Root State
├─ Branches
├─ Snapshots
├─ Materialisations
└─ Metadata
```

---

## Principle

Branching preserves contextual continuity while enabling exploratory discovery.

---

# 14. Context Accumulation Rules

Discovery Context accumulates through Activation States.

---

## Rule 1

Context is additive.

New states inherit preceding context.

---

## Rule 2

Activated Artefacts increase relevance of nearby artefacts.

---

## Rule 3

Discovery is path-sensitive.

```text
Spain
    ↓
Madrid
```

is not equivalent to:

```text
Madrid
```

executed independently.

---

## Rule 4

Discovery may branch.

Any Activation State may become the parent of multiple future Discovery States.

---

## Rule 5

Discovery Context may be materialised.

---

# 15. Decay And Pruning

Activation Chains may grow indefinitely.

Decay and pruning control activation size.

---

## Candidate Models

### No Decay

All states remain active.

---

### Weighted Decay

Older states contribute less activation influence.

---

### Windowed Context

Only the most recent states contribute.

Examples:

```text
Last 10 States

Last 25 States
```

---

### Explicit Pruning

States are intentionally removed from future context accumulation.

---

## Principle

Decay and pruning exist to manage context growth while preserving discovery continuity.

---

# 16. Snapshots

Activation States may be snapshotted.

---

## Purpose

Snapshots preserve Discovery Context for future reuse.

---

## Candidate Structure

```text
Discovery Snapshot
├─ Id
├─ Source State
├─ Snapshot Timestamp
├─ Activation Context
├─ Candidate Set
├─ Discovery Path
└─ Metadata
```

---

## Examples

```text
Save Discovery Session

Resume Exploration

Create New Branch

Share Discovery Context
```

---

## Principle

Snapshots preserve Discovery State independently of active Discovery Sessions.

---

# 17. Discovery Traversal

Traversal is a Discovery operation.

Traversal is not merely filtering.

---

## Candidate Example

```text
Spain

        ↓

Madrid

        ↓

Football

        ↓

Real Madrid
```

---

## Traversal Behaviour

Each traversal operation may introduce:

```text
New Assertions

New Relationships

New Engrams

New Collections
```

that were not present in previous candidate sets.

---

## F:9.5

Discovery Traversal is iterative Discovery rather than filtering against a fixed result set.

---

# 18. Discovery And Collections

Collections may participate in Discovery.

Collections are not mandatory.

---

## Principle

Discovery must remain capable of operating directly against the Knowledge Fabric.

Collections provide optimisation and organisational benefits but must not become required discovery boundaries.

---

## F:9.6

Collections are optional Discovery accelerators rather than mandatory Discovery entry points.

---

# 19. Discovery Provenance

Discovery Results may contain explainability information.

---

## Examples

```text
Keyword Match

Collection Membership

Relationship Traversal

Perspective Filtering

Ranking Selection
```

---

## Purpose

Supports:

```text
Explainability

Auditability

Result Interpretation
```

---

## Principle

Discovery Provenance primarily exists to explain why artefacts appeared within candidate sets.

---

# 20. Discovery Storage

Discovery artefacts may be stored.

---

## Storage Hierarchy

```text
Transient Discovery

        ↓

Materialised Discovery

        ↓

Lattice Storage
```

---

## User Namespace

Users may possess temporary discovery working spaces.

These remain consistent with wider lattice persistence models.

---

## Principle

Materialised Discovery remains a Knowledge Fabric concern rather than a client concern.

---

# 21. Discovery And Understanding

Discovery prepares candidate knowledge.

Understanding interprets candidate knowledge.

---

## Understanding Input Contract

```text
Understanding Input
├─ Discovery Tree
├─ Current Activation State
├─ Candidate Set
├─ Perspectives
├─ Lens Chain
├─ Reasoning Goal
├─ Understanding Strategy
└─ Metadata
```

---

## Contract Boundary

Discovery guarantees:

```text
Relevant Candidate Knowledge
```

Understanding guarantees:

```text
Interpretation
```

---

## F:9.7

Understanding consumes Discovery outputs rather than directly performing Discovery.

---

# 22. Current Discovery Model

```text
Discovery Request

        ↓

Governance Filter

        ↓

Collection Filter

        ↓

Discovery

        ↓

Activation State

        ↓

Activation Chain

        ↓

Discovery Tree

        ↓

Candidate Set

        ↓

Optional Materialisation

        ↓

Understanding

        ↓

Response
```

---

# Findings Register

## F:9.1

Discovery is the progressive construction of contextual knowledge states through query, traversal, activation and context accumulation.

---

## F:9.2

Discovery Scope is a first-class Discovery concern.

---

## F:9.3

Discovery Ranking is strategy-driven.

---

## F:9.4

Discovery operates through Activation State Chains which accumulate context across Discovery operations.

---

## F:9.5

Discovery Traversal is iterative Discovery rather than filtering against static result sets.

---

## F:9.6

Collections are optional Discovery accelerators rather than mandatory Discovery boundaries.

---

## F:9.7

Discovery creates candidate knowledge states which may subsequently be consumed by Understanding.

---

## F:9.8

Discovery Trees provide branching exploratory pathways while preserving contextual continuity.

---

## F:9.9

Materialised Discovery States, Sessions and Snapshots may persist independently from active Discovery operations.

---

## F:9.10

Discovery Provenance exists primarily to provide explainability for Discovery outcomes.

---

# Addendum A - Activation Chain Semantics

## Status

Candidate Model

---

# Activation State Principles

Activation States are immutable.

Once created an Activation State must not be modified.

Subsequent Discovery operations create new
Activation States.

Examples:

```text
S1
    Spain

S2
    Spain + Madrid

S3
    Spain + Madrid + Football
```

remain independently addressable.

---

# Activation Chain Semantics

An Activation Chain represents a sequence of
Discovery States.

```text
S1
    ↓

S2
    ↓

S3
```

Each Activation State references:

```text
Parent State

Discovery Request

Candidate Set

Context
```

and may inherit Context from its parent.

---

# Inheritance Rules

## Rule 1

Child states inherit parent context.

Example:

```text
S1
    Spain

S2
    Spain + Madrid
```

S2 inherits Spain.

---

## Rule 2

Child states may introduce new activated
artefacts.

Example:

```text
Spain

        ↓

Madrid

        ↓

Football
```

Football is introduced by S3.

---

## Rule 3

Previously activated artefacts remain
addressable while active within the chain.

---

# Branching Semantics

Any Activation State may become a branch point.

Example:

```text
Spain
        ↓
      Madrid
      /    \
Football   Tourism
```

Result:

```text
S1
    Spain

S2
    Spain + Madrid

S3A
    Spain + Madrid + Football

S3B
    Spain + Madrid + Tourism
```

---

## Branch Independence

Branches inherit parent context but evolve independently after creation.

Changes in one branch do not impact another branch.

---

# Chain Merge Semantics

Activation Chains may merge.

---

## Purpose

Merging combines multiple Discovery paths into a new Activation State.

Example:

```text
Spain
        ↓
      Madrid
      /    \
Football   Tourism
      \    /
       Merge
```

producing:

```text
Spain
Madrid
Football
Tourism
```

---

## Merge Rules

### Rule 1

A merge creates a new Activation State.

Existing states remain unchanged.

---

### Rule 2

Merged Context equals:

```text
Union Of Activated Context
```

from participating states.

---

### Rule 3

Duplicate artefacts collapse to a single reference.

Example:

```text
Madrid
```

appearing in both branches remains a single activated artefact.

---

### Rule 4

Discovery Provenance must preserve:

```text
Source Branches

Merge Timestamp

Merge Origin
```

---

### Rule 5

Merge does not alter historical chains.

Historical lineage remains preserved.

---

# Snapshot Semantics

Any Activation State may be snapshotted.

---

## Snapshot Rules

### Rule 1

Snapshot captures:

```text
Activation State

Discovery Path

Candidate Set

Context
```

at a specific moment.

---

### Rule 2

Snapshots are immutable.

---

### Rule 3

Snapshots may become the origin of new branches.

Example:

```text
Snapshot S5

        ↓

New Branch A

New Branch B
```

---

### Rule 4

Snapshots may be materialised into
persistent storage.

---

# Materialisation Semantics

Materialisation persists Discovery State.

---

## Candidate Targets

```text
User Namespace

Discovery Store

Collection

Persistent Lattice Storage
```

---

## Principle

Discovery Context may survive beyond the
lifetime of the originating Discovery Session.

---

# Decay Semantics

Discovery Context grows continuously.

Mechanisms must exist to restrict unchecked growth.

---

## Mode 1

### No Decay

All ancestor states remain active.

---

## Mode 2

### Maximum Chain Length

Example:

```text
Max Length = 25
```

Only the most recent 25 states contribute to activation.

Older states remain historically accessible but cease contributing to active discovery.

---

## Mode 3

### Windowed Context

Example:

```text
Last N States
```

contribute activation.

---

## Mode 4

### Explicit Pruning

Specific states are marked inactive for future activation calculations.

Historical lineage remains preserved.

---

## Principle

Pruning affects activation.

Pruning does not remove history.

---

# 15. Decay, Pruning And Activation Windows

Activation Chains may grow indefinitely.

The preferred approach is to preserve Discovery History while controlling the amount of Context participating in active Discovery.

---

## Principle

Discovery should prefer:

```text
History Preservation

Lineage Preservation

Activation Control
```

rather than deletion.

---

## Activation Window

Discovery operates over an Activation Window.

The Activation Window determines which Activation States participate in active Discovery.

Example:

```text
Discovery Chain

S1
    Spain

S2
    Spain + Madrid

S3
    Spain + Madrid + Football

S4
    Spain + Madrid + Football + Real Madrid

S5
    Spain + Madrid + Football + Real Madrid
    + Champions League
```

Current Window:

```text
S3 → S5
```

Active Discovery Context:

```text
Football

Real Madrid

Champions League
```

while:

```text
Spain

Madrid
```

remain preserved within the chain.

---

## Window Movement

Activation Windows may move forwards or backwards through a chain.

Examples:

```text
Move Start State

Move End State

Reset To Root

Resume From Snapshot
```

Window movement alters activation behaviour.

Window movement does not alter Discovery History.

---

# Logical Pruning

Logical Pruning adjusts active Discovery Context without removing Discovery History.

---

## Purpose

Logical Pruning allows Discovery to operate within a smaller contextual window while preserving the complete chain.

---

## Behaviour

Example:

```text
Original Chain

S1
S2
S3
S4
S5
```

Logical Pruning:

```text
Window Start = S3
```

Results in:

```text
Active Context

S3
S4
S5
```

while:

```text
S1
S2
```

remain:

```text
Accessible

Branchable

Snapshotable

Replayable
```

---

## Principle

Logical Pruning changes:

```text
Activation
```

not:

```text
History
```

---

## Restoration

Logical Pruning is fully reversible.

Examples:

```text
Move Window Backwards

Reset Window To Root

Resume Earlier Snapshot
```

restore previous Discovery Context without reconstruction.

---

# Physical Pruning

Physical Pruning removes persisted Discovery State.

---

## Purpose

Physical Pruning exists to support:

```text
Storage Management

Retention Policies

Resource Constraints

Operational Requirements
```

---

## Behaviour

Physical Pruning may remove:

```text
Activation States

Discovery Chains

Snapshots

Materialised Discovery Results
```

according to governance or operational policies.

---

## Principle

Physical Pruning should be exceptional.

Logical Pruning should be preferred.

---

## Reconstruction

Where Physical Pruning has occurred, restoration may require:

```text
Snapshot Recovery

Discovery Replay

Chain Reconstruction

Materialised Discovery Results
```

if such artefacts remain available.

---

# Snapshot Semantics

Snapshots preserve Discovery State independently from the currently active Activation Window.

---

## Snapshot Behaviour

A Snapshot captures:

```text
Activation State

Activation Window

Discovery Path

Candidate Set

Context
```

at a specific point in time.

---

## Immutability

Snapshots are immutable.

---

## Branch Creation

Snapshots may become the origin of new Discovery Chains.

Example:

```text
Snapshot S5

        ↓

Branch A

Branch B

Branch C
```

---

## Window Independence

Changing the current Activation Window does not modify existing Snapshots.

Snapshots preserve the Discovery Context that existed at creation time.

---

# Discovery History Preservation

The preferred Discovery model is:

```text
Preserve History

Prune Activation

Retain Lineage

Avoid Deletion
```

whenever operational constraints permit.

---

## F:9.11

Activation Windows provide contextual control over Discovery Chains without requiring deletion of historical Discovery States.

---

## F:9.12

Logical Pruning modifies active Discovery Context while preserving Discovery History.

---

## F:9.13

Physical Pruning is an operational concern intended for storage management and retention control.

---

## F:9.14

Snapshots preserve Discovery State independently from active Discovery Context and may act as origins for future Discovery branches.

# Open Questions Register

## F9-OQ1 - Discovery Goal Registry

Discovery Goals have been identified.

The formal relationship between:

```text
Discovery Goals

Understanding Goals
```

remains unresolved.

Possible future direction:

```text
Shared Goal Framework
```

Current Status:

Open

---

## F9-OQ2 - Ranking Strategy Composition

Multiple Ranking Strategies have been identified.

The mechanism for:

```text
Hybrid Ranking

Weighted Ranking

Composed Ranking
```

remains undefined.

Current Status:

Open

---

## F9-OQ3 - Activation Weighting

Context accumulation has been established.

The precise weighting model applied to:

```text
Activation States

Relationships

Collections

Engrams
```

during Discovery remains undefined.

Current Status:

Open

---

## F9-OQ4 - Discovery Result Explainability

Discovery Provenance exists to support explainability.

The appropriate level of detail remains unresolved.

Current Status:

Open

---

## F9-OQ5 - Snapshot Visibility

Snapshotting has been established.

Visibility rules for:

```text
Private Snapshots

Shared Snapshots

Collection Snapshots

Mesh Snapshots
```

remain undefined.

Current Status:

Open


---

# Future Concerns Register

## F9-FC1

Discovery Goal Framework

Potential convergence of:

```text
Discovery Goals

Understanding Goals
```

into a common goal architecture.

Deferred.

---

## F9-FC2

Advanced Recommendation Engines

Discovery recommendation based upon:

```text
Collections

Relationships

Personas

Understanding Activity

Behaviour
```

remains unexplored.

Deferred.

---

## F9-FC3

Cross-Lattice Discovery

Current Discovery assumes a single
logical Lattice.

Future support for:

```text
Multiple Lattices

Federated Discovery

Cross-Lattice Traversal
```

requires further investigation.

Deferred.

---

## F9-FC4

Distributed Discovery Execution

Discovery execution across:

```text
Nodes

Meshes

Providers
```

remains outside current scope.

Deferred to Distributed Fabric discussions.

---

## F9-FC5

Discovery Analytics

Future support for:

```text
Discovery Telemetry

Activation Analysis

Traversal Analytics

Knowledge Heatmaps
```

remains undefined.

Deferred.

---

## F9-FC6

Discovery Provider Architecture

The implementation model for Discovery Providers remains undefined.

Examples:

```text
Graph Discovery

Collection Discovery

Semantic Discovery

Hybrid Discovery
```

Deferred.

---

## F9-FC7

Discovery And Personas

The interaction between:

```text
Personas

Scenas

Discovery Sessions

Activation Trees
```

requires future exploration.

Deferred.

---

## F9-FC8

Persistent Cognitive Workspaces

Materialised Discovery Sessions may evolve into:

```text
Personal Discovery Spaces

Shared Discovery Spaces

Collaborative Discovery Trees
```

Future exploration required.

Deferred.

---
# ECOS-F Shared Understanding

## F:10 - Distributed Fabric Model

### Version 1

**Status:** Discovery Draft

**Purpose:** Establish a shared conceptual understanding of the Distributed Knowledge Fabric, including system boundaries, fabric topology, node capabilities, authoritative knowledge, replication, caching, reconciliation and mesh-wide knowledge evolution.

---

# 1. Scope

This interview focuses on:

```text
What a Distributed Lattice is.

What a Lattice Node is.

How Knowledge is distributed.

How Knowledge remains globally coherent.

How nodes cooperate.

How replication operates.

How reconciliation operates.

How distributed Understanding operates.

How distributed Discovery operates.

How distributed Governance operates.
```

The purpose of this document is not to define implementation technologies.

The purpose is to establish a stable conceptual model for the distributed Knowledge Fabric.


---
## Scope Boundary

F:10 assumes a single logical Lattice Fabric.

The distributed concerns described within this document apply to:

```text
Nodes

Capabilities

Replication

Hydration

Caching

Placement

Re-Evaluation
```

operating within a single Lattice.

Multiple Lattices, Lattice Boundaries, Federation and Cross-Lattice Knowledge Exchange are addressed by:

```text
F:11 Knowledge Exchange Model
```

and are intentionally excluded from the scope of this document.

---

# 2. Foundational Principle

The Lattice Fabric presents:

```text
One Logical Knowledge Fabric
```

while supporting:

```text
Many Physical Nodes
```

The user, persona, scena and services interact with:

```text
One Knowledge Fabric
```

regardless of:

```text
Physical Placement

Replication Strategy

Node Ownership

Storage Location
```

---

## Distributed Fabric Principle

```text
Logical Unity

Physical Distribution
```

is the fundamental model of the Lattice Fabric.

---

# 3. System Boundaries

## F:10.1

The Chorais ecosystem is composed of multiple cooperating fabrics.

Each fabric owns an independent responsibility domain.

---

## Ecosystem Model

```text
Governance Framework
          ↑
          │

RegistryHub
          ↑
          │

Abyss  ←→  Lattice  ←→  Chorais
          ↑
          │
        Surarti
```

---

## Chorais

Chorais is the Execution Fabric.

Chorais owns:

```text
Execution

Assemblies

Stages

Personas

Scenas

Provider Orchestration

Runtime Behaviour
```

Chorais answers:

```text
What should be executed?
```

---

## Abyss

Abyss is the Content Fabric.

Abyss owns:

```text
Content Identity

Content Storage

Content Addressability

Content Retrieval

Content Provenance
```

Abyss answers:

```text
What content exists?
```

---

## Lattice

Lattice is the Knowledge Fabric.

Lattice owns:

```text
Assertions

Relationships

Engrams

Collections

Discovery

Understanding

Knowledge Evolution
```

Lattice answers:

```text
What is known?

What is believed?

What is understood?

How is knowledge connected?
```

---

## Governance Framework

Governance is the Authority Fabric.

Governance owns:

```text
Trust

Authority

Visibility

Permissions

Roles

Policies

Promotion

Challenge
```

Governance answers:

```text
What is permitted?
```

---

## RegistryHub

RegistryHub is the Registry Fabric.

RegistryHub owns:

```text
Perspectives

Lenses

Goals

Strategies

Providers

Governance Objects

Registry Artefacts
```

RegistryHub answers:

```text
What definitions exist?
```

---

## Surarti

Surarti is the Mesh Fabric.

Surarti owns:

```text
Discovery Of Nodes

Capability Discovery

Mesh Communication

Distributed Coordination

Fabric Connectivity
```

Surarti answers:

```text
How do distributed fabrics cooperate?
```

---

## F:10.1 Finding

Lattice is a peer fabric within the Chorais ecosystem.

Lattice is not a subsystem of Chorais.

Lattice may operate independently of Chorais and may be deployed as a standalone capability while remaining consumable by Chorais through agreed fabric contracts.

---

# 4. Lattice Capability Model

## F:10.2

Lattice consists of managed artefacts and fabric services.

---

## Managed Artefacts

Persistent Knowledge Fabric artefacts:

```text
Assertions

Relationships

Engrams

Collections
```

---

## Fabric Services

Capabilities which operate upon artefacts.

Examples:

```text
Synaptic

Discovery

Understanding

Mesh Re-Evaluation
```

---

## Node Capability Advertisement

A Lattice Node advertises one or more fabric capabilities.

Capability availability is discoverable throughout the mesh.

---

## Standalone Node

A standalone deployment typically hosts:

```text
Knowledge Stewardship

Synaptic

Discovery

Understanding
```

allowing complete local operation.

---

## Specialised Node

A distributed deployment may host specialised nodes.

Examples:

```text
Stewardship Node

Discovery Node

Understanding Node

Re-Evaluation Node
```

---

## Capability Independence

Nodes are not required to expose every fabric capability.

Mesh composition determines the complete behaviour of the lattice.

---

## F:10.2 Finding

Lattice Nodes advertise capabilities rather than roles.

Distributed Lattice deployments may consist of specialised nodes exposing different combinations of Fabric Services and Artefact Stewardship responsibilities.

---

# 5. Minimum Capability Definitions

## Knowledge Stewardship

Provides:

```text
Assertion Stewardship

Relationship Stewardship

Engram Stewardship

Collection Stewardship
```

and maintains authoritative Knowledge Fabric artefacts.

---

## Synaptic

Provides:

```text
Relationship Creation

Relationship Maintenance

Relationship Traversal

Relationship Evaluation
```

---

## Discovery

Provides:

```text
Discovery Requests

Discovery Sessions

Activation Chains

Discovery Trees

Materialised Discovery
```

---

## Understanding

Provides:

```text
Perspective Interpretation

Lens Application

Reasoning Goal Execution

Understanding Strategies

Engram Creation
```

and requires access to AI providers.

---

## Mesh Re-Evaluation

Provides:

```text
Knowledge Reconciliation

Confidence Reassessment

Relationship Re-Evaluation

Governance Escalation

Engram Review Suggestion
```

---

# 6. Authoritative Knowledge Model

## F:10.3

Authorship, ownership, stewardship and authority are separate concerns.

---

## Definitions

### Authorship

```text
Who created the artefact.
```

---

### Ownership

```text
Who introduced or controls the artefact.
```

---

### Stewardship

```text
Who maintains the artefact.
```

---

### Authority

```text
How the artefact is evaluated and trusted.
```

---

## Example

```text
Node A

creates Assertion X
```

Result:

```text
Authored By
    = Node A

Authority
    = Mesh

Stewardship
    = Lattice Fabric
```

---

## Mesh Authority Principle

Knowledge Artefacts are globally authoritative mesh objects.

Nodes may create artefacts.

Nodes do not exclusively own artefacts.

Once admitted into the mesh, the broader Lattice Fabric assumes responsibility for stewardship and evaluation.

---

## Artefact Independence Principle

Assertions, Relationships, Engrams and Collections remain independently addressable artefacts.

Relationships and Engrams are not embedded within Assertions.

Knowledge remains decomposed into independently manageable artefacts.

---

## F:10.3 Finding

Knowledge Artefacts are globally authoritative fabric objects.

Nodes may author artefacts but do not exclusively own them.

The Lattice Fabric assumes stewardship responsibility once an artefact enters the mesh.


# F:10.4 Authoritative Knowledge Model

## Purpose

Establish what becomes authoritative within a distributed Lattice Fabric and how authority differs from authorship, ownership and stewardship.

---

## Principle

Authorship, authority and stewardship are independent concerns.

```text
Authorship
    =
Who created the artefact

Authority
    =
How the artefact is evaluated

Stewardship
    =
Who is responsible for maintaining it

Ownership
    =
Who introduced or controls it
```

---

## Example

```text
Node A

creates Assertion X
```

Result:

```text
Authored By
    = Node A

Authority
    = Mesh

Stewardship
    = Lattice Fabric
```

---

## Mesh Principle

Knowledge Artefacts are globally authoritative fabric objects.

Nodes may create artefacts.

Nodes do not exclusively own artefacts.

Once admitted into the mesh:

```text
The Lattice Fabric
```

assumes responsibility for stewardship and evaluation.

---

## Artefact Independence

Knowledge Artefacts remain independently addressable.

```text
Assertion
    =
Independent Artefact

Relationship
    =
Independent Artefact

Engram
    =
Independent Artefact

Collection
    =
Independent Artefact
```

---

## Assertion Structure

Assertions are self-contained.

```text
Assertion
├─ Id
├─ Statement
├─ Confidence
├─ Provenance
├─ Governance
├─ Perspective
└─ Metadata
```

Assertions should not maintain direct references to:

```text
Relationships

Engrams

Collections
```

These are discovered through Fabric Services.

---

## F:10.4 Finding

Knowledge Artefacts are globally authoritative mesh objects.

Nodes may author artefacts but do not exclusively own them.

The Lattice Fabric assumes stewardship responsibility once an artefact enters the mesh.

---

# F:10.5 Replication Model

## Purpose

Define how Knowledge Artefacts are replicated throughout the mesh.

---

## Principle

Knowledge is globally logical but physically distributed.

Users and services interact with:

```text
One Logical Knowledge Fabric
```

regardless of:

```text
Node Location

Replication Count

Physical Placement
```

---

## Replication Purpose

Replication exists to support:

```text
Availability

Recovery

Performance

Scalability

Offline Operation

Fault Tolerance
```

and not ownership.

---

## Replication Scope

### Assertions

Generally replicated broadly.

Assertions are comparatively small and foundational.

---

### Relationships

Replicated according to mesh policy.

Relationship volume may become significant.

---

### Engrams

Replicated selectively.

Engrams are higher-order artefacts and may have different replication requirements.

---

### Collections

Replicated according to:

```text
Visibility

Usage

Membership Activity
```

and governance requirements.

---

## Local Knowledge Cache

Nodes may maintain local knowledge caches.

Examples:

```text
Frequently Used Assertions

Frequently Used Relationships

Recently Accessed Engrams

Collection Memberships

Discovery Sessions

Activation Chains

Snapshots
```

---

## Purpose

Local caching supports:

```text
Low Latency

Offline Operation

Edge Deployments

IoT Deployments

Performance Optimisation
```

---

## Global Visibility Principle

Caching does not create ownership.

Caching does not create authority.

Caching exists solely to improve availability and performance.

---

## F:10.5 Finding

Nodes may maintain local knowledge caches.

Caching is an availability and performance concern rather than an ownership concern.

Knowledge Artefacts remain logically global regardless of physical placement.

---

# F:10.6 Mesh Re-Evaluation And Reconciliation

## Purpose

Define how disconnected knowledge is reintegrated into the mesh.

---

## Foundational Principle

Lattice does not primarily perform conflict resolution.

Lattice performs:

```text
Knowledge Re-Evaluation
```

---

## Traditional Database Model

```text
State A

State B

        ↓

Conflict Resolution

        ↓

Single State
```

---

## Lattice Model

```text
Knowledge A

Knowledge B

        ↓

Mesh Re-Evaluation

        ↓

Updated Understanding
```

---

## Principle

New knowledge entering the mesh does not require existing knowledge to be discarded.

The mesh determines how the broader Knowledge Fabric should evolve.

---

# Mesh Re-Evaluation Pipeline

```text
Node Reconnects

        ↓

Artefact Import

        ↓

Mesh Re-Evaluation

        ↓

Confidence Review

Relationship Review

Governance Review

Understanding Review

        ↓

Updated Mesh Knowledge State
```

---

# Re-Evaluation Outcomes

## Accepted

Artefact is incorporated without modification.

---

## Enriched

Artefact gains:

```text
Evidence

Confidence

Relationships

Provenance
```

---

## Contradictory

Artefacts coexist.

Contradiction relationships are created.

---

## Governance Review

Artefacts enter challenge and review workflows.

---

## Understanding Review

Affected Engrams are marked for re-evaluation.

---

# Contradiction Relationship Model

## Principle

Contradictions are relationships.

Contradictions are not deletion events.

---

## Candidate Relationship Types

```text
Contradicts

Challenges

Supports

Corroborates

Supersedes

Refines

Derived From
```

---

## Contradicts

Represents directly conflicting assertions.

Example:

```text
Assertion A

Madrid Population = 3.4M

        Contradicts

Assertion B

Madrid Population = 3.5M
```

Both assertions remain within the fabric.

---

## Challenges

Represents knowledge which questions the validity of another assertion without directly contradicting it.

---

## Supports

Represents reinforcing knowledge.

---

## Corroborates

Represents independent evidence supporting an existing assertion.

---

## Supersedes

Represents intentional replacement.

Example:

```text
Population 2025

Supersedes

Population 2024
```

---

## Refines

Represents increased precision rather than contradiction.

---

# Confidence Re-Evaluation

Confidence is re-evaluated using:

```text
Evidence

Authority

Governance

Provenance

Supporting Assertions

Contradictory Assertions

Relationship Context
```

---

## Understanding Re-Evaluation

New knowledge may trigger:

```text
Engram Review

Engram Reconstruction

Confidence Change

Freshness Change

Authority Change
```

without requiring Engram deletion.

---

# Mesh Re-Evaluation Service

Mesh Re-Evaluation is a first-class Lattice capability.

Responsibilities include:

```text
Confidence Reassessment

Contradiction Analysis

Relationship Re-Evaluation

Governance Escalation

Understanding Review Suggestion

Mesh Reconciliation
```

---

## Candidate Service Model

```text
Knowledge Stewardship

Synaptic

Discovery

Understanding

Mesh Re-Evaluation
```


---
## F:10.6 Finding

Mesh reconciliation is performed through knowledge re-evaluation rather than traditional conflict resolution.

New assertions, relationships and engrams are integrated into the broader knowledge estate where they may influence:

```text
Confidence

Relationships

Governance

Understanding

Engrams
```

without requiring competing artefacts to be discarded.

---

## F:10.7 Finding

Contradictions are represented explicitly through relationship modelling.

Conflicting knowledge may coexist within the Knowledge Fabric while governance, confidence, provenance and understanding determine how that knowledge is ultimately interpreted.

---

## F:10.8 Finding

Databases reconcile state.

Lattice reconciles understanding.

The outcome of mesh reconciliation is not a single surviving record but a broader and better-informed knowledge state.

---

# 7. Mesh Membership And Node Lifecycle

## F:10.9

Nodes are dynamic members of the Lattice Fabric.

Nodes may:

```text
Join

Leave

Disconnect

Reconnect

Fail

Recover
```

without requiring reconstruction of the Knowledge Fabric.

---

## Principle

The Distributed Fabric should assume:

```text
Partial Failure

Temporary Partitions

Changing Topology
```

as normal operational conditions.

---

## Membership Model

```text
Node

        ↓

Join Fabric

        ↓

Advertise Capabilities

        ↓

Receive Responsibilities

        ↓

Lease Renewal

        ↓

Continue Membership
```

---

## Capability Advertisement

Capability advertisement is independent from node discovery.

Examples of discovery mechanisms include:

```text
Lookup Services

Introducer Nodes

Federation Services

Mesh Registries
```

The fabric must not depend exclusively upon:

```text
Broadcast

Multicast

Cloud-Specific Discovery
```

mechanisms.

---

## Lease Model

Nodes participate in the mesh through leasing.

Lease expiration indicates a node may no longer be reachable.

Lease renewal indicates continuing participation.

---

## F:10.9 Finding

Nodes are dynamic members of the Knowledge Fabric.

Membership should be managed through capability advertisement and lease-based participation rather than static configuration.

---

# 8. Mesh Topology

## F:10.10

The Distributed Fabric does not mandate a single deployment topology.

---

## Principle

The Fabric should support a range of deployment strategies.

Examples include:

```text
Peer To Peer

Hub And Spoke

Federated

Delegated

Edge And Core

Hybrid Mesh
```

---

## Flexibility Principle

Topology selection is an operational concern.

Topology selection must not alter:

```text
Knowledge Semantics

Discovery Semantics

Understanding Semantics

Governance Semantics
```

---

## Fabric Capability Principle

Optimisation must not reduce Fabric Capability.

Operational efficiency should not require arbitrary restrictions upon:

```text
Discovery

Knowledge Placement

Replication

Understanding

Collection Usage
```

---

## F:10.10 Finding

The Lattice Fabric is topology-agnostic.

Specific deployment topologies may be selected to meet operational requirements provided they do not alter the semantic behaviour of the Knowledge Fabric.

---

# 9. Replication Sets

## F:10.11

Replication is managed through Replication Sets.

Replication Sets determine how artefacts are distributed throughout the mesh.

---

## Example

```text
Assertion X

Replicated To

Node A
Node B
Node C
```

---

## Replication Goals

Replication exists to support:

```text
Availability

Recovery

Performance

Resilience

Scalability
```

---

## Replica Targets

Replication policies may define:

```text
Minimum Replication Count

Preferred Replication Count

Maximum Replication Count
```

for a given artefact class.

---

## Failure Handling

If replication falls below the required threshold:

```text
Mesh

        ↓

Schedules Additional Replication
```

to restore target resilience.

---

## F:10.11 Finding

Knowledge placement is managed through Replication Sets rather than node ownership.

Artefact placement remains dynamic throughout the lifetime of the mesh.

---

# 10. Fabric Locality

## F:10.12

Global visibility and global replication are separate concerns.

---

## Principle

Knowledge Artefacts should be globally addressable regardless of physical location.

Knowledge Artefacts are not required to be universally replicated.

---

## Examples

Assertions may exist in:

```text
Billions
```

of instances throughout the fabric.

Universal replication is therefore neither practical nor required.

---

## Replication Strategy

Replication should be governed by:

```text
Resource Availability

Access Patterns

Recovery Requirements

Governance Policies

Operational Constraints
```

---

## Local Knowledge Caches

Nodes may maintain local caches containing:

```text
Assertions

Relationships

Engrams

Collections

Discovery Sessions

Activation Chains

Snapshots
```

---

## Purpose

Local caches support:

```text
Low Latency

Offline Operation

Edge Deployments

Local Understanding

Performance Optimisation
```

---

## F:10.12 Finding

Knowledge Artefacts should be globally addressable regardless of replication strategy.

Replication policies optimise availability and performance without defining ownership or authority.

---

# 11. Failure And Resilience

## F:10.13

The Distributed Fabric should tolerate partial failure.

---

## Graceful Degradation Principle

Unavailable capabilities should reduce functionality rather than immediately invalidate the entire fabric.

---

## Knowledge Failure Handling

If required knowledge becomes unavailable:

```text
Discovery

Understanding

Execution
```

may become temporarily unavailable.

---

## Chorais Integration

Where Knowledge Fabric dependencies cannot be satisfied:

```text
Assembly

        ↓

Suspended

Stage

        ↓

Suspended

Scena

        ↓

Restartable
```

rather than remaining indefinitely blocked.

---

## Principle

Replay and restartability should be preferred over permanent execution failure.

---

## F:10.13 Finding

The Distributed Fabric should degrade gracefully under partial failure.

Knowledge unavailability should result in recoverable execution states rather than unrecoverable runtime failure.

---

# 12. Service Placement

## F:10.14

Fabric Services may be distributed independently from artefact placement.

---

## Understanding Placement

Understanding services should preferentially execute close to relevant Knowledge Artefacts where practical.

---

## Discovery Placement

Discovery services may be distributed throughout the mesh.

Multiple Discovery instances may operate simultaneously.

---

## Synaptic Placement

Synaptic services should support distributed deployment.

No requirement exists for a centralised relationship service.

---

## Mesh Re-Evaluation Placement

Mesh Re-Evaluation services are high-priority fabric capabilities.

Responsibilities include:

```text
Knowledge Integration

Confidence Review

Contradiction Analysis

Governance Escalation

Engram Review
```

---

## Capability Principle

Service placement should optimise:

```text
Performance

Latency

Availability

Scale
```

without altering Knowledge Fabric semantics.

---

## F:10.14 Finding

Fabric Services may be deployed independently of Artefact Stewardship responsibilities provided fabric contracts and authoritative knowledge semantics remain preserved.

---


# 13. Mesh Hydration And Knowledge Acquisition

## F:10.15

Nodes may join the Distributed Fabric with no local Knowledge Artefacts.

Participation within the fabric is determined by capability availability rather than preloaded knowledge.

---

## Purpose

Mesh Hydration defines how a node acquires the knowledge required to perform useful work within the fabric.

Hydration supports:

```text
Scale Out

Recovery

Node Replacement

Edge Deployments

Offline Operation

Performance Optimisation
```

without altering Knowledge Fabric semantics.

---

## Foundational Principle

Knowledge presence is not required for participation.

Knowledge accessibility is required for participation.

---

## Empty Node Principle

A newly joined node may contain:

```text
Assertions
    = 0

Relationships
    = 0

Engrams
    = 0

Collections
    = 0
```

and still participate within the mesh.

---

## Example

User Request

```text
Tell me about Madrid
```

arrives at:

```text
Node X
```

Node X currently possesses:

```text
No Relevant Knowledge
```

Node X may:

```text
Query Mesh

Retrieve Assertions

Retrieve Relationships

Retrieve Engrams

Execute Request
```

without permanently hosting those artefacts.

---

## Capability-Based Participation

Nodes participate according to capabilities.

Nodes are not required to possess all knowledge locally.

---

## Examples

### Discovery Node

Requires:

```text
Knowledge Access

Relationship Access

Collection Access
```

Local ownership of artefacts is optional.

---

### Understanding Node

Requires:

```text
Perspective Definitions

Lens Definitions

Reasoning Goals

Understanding Strategies

AI Provider Access
```

These definitions may be cached locally.

---

### Knowledge Stewardship Node

Requires:

```text
Storage

Replication

Governance Access

Mesh Participation
```

and maintains authoritative artefact replicas.

---

# Hydration Sources

Hydration may occur from:

```text
Replication Sets

Collections

Perspectives

Subscriptions

Snapshots

Explicit Requests

Mesh Allocation Policies
```

---

## Collection Hydration

Collections may be used as hydration sources.

Example:

```text
Travel Collection

Finance Collection

Engineering Collection
```

allowing useful local optimisation.

---

## Perspective Hydration

Knowledge may be hydrated according to:

```text
Perspective

Lens

Reasoning Goal

Understanding Strategy
```

where beneficial.

---

## Subscription Hydration

Knowledge may be hydrated through:

```text
Collection Subscription

Knowledge Subscription

Replication Assignment
```

and related mesh activities.

---

# Hydration Strategy

Hydration should be responsibility-driven.

---

## Example

London Node

```text
Primary Responsibilities

    Finance

    Governance
```

Hydration:

```text
Finance Assertions

Finance Engrams

Finance Collections
```

---

## Example

New York Node

```text
Primary Responsibilities

    Marketing

    Sales
```

Hydration:

```text
Marketing Assertions

Marketing Engrams

Marketing Collections
```

---

## Principle

Hydration is an optimisation activity.

Hydration does not define:

```text
Authority

Ownership

Knowledge Boundaries
```

---

# Hydration Versus Replication

Hydration and Replication are separate concerns.

---

## Hydration

Hydration exists to make a node useful.

Examples:

```text
Collection Preload

Perspective Preload

Subscription Preload

Snapshot Load
```

---

## Replication

Replication exists to support:

```text
Availability

Recovery

Resilience

Fault Tolerance
```

---

## Principle

Hydration improves usefulness.

Replication improves survivability.

---

# Hydration Versus Caching

Hydration and Caching are separate concerns.

---

## Hydration

Intentional acquisition of knowledge.

Example:

```text
Mesh assigns collection hydration.
```

---

## Caching

Emergent acquisition of knowledge.

Example:

```text
Repeated Requests

        ↓

Local Cache
```

---

# Cache Promotion

Observed usage may influence future topology decisions.

Example:

```text
Travel Collection

90% Request Volume
```

may result in:

```text
Additional Replication

Additional Hydration

Additional Cache Promotion
```

within the mesh.

---

## Principle

Caching may influence replication decisions.

Caching does not determine authority.

---

# Replication Set Integration

Replication Sets are internal fabric constructs.

Replication Sets support:

```text
Placement

Recovery

Replication

Distribution
```

of Knowledge Artefacts.

---

## Principle

Replication Sets are mesh implementation concerns.

Replication Sets are not public Knowledge Fabric artefacts.

---

# Bootstrap Sequence

A typical bootstrap sequence is:

```text
Node Start

        ↓

Dependency Validation

        ↓

Mesh Join

        ↓

Capability Advertisement

        ↓

Hydration

        ↓

Replication Assignment

        ↓

Operational
```

---

## Dependency Validation

Nodes should validate required dependencies before becoming operational.

Examples:

```text
Storage

AI Providers

Governance Services

Registry Services

Mesh Connectivity
```

---

# Global Accessibility Principle

Knowledge Artefacts remain globally addressable regardless of:

```text
Hydration

Caching

Replication

Physical Location
```

---

## F:10.15 Finding

Nodes may join the Lattice Fabric with no local Knowledge Artefacts.

Participation within the fabric is based upon capability availability and mesh accessibility rather than preloaded knowledge.

Knowledge may be hydrated on demand through discovery, subscriptions, collections, perspectives, snapshots, replication assignments and mesh allocation policies.

The primary requirement for participation is access to the Knowledge Fabric rather than possession of the Knowledge Fabric.

---

## F:10.16 Finding

Hydration, caching and replication are independent concerns.

Hydration improves usefulness.

Caching improves performance.

Replication improves resilience and survivability.

Knowledge authority remains independent from all three.

---

## F:10.17 Finding

Hydration should be driven by capability responsibilities, operational requirements and observed usage patterns without introducing artificial ownership boundaries within the Knowledge Fabric.


# 14. Mesh Placement Policies

## F:10.16

Knowledge placement within the Lattice Fabric is policy-driven and evidence-informed.

The mesh continuously evaluates placement decisions using observed operational behaviour while preserving Knowledge Fabric semantics.

---

## Foundational Principle

Knowledge placement is an operational concern.

Knowledge placement must not alter:

```text
Knowledge Meaning

Knowledge Authority

Knowledge Visibility

Knowledge Relationships

Knowledge Understanding
```

---

## Principle

The mesh determines:

```text
Where Knowledge Lives

Where Knowledge Replicates

Where Knowledge Hydrates

Where Knowledge Caches
```

through Placement Policies.

---

## Policy-Driven Placement

Placement should be controlled through declarative policies.

Policies determine:

```text
Hydration

Caching

Replication

Migration

Recovery

Resilience
```

behaviour.

---

## Evidence-Informed Decisions

Placement policies may utilise evidence gathered from the mesh.

Examples:

```text
Resource Usage

Request Volumes

Cache Hit Rates

Hydration Success

Latency

Replication Health

Failure History

Governance Constraints

Collection Usage

Perspective Usage
```

---

## Principle

Evidence informs placement decisions.

Policies govern placement decisions.

---

# Placement Policy Categories

## Resource Policy

Determines placement according to:

```text
Memory

Storage

Network

CPU

GPU

Bandwidth
```

availability.

---

### Example

Large Engram Estates may be placed upon:

```text
High Memory Nodes
```

while lightweight assertions may be distributed more broadly.

---

## Locality Policy

Optimises knowledge placement near expected consumers.

Examples:

```text
Region

Office

Site

Tenant

Operational Group
```

---

### Example

Finance-related artefacts may be proactively hydrated near finance-heavy workloads.

---

## Capability Policy

Optimises placement according to advertised node capabilities.

Examples:

```text
Knowledge Stewardship

Discovery

Understanding

Mesh Re-Evaluation
```

---

### Example

Understanding-heavy knowledge may be hydrated near Understanding services.

---

## Usage Policy

Optimises placement according to observed usage.

Examples:

```text
Access Frequency

Query Frequency

Traversal Frequency

Collection Frequency

Engram Consumption
```

---

### Example

Frequently accessed Collections may be promoted into additional caches or replication sets.

---

## Resilience Policy

Optimises placement according to survivability targets.

Examples:

```text
Minimum Replica Count

Preferred Replica Count

Recovery Objectives

Fault Domains
```

---

## Governance Policy

Restricts placement according to governance requirements.

Examples:

```text
Classification

Trust Level

Authority Level

Jurisdiction

Placement Rules
```

---

## Cost Policy

Allows operational trade-offs between:

```text
Performance

Replication

Storage

Bandwidth

Compute
```

consumption.

---

# Placement Actions

Policies may result in:

```text
Hydration

Cache Promotion

Cache Eviction

Replication

Replication Reduction

Migration

Recovery Placement

Service Co-Location
```

---

## Cache Promotion

Cache activity may influence future placement decisions.

Example:

```text
Collection

        ↓

Repeated Access

        ↓

Persistent Cache

        ↓

Candidate Replication
```

---

## Principle

Caching may influence replication.

Caching does not determine replication.

Placement policies remain authoritative.

---

# Placement Neutrality

Placement policies must not introduce artificial fabric hierarchy.

---

## Examples Of Invalid Placement Assumptions

```text
Travel Node

Finance Node

Research Node

Governance Node
```

as exclusive ownership boundaries.

---

## Principle

Knowledge remains globally addressable regardless of placement.

Knowledge placement must not create semantic partitions within the Knowledge Fabric.

---

# Service Placement

Fabric Services may participate in placement policies.

Examples:

```text
Discovery

Understanding

Synaptic

Mesh Re-Evaluation
```

may be relocated, duplicated or scaled according to operational requirements.

---

## Principle

Service placement and knowledge placement are related but independent concerns.

---

# Dynamic Rebalancing

The mesh should continuously evaluate placement decisions.

Examples:

```text
Resource Pressure

Replica Loss

Usage Shifts

Node Failure

New Nodes

Hydration Patterns
```

may trigger placement re-evaluation.

---

## Principle

Knowledge placement is dynamic.

Static placement should be considered an implementation choice rather than a fabric requirement.

---

## F:10.18 Finding

Knowledge placement is policy-driven and evidence-informed.

The mesh continuously evaluates placement decisions using resource, locality, resilience, governance and usage policies without altering Knowledge Fabric semantics.

---

## F:10.19 Finding

Knowledge placement, hydration, caching and replication are independent but cooperating concerns.

Each serves a distinct operational purpose and should be controlled through explicit mesh policies.

---

## F:10.20 Finding

Knowledge must remain globally addressable regardless of physical placement.

Operational placement decisions must not introduce artificial ownership boundaries or semantic partitions within the Knowledge Fabric.

---

## F:10.21 Finding

The Distributed Fabric should continuously rebalance knowledge and service placement in response to changing operational conditions while preserving logical fabric unity.

---


# 15. Node Lifecycle

## F:10.17

Nodes are not permanent members of the Distributed Fabric.

Nodes participate in the mesh through a lifecycle model consisting of:

```text
Bootstrap

Join

Operate

Suspend

Disconnect

Reconnect

Recover

Retire
```

The fabric must tolerate transitions between lifecycle states without requiring reconstruction of the Knowledge Fabric.

---

# Node Lifecycle Model

```text
Bootstrap
    ↓

Join
    ↓

Advertise
    ↓

Hydrate
    ↓

Operate
    ↓

Suspend / Disconnect
    ↓

Reconnect
    ↓

Reconcile
    ↓

Operate

or

Retire
```

---

# Bootstrap

## Purpose

Prepare a Node for participation within the mesh.

---

## Bootstrap Activities

Examples:

```text
Load Configuration

Validate Storage

Validate AI Providers

Validate Governance Access

Validate Registry Access

Validate Mesh Connectivity

Establish Identity
```

---

## Principle

A Node must validate required dependencies before entering the mesh.

---

## Bootstrap Outcome

```text
Ready To Join

or

Not Ready
```

---

# Join

## Purpose

Become a recognised member of the mesh.

---

## Join Activities

```text
Mesh Discovery

Identity Registration

Capability Advertisement

Lease Allocation

Mesh Validation
```

---

## Principle

Nodes join the fabric as capability providers rather than infrastructure resources.

---

# Capability Advertisement

Nodes advertise the capabilities they provide.

Examples:

```text
Knowledge Stewardship

Discovery

Understanding

Synaptic

Mesh Re-Evaluation
```

---

## Principle

Capabilities determine participation.

Node type does not determine participation.

---

# Operate

## Purpose

Participate normally in the Knowledge Fabric.

---

## Operational Activities

```text
Knowledge Stewardship

Discovery

Understanding

Replication

Hydration

Re-Evaluation

Caching

Governance Enforcement
```

---

## Principle

During operation, responsibilities may change.

The mesh may dynamically assign:

```text
Hydration

Replication

Recovery

Caching

Placement
```

responsibilities.

---

# Suspend

## Purpose

Temporarily withdraw from active participation.

---

## Planned Suspension

Examples:

```text
Maintenance

Upgrade

Migration

Operational Shutdown
```

---

## Suspension Activities

```text
Lease Withdrawal

Responsibility Transfer

Replication Verification

Drain Active Work
```

---

## Principle

Planned suspension should not result in knowledge loss.

The mesh should redistribute responsibilities prior to node suspension.

---

# Disconnect

## Purpose

Represent unplanned loss of contact.

---

## Examples

```text
Network Failure

Power Failure

System Failure

Partition Event
```

---

## Detection

The mesh detects disconnects through:

```text
Lease Expiry

Heartbeat Failure

Capability Loss
```

---

## Principle

Disconnect is expected behaviour within a distributed fabric.

---

# Reconnect

## Purpose

Restore participation within the mesh.

---

## Reconnection Activities

```text
Lease Restoration

Capability Validation

Hydration Review

Replication Review

Knowledge Reconciliation
```

---

## Principle

Reconnect does not imply immediate operational status.

Reconciliation must complete before normal participation resumes.

---

# Recovery

## Purpose

Restore capabilities after failure.

---

## Examples

```text
Node Replacement

Cloud Recovery

Hardware Replacement

Workload Relocation
```

---

## Recovery Activities

```text
Hydration

Replication Assignment

Responsibility Reallocation

Knowledge Reconciliation
```

---

## Principle

Recovery restores capability rather than ownership.

Knowledge remains a fabric concern.

---

# Retirement

## Purpose

Permanently remove a node from the mesh.

---

## Retirement Activities

```text
Lease Withdrawal

Responsibility Transfer

Replication Verification

Identity Retirement

Capability Withdrawal
```

---

## Principle

Knowledge must remain available after retirement.

Retirement must not create knowledge loss.

---

# Lease Model

Nodes participate through leases.

---

## Lease Purpose

Leases allow the mesh to determine:

```text
Reachability

Availability

Capability Presence
```

---

## Lease Behaviour

### Active

Node remains available.

---

### Expired

Node considered unavailable.

---

### Renewed

Node remains active.

---

## Principle

Leases are indicators of participation rather than indicators of health.

---

# Responsibility Transfer

Responsibilities are fabric-managed.

Examples:

```text
Replication

Hydration

Recovery

Caching

Re-Evaluation
```

may move between nodes.

---

## Principle

Responsibilities belong to the mesh.

Nodes perform responsibilities on behalf of the mesh.

---

# Planned Shutdown

Planned shutdown should occur progressively.

---

## Example

```text
Transfer Responsibilities

Verify Replication

Drain Active Workloads

Withdraw Lease

Shutdown
```

---

## Principle

Planned node shutdown should not interrupt fabric operation.

Temporary performance degradation may occur, but knowledge integrity must be preserved.

---

# Mesh Sleep

The fabric may enter low-activity states.

---

## Purpose

Support:

```text
Developer Environments

Test Deployments

Edge Deployments

Power-Constrained Environments
```

---

## Sleep Behaviour

```text
Reduce Activity

Reduce Replication

Pause Re-Evaluation

Retain Knowledge
```

---

## Principle

Sleep preserves fabric state while reducing operational activity.

---

# Topology Change Principle

Topology changes must not alter:

```text
Knowledge Authority

Knowledge Availability

Knowledge Semantics

Discovery Semantics

Understanding Semantics
```

---

## Principle

The mesh changes.

The Knowledge Fabric remains logically continuous.

---

## F:10.22 Finding

Nodes participate in the Lattice Fabric through a lifecycle model of bootstrap, join, operate, suspend, disconnect, reconnect, recover and retire.

---

## F:10.23 Finding

Membership is lease-driven rather than permanently configured.

Node participation is determined through capability advertisement and lease renewal.

---

## F:10.24 Finding

Responsibilities belong to the mesh and may be reassigned dynamically between nodes throughout their lifecycle.

---

## F:10.25 Finding

Planned and unplanned node loss should result in graceful degradation and responsibility redistribution rather than knowledge loss.

---

## F:10.26 Finding

Topology change is an expected operational condition and must not alter the semantic behaviour of the Knowledge Fabric.

---

## F:10.27 Finding

The Distributed Fabric should preserve logical continuity through node join, failure, recovery and retirement events while maintaining a single logical Knowledge Fabric.

# 16. Mesh Decision-Making Rules

## F:10.18

The Distributed Fabric continuously makes operational decisions regarding:

```text
Hydration

Caching

Replication

Migration

Recovery

Responsibility Assignment

Service Placement
```

through policy-driven and evidence-informed decision making.

---

# Foundational Principle

Knowledge semantics are not determined through mesh decision making.

Mesh decision making determines:

```text
Where Knowledge Lives

Where Knowledge Moves

How Knowledge Survives

How Knowledge Is Accessed
```

without altering:

```text
Knowledge Meaning

Knowledge Authority

Knowledge Provenance

Knowledge Relationships

Knowledge Understanding
```

---

# Decision Hierarchy

Fabric decisions follow a hierarchy.

```text
Governance

        ↓

Policies

        ↓

Evidence

        ↓

Operational Decision
```

---

## Principle

Policies are authoritative.

Evidence informs policy execution.

---

# Policy Evaluation Model

The mesh continuously evaluates:

```text
Node State

Capability Availability

Resource Availability

Request Patterns

Replication Health

Knowledge Locality

Governance Requirements
```

and applies placement policies accordingly.

---

# Decision Categories

## Hydration Decisions

Determine:

```text
What should be acquired?

Where should it be acquired?

When should hydration occur?
```

---

## Replication Decisions

Determine:

```text
What should replicate?

How many copies should exist?

Where should replicas reside?
```

---

## Cache Decisions

Determine:

```text
What should remain local?

What should be evicted?

What should be promoted?
```

---

## Placement Decisions

Determine:

```text
Where knowledge should reside.

Where services should execute.

Where responsibilities should move.
```

---

## Recovery Decisions

Determine:

```text
How replica counts are restored.

How capabilities recover.

How service continuity is maintained.
```

---

# Evidence Sources

The mesh may utilise evidence obtained from:

```text
Resource Usage

Memory Pressure

CPU Usage

Storage Usage

Network Utilisation

Latency

Access Patterns

Query Volumes

Traversal Volumes

Discovery Activity

Understanding Activity

Hydration Activity

Cache Hit Rates

Cache Miss Rates

Replication Health

Failure Events

Recovery Events
```

---

## Principle

Evidence does not directly make decisions.

Evidence provides operational telemetry for policy evaluation.

---

# Resource Policy

## Purpose

Optimise utilisation of:

```text
Memory

Storage

CPU

GPU

Bandwidth
```

resources.

---

## Candidate Behaviour

Large knowledge estates may be preferentially replicated onto nodes possessing:

```text
Higher Capacity

Higher Availability

Higher Reliability
```

resources.

---

# Locality Policy

## Purpose

Reduce latency by placing knowledge nearer anticipated consumers.

---

## Candidate Inputs

```text
Region

Site

Office

Tenant

Operational Domain
```

---

## Principle

Locality improves performance.

Locality does not create ownership.

---

# Capability Policy

## Purpose

Align knowledge with node capabilities.

---

## Examples

```text
Discovery

Understanding

Knowledge Stewardship

Mesh Re-Evaluation
```

may influence local hydration behaviour.

---

## Principle

Capabilities influence placement.

Capabilities do not define authority.

---

# Usage Policy

## Purpose

Respond to observed demand.

---

## Candidate Inputs

```text
Queries

Discovery Sessions

Traversals

Engram Usage

Collection Usage

Relationship Traversal Rates
```

---

## Example

```text
Collection

        ↓

High Usage

        ↓

Cache Promotion

        ↓

Replication Candidate
```

---

## Principle

Observed demand may influence future placement decisions.

---

# Governance Policy

## Purpose

Enforce handling requirements.

---

## Candidate Constraints

```text
Classification

Sensitivity

Jurisdiction

Authority Level

Trust Requirements
```

---

## Principle

Governance may restrict placement options.

---

# Resilience Policy

## Purpose

Maintain survivability of knowledge.

---

## Candidate Inputs

```text
Replica Count

Failure Domains

Node Health

Mesh Health

Recovery Objectives
```

---

## Principle

Knowledge should remain available despite node loss.

---

# Cost Policy

## Purpose

Balance:

```text
Performance

Availability

Storage Cost

Bandwidth Cost

Compute Cost
```

against operational objectives.

---

## Principle

Cost may influence placement.

Cost must not compromise knowledge integrity.

---

# Placement Actions

Policies may produce:

```text
Hydrate

Replicate

Migrate

Promote Cache

Evict Cache

Assign Responsibility

Remove Responsibility

Create Replica

Retire Replica

Move Service
```

---

# Dynamic Rebalancing

The mesh should continuously re-evaluate placement decisions.

---

## Triggers

Examples:

```text
Node Failure

Node Join

Node Retirement

Replica Loss

Resource Pressure

Usage Changes

Governance Changes

Hydration Patterns
```

---

## Principle

Knowledge placement is dynamic.

Knowledge authority is not.

---

# Policy Override Rules

Conflicting policies must be resolved deterministically.

---

## Priority Order

Candidate ordering:

```text
Governance

        ↓

Resilience

        ↓

Capability

        ↓

Locality

        ↓

Usage

        ↓

Cost
```

---

## Principle

Knowledge integrity, governance and survivability take precedence over optimisation.

---

# Fabric Optimisation Principle

Operational optimisation is encouraged.

Semantic optimisation is prohibited.

---

## Examples Of Valid Optimisation

```text
Hydration

Caching

Replication

Migration

Locality Optimisation
```

---

## Examples Of Invalid Optimisation

```text
Artificial Knowledge Boundaries

Mandatory Ownership Domains

Semantic Partitioning

Topology-Driven Knowledge Segregation
```

---

## Principle

Optimisation must improve operation without reducing fabric capability.

---

## F:10.28 Finding

Mesh decision making is policy-driven and evidence-informed.

Policies remain authoritative while operational evidence provides decision-making inputs.

---

## F:10.29 Finding

Hydration, caching, replication, migration and recovery are determined through placement policies rather than static ownership or topology assumptions.

---

## F:10.30 Finding

Knowledge placement is dynamic while knowledge authority remains stable.

Operational decisions may change where knowledge resides without changing what that knowledge means.

---

## F:10.31 Finding

Operational optimisation must not create artificial semantic partitions or ownership boundaries within the Knowledge Fabric.

---

## F:10.32 Finding

Knowledge integrity, governance and resilience take precedence over locality, performance and cost optimisation decisions.


# RegistryHub Integration Note

## Status

Emerging Architectural Concern

Requires Future Investigation

---

## Observation

Several Registry Artefacts are consumed by both:

```text
Chorais
```

and:

```text
Lattice
```

including:

```text
Perspectives

Lenses

Reasoning Goals

Understanding Strategies
```

---

## Potential Direction

RegistryHub may evolve into a shared ecosystem capability in the same manner that the Governance Framework is emerging as a shared ecosystem capability.

---

## Candidate Shared Model

```text
Governance Framework
        ↑
        │

RegistryHub
        ↑
        │

Abyss  ←→  Lattice  ←→  Chorais
```

---

## Potential Benefits

Shared registry ownership could provide:

```text
Single Definition Source

Shared Governance

Version Consistency

Cross-Fabric Compatibility

Reduced Duplication
```

---

## Open Question

Should RegistryHub become:

```text
A Chorais Capability

or

A Shared Ecosystem Fabric
```

consumed equally by:

```text
Chorais

Lattice

Abyss

Governance
```

?

---

## Future Concern

Further investigation required once:

```text
F:10 Distributed Fabric Model

F:11 Knowledge Exchange Model

F:12 Operational Model
```

have been completed.




# Open Questions Register

## F10-OQ1 - RegistryHub Ownership Model

Several artefacts consumed by Lattice are currently modelled as Registry artefacts.

Examples:

```text
Perspectives

Lenses

Reasoning Goals

Understanding Strategies
```

It remains unresolved whether RegistryHub should ultimately exist as:

```text
Chorais Capability
```

or as:

```text
Shared Ecosystem Capability
```

consumed by multiple fabrics.

Current Status:

Open

---

## F10-OQ2 - Mesh Discovery Mechanism

Multiple node discovery approaches remain viable.

Examples:

```text
Registry Lookup

Introducer Nodes

Federation Services

Hybrid Discovery
```

The preferred mesh discovery mechanism remains unresolved.

Current Status:

Open

---

## F10-OQ3 - Re-Evaluation Placement

Mesh Re-Evaluation has emerged as a first-class fabric capability.

The optimal deployment model remains unresolved.

Options include:

```text
Distributed

Dedicated Nodes

Hybrid
```

Current Status:

Open

---

## F10-OQ4 - Knowledge Locality Optimisation

The balance between:

```text
Hydration

Caching

Replication
```

requires further investigation.

The precise conditions under which knowledge should transition between these states remains undefined.

Current Status:

Open

---

## F10-OQ5 - Policy Framework Representation

Placement Policies have been identified as foundational fabric behaviours.

The representation of:

```text
Policies

Rules

Thresholds

Evidence Inputs
```

remains undefined.

Current Status:

Open

---

## F10-OQ6 - Understanding Locality

Current preference is to execute Understanding close to knowledge.

The precise trade-offs between:

```text
Knowledge Movement

Service Movement

Engram Generation
```

require further investigation.

Current Status:

Open

---

## F10-OQ7 - Mesh Sleep Behaviour

Sleep behaviour has been identified for:

```text
Developer Installations

Constrained Deployments

Edge Environments
```

The exact operational semantics remain undefined.

Current Status:

Open

---

## F10-OQ8 - Distributed Governance Integration

Governance has been treated as a shared ecosystem capability.

The precise interaction between:

```text
Governance

Knowledge Placement

Replication

Hydration

Re-Evaluation
```

requires further modelling.

Current Status:

Open

---


# Future Concerns Register

## F10-FC1

Cross-Mesh Federation

Current Distributed Fabric discussions assume:

```text
Single Mesh
```

Future support for:

```text
Mesh Federation

Federated Discovery

Cross-Mesh Knowledge Access

Cross-Mesh Replication
```

requires dedicated investigation.

Likely addressed during:

```text
F:11 Knowledge Exchange
```

---

## F10-FC2

Global Placement Optimisation

Future implementations may support advanced placement optimisation using:

```text
Usage Analysis

Prediction

Behavioural Patterns

Knowledge Demand Forecasting
```

Deferred until operational architecture work.

---

## F10-FC3

Knowledge Distribution Networks (KDN)

Distributed placement increasingly resembles a:

```text
Knowledge Distribution Network
```

similar in concept to a Content Distribution Network.

Future investigation may formalise:

```text
Knowledge Edge Nodes

Knowledge Locality

Knowledge Distribution Strategies
```

Deferred.

---

## F10-FC4

Autonomous Mesh Placement

Future versions of the fabric may support:

```text
Self-Optimising Placement

Self-Healing Allocation

Autonomous Hydration

Autonomous Replication
```

based on observed mesh behaviour.

Deferred.

---

## F10-FC5

Specialised Node Classes

The current model is capability-driven.

Future implementations may introduce:

```text
Knowledge Stewardship Nodes

Discovery Nodes

Understanding Nodes

Re-Evaluation Nodes
```

as operational deployment patterns.

These remain implementation concerns rather than fabric requirements.

Deferred.

---

## F10-FC6

Large-Scale Fabric Operation

Operational characteristics for fabrics containing:

```text
Billions Of Assertions

Billions Of Relationships

Millions Of Engrams

Millions Of Collections
```

remain outside the scope of the current interview.

Deferred to:

```text
F:12 Operational Model
```

---

## F10-FC7

Knowledge Lifecycle Analytics

Future support for:

```text
Knowledge Heat Maps

Relationship Density Analysis

Engram Consumption Metrics

Knowledge Activity Scoring
```

remains undefined.

Deferred.

---

## F10-FC8

RegistryHub As Shared Fabric

Emerging evidence suggests RegistryHub may become a shared ecosystem capability alongside Governance.

Potential future consumers include:

```text
Chorais

Lattice

Governance

Abyss
```

Further investigation required following completion of:

```text
F:11 Knowledge Exchange

F:12 Operational Model
```

---

## F10-FC9

Distributed Understanding Meshes

Future deployments may support:

```text
Understanding Farms

Reasoning Pools

Engram Processing Clusters

Distributed Cognition Services
```

building upon the current Understanding capability model.

Deferred.

---

## F10-FC10

Distributed Knowledge Stewardship

Future implementations may allow:

```text
Stewardship Delegation

Stewardship Elections

Dynamic Stewardship Assignment
```

where stewardship becomes a mesh capability rather than a node capability.

Deferred pending operational modelling.


---

## F10-FC11

Multi-Lattice Fabrics

The current Distributed Fabric Model assumes
a single logical Lattice.

Future support for:

```text
Multiple Lattices

Cross-Lattice Discovery

Cross-Lattice Understanding

Lattice Federation

Knowledge Exchange
```

is addressed in:

```text
F:11 Knowledge Exchange Model
```
# ECOS-F Shared Understanding
## F:5 - Engram Model
### Version 1

**Status:** Discovery Draft

**Purpose:** Establish a shared conceptual understanding of Engrams, Understanding Traces, Engram Evolution, Understanding Provenance, Engram Governance and how Engrams participate within the Knowledge Fabric.

---

# 1. Scope

This interview focuses on:

```text
What an Engram is.

What an Engram contains.

What an Engram owns.

How Engrams are created.

How Engrams evolve.

How Engrams relate to Assertions.

How Engrams relate to Relationships.

How Engrams relate to Perspectives.

How Engrams participate in future
Understanding operations.
```

---

# 2. Foundational Principle

Assertions represent:

```text
Knowledge
```

Relationships represent:

```text
Meaning Between Knowledge
```

Lenses represent:

```text
How Understanding Occurs
```

Perspectives represent:

```text
Why Understanding Occurs
```

Engrams represent:

```text
What Was Understood
```

---

# 3. Engram Definition

## F:5.1

An Engram is a persistent understanding trace.

An Engram records the outcome of an Understanding event performed over one or more:

```text
Assertions

Relationships

Existing Engrams
```

and preserves the resulting understanding for future use.

---

## Biological Inspiration

The term Engram intentionally aligns with the neurological concept of a memory trace.

An Engram is not simply a collection of facts.

An Engram represents:

```text
A persistent understanding created from
the interpretation of knowledge.
```

---

## Principle

```text
Assertions
    = What is known

Relationships
    = What is connected

Engrams
    = What is understood
```

---

# 4. Engrams Are Understanding Artefacts

An Engram is not:

```text
Knowledge

A Lens

A Perspective

A Relationship
```

An Engram is:

```text
A persistent understanding artefact
derived from knowledge.
```

---

## Important Distinction

Two Engrams may reference:

```text
The same Assertions

The same Relationships
```

while reaching different understandings.

This aligns with the previously established principles of:

```text
Perspective Divergence

Cognitive Dissonance

Alternative Understandings
```

without modifying the underlying Knowledge Fabric.

---

# 5. Engram Inputs

An Understanding event may consume:

```text
Assertions

Relationship Assertions

Relationships

Existing Engrams
```

to create a new Engram.

---

## Knowledge Sources

Engrams should primarily contain references rather than copies of Knowledge Structures.

Examples:

```text
Assertion References

Relationship References

Engram References
```

The authoritative source remains:

```text
Lattice Knowledge
```

rather than the Engram itself.

---

## Security Principle

An Engram should not become an independent source of truth.

Engrams derive understanding from existing knowledge structures.

Engrams should not introduce independent Assertions which cannot be traced back to source knowledge or source understanding artefacts.

This preserves:

```text
Traceability

Authority

Auditability

Knowledge Provenance
```

throughout the Knowledge Fabric.

---

# 6. Understanding Events

## F:5.2

Understanding creates Engrams.

An Understanding Event represents the process of interpreting knowledge and understanding artefacts to derive new understanding.

---

### Conceptual Model

```text
Knowledge
        ↓

Understanding
        ↓

Engram
```

---

### Higher-Order Understanding

Engrams may participate in future Understanding events.

Example:

```text
Engram A

Engram B

Engram C

        ↓

Understanding

        ↓

Engram D
```

---

### Principle

Understanding is recursive.

Engrams may become inputs to future Understanding.

---

# 7. Engram Evolution

Engram combination should not be viewed as simple aggregation.

---

## Not Aggregation

This:

```text
Engram A
+
Engram B
```

does not automatically produce:

```text
Union(A,B)
```

---

## Evolution

Instead:

```text
Engram A

Engram B

        ↓

Understanding

        ↓

Engram C
```

creates:

```text
A new Understanding Trace
```

derived from all supplied inputs.

---

### Principle

```text
Engram Composition
    =
Understanding Event

not

Aggregation Event
```

---

## Candidate Finding

When multiple Engrams participate in the same Understanding Event, the resulting Engram represents a new understanding rather than a mechanical composition of previous Engrams.

---

# 8. No Combinatorial Explosion

Given:

```text
E1
E2
E3
```

Understanding produces:

```text
E4
```

using the complete supplied input set.

---

The Understanding process does not automatically generate:

```text
E1E2

E1E3

E2E3

E1E2E3
```

or any other permutation.

---

### Principle

The Understanding Event is evaluated once across all supplied inputs.

The resulting Engram represents the understanding derived from the complete input set at the moment of analysis.

---

# 9. Perspective Provenance

Perspective provenance and Perspective ownership are not identical concepts.

---

## Perspective Contributors

An Engram may record:

```text
Family Perspective

Weather Perspective

Governance Perspective
```

as contributing Perspectives.

---

## Perspective Identity

An Engram may also record:

```text
Primary Perspective

Composite Perspective

No Perspective
```

depending upon how the Understanding Event was performed.

---

### Important Observation

It remains valid for an Engram to exist without a Perspective.

Examples:

```text
Global Knowledge Collections

User Curated Knowledge Sets

Shared Reference Engrams
```

where no single viewpoint dominates the understanding.

---

## Candidate Position

An Engram may possess:

```text
Perspective Identity

Perspective Provenance

Perspective Contributors
```

as separate concerns.

---

# 10. Lens Provenance

Lens provenance and Perspective provenance are separate.

---

## Lens Chain

An Understanding Event may use:

```text
Lens A

Lens B

Lens C
```

to derive understanding.

---

## Provenance Recording

An Engram may record:

```text
Lens Chain

Lens Versions

Execution Ordering
```

used during Understanding.

---

### Purpose

Lens provenance supports:

```text
Replay

Reconstruction

Governance

Audit

Challenge
```

of resulting understanding.

---

## Optional Recording

Lens provenance may be:

```text
Full

Partial

Unavailable
```

depending upon Engram type and creation mechanism.

---

# 11. Engram Governance

Engrams are governable artefacts.

---

## Candidate Operations

```text
Approve

Authorise

Restrict

Publish

Share

Ratify

Challenge

Archive
```

---

## Governance Independence

An Engram may possess governance state independent from the Assertions it references.

Example:

```text
Accepted Assertions

Experimental Engram
```

is valid.

---

Likewise:

```text
Accepted Assertions

Authorised Engram
```

is also valid.

---

# 12. Engram Attribution

Engrams require attribution.

---

## Candidate Attribution

```text
Created By

Updated By

Curated By

Approved By

Authorised By
```

---

## Distributed Fabric Considerations

In distributed environments:

```text
User

Organisation

Collection

Mesh Node

Understanding Engine
```

may all contribute provenance information.

---

## Principle

Every Engram should be attributable.

---

# 13. Engram Ownership

Ownership and attribution are distinct.

---

## Creator

Responsible for initiating creation.

---

## Understanding Engine

Responsible for constructing the Engram.

---

## Collection

Responsible for housing the Engram.

---

## Lattice

Responsible for:

```text
Persistence

Retrieval

Transport
```

of Engram artefacts.

---

# 14. Engram Mutability

Engrams may possess preservation semantics.

---

## Candidate Modes

```text
Mutable

Immutable

Historical

Snapshot

Materialised

Transient

Reconstructable
```

---

## Mutability Principle

Low-confidence exploratory Engrams may be highly mutable.

Highly governed Engrams may be immutable.

---

## History

Even mutable Engrams may maintain:

```text
Change History

Lineage

Evolution History
```

to preserve auditability.

---

# 15. Engram Trust Model

Engrams may possess independent trust characteristics.

---

## Candidate Trust Metadata

```text
Confidence

Authority

Fact Status

Acceptance State

Approval State
```

---

### Principle

Trust in an Engram is not automatically derived from trust in its source Assertions.

---

# 16. Engram Scope

An Engram may contain or reference:

```text
Assertions

Relationship Assertions

Relationships

Engrams
```

simultaneously.

---

### Principle

An Engram represents understanding over knowledge structures rather than merely a collection of one specific artefact type.

---

# 17. Current Position

Current conceptual model:

```text
Knowledge
        ↓

Perspective
        ↓

Lens Chain
        ↓

Understanding
        ↓

Engram

        ↓

Understanding
        ↓

Engram

        ↓

Understanding
        ↓

Engram
```

Understanding therefore operates not only on Knowledge, but also on existing Understanding.

---

Additional Findings described from here


# F:5.8 - Engram Relationships

### Status

Candidate Finding

### Principle

Engrams participate directly within the Knowledge Fabric.

Engrams are not merely outputs of Understanding.

Engrams are first-class Understanding Artefacts capable of participating in relationship modelling and correlation.

---

## Relationship Abstraction

Relationships are not restricted to Assertions.

Relationships may exist between:

```text
Assertion ↔ Assertion

Assertion ↔ Engram

Engram ↔ Engram
```

allowing Synaptic to operate at the most appropriate level of abstraction.

---

### Examples

```text
Family Holiday Engram
    supported_by
Travel Booking Engram
```

```text
Governance Engram
    contradicts
Engineering Engram
```

```text
Meteorological Engram
    overlaps
Tourism Engram
```

---

## Relationship Meaning

A Relationship does not merely indicate that two things are connected.

A Relationship describes:

```text
Why

and

How
```

two knowledge structures are connected.

Examples:

```text
supports

contradicts

overlaps

depends_on

corroborates
```

therefore represent meaning rather than simple linkage.

---

## Synaptic Participation

Synaptic may establish, maintain, strengthen and evolve relationships involving Engrams.

Examples:

```text
Assertion ↔ Engram

Engram ↔ Engram
```

may be more meaningful than large numbers of low-value Assertion-level relationships.

---

## Relationship Sprawl Reduction

Engrams provide a mechanism for managing large-scale relationship complexity.

Instead of:

```text
Thousands of low-level relationships
```

Synaptic may establish:

```text
Higher-order Understanding Relationships
```

between Engrams.

This enables:

```text
Reduced Relationship Proliferation

Improved Explainability

Perspective-Aware Correlation

Explicit Modelling Of Divergence
```

without duplicating Assertions.

---

## Finding F:5.8

Engrams are first-class participants in the Knowledge Fabric.

Synaptic may establish and maintain relationships involving Engrams at the same level of importance as Assertion relationships when doing so improves understanding, reasoning and explainability.

---

# F:5.9 - Engram Challenge, Review and Reconstitution

### Status

Candidate Finding

### Principle

Assertions and Engrams are challenged independently.

An Engram should not automatically become invalid because one of its source Assertions changes.

---

## Assertion Challenge

An Assertion may be:

```text
Corrected

Challenged

Superseded

Removed

Reclassified
```

without immediately reconstructing all dependent Engrams.

---

## Dependency Preservation

Immediate reconstruction of all dependent Engrams would create:

```text
Excessive Fabric Churn

Dependency Explosion

Performance Collapse
```

within large Knowledge Fabrics.

---

## Engram Affected State

When source Knowledge changes:

```text
Engram
```

may be marked:

```text
Affected

Stale

Review Required

Rebuild Eligible
```

rather than immediately rebuilt.

---

## Reconstitution

An Engram may be reconstituted using:

```text
Current Assertions

Current Relationships

Current Source Engrams

Current Understanding Semantics
```

to create a revised understanding.

---

## Preservation Semantics

The result of reconstitution depends upon the Engram Preservation Model.

Examples:

```text
Replace Existing Engram

Create New Version

Update Existing Engram

Create Historical Snapshot

Create Branch
```

---

## Challenge Principle

A challenge to Knowledge does not directly challenge the Engram.

A challenge to Knowledge creates the possibility that existing understanding should be re-evaluated.

---

## Finding F:5.9

Knowledge challenges and Understanding challenges are separate concerns.

Changes to Assertions may trigger review, reconstruction or evolution of dependent Engrams according to their governance and preservation characteristics.

---

# F:5.10 - Engram Decay and Dormancy

### Status

Candidate Finding

### Principle

Engrams may change in relevance over time.

Decay does not necessarily imply deletion.

---

## Biological Inspiration

Similar to biological memory traces, Engrams may become:

```text
Active

Inactive

Dormant

Archived
```

while remaining reconstructable.

---

## Resource Considerations

In constrained deployments:

```text
Memory

Storage

Compute
```

may require Understanding Artefacts to be managed differently over time.

---

## Candidate Decay States

```text
Frequently Used

Active

Inactive

Dormant

Archived
```

---

## Decay Outcomes

Decay may influence:

```text
Priority

Retrieval Speed

Materialisation State

Caching Behaviour

Discovery Ranking
```

without destroying the Understanding itself.

---

## Reconstruction

Dormant or decayed Engrams may remain:

```text
Addressable

Discoverable

Reconstructable
```

depending upon preservation settings.

---

## Finding F:5.10

Engrams may transition between active and dormant states without losing their identity. Decay primarily affects accessibility, prioritisation and materialisation rather than the existence of the Understanding itself.

---

# F:5.11 - Engram Discovery and Retrieval

### Status

Candidate Finding

### Principle

Engrams are discoverable artefacts within the Knowledge Fabric.

Users, Understanding Engines and Synaptic may all utilise Engrams during retrieval operations.

---

## Understanding-First Retrieval

An Understanding Engine may choose to retrieve:

```text
Engrams First
```

rather than querying individual Assertions.

Example:

```text
Query
        ↓

Engram
        ↓

Assertions
        ↓

Relationships
```

This may significantly reduce retrieval costs.

---

## User Discovery

Engrams may be discoverable directly by users.

Examples:

```text
Family Holiday 2026

Project Atlas Governance Review

Provider Risk Analysis
```

represent useful Understanding Artefacts independently of their source Assertions.

---

## Fabric Discovery

Engrams participate in:

```text
Discovery

Correlation

Referencing

Relationship Modelling

Understanding Navigation
```

alongside:

```text
Assertions

Relationships
```

within Lattice.

---

## Engram As Retrieval Optimisation

Materialised Engrams may act as:

```text
Understanding Cache

Knowledge Rollup

Prefetched Understanding Set
```

allowing large numbers of related Assertions to be retrieved efficiently.

---

## Finding F:5.11

Engrams are discoverable first-class artefacts within the Knowledge Fabric and may participate directly in user retrieval, Understanding workflows and Synaptic correlation.

---

# F:5.12 - Engram Boundaries, Partitioning and Composition

### Status

Candidate Finding

### Principle

An Engram should represent a coherent understanding.

An Engram should not grow indefinitely.

---

## Boundary Indicators

Candidate indicators that an Engram should be reviewed include:

```text
Excessive Size

Excessive Complexity

Low Cohesion

Poor Retrieval Performance

Low Understanding Quality
```

---

## Partitioning

An Engram may be partitioned into smaller Engrams.

Example:

```text
Family History Engram
```

may become:

```text
Family Events Engram

Family Travel Engram

Family Relationships Engram
```

---

## Referential Preservation

Partitioning must not destroy identity.

The original Engram may remain as:

```text
Parent Engram

Umbrella Engram

Reference Engram
```

which points to the resulting child Engrams.

---

## Composition

Engrams may be composed through Understanding.

Examples:

```text
Travel Engram

Safety Engram

Accommodation Engram
```

may contribute to:

```text
Holiday Understanding Engram
```

through a new Understanding Event.

---

## Query-Driven Composition

Composition may be triggered by:

```text
User Requests

Understanding Operations

Knowledge Queries

Synaptic Correlation

Usage Patterns
```

where repeated access patterns suggest a higher-order understanding is useful.

---

## Understanding Principle

Engram Composition is a creative Understanding activity.

It is not a structural merge.

A new Engram represents a new memory trace derived from all supplied inputs.

---

## Finding F:5.12

Engrams may be partitioned or composed as Understanding evolves. Partitioning must preserve referential continuity, while composition creates new Understanding Artefacts rather than mechanically combining existing Engrams.

---



# Findings Register

## F:5.1

An Engram is a persistent understanding trace representing the outcome of a specific Understanding Event.

---

## F:5.2

Engram evolution is an Understanding Event rather than an aggregation event.

---

## F:5.3

Engrams may participate as both outputs and inputs of Understanding.

---

## F:5.4

Engrams are governable artefacts independent from the Assertions they reference.

---

## F:5.5

Perspective provenance, Lens provenance and Engram identity are separate concerns.

---

## F:5.6

An Engram may exist with one Perspective, multiple contributing Perspectives or no Perspective depending upon the Understanding Event which created it.

---

## F:5.7

Understanding over multiple Engrams should produce a single resulting Engram representing the complete Understanding Event rather than all possible permutations of the supplied source Engrams.


## F:5.8

Engrams are first-class participants in the Knowledge Fabric and may participate directly in Synaptic relationship modelling.

---

## F:5.9

Knowledge challenges and Understanding challenges are separate concerns.

---

## F:5.10

Engrams may decay, become dormant and later be reconstructed without losing their identity.

---

## F:5.11

Engrams are discoverable artefacts and may be used as retrieval, navigation and understanding optimisation structures.

---

## F:5.12

Engram composition and partitioning are Understanding operations which create new understanding structures while preserving lineage and traceability.

---

# Open Questions Register

## F5-OQ1 - Perspective Identity Of Composite Engrams

When an Understanding Event operates over Engrams originating from multiple Perspectives:

```text
Family

Weather

Travel
```

what becomes the resulting Perspective Identity?

Candidate approaches include:

```text
Primary Perspective

Composite Perspective

No Perspective

User-Specified Perspective
```

Current Status:

Open

---

## F5-OQ2 - Lens Provenance Persistence

Should Lens provenance always be retained within an Engram?

Current positions include:

```text
Full Lens Chain

Partial Lens Chain

No Lens Chain
```

depending upon governance, storage and reconstruction requirements.

Current Status:

Open

---

## F5-OQ3 - Engram Reconstitution Strategy

When source Knowledge changes, should affected Engrams:

```text
Automatically Rebuild

Mark Stale

Require Approval

Rebuild On Demand
```

The appropriate strategy may vary according to governance and preservation settings.

Current Status:

Open

---

## F5-OQ4 - Engram Evolution Governance

Who may initiate Engram Evolution?

Candidate actors include:

```text
User

Understanding Engine

Collection Owner

Governance Authority

Synaptic
```

Current Status:

Open

---

## F5-OQ5 - Engram Materialisation Policies

Under what circumstances should Understanding be materialised as an Engram rather than recalculated on demand?

Current considerations include:

```text
Performance

Popularity

Storage Constraints

Governance Requirements

User Curation
```

Current Status:

Open

---

# Future Concerns Register

## F5-FC1 - Biological Memory Analogues

The biological concept of an Engram has repeatedly informed the Understanding model.

Future investigation may explore concepts including:

```text
Memory Consolidation

Silent Memories

Recall Pathways

Memory Reconstruction

Memory Reinforcement

Memory Decay
```

without implying direct biological implementation.

---

## F5-FC2 - Distributed Engram Synchronisation

Future distributed Lattice deployments may require:

```text
Engram Replication

Engram Synchronisation

Engram Conflict Resolution

Cross-Mesh Understanding Sharing
```

Deferred pending Distributed Fabric discussions.

---

## F5-FC3 - Engram Compression And Optimisation

Large Knowledge Fabrics may benefit from:

```text
Engram Compression

Engram Summarisation

Progressive Expansion

Tiered Materialisation
```

Deferred pending large-scale implementation concerns.

---

## F5-FC4 - Understanding Replay Framework

Reconstructable Engrams introduce the possibility of:

```text
Understanding Replay

Understanding Auditing

Historical Comparison

Perspective Evolution Analysis
```

Deferred pending Understanding Model discussions.

---

## F5-FC5 - Engram Discovery Heuristics

Future work may explore:

```text
Popularity-Based Discovery

Relevance Scoring

Contextual Discovery

Recommendation Models
```

for large Understanding Fabrics.

---

## F5-FC6 - Engram Boundary Analysis

Automated identification of:

```text
Oversized Engrams

Underutilised Engrams

Split Candidates

Composition Candidates
```

may improve Fabric maintainability.

Deferred pending operational implementation.

---

## F5-FC7 - Cross-Perspective Understanding

The current model permits multiple Perspectives to contribute to Understanding.

The governance and semantic meaning of:

```text
Cross-Perspective Engrams
```

requires further exploration.

Deferred pending Governance and Understanding discussions.

---

## F5-FC8 - Chord Representation

The representation of:

```text
Engrams

Engram References

Engram Evolution

Understanding Events
```

within Chord remains intentionally undefined.

Deferred pending implementation architecture.
# ECOS-F Shared Understanding

## F:7 - Governance Model

### Version 1

**Status:** Discovery Draft

**Purpose:** Establish a shared conceptual understanding of Governance, Authority, Trust, Visibility, Promotion, Challenge and how Governance operates across Knowledge, Meaning, Understanding and Registry Artefacts within the ECOS-F ecosystem.

---

# 1. Scope

This interview focuses on:

```text
What Governance is.

What Governance is not.

What Governance governs.

How artefacts become accepted.

How artefacts may be challenged.

How authority operates.

How visibility operates.

How governance interacts with:

- Assertions
- Relationships
- Engrams
- Perspectives
- Lenses
- Reasoning Goals
- Understanding Strategies
- Collections
```

The purpose of this document is not to define the complete Governance Framework implementation.

The purpose is to establish a stable conceptual model upon which future GOV programme work may be built.

---

# 2. Foundational Principle

Lattice owns:

```text
Knowledge
```

Synaptic owns:

```text
Meaning
```

Understanding owns:

```text
Understanding
```

Governance owns:

```text
Trust
```

---

## Governance Is Not

Governance is not:

```text
Knowledge

Meaning

Understanding

Storage

Lifecycle Ownership
```

Governance is a cross-cutting concern applied across these systems.

---

## Governance Exists To Manage

```text
Authority

Trust

Visibility

Promotion

Challenge

Delegation

Acceptance
```

rather than the content of the artefacts being governed.

---

# 3. Governance Definition

## F:7.1

Governance is the capability responsible for determining the authority, trustworthiness, visibility and acceptance of artefacts throughout the Knowledge Fabric.

Governance applies equally to:

```text
Assertions

Relationships

Engrams

Registry Artefacts

Understanding Candidates
```

while allowing different artefact types to be governed differently.

---

## Principle

Governance does not create artefacts.

Governance determines:

```text
Who may see them.

Who may challenge them.

Who may approve them.

Who may delegate authority.

Who may promote them.

How much they may be trusted.
```

---

# 4. Governance Surface

Governance is applied across multiple classes of artefacts.

---

## Knowledge Artefacts

```text
Assertions

Relationships
```

---

## Understanding Artefacts

```text
Engrams
```

---

## Registry Artefacts

```text
Perspectives

Lenses

Reasoning Goals

Understanding Strategies
```

---

## Candidate Artefacts

```text
Assertion Candidates

Relationship Candidates

Metadata Candidates

Classification Candidates
```

---

## Principle

Governance may apply different rules to different artefact types while operating through a common Governance Framework.

---

# 5. Authority

Authority determines who may perform governance actions.

---

## Candidate Authority Sources

```text
User

Collection

Organisation

External Authority

System
```

Authority is expected to be exercised through governance roles.

---

## Role-Based Authority

Authority is assigned through roles.

Examples:

```text
Knowledge Curator

Reviewer

Approver

Collection Owner

Governance Officer

Administrator
```

---

## Attribution

Authority and attribution are separate concerns.

Example:

```text
Role:
    Governance Reviewer

Principal:
    Alice
```

The role provides authority.

The identity provides attribution.

---

## Principle

Authority should be granted through roles rather than directly through identity.

Detailed RBAC modelling is deferred to GOV.

---

# 6. Ownership, Stewardship And Visibility

Ownership, stewardship and visibility are separate concerns.

---

## Ownership

Represents responsibility for an artefact.

Conceptually:

```text
Responsible For
```

---

## Stewardship

Represents maintenance responsibility.

Examples:

```text
Collection

Engine

Curator
```

---

## Visibility

Represents who may view or discover an artefact.

Conceptually:

```text
Permitted To See
```

---

## Principle

Ownership does not imply visibility.

Visibility does not imply ownership.

Governance controls visibility independently of ownership.

---

# 7. Admissibility And Acceptance

## F:7.2

Admissibility and Acceptance are separate concerns.

---

## Admissibility

Determined by the owning engine.

Examples:

```text
Lattice
    validates Assertions.

Synaptic
    validates Relationships.

Understanding
    validates Understanding Outputs.
```

Admissibility asks:

```text
Is this structurally valid?
```

---

## Acceptance

Determined by Governance.

Acceptance asks:

```text
Should this be accepted?

Should it be promoted?

Should it be trusted?

Should it become visible?
```

---

## Principle

```text
Engines determine admissibility.

Governance determines acceptance.
```

---

# 8. Candidate Promotion

Governance controls promotion of candidate artefacts.

---

## Candidate Flow

```text
Candidate

        ↓

Admissibility

        ↓

Governance Review

        ↓

Accepted Artefact
```

---

## Examples

```text
Assertion Candidate

Relationship Candidate

Metadata Candidate

Classification Candidate
```

---

## Promotion Outcomes

Examples:

```text
Accepted

Rejected

Restricted

Escalated

Pending Review
```

---

## Principle

Understanding, Lattice and Synaptic may propose.

Governance decides whether those proposals should be accepted.

---

# 9. Challenge

## F:7.3

Governed artefacts may be challenged.

Challenge initiates review.

Challenge does not automatically invalidate an artefact.

---

## Challenge Reasons

Examples:

```text
Contradiction

Insufficient Evidence

Authority Dispute

Relationship Conflict

Perspective Conflict

Governance Breach
```

---

## Challenge Outcomes

Examples:

```text
No Action

Additional Evidence

Contradiction

Invalidation

Review Escalation

Branch

Reconstruction
```

---

## Challenge Review

Challenge introduces a governance workflow.

Challenge is expected to be reviewed according to governance policies.

---

# 10. Challenge Thresholds

Challenge success may depend on artefact characteristics.

Examples:

```text
Confidence

Evidence Volume

Authority Strength

Acceptance Status
```

---

## Principle

Higher-confidence and higher-authority artefacts may require stronger contradictory evidence before challenge succeeds.

---

# 11. Delegation

Governance authority may be delegated.

---

## Delegation Principle

Delegation is a permission rather than an independent governance capability.

Example:

```text
Role:
    Collection Curator

Permissions:
    Review
    Approve
    Delegate
```

Delegation may only occur where the role permits delegation.

---

## Principle

Governance authority is delegated through permissions rather than through ad-hoc delegation mechanisms.

---

# 12. Governance Provenance

Governance activities generate provenance.

---

## Candidate Provenance

Examples:

```text
Approved By

Rejected By

Reviewed By

Escalated By

Challenged By
```

---

## Auditability

Auditability requirements vary according to governance policy.

Examples:

```text
No Audit

Basic Audit

Governed Audit

Regulated Audit
```

---

## Principle

Governance provenance requirements are policy driven.

Not all deployments require identical auditability levels.

---

# 13. Governance Automation

## F:7.4

Governance may be automated.

Automation is policy-driven.

---

## Candidate Outcomes

Examples:

```text
Automatic Acceptance

Automatic Promotion

Conditional Promotion

Conditional Acceptance

Mandatory Human Review
```

---

## Governance Policy

Automation behaviour is expected to be controlled through Governance Policy definitions.

Identical artefacts may follow different governance paths depending upon the active policy.

---

# 14. Distributed Governance

Governance operates across the distributed mesh.

---

## Principle

Governed artefacts should not require knowledge of their physical location.

Governance aligns with the wider Chorais principle:

```text
One Logical Surface

Many Physical Locations
```

---

## Governance Consistency

Assertions, Relationships and Engrams should behave consistently throughout the mesh regardless of storage location.

---

# 15. Governance Framework Relationship

## F:7-D1

### Tentative Architectural Decision

Current preferred direction:

```text
Governance Framework
        ↑
        │

Chorais     Lattice
```

Governance should be implemented as a shared ecosystem capability consumed by both Chorais and Lattice.

This approach reduces:

```text
Governance Duplication

Policy Drift

Authority Divergence
```

while preserving logical separation between the Knowledge Fabric and the wider Chorais runtime.

---

### Status

```text
Tentatively Accepted
```

Future GOV work may refine implementation details.

---

# 16. Governance And Collections

Collections may influence governance behaviour.

Examples:

```text
Visibility

Auditability

Acceptance Rules

Promotion Policies

Review Policies
```

---

## Collection Governance

Different Collections may operate under different governance policies while participating in the same Governance Framework.

---

# 17. Governance And Perspectives

Perspectives may influence governance expectations.

Examples:

```text
Evidence Requirements

Confidence Thresholds

Review Requirements

Authorisation Rules
```

---

## Principle

Governance policies may be informed by Perspective without changing the underlying Governance Framework.

---

# 18. Current Governance Model

Current conceptual model:

```text
Knowledge
        ↓

Meaning
        ↓

Understanding

        ↓

Candidate Artefacts

        ↓

Admissibility
        ↓
    (Engine)

Acceptance
        ↓
 (Governance)

Authorised Artefacts
```

---

# GOV Programme Handoff

The following concerns have been identified and intentionally deferred to the GOV programme:

```text
Role Definitions

Permission Definitions

RBAC Model

Governance Policies

Governance Providers

Approval Workflows

Challenge Workflows

Escalation Models

Delegation Models

Governance Registry Artefacts

Governance Audit Models

Governance Visibility Models

Cross-Mesh Governance Policies
```

These concerns are considered requirements identified by ECOS-F but are not defined within the current Governance Model.

---

# Findings Register

## F:7.1

Governance is primarily concerned with authority, trust, visibility, challenge and acceptance rather than artefact content.

---

## F:7.2

Governance is a cross-cutting ecosystem capability that applies consistently across Knowledge, Meaning, Understanding and Registry Artefacts.

---

## F:7.3

Ownership, stewardship and visibility are independent concerns.

Visibility is governed independently from ownership.

---

## F:7.4

Governance authority is expected to be role-based while attribution remains identity-based.

---

## F:7.5

Delegation is a permission associated with governance roles rather than a separate governance capability.

---

## F:7.6

Challenge initiates review rather than immediate invalidation.

Challenge outcomes are policy-driven.

---

## F:7.7

Challenge thresholds may vary according to confidence, authority, evidence strength and acceptance status.

---

## F:7.8

Admissibility and Acceptance are separate concerns.

Engines determine admissibility.

Governance determines acceptance.

---

## F:7.9

Governance provenance, auditability and history requirements are policy driven.

---

## F:7.10

Governance automation is policy-driven and may permit automatic or human-mediated decision pathways.

---

## F:7.11

Governance authority is expected to operate consistently across the distributed mesh regardless of the physical location of governed artefacts.


# Open Questions Register

## F7-OQ1 - Governance Policy Model

The existence of governance policies has been established.

The formal representation of:

```text
Governance Policy

Policy Evaluation

Policy Composition

Policy Inheritance

Policy Conflict Resolution
```

remains undefined.

Current Status:

Open

Deferred To:

```text
GOV Programme
```

---

## F7-OQ2 - Governance Registry Artefacts

Governance is expected to consume Registry Artefacts.

The formal schema and lifecycle of:

```text
Role Definitions

Permission Definitions

Policy Definitions

Approval Definitions

Governance Providers
```

remain undefined.

Current Status:

Open

Deferred To:

```text
GOV Programme
```

---

## F7-OQ3 - Role And Permission Framework

Role-based authority has been established.

The governance model for:

```text
Roles

Permissions

Permission Sets

Role Hierarchies

Inherited Permissions
```

remains undefined.

Current Status:

Open

Deferred To:

```text
GOV Programme
```

---

## F7-OQ4 - Challenge Workflow Model

Challenge has been established as a review process.

The formal workflow for:

```text
Challenge

Review

Escalation

Appeal

Resolution
```

remains undefined.

Current Status:

Open

Deferred To:

```text
GOV Programme
```

---

## F7-OQ5 - Governance Automation Policies

Policy-driven governance automation has been established.

The conditions under which Governance may:

```text
Automatically Accept

Automatically Promote

Automatically Restrict

Automatically Reject
```

remain unresolved.

Current Status:

Open

Deferred To:

```text
GOV Programme
```

---

## F7-OQ6 - Collection Governance Variation

Collections may apply different governance policies.

The mechanism for:

```text
Collection Governance Profiles

Policy Overrides

Collection-Specific Rules

Cross-Collection Governance
```

remains undefined.

Current Status:

Open

---

## F7-OQ7 - Perspective-Informed Governance

Perspectives may influence governance decisions.

The degree to which:

```text
Perspective

Lens

Reasoning Goal
```

may alter governance behaviour remains unresolved.

Current Status:

Open

---

## F7-OQ8 - Governance Provenance Profiles

Governance provenance has been identified as policy-driven.

The formal governance profiles for:

```text
No Audit

Basic Audit

Governed Audit

Regulated Audit
```

remain undefined.

Current Status:

Open


---


# Future Concerns Register

## F7-FC1 - Multiple Lattice Governance

The current model assumes:

```text
One Logical Governance Surface

One Logical Mesh
```

Future work may explore:

```text
Multiple Lattices

Governance Federation

Trust Federation

Cross-Lattice Authority
```

Deferred.

---

## F7-FC2 - Governance Framework Extraction

The current preferred direction is a shared Governance Framework consumed by:

```text
Chorais

Lattice
```

The implementation approach remains unresolved.

Future work should determine whether Governance should exist as:

```text
Shared Library

Shared Service

Independent Capability
```

Deferred.

---

## F7-FC3 - Governance Provider Model

Governance Providers have been identified as a likely future concept.

Examples:

```text
Local Governance

Enterprise Governance

Regulated Governance

External Governance Authority
```

The provider architecture remains undefined.

Deferred.

---

## F7-FC4 - Cross-Mesh Governance Authority

The current model assumes:

```text
One Logical Mesh
```

Future distributed deployments may require:

```text
Cross-Mesh Governance

Authority Translation

Trust Brokerage

Governance Federation
```

Deferred.

---

## F7-FC5 - Governance And Discovery

The interaction between:

```text
Governance

Visibility

Discovery

Search

Recall
```

has not yet been explored.

Deferred to later Discovery discussions.

---

## F7-FC6 - Governance And Personas

Governance requirements for:

```text
Personas

Scenas

Autonomous Behaviour

Delegated Actions
```

remain outside the scope of ECOS-F.

Deferred to future Persona architecture discussions.

---

## F7-FC7 - Governance Registry Model

Governance is expected to introduce additional Registry Artefacts.

Potential future artefacts include:

```text
Policy

Role

Permission

Approval Workflow

Governance Provider
```

The complete Governance Registry Model remains deferred to GOV.
# ECOS-F Shared Understanding

## F:11 - Knowledge Exchange Model

### Version 1

**Status:** Discovery Draft

**Purpose:** Establish a shared conceptual understanding of Knowledge Exchange, Federation, Trust, Provenance Preservation, Governance Alignment and the movement of Knowledge Artefacts between independent Lattice Fabrics.

---

# 1. Scope

This interview focuses on:

```text
Independent Lattices

Knowledge Exchange

Knowledge Federation

Subscriptions

Sharing

Trust

Governance Alignment

Cross-Lattice Discovery

Cross-Lattice Understanding

Cross-Lattice Collections

Cross-Lattice Engrams
```

The purpose of this document is not to define internal node-to-node exchange within a single Lattice.

That responsibility belongs to:

```text
F:10 Distributed Fabric Model
```

This interview concerns:

```text
Lattice-to-Lattice
```

interaction.

---

# 2. Foundational Principle

Knowledge Exchange occurs between independent Knowledge Fabrics.

Knowledge Exchange is governed before it is connected.

Federation is primarily a governance concern.

Federation is secondarily a networking concern.

---

## Principle

The question is not:

```text
Can Lattice A connect to Lattice B?
```

The question is:

```text
Should Lattice A be permitted
to interact with Lattice B?
```

---

# 3. Lattice Boundary Models

## F:11.1

Multiple Lattices may exist within the wider ecosystem.

Mesh boundaries and Lattice boundaries are independent concerns.

---

# Model 1 - Intra-Mesh Multi-Lattice

A single mesh contains multiple Lattices.

---

## Example

```text
Shared Mesh

Shared RegistryHub

Shared Governance

        │

 ┌──────┴──────┐

Lattice A   Lattice B
```

---

## Characteristics

```text
Shared Infrastructure

Shared Governance

Shared RegistryHub

Shared Identity Model
```

with:

```text
Separate Knowledge Strata
```

---

## Purpose

Examples:

```text
Security Separation

Operational Separation

Research Segregation

Regulatory Isolation

Organisational Division
```

---

## Principle

Multiple Knowledge Fabrics may coexist inside a single mesh.

---

# Model 2 - Multi-Surface Multi-Lattice

Multiple Lattices expose independent surfaces.

---

## Example

```text
Shared Mesh

Shared RegistryHub

Shared Governance

        │

 ┌──────┴──────┐

finance.company.net

research.company.net
```

---

## Characteristics

```text
Separate APIs

Separate Endpoints

Separate Client Access
```

while maintaining:

```text
Shared Infrastructure
```

if desired.

---

## Purpose

Provide stronger operational separation while retaining shared ecosystem capabilities.

---

# Model 3 - Inter-Mesh Federation

Independent ecosystem deployments interact.

---

## Example

```text
Organisation A

        ↔

Organisation B
```

---

or

```text
Personal Lattice

        ↔

Enterprise Lattice
```

---

## Characteristics

```text
Separate Meshes

Separate Governance

Separate RegistryHub

Separate Identities

Separate Operators
```

---

## Principle

Inter-Mesh Federation represents the strongest form of lattice separation.

---

## F:11.1 Finding

Multiple Lattices may coexist within a single mesh or across multiple meshes.

Lattice boundaries, mesh boundaries and governance boundaries are independent concerns.

---

# 4. Governance First Exchange

## F:11.2

Knowledge Exchange is controlled by governance.

Topology alone never grants access.

---

## Principle

Access is determined through:

```text
Governance

Trust

Authorisation

Classification

Policy Alignment
```

before any knowledge exchange occurs.

---

## Exchange Rule

The existence of connectivity does not imply:

```text
Visibility

Subscription

Discovery

Exchange

Federation
```

rights.

---

## Governance Alignment

Knowledge exchange requires compatible governance postures.

---

### Example

```text
Lattice A

Classification:
    Internal

        ↓

Lattice B

Classification:
    Public Only
```

may prohibit exchange.

---

## Principle

Governance alignment determines knowledge exchange eligibility.

---

## F:11.2 Finding

Knowledge exchange is governed before it is connected.

Governance alignment is a prerequisite for federation, subscription and exchange.

---

# 5. Exchangeable Artefacts

## F:11.3

Knowledge exchange occurs through artefacts.

---

## Candidate Artefacts

```text
Assertions

Relationships

Engrams

Collections
```

---

## Exchange Principle

Knowledge artefacts remain independently addressable.

Exchange should preserve artefact identity wherever practical.

---

## F:11.3 Finding

Assertions, Relationships, Engrams and Collections are first-class exchangeable artefacts within the Knowledge Fabric.

---

# 6. Collection Exchange

## F:11.4

Collections may be exchanged independently from their contents.

---

## Principle

Collection visibility does not imply artefact visibility.

---

## Example

```text
Collection Visible

        ↓

Contains Assertions

        ↓

Assertions Restricted
```

---

## Result

A Collection may be visible while:

```text
Assertions

Relationships

Engrams
```

remain inaccessible.

---

## Candidate Operations

```text
Expose Collection

Subscribe Collection

Mirror Collection

Federate Collection
```

---

## F:11.4 Finding

Collection visibility and artefact visibility are independent governance decisions.

---

# 7. Engram Exchange

## F:11.5

Engrams may participate in knowledge exchange.

---

## Principle

Engrams represent Understanding.

Understanding may be shared.

---

## Example

```text
Organisation A

Travel Engram

        ↓

Organisation B
```

---

## Candidate Operations

```text
Export

Import

Subscribe

Mirror

Review
```

---

## Governance Principle

Imported Engrams remain subject to:

```text
Trust

Governance

Review

Re-Evaluation
```

within the receiving lattice.

---

## F:11.5 Finding

Engrams are exchangeable knowledge artefacts and remain subject to local governance and trust evaluation after import.

---

# 8. Discovery Across Boundaries

## F:11.6

Discovery may cross lattice boundaries.

---

## Principle

Cross-Lattice Discovery is permitted only where governance allows.

---

## Example

```text
Discovery

        ↓

Lattice A

        ↓

Lattice B
```

---

## Requirements

```text
Authorisation

Trust

Visibility

Federation Agreement
```

---

## F:11.6 Finding

Cross-Lattice Discovery is a governance-controlled capability rather than a networking capability.

---

# 9. Understanding Across Boundaries

## F:11.7

Understanding may consume imported knowledge.

---

## Principle

Understanding should not create runtime dependencies upon remote knowledge fabrics.

---

## Known-As-At-Creation Principle

Imported knowledge becomes:

```text
Known-As-At-Creation Knowledge
```

within the receiving lattice.

---

## Rules

Engrams should not maintain:

```text
Remote Assertion References

Remote Relationship References

Remote Engram References
```

as runtime dependencies.

---

## Benefits

```text
Resilience

Offline Operation

Governance Simplicity

GDPR Compliance

Reduced Coupling
```

---

## F:11.7 Finding

Cross-Lattice Understanding should consume imported knowledge rather than maintain runtime dependencies upon remote knowledge fabrics.

---

# 10. Trust And Provenance

## F:11.8

Trust survives exchange through provenance preservation.

---

## Principle

Knowledge exchange must preserve provenance.

---

## Candidate Elements

```text
Originating Lattice

Originating Mesh

Originating Author

Confidence

Evidence

Governance Metadata

Lineage
```

---

## Exchange Rule

Imported artefacts extend provenance.

Imported artefacts do not replace provenance.

---

## F:11.8 Finding

Knowledge exchange preserves and extends provenance rather than replacing provenance.

---

# 11. Cross-Organisational Exchange

## F:11.9

Cross-organisational exchange requires additional governance controls.

---

## Candidate Constraints

```text
Data Protection

Privacy

GDPR

Classification

Contractual Restrictions

Jurisdiction
```

---

## Principle

Cross-organisational federation is an explicit governance decision.

---

## Default Position

Cross-organisational exchange should be denied unless explicitly permitted.

---

## F:11.9 Finding

Cross-organisational knowledge exchange is a governance-controlled activity requiring explicit policy alignment.

---

# 12. Exchange Re-Evaluation

## F:11.10

Imported knowledge participates in Mesh Re-Evaluation.

---

## Principle

Knowledge exchange expands understanding.

Knowledge exchange does not bypass validation.

---

## Candidate Outcomes

```text
Accepted

Enriched

Contradictory

Governance Review

Understanding Review
```

---

## F:11.10 Finding

Imported knowledge participates in local knowledge re-evaluation and may influence confidence, relationships, governance and understanding without bypassing existing fabric controls.

---

# 13. F:11 Core Principles

## F:11.11 Finding

Multiple Lattices may exist within a single mesh or across multiple meshes.

---

## F:11.12 Finding

Knowledge exchange is governed before it is connected.

---

## F:11.13 Finding

Federation is primarily a governance activity rather than a networking activity.

---

## F:11.14 Finding

Collection visibility does not imply artefact visibility.

---

## F:11.15 Finding

Cross-Lattice Understanding should use imported knowledge snapshots rather than remote runtime dependencies.

---

## F:11.16 Finding

Knowledge exchange preserves provenance, lineage and governance context wherever possible.

---

## F:11.17 Finding

Imported knowledge remains subject to local governance, trust evaluation and re-evaluation processes.

---

## F:11.18 Finding

Cross-organisational federation requires explicit governance alignment and should not be assumed by the existence of connectivity.


# 14. Exchange Modes

## F:11.11

Knowledge Exchange supports multiple exchange modes.

Each mode establishes a different relationship between participating lattices.

Exchange modes are governed by:

```text
Trust

Governance

Authorisation

Federation Agreements
```

rather than connectivity alone.

---

# Import

## Purpose

Create an independent local copy of knowledge.

---

## Behaviour

```text
Source Lattice

        ↓

Export

        ↓

Import

        ↓

Destination Lattice
```

---

## Characteristics

```text
Knowledge Copied

Independent Lifecycle

Independent Re-Evaluation

Independent Governance
```

---

## Principle

After import the destination lattice owns its local copy.

Subsequent changes are independent unless additional exchange occurs.

---

# Shared Reference

## Purpose

Provide visibility without duplication.

---

## Behaviour

```text
Knowledge

        ↓

Reference

        ↓

Destination Visibility
```

---

## Characteristics

```text
Knowledge Not Copied

Remote Resolution

Revocable

Governed
```

---

## Principle

Shared references do not imply ongoing availability.

References remain subject to source governance.

---

# Subscription

## Purpose

Provide awareness of knowledge changes.

---

## Behaviour

```text
Event Raised

        ↓

Subscriber Notified

        ↓

Optional Retrieval
```

---

## Principle

Subscription provides awareness.

Subscription does not necessarily provide knowledge.

---

## Trust-Sensitive Delivery

Low Trust:

```text
Event Only
```

Example:

```text
Artefact Updated
```

---

Medium Trust:

```text
Event
+
Metadata
```

---

High Trust:

```text
Event
+
Artefact
```

---

# Mirror

## Purpose

Maintain aligned knowledge estates.

---

## Characteristics

```text
High Trust

Strong Governance Alignment

Operational Replication
```

---

## Typical Uses

```text
Disaster Recovery

Regional Deployment

Operational Replica

Continuity
```

---

## Principle

Mirror is a survivability capability rather than a sharing capability.

---

# Federation

## Purpose

Establish trusted cooperation between independent lattices.

---

## Characteristics

```text
Discovery

Subscriptions

References

Imports
```

subject to governance agreement.

---

## Principle

Federation establishes governed cooperation.

Federation does not automatically grant visibility.

---

## F:11.19 Finding

Exchange modes are governance-driven and trust-driven rather than connectivity-driven.

---

## F:11.20 Finding

Subscription provides awareness.

Import provides independence.

Shared references provide governed visibility.

Mirror provides survivability.

Federation provides trusted service cooperation.

--- 

# 15. Governance Alignment

## F:11.12

Governance alignment determines the permitted exchange relationship between lattices.

---

# Governance Alignment Levels

## Level 0 - No Trust

```text
No Exchange

No Federation

No Discovery

No Subscription
```

---

## Level 1 - Governance Equivalence

Participating lattices adopt the same governance posture.

---

## Characteristics

```text
Highest Trust

Strongest Guarantees

Reduced Translation
```

---

## Principle

Agreement Through Equivalence.

---

## Level 2 - Governance Mapping

Independent governance models are connected through explicit mappings.

---

## Example

```text
Confidential

        ↔

Internal
```

through agreed governance translation.

---

## Principle

Agreement Through Mapping.

---

## Level 3 - Governance Negotiation

Participating lattices negotiate capabilities.

---

## Example

Source:

```text
Import

Subscription
```

Destination:

```text
Subscription
```

Result:

```text
Subscription
```

---

## Principle

Agreement Through Intersection.

---

# Bridge Lattice Pattern

## Purpose

Provide a dedicated governance boundary for knowledge exchange.

---

## Example

```text
Organisation A

Lattice X

        ↓

Exchange

        ↓

Bridge Lattice Z

        ↑

Exchange

Organisation B

Lattice Y
```

---

## Characteristics

```text
Shared Governance Posture

Explicit Exchange Policies

Controlled Visibility

Independent Primary Lattices
```

---

## Principle

Primary organisational lattices remain autonomous.

Knowledge intended for exchange is published into the Bridge Lattice.

---

## Benefits

```text
Governance Clarity

Strong Auditability

Reduced Coupling

GDPR Alignment

Controlled Knowledge Sharing
```

---

## F:11.21 Finding

Governance alignment may be achieved through equivalence, mapping or negotiation.

---

## F:11.22 Finding

Bridge Lattices provide the preferred pattern for cross-organisational federation and knowledge exchange.

---

## F:11.23 Finding

Knowledge exchange rights are determined by governance alignment rather than topology.

---

# 16. Subscription Semantics

## F:11.13

Subscriptions provide continuing awareness of change.

---

# Subscription Model

Subscriptions establish awareness relationships.

---

## Artefact Subscriptions

Examples:

```text
Assertion

Relationship

Engram

Collection
```

subscriptions.

---

## Collection Subscriptions

Example:

```text
Research Collection

        ↓

Subscription
```

Future Collection activity becomes visible according to governance rules.

---

## Event Types

Examples:

```text
Created

Updated

Retired

Governance Changed

Confidence Changed
```

---

# Delivery Levels

## Event Only

Example:

```text
Artefact Updated
```

---

## Event Plus Metadata

Example:

```text
Artefact Updated

Confidence Changed

Classification Changed
```

---

## Event Plus Artefact

The artefact itself is delivered.

---

## Principle

Delivery level is determined by trust and governance posture.

---

# Pull Model

Subscriptions may require:

```text
Receive Event

        ↓

Request Artefact

        ↓

Governance Validation

        ↓

Delivery
```

---

## Principle

Subscription does not bypass authorisation.

---

# Subscription Lifecycle

Subscriptions may be:

```text
Created

Suspended

Resumed

Terminated
```

---

## Principle

Subscriptions remain governed relationships throughout their lifecycle.

---

## F:11.24 Finding

Subscriptions establish continuing awareness relationships without implying ownership or visibility.

---

## F:11.25 Finding

Subscription events may expose differing levels of information according to governance and trust posture.

---

## F:11.26 Finding

Subscription awareness and artefact visibility are independent concerns.

Receiving an event does not imply the right to retrieve the associated artefact.


---

# 17. Provenance Extension

## F:11.14

Knowledge exchange preserves provenance while respecting governance and regulatory boundaries.

---

## Provenance Principle

Imported knowledge must preserve sufficient provenance to:

```text
Establish Trust

Support Audit

Support Governance

Support Re-Evaluation
```

---

## Provenance Minimisation Principle

Imported knowledge should not automatically inherit the complete provenance estate of the source lattice.

---

## Candidate Imported Provenance

```text
Source Lattice

Source Organisation

Confidence

Accepted Status

Governance Classification

Import Timestamp
```

---

## Candidate Restricted Provenance

Examples:

```text
Internal Discussions

Private Governance Decisions

Sensitive Evidence

Protected Sources

Commercial Information
```

may remain within the originating lattice.

---

## Principle

Provenance is governed.

Not all provenance is exchangeable.

---

## Provenance Extension

Imported artefacts extend provenance.

Example:

```text
Created In Lattice A

        ↓

Imported To Lattice B

        ↓

Re-Evaluated In Lattice B
```

Both histories remain visible.

---

## F:11.27 Finding

Knowledge exchange preserves provenance but may intentionally minimise provenance detail to satisfy governance, privacy and regulatory requirements.

---

## F:11.28 Finding

Imported knowledge extends provenance chains rather than replacing them.


---
# 18. Exchange Trust Model

## F:11.15

Trust determines which exchange modes are permitted between lattices.

---

## Trust Levels

```text
None

Limited

Moderate

Strong

Equivalent
```

---

## Trust Influence

Trust may influence:

```text
Subscription Detail

Reference Visibility

Import Rights

Discovery Rights

Federation Rights

Mirror Rights
```

---

## Principle

Trust extends capability.

Governance constrains capability.

---

## F:11.29 Finding

Trust and governance jointly determine the effective exchange relationship between participating lattices.

---


# 19. Federation And Exchange Agreements

## F:11.16

Knowledge Exchange occurs through explicit agreements.

---

# Agreement Types

```text
Federation Agreement

Subscription Agreement

Mirror Agreement

Bridge Lattice Agreement
```

---

# Agreement Contents

Examples:

```text
Allowed Artefacts

Permitted Exchange Modes

Trust Level

Governance Mapping

Retention Rules

Audit Requirements

Termination Rules
```

---

# Breach Behaviour

When an agreement is violated:

```text
Visibility Revocation

Subscription Suspension

Federation Suspension

Governance Escalation

Audit Investigation
```

may occur.

---

# Principle

Knowledge exchange remains revocable.

---

# Agreement Termination

Termination may require:

```text
Subscription Removal

Reference Revocation

Future Exchange Prevention

Governance Review
```

---

## Principle

Agreement termination does not automatically remove previously imported knowledge.

Imported knowledge remains subject to local governance policies.

---

## F:11.30 Finding

Knowledge exchange requires explicit agreements defining permitted artefacts, exchange modes, governance obligations and trust expectations.

---

## F:11.31 Finding

Exchange agreements are revocable and remain subject to ongoing governance validation.

---

## F:11.32 Finding

Termination of knowledge exchange affects future exchange rights but does not automatically invalidate previously imported knowledge.

---

# Open Questions Register

## F11-OQ1 - Governance Model Interoperability

Governance alignment has been established through:

```text
Equivalence

Mapping

Negotiation
```

The formal representation of governance mappings remains undefined.

Examples:

```text
Classification Mappings

Trust Mappings

Role Mappings

Policy Mappings
```

Current Status:

Open

---

## F11-OQ2 - Provenance Exchange Boundaries

Knowledge exchange may preserve only a subset of available provenance.

The precise rules determining:

```text
Mandatory Provenance

Optional Provenance

Restricted Provenance

Private Provenance
```

remain undefined.

Current Status:

Open

---

## F11-OQ3 - Shared Reference Lifecycle

Shared References have been established as a first-class exchange mode.

The long-term behaviour of:

```text
Reference Expiry

Reference Revocation

Reference Redirection

Reference Migration
```

requires further definition.

Current Status:

Open

---

## F11-OQ4 - Subscription Scale Characteristics

Subscription behaviour has been established conceptually.

Operational characteristics for:

```text
Millions Of Subscribers

Millions Of Events

Cross-Mesh Subscriptions

Event Retention
```

remain undefined.

Current Status:

Open

---

## F11-OQ5 - Exchange Event Taxonomy

Subscription events have been identified.

The complete event taxonomy remains undefined.

Examples:

```text
Created

Updated

Retired

Governance Changed

Confidence Changed

Relationship Changed

Collection Changed
```

Current Status:

Open

---

## F11-OQ6 - Bridge Lattice Ownership

Bridge Lattices have been established as the preferred cross-organisational exchange pattern.

The recommended ownership model remains unresolved.

Examples:

```text
Owned By Organisation A

Owned By Organisation B

Jointly Managed

Neutral Third Party
```

Current Status:

Open

---

## F11-OQ7 - Imported Engram Freshness

Imported Engrams are treated as:

```text
Known-As-At-Creation
```

knowledge artefacts.

The mechanism by which imported Engrams communicate freshness or staleness remains undefined.

Current Status:

Open

---

## F11-OQ8 - Trust Scoring

Trust levels have been identified.

The mechanism used to establish:

```text
Trust

Confidence In Trust

Trust Evolution
```

requires future investigation.

Current Status:

Open

---


# Future Concerns Register

## F11-FC1

Cross-Industry Knowledge Networks

Future deployments may support:

```text
Research Networks

Healthcare Networks

Academic Networks

Government Networks

Industry Sharing Networks
```

connected through Bridge Lattices.

Deferred.

---

## F11-FC2

Bridge Lattice Automation

Future Bridge Lattices may support:

```text
Automatic Governance Review

Automated Publication Rules

Automated Exchange Approval

Automated Subscription Management
```

Deferred.

---

## F11-FC3

Knowledge Marketplaces

Future ecosystems may support governed publication of:

```text
Collections

Assertions

Engrams

Knowledge Products
```

through exchange domains.

Deferred.

---

## F11-FC4

Federated Discovery Networks

Cross-lattice discovery may evolve into:

```text
Discovery Federations

Knowledge Federations

Industry Discovery Networks
```

spanning multiple independent organisations.

Deferred.

---

## F11-FC5

Cross-Lattice Understanding

Current guidance favours:

```text
Imported Knowledge

Known-As-At-Creation Snapshots
```

rather than runtime dependencies.

Future models for:

```text
Federated Reasoning

Federated Understanding

Distributed Cognition
```

require further investigation.

Deferred.

---

## F11-FC6

Federated Governance Standards

Inter-organisational exchange may eventually require:

```text
Governance Standards

Trust Frameworks

Exchange Standards

Classification Standards
```

analogous to internet protocols for knowledge exchange.

Deferred.

---

## F11-FC7

Knowledge Treaty Model

Bridge Lattices suggest the possibility of explicit:

```text
Knowledge Treaties

Sharing Agreements

Exchange Contracts

Federation Charters
```

between participating organisations.

Deferred.

---

## F11-FC8

Exchange Analytics

Future support for:

```text
Exchange Auditing

Knowledge Flow Analysis

Subscription Metrics

Federation Analytics

Bridge Lattice Reporting
```

remains undefined.

Deferred.

---

## F11-FC9

Multi-Lattice Organisation Topologies

Current models include:

```text
Intra-Mesh Multi-Lattice

Multi-Surface Multi-Lattice

Inter-Mesh Federation
```

Future organisational patterns may introduce additional topology models.

Deferred.

---

## F11-FC10

Selective Knowledge Packaging

Future exchange may support curated exchange packages composed of:

```text
Assertions

Relationships

Engrams

Collections

Governance Metadata

Provenance
```

as governed exchange units.

Deferred.

---

## F11-FC11

Service Federation

Current F:11 primarily models knowledge exchange.

Future investigation may explore federation of:

```text
Discovery Services

Understanding Services

Mesh Re-Evaluation Services

Knowledge Stewardship Services
```

between independent lattices.

Deferred.

---

## F11-FC12

RegistryHub Federation

RegistryHub is emerging as a shared ecosystem capability.

Future support for:

```text
Registry Synchronisation

Registry Federation

Registry Exchange

Cross-Lattice Registry Governance
```

requires further investigation.

Deferred pending:

```text
F:12 Operational Model

ADR Consolidation
```
F:2 Final Position
Lattice Model

Status: Provisionally Complete

Purpose: Establish the architectural model for knowledge storage, ownership, representation, lifecycle and interaction within ECOS-F.

F:2.1 Core Principle

Lattice is currently understood as a:

Knowledge Fabric


rather than:

Graph Database
Knowledge Base
Knowledge Store


Lattice provides:

Multiple Knowledge Collections

behind

One Logical Knowledge Surface


in a manner conceptually similar to how Abyss provides a unified content surface across multiple content stores.

F:2.2 Knowledge Collections

Knowledge is organised into:

Knowledge Collections


A collection is an independently governed body of knowledge.

Examples:

Architecture Knowledge

Governance Knowledge

Research Knowledge

Customer Knowledge


Collections are not required to share the same behaviour.

F:2.3 Knowledge Behaviours

Collections may implement different behavioural models.

Examples:

Deterministic

Governed

Experiential

Adaptive


Behaviour defines:

Mutability

Authority

Evidence Requirements

Reconstruction

Lifecycle


Knowledge ownership and knowledge behaviour are distinct concerns.

Multiple collections may share the same behaviour profile.

F:2.4 Atomic Knowledge Unit

The strongest candidate identified is:

Knowledge Assertion


Knowledge assertions represent the smallest authoritative unit stored within Lattice.

Examples:

Project Atlas is governed by ADR-0114.

Provider Framework implements Capability Negotiation.

The Guest Book is located at Reception.


Assertions represent knowledge.

They are distinct from:

Content

Understanding

Relationships

Facets

Projections

F:2.5 Assertion Structure

Current candidate structure:

Assertion
├─ Statement
├─ Evidence
├─ Provenance
├─ Authority
├─ Confidence
├─ Behaviour
├─ References
├─ Perspective Interpretations
├─ Referenced By Engrams
└─ Metadata

## Statement

The assertion itself.

Example:

Project Atlas is governed by ADR-0114.

## Evidence

The supporting basis for the assertion.

Examples:

ADR-0114

Governance Review

Authority Act

## Provenance

Origin of the assertion.

Examples:

Declared

Inferred

Correlated

Experiential

External

## Authority

Who or what is authoritative for the assertion.

Examples:

Ratified

Governance

User Owned

External Authority

## Confidence

Assertions maintain canonical confidence.

Perspectives may maintain additional perspective-specific confidence and
interpretation metadata.

Examples:

```text
Canonical Confidence

Governance Confidence

Perspective Confidence
```

Perspective-specific confidence does not create new Assertions.

It represents alternative evaluation of the same Assertion.

## Behaviour

Determines assertion lifecycle characteristics.

Examples:

Deterministic

Governed

Experiential

Adaptive

## References

Assertions may reference:

Content

Collections

External Systems

Other Assertions


This enables composition of knowledge across collections and across the mesh.

## Perspective Interpretations

Perspectives do not create new assertions.

Instead they interpret existing assertions.

Examples:

Confidence

Classification

Significance

Weighting

Relevance

# F:2.6 Perspectives and Assertions

This area is considered provisionally resolved.

Principle

Assertions exist once.

Perspectives do not duplicate assertions.

Preferred model:

One Assertion

Many Interpretations


Avoiding:

Many Assertions

for

One Fact


This prevents:

Fact Drift

Knowledge Divergence

Update Inconsistency

Lifecycle Fragmentation


When assertions change:

Perspective Interpretations


may be invalidated and recomputed.

Finding F:2.10

Assertions are canonical.

Perspective Interpretations are derived.

# F:2.7 Synaptic and Lattice Ownership

A strong separation of concerns has emerged.

Lattice Owns
Assertions

Assertion Lifecycle

Authority

Evidence

Provenance

Mutation

Archival

Persistence

Synaptic Owns
Relationship Formation

Relationship Discovery

Relationship Confidence

Relationship Strength

Relationship Decay

Relationship Contradiction

Relationship Correlation

Key Principle

Lattice owns facts.

Synaptic owns meaning between facts.

# F:2.8 Perspectives and Relationships

Relationships are perspective-dependent.

Assertions are not.

Example:

Assertion:
    ADR-0114 applies to Project Atlas


may produce:

Governance Perspective

ADR-0114
    governs
Project Atlas


and:

Engineering Perspective

ADR-0114
    constrains
Project Atlas


and:

Risk Perspective

ADR-0114
    mitigates risk for
Project Atlas


The shared assertion remains unchanged.

Relationship structures vary.

Finding F:2.11

Assertion lifecycle and relationship lifecycle are independent concerns.

## F:2.9 Declaration, Storage and Execution

A foundational principle emerged:

Declaration
    ≠
Storage
    ≠
Execution


Examples:

Declared in Chord

Stored in Lattice

Correlated by Synaptic

Exposed through Projections


The declaration experience must not unnecessarily constrain internal implementation choices.

Finding F:2.8

Declaration, Storage and Execution are independent concerns.

## F:2.10 Chord and Knowledge

A potential long-term direction is that:

Chord


becomes the canonical ecosystem declaration language.

Potential artefacts include:

Persona

Scena

Assembly

Manifest

Assertion

Facet

Projection


This does not imply:

Chord
=
Storage Format


Instead:

Chord
=
Declaration Format

Example
assertion "project-governance" {
    statement:
        "Project Atlas is governed by ADR-0114"

    authority:
        ratified

    provenance:
        governance

    evidence:
        "ADR-0114"

    behaviour:
        governed
}


Syntax remains exploratory.

Representability is the finding.

Not syntax.

Finding F:2.9

Knowledge Assertions should be representable as first-class Chord artefacts.

## F:2.11 Lattice Outputs

Knowledge Assertions are the first identified canonical output representation of Lattice.

Example:

Project Atlas is governed by ADR-0114.

Provider Framework implements Capability Negotiation.

Capability Negotiation is ratified by ADR-0114.


The following remain intentionally undefined:

Graphs

Relationship Structures

Knowledge Paths

Evidence Views

Facets

Projections


These may emerge as additional outputs in future discovery.

### Finding F:2.12

Knowledge Assertions are the first identified canonical output representation of Lattice.

They are not yet considered the only output representation.

## F:2.13

Assertions remain the canonical source of knowledge.

Engrams derive understanding from Assertions but do not replace them as the authoritative knowledge source.

### Finding F:2.13A

Assertion confidence may consist of both canonical confidence and perspective-specific evaluation.

Assertions remain singular and canonical.

Perspectives evaluate Assertions rather than creating alternative Assertion instances.

# F:2 Closure Summary

The Lattice interview provisionally concludes that:

Lattice
    owns assertions

Synaptic
    owns relationships

Assertions
    exist once

Perspectives
    interpret assertions

Engrams
    preserve understanding

Relationships
    vary by perspective

Collections
    own knowledge

Behaviours
    define lifecycle

Chord
    declares knowledge

Lattice
    stores knowledge

Declaration
    is not Storage



F:2 Additional Addenda Recommended

I would definitely add these.

# Addendum A - Open Questions
F2-OQ1
Can Lattice be fully regenerated?


Still not fully closed.

F2-OQ2
How are Collections discovered?


Moved to later interviews.

F2-OQ3
Collection visibility model.


Still open.

F2-OQ4
Cross-Collection Governance.


Deferred.

# Addendum B - Assertion Data Model

Currently F:2 contains assertion structure discussions but not a formal data model equivalent to the relationship model.

Assertion
├─ Id
├─ Statement
├─ Fact Status
├─ Canonical Confidence
├─ Perspective Confidence Profiles
├─ Evidence
├─ Provenance
├─ Authority
├─ Behaviour
├─ Perspective Interpretations
├─ Derived From
├─ Supersedes
├─ Contradictions
└─ Metadata

# Future Concerns Register

F2-FC1
Distributed Collection Discovery

Deferred to Mesh interviews.

---

# Addendum C — ACA-07 Reconciliation Addendum

Status: Controlled amendment executed under Authority Determination ACA-07
(Part 2 Architecture Closure, Reconciliation & Tranche A Commencement),
dispositions D-3 and D-4. Executed 2026-11-18.

This addendum is appended; the body of this document (F:1–F:2 and
Addenda A–B) is preserved unaltered as historical record. Where this
addendum conflicts with the body, this addendum prevails.

## C-R1 — Collections Ownership Correction (D-3)

The Authority has determined (ACA-07 D-3) that:

```text
Collections do not own Knowledge.
```

Collections are:

```text
Reference Structures
```

which organise and expose relationships between artefacts. Collections
may contain references to Assertions, Relationships, Engrams and other
Collections, but are not themselves the authoritative owner of those
artefacts.

Accordingly, the following body statements are **superseded**:

```text
F:2.2 (Knowledge Collections) — where read as assigning ownership of
      Knowledge to Collections.

F:2 Closure Summary — the line "Collections / own knowledge".
```

The authoritative position is `collection-model.md` (finding F8-D3),
which ACA-07 D-3 declares authoritative where conflict exists.

## C-R2 — Stimulus Incorporation (D-4 / O4 R-2)

Incorporated as a foundational concept: the **Stimulus observation
layer** (IA-06). A Stimulus Event is an immutable observation recording
that something occurred; Stimulus owns "what happened" and does not own
"why it matters" (observation-before-meaning). Stimulus delivery is
advisory and loss-tolerant: the architecture shall not assume guaranteed
delivery, and Knowledge validity shall never depend upon successful
Stimulus delivery. The Stimulus Surface stops at observation;
interpretation belongs to consumers.

## C-R3 — Knowledge Evolution Incorporation (D-4 / O4 R-3)

Incorporated as a foundational concept: **Knowledge Evolution** (IA-07),
with the canonical flow:

```text
Stimulus Event → Evolution State → Evolution Handler →
Evolution Evidence → Evolution Candidate → Policy Evaluation →
Evolution Decision → Mutation → Knowledge Metadata
```

Principles: evolution operates on observations rather than direct
Knowledge mutation; Knowledge Statements remain stable while Knowledge
Characteristics may evolve; recognition of a pattern does not imply
acceptance of a conclusion (candidate-driven, policy-gated); every
accepted mutation should be explainable through Evolution Evidence.

## C-R4 — Maturity And Dissonance Incorporation (D-4 / O4 R-4, under D-2 ownership)

Incorporated as foundational concepts: **Maturity** and **Dissonance**
(IA-08), recorded under the ownership determined by ACA-07 D-2:

```text
Engram Lifecycle & Maturity (IA-08) owns:
    Maturity, Dissonance, Lifecycle, Dormancy,
    Rehydration, Understanding Stability

Knowledge Evolution (IA-07) owns:
    Evolution State, Evolution Evidence, Evolution Candidate,
    Evolution Policies, Evolution Mutation
```

Maturity represents the stability of an **Understanding** over time
(IA-08 §1.2, §2.2) — not the stability of Knowledge. Knowledge Evolution
may provide Evidence, Signals and Inputs to Maturity evaluation and
shall not own Maturity. IA-08 is authoritative for Maturity and
Dissonance.

## C-R5 — Mesh Authority, Stewardship And Re-Evaluation Incorporation (D-4 / O4 R-5)

Incorporated as foundational concepts (IA-09): **Mesh Authority**
(authority belongs to the Fabric, not to individual nodes),
**Mesh Stewardship** (nodes participate in stewardship of Mesh
Artefacts), and **Mesh Re-Evaluation** (degree-based impact re-evaluation
across the Fabric following change). Knowledge Artefacts, Registry
Artefacts and Evolution Artefacts are first-class Mesh Artefacts. This
records in shared understanding what was previously recorded only in the
implementation architecture.

## C-R6 — Engram Lifecycle Incorporation (D-4 / O4 R-6)

Incorporated as a foundational concept: the **Engram lifecycle**
(IA-08 §11, extending F:5.10) — Engrams may be materialised, hydrated,
dormant, rehydrated, archived and pruned according to policy, beyond the
archival/persistence posture recorded in the body of this document.

## C-R7 — Understanding Output Model (D-4 / O4 R-7)

Recorded for consistency with IA-05 §13/§14: Understanding produces
**Understanding Results, Understanding Candidates and Understanding
Signals**. Engram construction is a separate, subsequent stage. An
Understanding Result is not an Engram.

## C-R8 — Lossy Stimulus Delivery vs Evidence Auditability (D-4 / O4 R-8)

Recorded as accepted design context: IA-06 §9 (lossy, loss-tolerant
Stimulus delivery) is in tension with the evidence-auditability
principles of IA-07 §17.3 and IA-08 (finding IA-08.14). This tension is
acknowledged as an accepted design risk pending any future
evidence-chain doctrine.

## Provenance

```text
Authority act:    ECOS-F-ACA-07 — Part 2 Architecture Closure,
                  Reconciliation & Tranche A Commencement Authority
                  Determination (D-3, D-4)
Reports executed: O4 Knowledge Foundations Reconciliation Report
                  (ECOS-F-ACA-06 execution record §7)
Executed:         2026-11-18
Registry impact:  none — no tranche opened by this amendment
```
# ECOS-F Shared Understanding
## F:1 - Knowledge Ontology
### Version 1

**Status:** Discovery Draft

**Purpose:** Establish a shared conceptual understanding of Knowledge, Information, Understanding, Assertions, Engrams and Relationships before progressing further into ECOS-F architecture and implementation.

---

# 1. Scope

This document focuses on:

```text
What knowledge is.

What knowledge is not.

How knowledge differs from:
    Content
    Information
    Understanding
    Memory
    Evidence
    Relationships
```

The purpose of this document is not to define implementation details.

The purpose is to establish a stable ontology upon which later architecture can be built.

---

# 2. Core Ontological Model

The current understanding of ECOS-F suggests the following progression:

```text
Content
    ↓
Information
    ↓
Perspective
    ↓
Lens Chain
    ↓
Understanding
    ↓
Engram

Assertions
+
Relationships
        ↓

Knowledge Fabric

Engrams
        ↓

Understanding
```

Not all stages are stored.

Not all stages are artefacts.

Some stages are processes.

Some stages are outputs.

---

# 3. Content

## Definition

Content is an artefact.

Examples:

```text
Document

Image

Audio Recording

Video

Website

Transcript

Dataset
```

Content exists independently of understanding.

Content is not knowledge.

Content is not understanding.

Content is raw material from which information may be extracted.

---

# 4. Information

## Definition

Information is the collection of observations and derivations available from content or existing knowledge.

Information is the broadest category currently identified within the ontology.

Examples:

```text
Alice appears present.

Rain appears present.

Location appears to be Madrid.

A document references governance.
```

Information may originate from:

```text
Content Ingestion

Knowledge Derivation

External Systems

User Declaration
```

Information is not necessarily accepted as true.

Information may be incomplete, uncertain or provisional.

---

## Observation

An Observation is a specialised form of Information.

An Observation is information derived directly from content.

Example:

```text
Image Observation

- Alice appears present.
- Madrid appears present.
- Rain appears present.
```

Observations should not automatically be considered Knowledge.

Observations are inputs into Understanding.

---

# 5. Perspective

## Definition

A Perspective defines what is important, relevant or significant.

Examples:

```text
Family Perspective

Governance Perspective

Engineering Perspective

Meteorological Perspective

Security Perspective
```

The same information may produce different outcomes when viewed through different perspectives.

A Perspective does not create knowledge.

A Perspective determines significance.

---

# 6. Understanding

## Definition

Understanding is a process.

Understanding is not knowledge.

Understanding is not an artefact.

Understanding is the process of applying a Perspective to an Information Set in order to derive meaningful output.

Conceptually:

```text
Understanding(
    Information,
    Perspective
)
```

The output of Understanding is an Engram.

---

## Working Interpretation

Understanding answers:

```text
Given this information
and this perspective

what is meaningful?
```

Examples:

### Family Perspective

Information:

```text
Alice
Bob
Madrid
June
Rain
```

Understanding may determine:

```text
Alice

Bob

Madrid
```

are most significant.

---

### Meteorological Perspective

Information:

```text
Alice
Bob
Madrid
June
Rain
```

Understanding may determine:

```text
Madrid

June

Rain
```

are most significant.

---

# 7. Engrams

## Definition

An Engram is a persistent understanding trace.

An Engram records the outcome of an Understanding Event and may participate as input to future Understanding Events.

An Engram is:

> A persistent understanding artefact derived from Assertions, Relationships and optionally existing Engrams.


An Engram represents understanding viewed through a particular perspective.

---

## Characteristics

An Engram:

```text
Contains Assertions

Has a Perspective

May span multiple content items

May span multiple knowledge sources

May be generated

May be persisted
```

---

## Examples

### Family Holiday Engram

```text
Alice was present in Madrid.

Bob was present in Madrid.

The photograph was taken in Madrid.
```

---

### Meteorological Engram

```text
Rain was present.

The photograph was taken in Madrid.

The photograph was taken in June.
```

---

## Important Distinction

An Engram is not an Assertion.

An Engram contains Assertions.

An Assertion is atomic.

An Engram is composite.

---

# 8. Knowledge Assertions

## Definition

A Knowledge Assertion is the smallest identified unit of Knowledge.

A Knowledge Assertion represents a single concern expressed as a subject-verb-object statement.

Examples:

```text
Alice was present in Madrid.

Project Atlas is governed by ADR-0114.

The Guest Book is located at Reception.
```

Assertions may originate from:

```text
Content

Users

Systems

Inference

Correlation

External Sources
```

Not all Assertions originate from content.

---

## Atomicity

Assertions are considered atomic.

For example:

```text
Project Atlas
    is governed by
ADR-0114
```

represents a single knowledge concern.

---

# 9. Facts

## Definition

A Fact is not a separate ontology object.

Instead:

```text
Fact
=
Assertion
+
Fact Status
```

Examples:

```text
Supposed

Accepted

Evidenced

Authorised

Incontrovertible
```

A Fact is therefore an assertion whose status has been evaluated.

Facthood is not binary.

Facthood may be governed by:

```text
Confidence

Authority

Evidence

Governance
```

---

# 10. Relationships

## Definition

Relationships connect knowledge structures.

Relationships are distinct from Assertions.

Relationships may connect:

```text
Assertion ↔ Assertion

Assertion ↔ Engram

Engram ↔ Engram
```

---

## Asserted Relationships

Some relationships are explicitly stated.

Example:

```text
Project Atlas is governed by ADR-0114.
```

The relationship exists within the assertion itself.

---

## Emergent Relationships

Other relationships emerge through Synaptic correlation.

Example:

```text
Family Holiday Engram

relates_to

Tour Operator Engram
```

Such relationships may not be explicitly stated anywhere.

### Relationship Stewardship

Relationships are conceptual fabric artefacts.

The storage and retrieval model used to steward relationships is an implementation concern.

Large Knowledge Fabrics may utilise relationship aggregation structures to improve operational efficiency.

Examples:

```text
Assertion
    ASSERT-01

        ↓

Relationship Aggregate

    ASSERT-01-REL
```

containing relationship participation information for the associated assertion.

These structures do not alter the conceptual relationship model.

Relationships remain first-class knowledge fabric artefacts regardless of storage representation.

---

# 11. Synaptic Correlation

## Definition

The Synaptic Engine operates upon Assertions and Engrams to discover and maintain Relationships.

Synaptic answers:

```text
How does this relate
to everything else?
```

---

## Responsibilities

Examples:

```text
Relationship Discovery

Relationship Formation

Relationship Strength

Relationship Decay

Relationship Confidence

Relationship Contradiction
```

---

## Relationship Scope

Relationships exist independently from Assertions.

An Assertion may remain unchanged while its Relationships evolve.

---

# 12. Knowledge Fabric

## Definition

Knowledge Fabric is the combination of:

```text
Assertions

Relationships
```

distributed and organised within Lattice.

Knowledge may exist as a single Assertion.

Knowledge becomes richer as Relationships emerge.

Therefore:

```text
Knowledge
```

is not dependent upon Relationships.

However:

```text
Knowledge Fabric
```

is.

---

# 13. Evidence

## Definition

Evidence is itself a form of Knowledge.

Evidence may support other Assertions.

Example:

```text
ADR-0114 exists.
```

Knowledge.

---

```text
Project Atlas is governed by ADR-0114.
```

Knowledge.

---

The first assertion may act as Evidence for the second.

Evidence therefore supports Knowledge while remaining Knowledge itself.

---

# 14. Memory

## Runtime Memory

Execution state.

Examples:

```text
Execution Context

Replay State

Workflow State
```

---

## Storage Memory

Persistent storage and retrieval capability.

Examples:

```text
Memory Providers

Databases

Stores
```

---

## Knowledge

Knowledge is distinct from Memory.

Knowledge may be stored.

Knowledge is not Memory.

---

## Engrams

Engrams represent the perspective-derived output of Understanding.

Engrams may be persisted.

Persistence does not redefine them as Memory.

---

# 15. Open Concepts

The following concepts remain intentionally unresolved.

---

## Paradigm

Current hypothesis:

```text
Paradigm
    ↓
Perspective
    ↓
Understanding
```

A Paradigm may represent a wider worldview within which Perspectives operate.

Further discussion required.

---

## Heuristic

Current hypothesis:

A Heuristic influences how Understanding or Synaptic reasoning operates.

Further discussion required.

---

# F:1 Findings

### F:1.1

Knowledge may exist as Assertions.

Relationships enrich Knowledge but are not required for Knowledge to exist.

---

### F:1.2

Understanding is a process rather than an artefact.

---

### F:1.3

The output of Understanding is an Engram.

---

### F:1.4

An Engram is a persistent understanding artefact representing the outcome of an Understanding Event.

---

### F:1.5

Assertions are atomic.

Engrams are composite.

---

### F:1.6

Facts are Assertions with assigned Fact Status.

---

### F:1.7

Relationships may connect Assertions, Engrams or both.

---

### F:1.8

Relationship abstraction through Engrams provides a mechanism for reducing relationship sprawl within large Knowledge Fabrics.


---

### F:1.9 - Engrams, Divergence and Cognitive Dissonance

Engrams represent more than collections of relevant assertions.

An Engram represents a coherent understanding of knowledge viewed through a particular Perspective.

As a result, multiple Engrams may coexist over the same assertions while reaching different conclusions, priorities or interpretations.

---

#### Principle

Assertions are shared.

Understanding is not.

Different Perspectives may produce different Engrams from the same underlying assertion set.

For example:

```text
Shared Assertion

Project Atlas depends upon ADR-0114.
```

May contribute to:

```text
Governance Engram

ADR-0114 is mandatory.
ADR-0114 strengthens compliance.
ADR-0114 reduces governance risk.
```

and simultaneously:

```text
Engineering Engram

ADR-0114 constrains implementation.
ADR-0114 increases delivery complexity.
ADR-0114 reduces implementation flexibility.
```

The Assertion remains unchanged.

The Engrams differ.

---

#### Cognitive Dissonance

Cognitive dissonance may occur when two or more Engrams contain understandings which conflict, diverge or compete.

Importantly:

```text
Engram Conflict
≠
Assertion Conflict
```

The underlying Assertions may remain entirely valid.

It is the interpretation, significance or weighting of those Assertions which differs.

---

#### Engram Divergence

Engrams may:

```text
Agree

Overlap

Support

Reinforce

Compete

Diverge

Contradict
```

without requiring modification of the underlying Assertions.

Divergence is therefore considered a natural and expected characteristic of a knowledge system rather than an error condition.

---

#### Relationship Abstraction

Relationships do not need to exist exclusively at the Assertion level.

Synaptic may establish relationships between:

```text
Assertion ↔ Assertion

Assertion ↔ Engram

Engram ↔ Engram
```

allowing relationship modelling to occur at the most meaningful level of abstraction.

Examples:

```text
Family Holiday Engram
    supported_by
Tour Operator Engram

Governance Engram
    contradicts
Engineering Engram

Meteorological Engram
    overlaps
Tourism Engram
```

---

#### Relationship Sprawl Reduction

Engrams provide a mechanism for managing complexity within large Knowledge Fabrics.

Rather than creating vast numbers of low-value Assertion-level relationships, higher-order relationships may be formed between coherent understandings represented by Engrams.

This allows:

```text
Reduced Relationship Proliferation

Improved Explainability

Perspective-Specific Reasoning

Explicit Modelling of Divergence
```

without requiring duplication of Assertions.

---

### Finding F:1.9

Engrams represent coherent perspective-specific understandings which may coexist, diverge, overlap or conflict while sharing the same underlying Assertions.

---

### Finding F:1.10

Relationships may operate across multiple abstraction levels including Assertions and Engrams. Engram-level relationships provide a mechanism for modelling agreement, contradiction, reinforcement and cognitive dissonance while reducing unnecessary relationship proliferation within the Knowledge Fabric.

---

#### F:1.11

Engrams are first-class Understanding Artefacts within the Knowledge Fabric.

Engrams may participate in:

- Relationship Formation
- Understanding
- Discovery
- Correlation
- Navigation
- Governance

alongside Assertions and Relationships.

---

# Ontology Summary

```text
Content
    =
Artefact

Information
    =
Observations and derivations

Perspective
    =
Determines significance

Understanding
    =
Process

Engram
    =
Persistent understanding trace

Knowledge Assertion
    =
Atomic knowledge unit

Fact
    =
Assertion with fact status

Relationship
    =
Connection between knowledge structures

Synaptic
    =
Relationship engine

Knowledge Fabric
    =
Assertions + Relationships
```



Addendum A - Open Questions

There aren't many left, but the important ones are significant.

F1-OQ1 - Paradigms
What is a Paradigm?

Where does it sit relative to Perspective?

Can multiple Perspectives belong to the same Paradigm?

Can Paradigms conflict?


Current hypothesis:

Paradigm
    ↓
Perspective
    ↓
Understanding

F1-OQ2 - Heuristics
What are Heuristics?

Are they owned by Perspectives?

Can Synaptic use Heuristics?

Can Understanding use Heuristics?

Can Collections define Heuristics?

F1-OQ3 - Fact Status Governance
Who assigns Fact Status?

Can Fact Status change?

Can Perspectives override Fact Status?

Can different Collections assign
different Fact Status values?

Addendum B - Decision Register

Record things like:

F1-D1
Understanding is a process,
not an artefact.


Accepted.

F1-D2
The output of Understanding
is an Engram.


Accepted.

F1-D3
An Assertion is the atomic
unit of Knowledge.


Accepted.

F1-D4
An Engram is a perspective-derived
collection of Assertions.


Accepted.

F1-D5
Facts are Assertions plus
Fact Status.


Accepted.


# Future Concerns Register


F1-FC1
Paradigm Definition


Deferred.

---

# Addendum C — ACA-07 Reconciliation Addendum

Status: Controlled amendment executed under Authority Determination ACA-07
(Part 2 Architecture Closure, Reconciliation & Tranche A Commencement),
disposition D-5. Executed 2026-11-18.

This addendum is appended; the body of this document (F:1 sections 1–15,
Findings, Addenda A–B and the Future Concerns Register) is preserved
unaltered as historical record. Where this addendum conflicts with the
body, this addendum prevails.

## C-R1 — Understanding Result Reconciliation (D-5 / O5 R-1)

The following body statements are **superseded** by IA-05 §13/§14:

```text
F1.3 / §6 — "The output of Understanding is an Engram."
F1-D2 — "The output of Understanding is an Engram." (Accepted)
```

The reconciled model (IA-05):

```text
Understanding produces:
    Understanding Results
    Understanding Candidates
    Understanding Signals

Engram construction is a separate, subsequent stage.

An Understanding Result is not an Engram.
```

Understanding remains a process, not an artefact (F1.2 and F1-D1 stand
unchanged). The Engram remains a persistent understanding artefact
derived from Assertions, Relationships and optionally existing Engrams
(§7, F1.4, F1-D4 stand unchanged); it is the construction of that
artefact, not the Understanding Result itself, that follows the
Understanding process.

## C-R2 — Evolution As First-Class Ontological Position (D-5 / O5 R-2)

**Evolution** is introduced as a first-class ontological concept when
supported by the ratified corpus (IA-07; IA-09 §2.4/§13, which declares
Evolution Artefacts as first-class Mesh Artefacts):

```text
Knowledge may evolve.

Knowledge Statements remain stable.
Knowledge Characteristics may evolve.

Evolution is observation-driven, candidate-producing
and policy-gated.

Evolution does not determine Knowledge truth.
```

Evolution Artefacts (Evolution State, Evolution Evidence, Evolution
Candidates) are first-class fabric artefacts alongside Knowledge and
Relationships.

## C-R3 — Stimulus As First-Class Ontological Position (D-5 / O5 R-4)

**Stimulus** is introduced as the ontological observation layer (IA-06):

```text
A Stimulus Event is an immutable observation.

Stimulus owns what happened.
Stimulus does not own why it matters.

Knowledge validity never depends upon
successful Stimulus delivery.
```

## C-R4 — Maturity And Dissonance As Assessed Axes (D-5 / O5 R-5, under D-2 ownership)

**Maturity** and **Dissonance** are introduced as assessed dimensions of
Understanding stability (IA-08), under the ownership determined by
ACA-07 D-2:

```text
Maturity represents the stability of an
Understanding over time (IA-08 §1.2, §2.2).

Dissonance represents divergence or conflict
between understandings.

Engram Lifecycle & Maturity (IA-08) owns
Maturity and Dissonance.
Knowledge Evolution (IA-07) provides
Evidence, Signals and Inputs only.
```

Naming reconciliation: the body concept **"Cognitive Dissonance"
(F:1.9)** is reconciled with the implementation-architecture term
**"Dissonance" (IA-08)**. The two refer to the same concept; IA-08's
naming is authoritative going forward. F:1.9's core distinction
(`Engram Conflict ≠ Assertion Conflict`) stands unchanged.

## C-R5 — Governance As Ontological Position (D-5 / O5 R-3)

**Governance** is introduced as an ontological position (governance-model
§2; PSU-005) rather than existing only as an example Perspective and a
facthood governor (§9):

```text
Governance determines what is accepted as
Knowledge and under what conditions.

Facthood may be governed by Confidence,
Authority, Evidence and Governance.

Governance, Knowledge and Understanding are
distinct concerns with explicit boundaries.
```

## C-R6 — Mesh Stewardship And Re-Evaluation (D-5 / O5 R-4)

Introduced per IA-09: **Mesh Authority** (authority belongs to the
Fabric, not individual nodes), **Mesh Stewardship** (nodes participate
in stewardship of first-class Mesh Artefacts: Knowledge, Registry and
Evolution Artefacts) and **Mesh Re-Evaluation** (degree-based impact
re-evaluation following change). The Knowledge Fabric position (§12)
extends to the distributed Fabric without alteration of its definition.

## C-R7 — Perspective Derivation Chain Alignment (D-5 / O5 R-7)

The perspective-model §2 derivation chain is to be aligned with the
ordering of ontology §2 (this addendum records the required alignment;
the perspective-model edit is executed separately under the same
authority). The ontology §2 chain itself stands, with the refinement
from C-R1: the Understanding stage produces Understanding Results, and
Engram construction follows as a separate stage.

## C-R8 — Fabric Behaviour Position

The ontology deliberately does not introduce **Fabric Behaviour**
(deterministic/governed/experiential/adaptive, foundations F:2.3) as an
ontological position. Behaviour classification remains recorded in
knowledge-foundations.md; this addendum records that decision rather
than expanding the ontology.

## Provenance

```text
Authority act:    ECOS-F-ACA-07 — Part 2 Architecture Closure,
                  Reconciliation & Tranche A Commencement Authority
                  Determination (D-5)
Reports executed: O5 Knowledge Ontology Reconciliation Report
                  (ECOS-F-ACA-06 execution record §8)
Executed:         2026-11-18
Registry impact:  none — no tranche opened by this amendment
```
# ECOS-F Shared Understanding

# F:12 - Operational Model

## Version 1

**Status:** Discovery Complete

**Purpose:** Establish a shared operational model for the Knowledge Fabric including persistence, lifecycle management, retention, snapshots, backups, recovery, scale, observability and operational governance.

---

# 1. Scope

This interview focuses on:

```text
Lifecycle

Persistence

Materialisation

Snapshots

Archives

Backups

Recovery

Scale

Storage Tiers

Observability

Operational Governance
```

The purpose of this document is not to redefine the Knowledge Fabric.

The purpose is to define how the Knowledge Fabric operates, survives and evolves over time.

---

# 2. Operational Principles

## F:12.1

The Knowledge Fabric is designed to preserve knowledge while allowing understanding to evolve.

---

## Foundational Principles

```text
Preserve History

Preserve Lineage

Preserve Provenance

Prefer Re-Evaluation

Prefer Archive Over Deletion

Prefer Recovery Over Recreation

Preserve Understanding Where Practical
```

---

## Principle

Knowledge loss should be exceptional.

Operational processes should seek to preserve knowledge and understanding whenever practical.

---

## F:12.1 Finding

Knowledge preservation is preferred over knowledge destruction.

Deletion must be considered an exceptional operational activity.

---

# 3. Knowledge Lifecycle

## F:12.2

Knowledge Artefacts participate in a lifecycle.

---

## Lifecycle Model

```text
Active

    ↓

Ageing

    ↓

Decaying

    ↓

Review

    ↓

Archive

    ↓

Rehydrate

or

Delete
```

---

## Decay Indicators

Examples:

```text
Last Used

Last Referenced

Last Traversed

Confidence Decline

Relationship Decline

Supersession

Contradiction Pressure

Governance Status

Review Age
```

---

## Review Process

Review may be performed by:

```text
Human Review

AI Review

Governance Review
```

depending upon policy.

---

## Possible Outcomes

```text
Remain Active

Increase Confidence

Decrease Confidence

Archive

Delete
```

---

## Principle

Decay indicates a need for review.

Decay does not imply deletion.

---

## F:12.2 Finding

Knowledge Artefacts follow a lifecycle driven by vitality, relevance, confidence, governance and usage signals.

---

# 4. Persistence & Materialisation

## F:12.3

Knowledge persistence is classified into operational tiers.

---

# Tier 1 - Authoritative Knowledge

Must Persist.

Examples:

```text
Assertions

Relationships

Collections

Governance Metadata

Provenance

Trust Metadata
```

---

## Failure Impact

```text
Knowledge Loss
```

---

# Tier 2 - Materialised Understanding

Should Persist.

Examples:

```text
Engrams

Engram Derivation Instructions

Understanding Provenance

Understanding Snapshots
```

---

## Failure Impact

```text
Understanding Drift
```

rather than knowledge loss.

---

## Principle

An Engram may be regenerated.

A regenerated Engram is not guaranteed to be identical to the original Engram.

---

# Tier 3 - Operational Knowledge

Optional Persistence.

Examples:

```text
Derived Assertions

Discovery Results

Candidate Sets

Activation Windows

Hydration State
```

---

## Principle

These artefacts may be regenerated.

---

# Tier 4 - Runtime State

Transient.

Examples:

```text
Live Sessions

Temporary Context

Streaming Operations

Traversal State

Work Queues
```

---

## Principle

Runtime state need not survive restart.

---

## F:12.3 Finding

Persistence requirements vary according to artefact type and the consequences of losing that artefact.

---

# 5. Local Operational Storage

## F:12.4

All nodes require operational storage.

---

## Purpose

Support:

```text
Caching

Hydration

Streaming

Temporary Processing

Snapshot Operations

Recovery Operations
```

---

## Principle

Operational storage does not participate in authoritative knowledge governance.

---

## F:12.4 Finding

Every Lattice node should maintain local operational storage independent from Knowledge Fabric persistence.

---

# 6. Snapshot Model

## F:12.5

Snapshots preserve active knowledge state.

---

## Snapshot Principle

A snapshot captures active artefacts at a point in time.

Archived artefacts are not included.

---

## Snapshot Layers

### Assertion Snapshot

```text
Assertions

Confidence

Governance

Provenance
```

---

### Relationship Snapshot

```text
Relationships

Relationship Metadata
```

---

### Collection Snapshot

```text
Collections

Membership

Collection Metadata
```

---

### Engram Snapshot

```text
Engrams

Derivation Instructions

Understanding Metadata
```

---

### Governance Snapshot

```text
Governance State

Trust Policies

Retention Policies
```

---

### Exchange Snapshot

```text
Subscriptions

Federation Agreements

Exchange State
```

---

# Lattice Snapshot

A Lattice Snapshot consists of:

```text
Snapshot Manifest

+
Assertion Snapshot

+
Relationship Snapshot

+
Collection Snapshot

+
Engram Snapshot

+
Governance Snapshot

+
Exchange Snapshot
```

---

## Snapshot Manifest

Contains:

```text
Snapshot Metadata

Artefact Counts

Version Information

Dependency Ordering

Archive References
```

---

## Principle

Snapshots preserve active knowledge state.

Snapshots do not preserve archived knowledge content.

---

## F:12.5 Finding

Snapshots are hierarchical and consist of layered knowledge preservation units governed through a snapshot manifest.

---

# 7. Archive Model

## F:12.6

Archives preserve inactive knowledge.

---

## Archive Principle

Archived artefacts no longer participate in:

```text
Discovery

Understanding

Subscriptions

Re-Evaluation

Placement
```

unless rehydrated.

---

## Rehydration

```text
Archive

    ↓

Rehydrate

    ↓

Active Fabric
```

---

## Principle

Archive is preferred over deletion.

---

## F:12.6 Finding

Archived knowledge remains recoverable and may re-enter the active fabric through rehydration.

---

# 8. Backup Model

## F:12.7

Backups are recoverable preservation packages.

---

## Backup Contents

```text
Snapshots

Snapshot Manifest

Archive References

Backup Metadata

Verification Data

Signatures

Encryption Metadata
```

---

## Backup Operations

```text
Compress

Encrypt

Sign

Verify
```

---

## Scope

Backups are lattice-scoped.

---

## Multi-Lattice Environments

Meshes coordinate backup operations.

Lattices remain the authoritative backup boundary.

---

## Principle

Replication provides availability.

Snapshots provide preservation.

Archives provide retention.

Backups provide recovery.

---

## F:12.7 Finding

Backups are disaster recovery artefacts composed of snapshots, manifests and archive references.

---

# 9. Recovery Model

## F:12.8

Recovery is hierarchical.

---

## Restoration Sequence

```text
Assertions

    ↓

Relationships

    ↓

Collections

    ↓

Engrams

    ↓

Governance

    ↓

Exchange State

    ↓

Operational
```

---

## Principle

Recovery should restore knowledge layers sequentially.

---

## F:12.8 Finding

Lattice restoration should be performed through ordered knowledge-layer restoration rather than monolithic restore operations.

---

# 10. Scale Model

## F:12.9

Scale is primarily driven through knowledge complexity rather than artefact count.

---

## Major Scaling Factors

```text
Assertion Count

Relationship Count

Relationship Density

Governance Metadata

Provenance Volume

Historical State

Audit Trails
```

---

## Principle

Operational scale is dominated by metadata, relationships and governance overhead rather than assertion content.

---

## Governance Optimisation

Different lattices may implement different governance profiles.

Examples:

```text
Deep Audit Lattice

Research Lattice

Lightweight Knowledge Lattice
```

---

## Principle

Lattice separation may be used as a governance and storage optimisation strategy.

---

## Relationship Aggregates

Implementations may provide relationship aggregates.

Example:

```text
ASSERT-01

        ↓

ASSERT-01-REL
```

containing:

```text
Incoming Relationships

Outgoing Relationships

Relationship Metadata
```

for direct retrieval.

---

## F:12.9 Finding

Operational scale should be evaluated through knowledge density, metadata volume and relationship complexity rather than object counts alone.

---

# 11. Storage Tier Model

## F:12.10

Knowledge progresses through storage tiers.

---

## Hot Tier

Frequently used knowledge.

---

## Warm Tier

Available but less active knowledge.

---

## Cold Tier

Rarely used knowledge.

---

## Archive Tier

Inactive recoverable knowledge.

---

## Dark Tier

Deleted knowledge records.

Contains:

```text
Deletion Metadata

Deletion Reason

Deletion Authority

Deletion Timestamp
```

but not the deleted knowledge itself.

---

## Principle

The Dark Tier preserves proof of deletion rather than deleted knowledge.

---

## F:12.10 Finding

Storage tiers govern operational treatment of knowledge while preserving logical continuity.

---

# 12. Resource Optimisation

## F:12.11

Operational optimisation must preserve knowledge integrity.

---

## Valid Optimisations

```text
Cache Management

Hydration Reduction

Replication Rebalancing

Compression

Compaction

Tier Migration
```

---

## Invalid Optimisations

```text
Removing Provenance

Removing Contradictions

Removing Relationships

Removing Governance History
```

for performance reasons.

---

## Principle

Optimisation may reduce resource consumption.

Optimisation must not reduce knowledge integrity.

---

## F:12.11 Finding

Operational optimisation is permissible provided Knowledge Fabric semantics remain unchanged.

---

# 13. Observability

## F:12.12

The fabric must expose operational and knowledge health metrics.

---

## Technology Support

Examples:

```text
OpenTelemetry

Prometheus

Grafana
```

---

# Infrastructure Metrics

```text
CPU

Memory

Storage

Network

Queue Lengths

Cache Health
```

---

# Service Metrics

```text
Discovery Health

Understanding Health

Re-Evaluation Health

Stewardship Health
```

---

# Knowledge Health Metrics

Examples:

```text
Vitality Score

Decay Candidates

Relationship Density

Connectivity

Archive Candidates

Knowledge Growth
```

---

## Understanding Metrics

Examples:

```text
Engram Creation

Engram Refresh

Repeated Query Patterns

Collection Utilisation

Perspective Quality
```

---

## User Quality Metrics

Examples:

```text
False Result Reports

Perspective Challenges

Lens Challenges

Governance Challenges
```

---

## Principle

Knowledge health is distinct from infrastructure health.

---

## F:12.12 Finding

The fabric shall expose Knowledge Health metrics in addition to traditional operational metrics.

---

# 14. Operational Governance

## F:12.13

Operational activities are governed independently from knowledge activities.

---

## Knowledge Operations

```text
Create Assertion

Create Relationship

Create Engram

Create Collection
```

---

## Preservation Operations

```text
Snapshot

Backup

Archive

Restore

Rehydrate
```

---

## Fabric Operations

```text
Replication

Placement

Hydration

Recovery

Re-Evaluation
```

---

## Destructive Operations

```text
Delete Assertion

Delete Engram

Delete Archive

Purge Snapshot
```

---

## AI Assistance

AI may:

```text
Recommend Review

Recommend Archive

Recommend Rehydrate
```

---

## AI Controlled Archive

Where explicitly authorised by governance policy:

```text
AI May Archive
```

---

## AI Controlled Delete

```text
Not Recommended
```

without explicit governance approval.

---

## Snapshot-Assisted Review

Snapshot activities may evaluate:

```text
Vitality

Decay

Usage

Relationships
```

and nominate review candidates.

---

## F:12.13 Finding

Knowledge lifecycle management should be policy-driven and may utilise AI-assisted archival recommendation and execution where explicitly authorised.

---

# Open Questions Register

## F12-OQ1 - Perspective-Specific Confidence

Should confidence be represented as:

```text
Single Confidence

or

Perspective-Specific Confidence Profiles
```

?

---

## F12-OQ2 - Relationship Aggregate Model

Should relationship aggregates become:

```text
First-Class Artefacts

Materialised Views

Operational Optimisations
```

?

---

## F12-OQ3 - Dark Tier Retention

How long should deletion records remain within the Dark Tier?

---

## F12-OQ4 - Governance Profile Templates

Should common governance profiles become reusable operational templates?

Examples:

```text
Research

Healthcare

Finance

Public Knowledge
```

---

## F12-OQ5 - Engram Drift Detection

How should regenerated Engrams be compared against historical Understanding?

---

# Future Concerns Register

## F12-FC1

Autonomous Lifecycle Management

Future support for:

```text
Self-Archiving

Self-Rehydration

Lifecycle Automation
```

---

## F12-FC2

Knowledge Vitality Standards

Formal vitality scoring and decay models.

---

## F12-FC3

Large Scale Fabric Operation

Multi-billion assertion and relationship environments.

---

## F12-FC4

Knowledge Tier Optimisation

Advanced storage placement and tier migration.

---

## F12-FC5

Historical Understanding Preservation

Long-term preservation and replay of historical Engrams.

---

## F12-FC6

Operational Digital Preservation

Decades-long retention models for regulated knowledge estates.

---

# F:12 Closure Assessment

The Operational Model establishes:

```text
✓ Knowledge Lifecycle

✓ Persistence Model

✓ Materialisation Model

✓ Snapshot Model

✓ Archive Model

✓ Backup Model

✓ Recovery Model

✓ Scale Model

✓ Storage Tiers

✓ Resource Optimisation

✓ Observability

✓ Operational Governance
```

---

## F:12 Core Principle

```text
Replication preserves availability.

Snapshots preserve active state.

Archives preserve historical knowledge.

Backups preserve recoverability.

Governance preserves integrity.
```

Together F:1 through F:12 establish the conceptual, operational and exchange foundations of the Lattice Knowledge Fabric and provide the basis for ADR extraction and implementation planning.
# ECOS-F Shared Understanding
## F:4 - Perspective Model
### Version 1

**Status:** In Progress

**Purpose:** Establish a shared conceptual understanding of Perspectives, Lenses, Understanding Guidance, Significance Determination and how Perspectives influence Understanding, Engrams, Assertions and Synaptic.

---

# 1. Scope

This interview focuses on:

```text
What a Perspective is.

What a Perspective contains.

What a Perspective owns.

What a Perspective influences.

How Perspectives affect:
    Understanding
    Engrams
    Assertions
    Relationships
    Synaptic
```

The purpose of this interview is not to define implementation.

The purpose is to establish a stable conceptual model for perspective-driven understanding.

---

# 2. Current Position

Previous interviews established:

```text
Content
    ↓

Information
    ↓

Understanding
    ↓

Engram
    ↓

Knowledge Assertions
    ↓

Relationships
```

and:

```text
Understanding
```

is a process rather than an artefact.

and:

```text
Engram
```

is the result of Understanding.

Therefore:

```text
Perspective
```

becomes one of the key inputs into the Understanding process.

---

# 3. Current Shared Understanding

## F:4.1 Perspective

A Perspective represents a conceptual viewpoint through which Information and Knowledge are interpreted.

Examples:

```text
Family

Governance

Engineering

Meteorological

Tourism

Security
```

A Perspective does not itself constitute Knowledge.

A Perspective influences how Knowledge is interpreted.
See F:4.17 for the complete Perspective Data Model and Understanding Topology.

---

## F:4.2 Lens

A Lens is the concrete mechanism through which a Perspective is applied.

A Lens may define:

```text
Goals
Filters
Vocabulary
Relationship Preferences
Fact Thresholds
Confidence Thresholds
```
See F:4.12 for the complete Lens Data Model.


A Lens does not create Knowledge.

A Lens influences Understanding.

---

## F:4.3 Understanding

Understanding applies a Lens to an Information Set.

Conceptually:

```text
Understanding(
    Information,
    Lens
)
    → Engram
```

The resulting Engram contains those Assertions and Relationships considered significant under that Lens.

---

# Findings Register

## F:4.1

A Perspective is best understood as a viewpoint rather than a collection of Knowledge.

Status:

```text
Provisionally Accepted
```

---

## F:4.2

A Lens is the mechanism through which a Perspective is applied during Understanding.

Status:

```text
Provisionally Accepted
```

---

## F:4.3

The application of a Lens may be performed by an AI Provider, deterministic logic or a combination of both.

Status:

```text
Provisionally Accepted
```

--- 

# F:4.4 Lens Composition

A Lens may be composed from multiple Lenses.
Composition is not merely structural reuse.

Composition defines the order in which significance, vocabulary, thresholds and relationship preferences are applied during Understanding.

Example:

Family Lens
    ↓
Travel Lens


may produce a different result to:

Travel Lens
    ↓
Family Lens


because significance determination occurs sequentially.

### Deterministic Behaviour

The ordering of Lenses is considered significant.

For example:

Family Lens
    ↓
Travel Lens


may prioritise:

People
before:
Locations


whereas:

Travel Lens
    ↓
Family Lens


may prioritise:

Locations
before:
People


Even when operating over the same Information Set.

Therefore:

Lens ordering forms part of the
deterministic definition of understanding.

Lens Composition Modes

A Lens may permit:

- Additive
- Override
- Merge
- Protected


behaviour when participating in compound Lenses.

These controls are considered governance concerns rather than understanding concerns.

Lens Governance

A Lens may define:

- Whether it may be inherited.
- Whether it may be composed.
- Whether composition is restricted.
- Whether portions of the Lens are protected.

This allows Lens authors to control how understanding behaviour may be extended.

Important Consequence

This creates an interesting distinction:

A Lens is not:
Knowledge
nor:
Understanding

Instead:

A Lens describes:
How Understanding should occur.


A Lens may therefore be:

- Persisted
- Versioned
- Governed
- Shared
- Composed


without becoming a Knowledge Artefact.

# F:4.5

Lenses are governed interpretation artefacts rather than knowledge artefacts.

Lenses may be persisted within the Lattice and participate in governance, versioning and composition.

However:

Lenses do not become Assertions.

Lenses do not become Relationships.

Lenses do not become Engrams.


A Lens influences Knowledge and Understanding without itself participating in the Knowledge Fabric.

I actually think this answers something we were struggling with earlier:

Assertion = What is known
Engram = What is understood
Lens = How understanding occurs


Those now feel like three very distinct concepts rather than variations of the same thing.



## F:4.6 - Compound Lens Composition

### Status

Candidate Finding

### Principle

A Compound Lens is an ordered composition of one or more Lenses.

A Compound Lens allows Understanding to be performed through multiple viewpoints while preserving deterministic execution behaviour.

A Compound Lens is not inheritance.

A Compound Lens is an execution pipeline.

---

### Composition Model

Example:

```text
Family Lens
    ↓

Travel Lens
    ↓

Safety Lens
```

The resulting Understanding is produced from the ordered application of all participating Lenses.

The order of execution is significant.

---

### Deterministic Execution

The following:

```text
Family
    ↓
Travel
```

is not equivalent to:

```text
Travel
    ↓
Family
```

because each Lens may alter:

```text
Significance

Vocabulary

Relationship Preferences

Fact Thresholds

Confidence Thresholds
```

before subsequent Lenses are applied.

Lens ordering therefore forms part of the deterministic definition of Understanding.

Changing Lens order constitutes behavioural change.

---

### Lens Composition Modes

A Lens may declare how it participates within a Compound Lens.

Candidate modes:

```text
Additive

Override

Merge

Protected
```

#### Additive

The Lens contributes behaviour without modifying existing behaviour.

#### Override

The Lens replaces selected behaviour inherited from previous execution stages.

#### Merge

The Lens combines its behaviour with previously applied Lenses.

Conflict resolution rules may be required.

#### Protected

Some portions of a Lens may not be overridden or modified.

Examples:

```text
Vocabulary protected

Relationship Preferences protected

Goals protected
```

---

### Lens Governance

A Lens may declare:

```text
Composable

Non-Composable

Protected

Restricted

Version Locked
```

allowing ownership and governance models to control Lens reuse.

---

## Finding F:4.6

Compound Lenses are ordered compositions of Lenses.

Execution order is considered part of the Lens definition itself and contributes directly to deterministic Understanding behaviour.

---

# F:4.7 - Lens Execution Semantics

### Status

Candidate Finding

### Principle

A Lens does not directly create Knowledge.

A Lens influences Understanding.

The Understanding process applies one or more Lenses to available Knowledge Structures in order to derive an Engram.

---

### Lens Inputs

A Lens may operate over:

```text
Information

Assertions

Relationship Assertions

Relationships

Engrams
```

A Lens is not restricted to raw content-derived information.

A Lens may operate over existing knowledge and prior understanding.

---

### Lens Outputs

A Lens does not typically create Assertions directly.

A Lens contributes:

```text
Significance

Prioritisation

Vocabulary Selection

Relationship Preferences

Confidence Interpretation

Fact Interpretation
```

which influence Engram generation.

---

### Understanding Pipeline

Conceptually:

```text
Knowledge Structures
    ↓

Lens
    ↓

Understanding
    ↓

Engram
```

where:

```text
Knowledge Structures
```

may include:

```text
Information

Assertions

Relationships

Engrams
```

---

### Intermediate Execution State

A Lens may adjust:

```text
Importance Scores

Fact Acceptance Thresholds

Relationship Visibility

Relationship Classification Preferences

Vocabulary Selection
```

before the next Lens executes.

Therefore Understanding should be considered an accumulation process rather than a single transformation.

---

## Finding F:4.7

Lens execution operates over multiple knowledge abstraction levels and influences how Understanding determines significance rather than directly creating Knowledge.

---

# F:4.8 - Engram Reuse, Expansion and Unpacking

### Status

Candidate Finding

### Principle

An Engram is both:

```text
An Output Of Understanding
```

and:

```text
An Input To Future Understanding
```

Engrams are therefore reusable understanding artefacts.

---

### Engrams As Understanding Rollups

An Engram may represent:

```text
Many Assertions

Many Relationship Assertions

Many Relationships
```

through a coherent Perspective-aligned understanding.

Example:

```text
Spain Holiday Engram
```

may encapsulate:

```text
Travel Information

Holiday Information

Location Information

Family Information
```

without requiring each Lens execution to revisit all underlying knowledge structures.

---

### Engram Unpacking

A Lens may consume an Engram at multiple levels.

#### Opaque Consumption

Treat the Engram as a single understanding artefact.

Example:

```text
Family Holiday Engram

supports

Travel Safety Analysis
```

without unpacking internal assertions.

---

#### Partial Unpacking

Extract only relevant assertions or relationships.

Example:

```text
Location Assertions Only

Travel Assertions Only
```

---

#### Full Unpacking

Expand the Engram into all underlying structures.

Example:

```text
All Assertions

All Relationship Assertions

All Relationships
```

become available for Understanding.

---

### Engram Merging

Multiple Engrams may be combined.

Examples:

```text
Family Engram
+
Travel Engram

Family Engram
+
Safety Engram

Governance Engram
+
Engineering Engram
```

The resulting Engram should preserve lineage information.

---

## Finding F:4.8

Engrams act as reusable understanding rollups which may participate as both inputs and outputs of the Understanding process.

---

# F:4.9 - Engram Materialisation and Cache Semantics

### Status

Candidate Finding

### Principle

Most Engrams should be considered Understanding Artefacts.

However some Engrams may additionally act as cached Understanding results.

---

### Materialised Engrams

A Materialised Engram represents:

```text
Persisted Understanding
```

derived from:

```text
Known Inputs

Known Lenses

Known Knowledge Structures
```

allowing expensive Understanding operations to be reused.

---

### Reconstructable Engrams

An Engram may optionally record:

```text
Source Assertions

Source Relationships

Source Engrams

Lens Chain

Understanding Version

Lineage Information
```

allowing the Engram to be reconstructed.

---

### Cache Invalidation

A Materialised Engram may become invalid if:

```text
Source Assertions Change

Source Relationships Change

Fact Status Changes

Lens Definitions Change

Understanding Behaviour Changes

Classification Rules Change
```

---

### Invalidation Behaviour

Candidate behaviours:

```text
Invalidate Immediately

Mark Stale

Rebuild On Demand

Lazy Rebuild

Permanent Snapshot
```

---

### Rebuild Capability

Not all Engrams are required to be rebuildable.

Candidate metadata:

```text
Reconstructable

Materialised

Snapshot

Immutable

Transient
```

---

### Knowledge Stability

The existence of a Materialised Engram does not imply that the underlying Knowledge has changed.

An Engram remains:

```text
Understanding

not

Knowledge
```

The Engram represents the result of applying a Lens chain to the current knowledge state.

---

### Compound Lens Data Flow

Current candidate execution model:

```text
Information
Assertions
Relationship Assertions
Relationships
Existing Engrams

        ↓

Lens A

        ↓

Intermediate Understanding State

        ↓

Lens B

        ↓

Intermediate Understanding State

        ↓

Lens C

        ↓

Understanding

        ↓

Engram

        ↓

Materialise (Optional)
```

A subsequent Lens may consume:

```text
Raw Knowledge Structures

Materialised Engrams

Or Both
```

depending upon the Understanding strategy.

---

## Finding F:4.9

Engrams may optionally operate as materialised understanding caches. Reconstructable Engrams may be invalidated and rebuilt when their source knowledge, relationships, lenses or understanding semantics change.

---

## F:4.10 - Lens Conflict Resolution and Constraint Accumulation

### Status

Candidate Finding

### Principle

Lens conflict should not be treated as a knowledge conflict.

Lens conflict occurs when multiple Lenses attempt to influence Understanding in different ways.

The underlying Knowledge Fabric remains unchanged.

Conflict therefore exists within:

```text
Interpretation

Significance

Classification

Thresholds

Understanding Behaviour
```

rather than within Knowledge itself.

---

### Knowledge Preservation Principle

A Lens must not remove Knowledge.

A Lens may:

```text
Prioritise

Weight

Rank

Suppress

Hide

Promote

Deprioritise
```

Knowledge Structures during Understanding.

However:

```text
Assertions

Relationship Assertions

Relationships

Engrams
```

remain available for future Understanding operations.

This ensures that changing Perspectives does not require Knowledge reconstruction.

---

### Conflict Categories

Candidate conflict classes include:

#### Vocabulary Conflict

```text
travelling_with

versus

holidaying_with
```

A semantic classification difference.

May not require resolution.

---

#### Significance Conflict

```text
Family Lens

People = High
```

versus

```text
Meteorological Lens

Weather = High
```

A prioritisation conflict.

---

#### Threshold Conflict

```text
Confidence > 0.50
```

versus

```text
Confidence > 0.95
```

A constraint conflict.

---

#### Relationship Preference Conflict

```text
Family Relationships
```

versus

```text
Geographic Relationships
```

A relationship visibility conflict.

---

#### Governance Conflict

```text
Composable
```

versus

```text
Protected
```

A control conflict.

---

### Conflict Resolution Modes

Candidate modes:

#### Override

Later Lens replaces previous behaviour.

```text
Lens A
    ↓
Lens B
```

Lens B wins.

---

#### Merge

Behaviour is combined.

Conflict rules determine the resulting state.

---

#### Preserve

Both outcomes remain visible.

Allows intentional divergence.

Suitable for:

```text
Competing Perspectives

Governance Reviews

Cognitive Dissonance Analysis
```

---

#### Abort

Execution stops.

Conflict requires intervention.

---

#### Escalate

Understanding continues but conflict is recorded.

Governance or human review may be required.

---

#### Least Privilege

The most restrictive interpretation is selected.

Examples:

```text
Confidence > 0.50

Confidence > 0.95
```

Effective result:

```text
Confidence > 0.95
```

and:

```text
Fact Status >= Accepted

Fact Status >= Authorised
```

Effective result:

```text
Fact Status >= Authorised
```

Least Privilege is expected to be particularly useful for:

```text
Security

Governance

Compliance
```

understanding scenarios.

---

### Constraint Accumulation

Lens execution should be viewed as:

```text
Constraint Accumulation
```

rather than:

```text
Knowledge Filtering
```

Knowledge remains stable.

Interpretation evolves.

---

## Finding F:4.10 Continued

Lens conflict is primarily an interpretation concern rather than a Knowledge concern.

Compound Lenses accumulate and resolve interpretation constraints while preserving access to the underlying Knowledge Fabric.

---

# F:4.11 - Compound Lens Data Flow and Understanding Paths

### Status

Candidate Finding

### Principle

A Lens operates over available Knowledge Structures.

Understanding may execute through multiple Lens execution paths before producing an Engram.

Lens execution is therefore not limited to simple serial processing.

---

### Supported Understanding Inputs

A Lens may consume:

```text
Information

Assertions

Relationship Assertions

Relationships

Engrams
```

Existing Engrams are considered valid Understanding inputs.

---

### Serial Lens Flow

Sequential execution.

```text
Knowledge Structures
        ↓

Lens A
        ↓

Lens B
        ↓

Lens C
        ↓

Understanding
        ↓

Engram
```

Each Lens contributes to a shared understanding state.

Execution order is significant.

---

### Parallel Lens Flow

Independent execution paths.

```text
Knowledge Structures
        ↓

 ┌─────────────┐
 │             │
 ↓             ↓

Lens A      Lens B

 ↓             ↓

Subset A    Subset B

 └─────┬───────┘
       ↓

Union

       ↓

Lens C

       ↓

Engram
```

Parallel paths allow different significance models to be applied simultaneously.

---

### Federated Lens Flow

Independent Engram production.

```text
Knowledge Structures

    ↓

Lens A
    ↓
Engram A

Lens B
    ↓
Engram B

Lens C
    ↓
Engram C

    ↓

Merge

    ↓

Compound Engram
```

This maximises:

```text
Explainability

Traceability

Governance Visibility
```

---

### Engram Rehydration Flow

Understanding operating over prior Understanding.

```text
Engram
    ↓

Unpack

    ↓

Lens

    ↓

New Engram
```

This permits progressive construction of higher-order understanding.

---

### Engram Unpacking Semantics

An Engram may be consumed in multiple ways.

#### Opaque Consumption

```text
Engram
```

treated as a single understanding artefact.

No internal inspection.

---

#### Partial Unpacking

Only selected portions become visible.

Examples:

```text
Assertions Only

Relationships Only

Travel Assertions Only
```

---

#### Full Unpacking

The complete underlying structure becomes available.

Examples:

```text
Assertions

Relationship Assertions

Relationships

Source Engrams
```

---

### Engram Rollup Principle

An Engram may act as:

```text
Understanding

Compression

Aggregation

Rollup

Reuse Mechanism
```

for previously derived Understanding.

This allows future Lens execution to avoid unnecessary reprocessing of lower-level structures.

---

### Materialised Engrams

Some Engrams may be materialised.

In this mode the Engram acts as a reusable Understanding cache.

The Engram may record:

```text
Source Assertions

Source Relationships

Source Engrams

Lens Chain

Understanding Version

Lineage
```

enabling reconstruction.

---

### Cache Invalidation Semantics

A materialised Engram may become stale when:

```text
Source Assertions Change

Source Relationships Change

Fact Status Changes

Lens Definitions Change

Understanding Semantics Change

Governance Rules Change
```

---

### Candidate Invalidation Modes

```text
Immediate Invalidate

Mark Stale

Rebuild On Demand

Lazy Rebuild

Permanent Snapshot
```

---

### Reconstructable Engrams

Not all Engrams are required to be rebuildable.

Candidate flags:

```text
Reconstructable

Materialised

Snapshot

Immutable

Transient
```

---

### Knowledge Preservation Principle

Even when an Engram is materialised:

```text
Knowledge
```

remains the underlying source of truth.

An Engram represents:

```text
Understanding Of Knowledge
```

rather than Knowledge itself.

---

## Finding F:4.11

Understanding may execute through serial, parallel, federated or Engram-rehydrated flows.

Engrams may function as reusable understanding rollups which support efficient Knowledge interpretation while preserving determinism, explainability and reconstruction capability.

---

## F:4.12 - Lens Data Model

### Status

Candidate Finding

### Principle

A Lens is a governed interpretation artefact which defines how Understanding should derive significance from available Knowledge Structures.

A Lens is not Knowledge.

A Lens is not Understanding.

A Lens defines how Understanding occurs.

---

### Candidate Structure

```text
Lens
├─ Id
├─ Name
├─ Version
├─ Description
├─ Goals
├─ Filters
├─ Vocabulary
├─ Relationship Preferences
├─ Fact Thresholds
├─ Confidence Thresholds
├─ Composition Rules
├─ Conflict Rules
├─ Governance Rules
├─ Lineage
├─ Scope
├─ Status
└─ Metadata
```

---

### Id

Unique Lens identifier.

Example:

```text
family-lens
```

---

### Name

Human-friendly Lens name.

Examples:

```text
Family

Governance

Engineering

Travel

Meteorological
```

---

### Version

Version of the Lens definition.

Lens changes are considered behavioural changes.

Examples:

```text
1.0

2.0

2.1
```

---

### Description

Human-readable purpose.

Example:

```text
Prioritises family-related significance when
interpreting travel information.
```

---

### Goals

Describes intended outcomes.

Examples:

```text
Identify Family Relationships

Identify Holiday Activities

Identify Governance Risk
```

---

### Filters

Defines significance weighting.

Filters do not remove knowledge.

Filters influence:

```text
Importance

Visibility

Priority

Selection
```

---

### Vocabulary

Preferred terminology.

Examples:

```text
travelling_with

visited

holidayed_with
```

---

### Relationship Preferences

Preferred relationship classes.

Examples:

```text
Family

Temporal

Geographic

Governance

Dependency
```

---

### Fact Thresholds

Controls acceptable Fact Status.

Examples:

```text
Accepted+

Authorised+

Evidenced+
```

---

### Confidence Thresholds

Controls uncertainty tolerance.

Examples:

```text
0.50

0.75

0.95
```

---

### Composition Rules

Controls participation in Compound Lenses.

Examples:

```text
Additive

Merge

Override

Protected

Composable
```

---

### Conflict Rules

Controls how Lens conflicts are resolved.

Examples:

```text
Override

Preserve

Merge

Abort

Escalate

Least Privilege
```

---

### Governance Rules

Controls ownership and reuse.

Examples:

```text
Composable

Non-Composable

Version Locked

Private

Public

Governed
```

---

### Lineage

Relationship to prior Lens definitions.

Examples:

```text
Derived From

Inherited From

Composed From
```

---

### Scope

Operational applicability.

Examples:

```text
Personal

Collection

Domain

Organisation

Mesh
```

---

### Status

Lifecycle state.

Examples:

```text
Draft

Active

Superseded

Deprecated

Archived
```

---

## Finding F:4.12

Lenses are governed interpretation artefacts containing sufficient metadata to drive deterministic Understanding behaviour and Compound Lens execution.

---

## F:4.13 - Engram Data Model

### Status

Candidate Finding

### Principle

An Engram is a persistent understanding trace.

An Engram records the outcome of an Understanding Event performed over one or more:

```text
Assertions

Relationships

Existing Engrams
```

An Engram is not Knowledge.

An Engram is the persistent record of understanding derived from Knowledge.

---

### Candidate Structure

```text
Engram
├─ Id
├─ Name
├─ Version
├─ Perspective Identity
├─ Perspective Contributors
├─ Assertions
├─ Relationship Assertions
├─ Relationships
├─ Referenced Engrams
├─ Source Knowledge
├─ Understanding Event
├─ Provenance
├─ Attribution
├─ Trust
├─ Preservation
├─ Materialisation
├─ Reconstructability
├─ Validity
├─ Conflict State
├─ Lineage
├─ Generated At
└─ Metadata
```

---

### Id

Unique Engram identifier.

Examples:

```text
engram-family-spain-2026

engram-atlas-governance-001
```

---

### Name

Human-readable understanding name.

Examples:

```text
Spain Holiday 2026

Project Atlas Governance View

Provider Risk Assessment
```

---

### Version

Version of the Engram itself.

Engrams may evolve independently from source Knowledge.

Version changes should preserve historical reconstruction capability.

---

### Perspective Identity

The primary perspective under which the Engram is interpreted.

Examples:

```text
Family

Governance

Engineering

Travel

None
```

An Engram may exist without a Perspective.

This allows:

```text
Reference Collections

Accepted Knowledge Groups

Shared Understanding Structures
```

which do not require a specific viewpoint.

---

### Perspective Contributors

Records the Perspectives which contributed to the Understanding Event.

Examples:

```text
Family

Weather
```

or:

```text
Governance

Engineering

Security
```

Perspective Contributors provide provenance.

They do not necessarily define ownership of the resulting Engram.

---

### Assertions

Referenced Assertions considered significant within the Understanding Event.

Assertions remain authoritative within Lattice.

The Engram may references rather than hold them in situ in the Engram.

Every References will have an efficiency penalty for lookup

---

### Relationship Assertions

Referenced Relationship Assertions selected during Understanding.

---

### Relationships

Relationships determined to be significant within the resulting understanding.

---

### Referenced Engrams

Existing Engrams utilised during Understanding.

Examples:

```text
Family Holiday Engram

Travel Safety Engram

Provider Risk Engram
```

Referenced Engrams provide understanding lineage and support recursive understanding.

---

### Source Knowledge

Knowledge structures used during Understanding.

Examples:

```text
Assertions

Relationships

Engrams
```

Source Knowledge provides traceability and reconstruction capability.

---

### Understanding Event

Describes the Understanding operation which produced the Engram.

May include:

```text
Perspective

Perspective Contributors

Lens Chain

Understanding Strategy

Flow Type

Understanding Version
```

This represents:

```text
How the understanding occurred.
```

---

### Provenance

Records the origin of the Engram.

Examples:

```text
AI Generated

Human Curated

Imported

Hybrid Generated

Understanding Derived
```

---

### Attribution

Records responsible actors.

Examples:

```text
Created By

Updated By

Curated By

Approved By

Authorised By
```

Every Engram should be attributable.

---

### Trust

The trust state of the Engram.

Candidate metadata:

```text
Confidence

Fact Status

Acceptance State

Authority

Approval State
```

Trust in an Engram is independent of trust in its source Assertions.

---

### Preservation

Defines mutability behaviour.

Candidate values:

```text
Mutable

Immutable

Historical

Snapshot

Transient
```

Preservation determines how the Engram may evolve over time.

---

### Materialisation

Defines persistence behaviour.

Examples:

```text
Transient

Materialised

Snapshot
```

Materialised Engrams may function as understanding caches.

---

### Reconstructability

Defines rebuild capability.

Examples:

```text
Rebuildable

Partially Rebuildable

Non-Rebuildable
```

---

### Validity

Current validity state.

Examples:

```text
Valid

Stale

Pending Review

Pending Rebuild

Invalid
```

---

### Conflict State

Records unresolved understanding conflicts.

Examples:

```text
Perspective Divergence

Fact Ambiguity

Relationship Contradiction

Understanding Conflict
```

---

### Lineage

Records evolution history.

Examples:

```text
Derived From

Evolved From

Expanded From

Reconstructed From
```

The concept of:

```text
Merged From
```

is intentionally replaced by:

```text
Evolved From
```

because Engram composition is an Understanding Event rather than a structural merge.

---

### Generated At

Timestamp of Engram creation.

---

## Engram Behaviour

An Engram may function as:

```text
Understanding Trace

Understanding Artefact

Understanding Rollup

Understanding Cache

Understanding Input

Understanding Output
```

depending upon configuration.

---

## Engram Lifecycle

Candidate lifecycle:

```text
Draft

Active

Materialised

Stale

Reconstructed

Archived
```

Unlike Lenses, Engrams typically evolve through new Understanding Events rather than direct replacement.

---

## Important Principle

An Engram should not become an independent source of truth.

Knowledge remains authoritative within Lattice.

Engrams represent understanding derived from Knowledge.

---

## Finding F:4.13

Engrams are persistent understanding traces containing the provenance, attribution, lineage, reconstruction metadata and understanding outcomes required to support reusable, composable and auditable Understanding throughout the Knowledge Fabric.

---

## F:4.14 - Understanding Flow Types

### Status

Candidate Finding

### Purpose

Define the supported execution models through which Understanding may derive Engrams from Knowledge Structures.

Understanding is not restricted to a single execution mode.

Different flows may be more appropriate depending upon:

```text
Performance

Governance

Explainability

Determinism

Knowledge Volume

Lens Complexity

Engram Reuse
```

---

### Principle

All Understanding flows operate over the same conceptual inputs:

```text
Information

Assertions

Relationship Assertions

Relationships

Engrams
```

and produce:

```text
Engrams
```

The flow determines how Understanding reaches that result.

---

## Direct Flow

The simplest execution model.

```text
Knowledge Structures
        ↓

Lens
        ↓

Understanding
        ↓

Engram
```

Suitable for:

```text
Simple Analysis

Single Perspective Evaluation

Low Complexity
```

---

## Serial Flow

Sequential Lens execution.

```text
Knowledge Structures
        ↓

Lens A
        ↓

Lens B
        ↓

Lens C
        ↓

Understanding
        ↓

Engram
```

Each Lens contributes to a shared interpretation state.

Execution order is significant.

Example:

```text
Family
    ↓
Travel
```

is not necessarily equivalent to:

```text
Travel
    ↓
Family
```

---

## Parallel Flow

Multiple Lens paths execute independently.

```text
Knowledge Structures

      ↓

 ┌─────────────┐
 │             │
 ↓             ↓

Lens A      Lens B

 ↓             ↓

Subset A    Subset B

 └─────┬───────┘
       ↓

Union

       ↓

Lens C

       ↓

Engram
```

Different significance models may operate over the same knowledge simultaneously.

---

### Parallel Flow Principle

Parallel execution does not duplicate Knowledge.

Each Lens creates its own interpretation path.

Results may later be:

```text
Merged

Compared

Filtered

Prioritised
```

before final Engram creation.

---

## Federated Flow

Independent Understanding execution.

```text
Knowledge Structures
     ↓

Lens A
     ↓
Engram A

Lens B
     ↓
Engram B

Lens C
     ↓
Engram C

     ↓

Merge

     ↓

Compound Engram
```

This maximises:

```text
Explainability

Lineage

Traceability

Governance Visibility
```

because each intermediate Engram survives independently.

---

## Engram Rehydration Flow

Understanding operating over prior Understanding.

```text
Engram
    ↓

Unpack

    ↓

Lens

    ↓

New Engram
```

This permits:

```text
Recursive Understanding

Progressive Analysis

Understanding Refinement

Higher-Order Understanding
```

without revisiting original content.

---

## Hybrid Flow

Flow models may be combined.

Example:

```text
Parallel

    ↓

Federated

    ↓

Serial

    ↓

Compound Engram
```

No restriction currently exists preventing multiple flow types from participating within the same Understanding process.

---

### Flow Selection

Flow selection may be influenced by:

```text
Lens Definition

Governance

Performance Constraints

Explainability Requirements

Materialised Engram Availability
```

---

## Finding F:4.14

Understanding supports multiple execution flows including Direct, Serial, Parallel, Federated and Engram Rehydration modes.

These flow types may be combined to produce deterministic, explainable and reusable understanding outcomes.

---

# F:4.15 - Lens Lifecycle

### Status

Candidate Finding

### Purpose

Define how Lenses evolve over time.

A Lens represents understanding behaviour.

Changing a Lens therefore changes future Understanding outcomes.

Lens lifecycle must therefore be governed.

---

## Principle

Lenses are versioned interpretation artefacts.

A Lens version represents a deterministic Understanding definition.

Changes to a Lens produce a new Lens version.

A Lens should never silently change historical understanding.

---

## Candidate Lifecycle

```text
Draft
    ↓

Review
    ↓

Approved
    ↓

Active
    ↓

Superseded
    ↓

Archived
```

---

## Draft

Lens is under development.

Characteristics:

```text
Editable

Composable

Experimental

Not Governed
```

Understanding results should generally be considered provisional.

---

## Review

Lens is undergoing validation.

Examples:

```text
Peer Review

Governance Review

Domain Review

AI Review
```

Behaviour remains subject to change.

---

## Approved

Lens behaviour has been formally accepted.

Examples:

```text
Organisation Approved

Governance Approved

Domain Approved
```

Approved Lenses may be promoted to Active status.

---

## Active

Current recommended Lens.

Characteristics:

```text
Version Stable

Composable

Discoverable

Reusable
```

New Understanding work should typically target the Active version.

---

## Superseded

A newer Lens version exists.

The Lens remains valid.

However:

```text
New Development
```

should typically move to the newer version.

---

## Archived

Lens retained for historical reconstruction and audit purposes.

The Lens is no longer recommended for active use.

---

## Lens Versioning

Lens changes create new versions.

Examples:

```text
Vocabulary Changes

Filter Changes

Threshold Changes

Relationship Preference Changes

Conflict Rule Changes
```

all constitute behavioural changes.

---

### Important Principle

```text
Lens Behaviour
    =
Understanding Behaviour
```

Changing a Lens may therefore alter resulting Engrams.

---

## Engram Impact

A Lens change does not automatically invalidate existing Engrams.

However:

```text
Reconstructable Engrams
```

may be marked:

```text
Stale

Requires Review

Eligible For Rebuild
```

depending upon governance policy.

---

## Lens Dependencies

Lenses may participate in:

```text
Compound Lenses

Inherited Lens Structures

Lens Chains
```

Lifecycle changes therefore have dependency implications.

Examples:

```text
Lens A
```

being superseded may affect:

```text
Compound Lens B

Compound Lens C

Compound Lens D
```

which consume it.

---

## Lens Governance

A Lens may define lifecycle controls.

Examples:

```text
Public

Restricted

Private

Organisation Scoped

Collection Scoped

Version Locked

Protected
```

---

## Historical Reproducibility

The Lens version used during Understanding should be retained within the resulting Engram.

This permits:

```text
Replay

Audit

Understanding Reconstruction

Historical Analysis
```

even when newer Lens versions exist.

---

## Finding F:4.15

Lenses are governed, versioned interpretation artefacts with independent lifecycles. Changes to Lens definitions constitute behavioural changes and must be versioned to preserve deterministic Understanding, replayability and auditability.

---

F:4.16

Lenses are governed Registry Artefacts rather
than Knowledge Artefacts.

Lenses define how Understanding occurs but do
not themselves participate in the Knowledge
Fabric.

Lenses may therefore be:

- Persisted
- Versioned
- Governed
- Composed
- Discovered
- Shared

in a manner similar to other Chorais Registry
Artefacts including Personas, Scenas and
Assemblies.

---

## F:4.17 - Perspective Model and Understanding Topology

### Status

Candidate Finding

### Purpose

Define the role of Perspectives within the Understanding architecture and establish the relationships between:

```text
Perspective

Lens

Understanding

Engram

Knowledge
```

This section formalises the distinction between conceptual viewpoint, understanding behaviour and understanding output.

---

## Principle

Perspective and Lens are not equivalent concepts.

A Perspective defines:

```text
Why Understanding occurs.
```

A Lens defines:

```text
How Understanding occurs.
```

An Engram represents:

```text
What was understood.
```

These concepts exist at different levels of abstraction and should remain separate within the ontology.

---

## Perspective Definition

A Perspective represents a conceptual viewpoint through which Knowledge is interpreted.

Examples:

```text
Family

Governance

Engineering

Security

Travel

Meteorological

Genealogical
```

A Perspective is not a Knowledge Artefact.

A Perspective is not an Understanding Artefact.

A Perspective represents intent.

---

## Perspective Characteristics

A Perspective defines:

```text
Purpose

Viewpoint

Interpretive Intent

Domain of Interest

Meaning Context
```

A Perspective does not directly execute.

A Perspective does not directly generate Engrams.

A Perspective provides the conceptual context within which Understanding occurs.

---

## Lens Definition

A Lens is a governed interpretation artefact which implements behaviour associated with a Perspective.

Examples:

```text
Relationship Lens

Significance Lens

Travel Lens

Risk Lens

Safety Lens

Dependency Lens
```

A Lens defines behaviour.

A Lens does not define purpose.

---

## Perspective and Lens Relationship

A Perspective may utilise:

```text
One Lens

Many Lenses
```

during Understanding.

Examples:

```text
Perspective:
    Family
```

Using:

```text
Relationship Lens

Travel Lens

Safety Lens
```

to produce:

```text
Family Engram
```

---

## Lens Reuse

A Lens may be reused across multiple Perspectives.

Example:

```text
Perspective:
    Family
```

and:

```text
Perspective:
    Corporate Travel
```

may both utilise:

```text
Travel Lens
```

during Understanding.

---

### Principle

```text
One Perspective
    → Many Lenses

One Lens
    → Many Perspectives
```

Perspective and Lens therefore form a many-to-many relationship.

### Perspective Definitions

A Perspective should be considered a Registry Artefact.

The Perspective Definition represents the persisted and governed form of a Perspective.

The Perspective Definition assembles one or more Lens Definitions into an ordered Lens Chain used during Understanding.

Conceptually:

Perspective
        ↓
Perspective Definition
        ↓
Lens Chain
        ↓
Understanding
        ↓
Engram

The Perspective remains the conceptual viewpoint.

The Perspective Definition becomes the executable registry representation of that viewpoint.

---

## Perspective Data Model

### Candidate Structure

```text
Perspective
├─ Id
├─ Name
├─ Version
├─ Description
├─ Purpose
├─ Lens Definitions
├─ Governance
├─ Scope
├─ Lifecycle
├─ Lineage
└─ Metadata
```

---

### Id

Unique Perspective identifier.

Examples:

```text
family

governance

engineering
```

---

### Name

Human-readable Perspective name.

Examples:

```text
Family

Governance

Travel

Security
```

---

### Version

Version of the Perspective definition.

Perspective evolution should be versioned.

---

### Description

Human-readable explanation.

Example:

```text
Interpret knowledge through the context of
family activities, relationships and events.
```

---

### Purpose

Defines the intent of the Perspective.

Examples:

```text
Understand family relationships.

Understand governance obligations.

Understand travel activities.
```

Purpose is one of the defining characteristics of a Perspective.

---

### Lens Definitions

Ordered Lens chain used to implement Understanding.

Examples:

```text
Relationship Lens
    ↓

Travel Lens
    ↓

Safety Lens
```

A Perspective may reference:

```text
One Lens

Many Lenses
```

---

### Governance

Ownership and control information.

Examples:

```text
User Owned

Collection Owned

Governance Owned

Organisation Owned
```

---

### Scope

Defines where the Perspective may operate.

Examples:

```text
Personal

Collection

Organisation

Mesh
```

---

### Lifecycle

Candidate states:

```text
Draft

Active

Superseded

Archived
```

---

### Lineage

Historical Perspective relationships.

Examples:

```text
Derived From

Depends On

Supersedes
```

---

## Understanding Topology

Current relationship model:

```text
Perspective
        ↓

Lens Chain
        ↓

Understanding
        ↓

Engram
```

where:

```text
Perspective
```

provides:

```text
Intent
```

and:

```text
Lens Chain
```

provides:

```text
Behaviour
```

---

## Engram Perspective Boundary

An Engram belongs to exactly one Perspective.

This preserves the semantic meaning of the Engram.

Example:

```text
Family Perspective
```

may produce:

```text
Family Engram
```

---

```text
Governance Perspective
```

may produce:

```text
Governance Engram
```

---

Both Engrams may operate over the same Assertion set.

Both Engrams may use some of the same Lenses.

However:

```text
They remain distinct understandings.
```

---

### Important Principle

Different Perspectives may produce different Engrams from the same underlying Knowledge.

This aligns with:

```text
F:1.9

Engrams, Divergence and Cognitive Dissonance
```

and preserves the distinction between:

```text
Knowledge

and

Understanding
```

---

## Relationship To Other Ontology Concepts

Current candidate hierarchy:

```text
Paradigm
    (Unresolved)

        ↓

Perspective
    (Why)

        ↓

Lens Chain
    (How)

        ↓

Understanding
    (Process)

        ↓

Engram
    (What Was Understood)

        ↓

Assertions
+
Relationships
    (Knowledge)
```

---

## Perspective Registry Classification

Perspectives are considered Registry Artefacts.

Perspectives are:

```text
Persisted

Versioned

Governed

Discoverable

Composable
```

However Perspectives do not directly participate in the Knowledge Fabric.

Perspectives influence Knowledge interpretation but are not themselves Knowledge.

---

## Finding F:4.17

Perspectives and Lenses are distinct concepts.

A Perspective defines the intent and viewpoint of Understanding.

A Lens defines the behaviour used to perform Understanding.

Understanding applies one or more Lenses on behalf of a single Perspective and produces an Engram representing the resulting understanding.

---

## Finding F:4.18

An Engram may utilise many Lenses during its creation but shall belong to exactly one Perspective.

This preserves semantic clarity, enables understanding divergence and supports multiple concurrent understandings over the same underlying Knowledge Fabric.

---

## Finding F:4.19

Lenses are reusable interpretation artefacts.

The same Lens definition may participate in multiple Perspectives, allowing understanding behaviour to be shared without coupling Perspectives together.

---

## F:4.20 - Perspective Lifecycle

### Status

Candidate Finding

### Principle

Perspectives are governed Registry Artefacts.

A Perspective represents Understanding intent.

Changes to a Perspective may alter future Understanding outcomes and must therefore be versioned and governed.

---

### Candidate Lifecycle

Draft
    ↓
Review
    ↓
Approved
    ↓
Active
    ↓
Superseded
    ↓
Archived

---

### Draft

Perspective is under development.

Behaviour and Lens Chains may change.

---

### Review

Perspective is undergoing validation.

Examples:

- Governance Review
- Domain Review
- User Review

---

### Approved

Perspective has been formally accepted.

Approved Perspectives may be promoted to Active.

---

### Active

Current recommended Perspective version.

Suitable for production Understanding.

---

### Superseded

A newer Perspective exists.

Historical Understanding remains valid.

Future Understanding should generally use the newer version.

---

### Archived

Perspective retained for replay, reconstruction and audit.

Not recommended for new Understanding operations.

---

### Historical Reproducibility

The Perspective version used during Understanding should be retained within the resulting Engram.

This enables:

- Replay
- Audit
- Reconstruction
- Historical Comparison

---

### Finding F:4.20

Perspectives are versioned Registry Artefacts with independent lifecycles. Perspective changes constitute changes to Understanding intent and must therefore be governed separately from Lens changes.


---
# Open Questions

## F4-OQ1

Can Perspectives inherit from other Perspectives?

Example:

```text
Family Holiday

inherits

Family
```

---

### F4-OQ2

Resolved by F:4.14 - Understanding Flow Types.

Decision:

Understanding supports:

- Direct Flow
- Serial Flow
- Parallel Flow
- Federated Flow
- Engram Rehydration Flow
- Hybrid Flow

Multiple Lenses may participate simultaneously through Parallel, Federated and Hybrid execution models.

Status:

Closed

---

## F4-OQ3

Can Perspectives conflict?

If so:

```text
How are conflicts resolved?

Or are both Understandings preserved?
```

---

### F4-OQ4

What is the relationship between:

Paradigm
Perspective
Lens

Current Position:

Paradigm remains intentionally undefined.

No current findings depend upon Paradigm.

Status:

Deferred

---

### F4-OQ5

Resolved by F:4.12, F:4.15 and F:4.16.

Decision:

Lenses are governed Registry Artefacts.

Lenses are:

- Persisted
- Versioned
- Governed
- Discoverable
- Composable

However:

Lenses are not Knowledge Artefacts.

Lenses do not become:

- Assertions
- Relationships
- Engrams

Whether Lenses eventually become first-class Chord constructs remains an implementation concern.

Status:

Closed

---

### F4-OQ6

Should Perspectives support inheritance?

Current Observation:

Lens composition already provides a powerful reuse mechanism.

Future investigation should determine whether Perspective inheritance provides sufficient value beyond Lens composition.

Status:

Open


## Future Concerns Register

### F4-FC1

Paradigm Definition

Deferred pending future ontology exploration.

---

### F4-FC2

Perspective Inheritance

Deferred pending assessment of overlap with Lens composition.

---

### F4-FC3

Perspective Conflict Resolution

Deferred pending Governance Model discussions.

---

### F4-FC4

Chord Representation

The representational model for Perspectives and Lenses within Chord remains intentionally unresolved.
# ECOS-F Shared Understanding

# Service Nomenclature and Stewardship Model

## Version 1

**Status:** Authoritative Naming Convention

**Purpose:** Establish the canonical service identities, stewardship boundaries and terminology used throughout the ECOS-F Knowledge Fabric architecture.

This document supplements:

```text
F:1 through F:12
```

and should be considered the authoritative reference where earlier interviews use generic terms such as:

```text
Discovery Service

Understanding Service

Preservation Service
```

or equivalent exploratory naming.

---

# 1. Core Principle

ECOS-F separates responsibilities through stewardship boundaries.

A stewardship boundary represents ownership of a conceptual concern rather than an implementation technology.

---

# 2. Knowledge Fabric Stewardship Map

```text
Lattice
    ↓
Knowledge Stewardship

Synaptic
    ↓
Relationship Stewardship

Pathfinder
    ↓
Discovery Stewardship

Synthesis
    ↓
Understanding Stewardship

Iceberg
    ↓
Preservation Stewardship

RegistryHub
    ↓
Registry Stewardship

Governance Framework
    ↓
Governance Stewardship
```

---

# 3. Lattice

## Responsibility

Knowledge Stewardship

---

## Owns

```text
Assertions

Collections

Knowledge Lifecycle

Persistence

Authority

Provenance

Fact Status

Knowledge Classification
```

---

## Principle

Lattice owns knowledge.

Lattice does not own meaning between knowledge.

---

# 4. Synaptic

## Responsibility

Relationship Stewardship

---

## Owns

```text
Relationship Formation

Relationship Discovery

Relationship Classification

Relationship Confidence

Relationship Strength

Relationship Decay

Relationship Contradiction

Relationship Lifecycle
```

---

## Principle

Synaptic owns meaning between knowledge.

Synaptic does not own knowledge.

---

# 5. Pathfinder

## Responsibility

Discovery Stewardship

---

## Owns

```text
Discovery Sessions

Knowledge Traversal

Knowledge Navigation

Knowledge Exploration

Candidate Identification

Collection Navigation

Discovery Context
```

---

## Principle

Pathfinder finds knowledge.

Pathfinder does not create knowledge.

---

# 6. Synthesis

## Responsibility

Understanding Stewardship

---

## Owns

```text
Understanding

Perspective Evaluation

Lens Evaluation

Reasoning

Engram Generation

Engram Refresh

Understanding Provenance
```

---

## Principle

Synthesis transforms knowledge into understanding.

Synthesis does not create authoritative facts.

---

# 7. Iceberg

## Responsibility

Preservation Stewardship

---

## Owns

```text
Snapshots

Archives

Backups

Recovery

Rehydration

Retention

Dark Tier

Preservation Catalogues
```

---

## Principle

Iceberg preserves knowledge through time.

Iceberg does not own knowledge semantics.

---

# 8. RegistryHub

## Responsibility

Registry Stewardship

---

## Owns

```text
Perspectives

Lenses

Goals

Strategies

Capabilities

Registrations

Definitions
```

---

## Principle

RegistryHub provides canonical definitions consumed by Knowledge Fabric services.

---

# 9. Governance Framework

## Responsibility

Governance Stewardship

---

## Owns

```text
Trust

RBAC

Classification

Retention Policies

Exchange Policies

Federation Policies

Governance Decisions
```

---

## Principle

Governance determines what may occur.

Services determine how it occurs.

---

# 10. Stewardship Relationships

## Knowledge Fabric

```text
Lattice
    ↔
Synaptic
```

Knowledge and meaning.

---

## Discovery Fabric

```text
Pathfinder
    ↔
Lattice

Pathfinder
    ↔
Synaptic

Pathfinder
    ↔
Synthesis
```

Knowledge discovery and navigation.

---

## Understanding Fabric

```text
Synthesis
    ↔
Lattice

Synthesis
    ↔
Synaptic

Synthesis
    ↔
RegistryHub
```

Knowledge interpretation and Engram creation.

---

## Preservation Fabric

```text
Iceberg
    ↔
Lattice

Iceberg
    ↔
Synaptic

Iceberg
    ↔
Synthesis
```

Knowledge preservation and recovery.

---

# 11. Terminology Mapping

The following historical names should be considered equivalent:

```text
Discovery Service
    ⇒ Pathfinder

Discovery Engine
    ⇒ Pathfinder

Understanding Service
    ⇒ Synthesis

Understanding Engine
    ⇒ Synthesis

Preservation Service
    ⇒ Iceberg

Snapshot Service
    ⇒ Iceberg

Archive Service
    ⇒ Iceberg
```

---

# 12. Finding N:1

The Knowledge Fabric is composed of independent stewardship services with clearly defined responsibility boundaries.

---

# 13. Finding N:2

Lattice, Synaptic, Pathfinder, Synthesis, Iceberg, RegistryHub and the Governance Framework represent the current preferred conceptual service decomposition for the Knowledge Fabric ecosystem.

---

# 14. Finding N:3

Service names establish responsibility boundaries but do not prescribe deployment, implementation or scaling models.
# ECOS-F Shared Understanding
## F:3 - Synaptic Model
### Version 1

**Status:** Discovery Draft

**Purpose:** Establish a shared conceptual understanding of Synaptic, Relationships, Correlation, Relationship Lifecycle and the role Synaptic plays within the broader Knowledge Fabric.

---

# 1. Scope

This document focuses on:

```text
What Synaptic is.

What Synaptic owns.

What Synaptic does not own.

How relationships emerge.

How relationships evolve.

How relationships interact with
Assertions, Engrams and Collections.
```

---

# 2. Foundational Principle

A strong separation of concern exists between:

```text
Lattice
```

and

```text
Synaptic
```

---

## Lattice Owns

```text
Assertions

Assertion Lifecycle

Authority

Evidence

Provenance

Mutation

Persistence

Archival
```

---

## Synaptic Owns

```text
Relationship Formation

Relationship Discovery

Relationship Classification

Relationship Correlation

Relationship Confidence

Relationship Strength

Relationship Decay

Relationship Contradiction

Relationship Lifecycle
```

---

## Key Principle

```text
Lattice owns facts.

Synaptic owns meaning between facts.
```

---

# 3. Synaptic Purpose

Synaptic is not:

```text
A Graph Database

A Knowledge Store

An Assertion Store
```

Synaptic is:

```text
Synaptic is:

A Relationship Stewardship Engine

and

an Understanding Correlation Engine
```

responsible for discovering, maintaining and evolving relationships throughout the Knowledge Fabric.

---

# 4. Relationship Origins

Relationships may emerge from multiple sources.

---

## Content-Derived Relationships

Content ingestion may produce:

```text
Knowledge Assertions

Relationship Assertions
```

simultaneously.

Example:

```text
Assertions

Alice present.

Bob present.

Madrid present.
```

and:

```text
Relationship Assertions

Alice travelling_with Bob

Alice observed_in Madrid

Bob observed_in Madrid
```

These relationships are local to the content being analysed.

---

## Understanding-Derived Relationships

The Understanding process may identify:

```text
Perspective-relevant
relationships
```

which become part of Engrams.

These relationships may not be universally important.

They may only be relevant within particular perspectives.

---

## Synaptic-Derived Relationships

Synaptic may discover new relationships across:

```text
Assertions

Relationship Assertions

Engrams

Collections
```

which were not visible within individual content items.

---

# 5. Relationship Candidates

Relationships do not necessarily become accepted immediately.

A relationship may initially exist as:

```text
Relationship Candidate
```

Examples:

```text
Image 1
    may support
Madrid

Image 2
    may support
Madrid
```

At this stage:

```text
Correlation exists.

Meaning may still be uncertain.
```

---

# 6. Relationship Lifecycle

Relationships possess independent lifecycle.

They are not immutable.

---

## Relationship Evolution

Relationships may:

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

without requiring mutation of the underlying Assertions.

---

## Example

Initial relationship:

```text
Alice travelled_with Bob
```

may have:

```text
Confidence = 0.4
```

Additional evidence:

```text
Images

Bookings

Travel Documents
```

may increase confidence:

```text
0.4 → 0.7 → 0.95
```

---

# 7. Relationship State

Relationship confidence is not itself Knowledge.

Relationship confidence is:

```text
Relationship State
```

maintained by Synaptic.

Examples:

```text
Confidence

Strength

Evidence Count

Supporting Relationships

Contradictory Relationships
```

The evolution of relationship state may eventually justify creation of new Assertions.

---

# 8. Derived Knowledge

Synaptic may cause new Assertions to emerge.

Example:

Initially:

```text
Image may be Madrid.
```

Later:

```text
Multiple independent
sources support Madrid.
```

Result:

```text
Derived Assertion:

Image was taken in Madrid.
```

The relationship evidence remains Synaptic concern.

The newly created Assertion becomes a Lattice concern.

---

## Principle

```text
Synaptic evolves confidence.

Lattice stores resulting knowledge.
```

---

# 9. Relationship Vocabulary

Relationship vocabulary is layered.

---

## Core Vocabulary

Built-in relationship types.

Examples:

```text
supports

contradicts

contains

references

governs

depends_on

supersedes

related_to
```

---

## Extended Vocabulary

Domain-specific relationship terms.

Examples:

```text
travelling_with

ratified_by

implemented_by

attended_with
```

May be supplied by:

```text
Collections

Perspectives

Governance

Plugins
```

---

## Emergent Vocabulary

AI-assisted discovery of previously unknown relationship types.

Examples:

```text
holiday_companion_of

seasonal_pattern_of
```

These enter as candidates requiring classification and acceptance.

---

# 10. Relationship Classification

Synaptic is capable of:

```text
Discovering Relationships

Classifying Relationships
```

These responsibilities are separate.

---

## Discovery

Determining that a connection exists.

Example:

```text
Assertion A

connected_to

Assertion B
```

---

## Classification

Determining:

```text
How
```

the connection exists.

Example:

```text
travelling_with

supports

contradicts

governs
```

---

## Human Classification

Where automatic classification is insufficient:

```text
Relationship Candidate
```

may be escalated for human review.

---

# 11. Contradiction

Contradiction differs from uncertainty.

---

## Uncertainty

Example:

```text
Photo may be Madrid.

Photo may be Barcelona.
```

Both may coexist.

Neither is necessarily contradictory.

---

## Contradiction

Occurs when:

```text
Accepted Assertion A
```

and

```text
Accepted Assertion B
```

cannot simultaneously be true within the same context.

Example:

```text
Photo was taken in Madrid.

Photo was taken in Barcelona.
```

for the same photo.

---

## Synaptic Responsibility

Synaptic models contradiction.

Synaptic does not necessarily resolve contradiction.

---

# 12. Relationship Metadata

Relationships require metadata richness comparable to Assertions.

Candidate structure:

```text
Relationship
├─ Type
├─ Confidence
├─ Strength
├─ Evidence
├─ Provenance
├─ Authority
├─ Fact Status
├─ Behaviour
└─ Lifecycle
```

Relationship metadata is expected to be more dynamic than many Assertion properties.

---

# 13. Fabric-Wide Synaptic

Synaptic is not restricted to a single Collection.

Relationships may operate across:

```text
Content
Assertions
Engrams
Understanding Structures
Collections
Knowledge Domains
Mesh Nodes

```

subject to governance constraints.

---

## Example

```text
Personal Photos
    ↔
Travel Documents

Travel Documents
    ↔
Bookings

Bookings
    ↔
Emails
```

Cross-collection correlation is considered a core capability.

---

# 14. Multi-Layer Relationship Fabric

Synaptic operates across multiple abstraction levels.

---

## Assertion Relationships

```text
Assertion ↔ Assertion
```

Example:

```text
Alice travelled_with Bob
```

---

## Assertion ↔ Engram

```text
Assertion ↔ Engram
```

Example:

```text
Booking Confirmation
    supports
Family Holiday Engram
```

---

## Engram Relationships

```text
Engram ↔ Engram
```

Example:

```text
Tourism Engram
    overlaps
Family Holiday Engram
```

---

# 15. Relationship Traversal

The relationship fabric may itself be traversed.

Example:

```text
A relates_to B

B relates_to C

C relates_to D
```

may permit:

```text
A indirectly relates_to D
```

without reprocessing original content.

---

## Important Principle

Synaptic may reason over:

```text
Assertions

Relationships

Engrams
```

as first-class fabric artefacts.

Relationship traversal is therefore not limited to atomic knowledge assertions.

---

# 16. Perspective Contribution

Perspectives may contribute:

```text
Vocabulary

Relationship Preference

Relationship Weighting

Classification Context
```

Examples:

### Governance Perspective

```text
governs

authorises

ratifies

supersedes
```

---

### Family Perspective

```text
travelling_with

visited

related_to
```

---

### Meteorological Perspective

```text
correlates_with

occurred_in

affects
```

Perspectives therefore help shape relationship interpretation without directly owning relationships.

---

# F:3 Findings

### F:3.1

Lattice owns Assertions.

Synaptic owns Relationships.

---

### F:3.2

Content ingestion may generate both Knowledge Assertions and Relationship Assertions.

---

### F:3.3

Relationships possess independent lifecycle and relationship state.

---

### F:3.4

Relationship confidence and evidence accumulation are not themselves Knowledge.

They are relationship state maintained by Synaptic.

---

### F:3.5

Synaptic may discover and classify relationships independently.

---

### F:3.6

Relationships require metadata richness comparable to Assertions.

---

### F:3.7

Uncertainty and contradiction are distinct concepts.

---

### F:3.8

Synaptic may operate fabric-wide across Collections and Knowledge Domains.

---

### F:3.9

Relationships may exist between Assertions, Engrams or both.

---

### F:3.10

The relationship fabric may itself be traversed and reasoned over independently of original content.

---

### F:3.11

Perspectives may contribute relationship vocabulary and semantic context used during relationship classification.

---

#### F:3.12

Engrams are first-class participants within Synaptic correlation.

Relationships may be created, strengthened, weakened, classified and traversed using Engrams as primary 
relationship participants rather than only as containers of Assertions.

---

# Current Synaptic Model Summary

```text
Content
    ↓

Information

    ↓

Assertions
+
Relationship Assertions

    ↓

Understanding

    ↓

Engrams

    ↓

Synaptic

    ↓

Relationship Discovery

Relationship Classification

Relationship Evolution

Relationship Fabric

    ↓

Derived Assertions

    ↓

Lattice
```

**Provisional Position:** Synaptic is best understood not as a graph engine or knowledge store, but as a fabric-wide relationship stewardship engine responsible for modelling, maintaining and evolving meaning between knowledge structures over time.


# Addendum A - Outstanding Decisions and Unresolved Questions

## Status

Open

These areas have been identified during the F:3 interview but remain unresolved pending future Shared Understanding interviews.

---

# A.1 Relationship Governance

### Open Questions

```text
Can Relationships possess Fact Status?

Can Relationships be Ratified?

Can Relationships be Authorised?

Can Relationships be Governed independently
of Assertions?
```

Examples:

```text
Alice travelling_with Bob
```

and

```text
Project Atlas depends_on ADR-0114
```

may represent relationships with very different governance requirements.

No final model has been established.

---

# A.2 Relationship Acceptance

Synaptic can create:

```text
Relationship Candidates
```

and

```text
Relationship Classifications
```

but acceptance policy remains unresolved.

### Open Questions

```text
When does a Relationship Candidate become
an accepted Relationship?

Does confidence alone cause acceptance?

Does evidence alone cause acceptance?

Is a governance process required?

Can different Collections have different
acceptance rules?
```

---

# A.3 Relationship Vocabulary Governance

The relationship vocabulary has been identified as:

```text
Core Vocabulary

Extended Vocabulary

Emergent Vocabulary
```

however governance remains unresolved.

### Open Questions

```text
Can Synaptic invent new verbs?

Can Perspectives provide new verbs?

Can Collections provide new verbs?

Can Plugins extend the vocabulary?

How are duplicate verbs reconciled?

How are synonymous verbs resolved?

How is verb governance performed?
```

Examples:

```text
travelling_with

journeyed_with

holidayed_with
```

may represent similar concepts.

---

# A.4 Relationship Contradiction

Contradiction has been identified as separate from uncertainty.

However:

### Open Questions

```text
How are contradictory relationships stored?

Can contradictory relationships coexist?

How are contradictions surfaced?

Which engine is responsible for contradiction
analysis?

Can contradiction itself become Knowledge?
```

---

# A.5 Fabric-Wide Correlation

The current direction strongly favours:

```text
Collection-wide

Domain-wide

Fabric-wide

Mesh-wide
```

correlation.

Governance remains unresolved.

### Open Questions

```text
How is discovery performed?

How is visibility controlled?

How are permissions enforced?

How are cross-mesh relationships governed?

Can a Collection opt-out from Synaptic
correlation?
```

---

# A.6 Relationship Persistence

The lifecycle of relationships has been discussed.

Persistence strategy has not.

### Open Questions

```text
Are all relationships persisted?

Are some relationships recomputed?

Can relationships be archived?

Can relationships be materialised on demand?

Can relationship state be rebuilt from source
knowledge?
```

---

# A.7 Relationship Provenance

Assertions already possess:

```text
Evidence


Authority
Provenance
```

Equivalent governance for relationships requires further exploration.

### Open Questions

```text
Who originated the relationship?

Was it:
    User created
    Content derived
    Understanding derived
    Synaptic derived
    Human classified
    AI classified

How is this represented?
```

---

# A.8 Paradigms and Heuristics

The role of:

```text
Paradigms

Heuristics
```

within Synaptic and Understanding remains unresolved.

### Open Questions

```text
Can Paradigms influence relationship
classification?

Can Heuristics influence confidence?

Can different Paradigms produce different
relationship outcomes from identical
assertions?

Can Synaptic operate without a Paradigm?
```

---

# A.9 Relationship Reasoning

A significant future discussion area.

### Open Questions

```text
Can relationships reason over relationships?

Can relationship chains become assertions?

Can indirect relationships become direct
relationships?

Can relationship paths be promoted into
Engrams?

When should derived reasoning become stored
knowledge?
```

---

# Current Position

The Synaptic interview has established:

```text
Relationship Discovery

Relationship Classification

Relationship Lifecycle

Relationship State

Relationship Metadata

Relationship Traversal
```

but has intentionally deferred final decisions concerning governance, promotion and acceptance.

---

# Decision Register

## Accepted Decisions

### F3-D1

```text
Lattice owns Assertions.
```

Accepted.

---

### F3-D2

```text
Synaptic owns Relationships.
```

Accepted.

---

### F3-D3

```text
Content ingestion may generate both
Assertions and Relationship Assertions.
```

Accepted.

---

### F3-D4

```text
Relationships possess independent lifecycle.
```

Accepted.

---

### F3-D5

```text
Relationship confidence and evidence are
relationship state rather than Knowledge.
```

Accepted.

---

### F3-D6

```text
Relationships may connect:

Assertion ↔ Assertion

Assertion ↔ Engram

Engram ↔ Engram
```

Accepted.

---

### F3-D7

```text
Relationships may be traversed independently
of original content.
```

Accepted.

---

### F3-D8

```text
Perspectives may contribute relationship
vocabulary and semantic classification
context.
```

Accepted.

---

### F3-D9

```text
Synaptic may discover and classify
relationships independently.
```

Accepted.

---

### F3-D10

```text
Fabric-wide correlation is a preferred
architectural direction.
```

Provisionally Accepted.

---

# Addendum B - Relationship Data Model

## Status

Working Model

Not Final

---

# Relationship

A Relationship represents meaning between two or more Knowledge Structures.

A Relationship may connect:

```text
Assertion ↔ Assertion

Assertion ↔ Engram

Engram ↔ Engram
```

and potentially future fabric structures.

---

## Candidate Structure

```text
Relationship
├─ Id
├─ Type
├─ Participants
├─ Fact Status
├─ Confidence
├─ Strength
├─ Evidence
├─ Provenance
├─ Authority
├─ Behaviour
├─ Lifecycle
├─ Classification
├─ Perspective Context
├─ Derived From
├─ Contradictions
└─ Metadata
```

---

## Id

Unique identifier.

```text
relationship-id
```

---

## Type

Relationship meaning.

Examples:

```text
supports

contradicts

travelling_with

governs

depends_on

related_to
```

---

## Participants

Connected knowledge structures.

Examples:

```text
Assertion A
Assertion B
```

or

```text
Family Holiday Engram
Tour Operator Engram
```


Participants may be:

- Assertion
- Relationship
- Engram

or future Knowledge Fabric structures.

---

## Fact Status

Relationship acceptance state.

Candidate values:

```text
Proposed

Supposed

Accepted

Evidenced

Authorised

Incontrovertible
```

---

## Confidence

Current confidence value.

Example:

```text
0.84
```

---

## Strength

Represents importance, weight or significance.

Confidence and Strength are intentionally separate.

---

## Evidence

Supporting Assertions, Relationships or Engrams.

Examples:

```text
Assertion A

Assertion B

Relationship R4
```

---

## Provenance

Origin of the Relationship.

Examples:

```text
Content Derived

Understanding Derived

Synaptic Derived

User Created

Human Classified

AI Classified
```

---

## Authority

Authority responsible for accepting the Relationship.

Examples:

```text
System

Governance

User

External Authority
```

---

## Behaviour

Lifecycle characteristics.

Examples:

```text
Static

Governed

Adaptive

Experiential
```

---

## Lifecycle

Current lifecycle state.

Examples:

```text
Proposed

Active

Superseded

Archived

Expired
```

---

## Classification

Relationship classification status.

Examples:

```text
Automatic

Human Reviewed

Governed

Ratified
```

---

## Perspective Context

Perspectives that influenced creation or classification.

Example:

```text
Family

Governance

Engineering
```

---

## Derived From

Lineage information.

Examples:

```text
Assertion A

Assertion B

Relationship R3

Engram E8
```

---

## Contradictions

Explicit contradictory relationships.

Example:

```text
Relationship R44
```

---

## Metadata

Implementation-specific extension area.

Reserved for future evolution.

---


## Relationship Aggregates

### Status

Operational Model

Introduced F:12 Operational Model

### Purpose

Relationship Aggregates provide an operational
representation of relationship participation
for a Knowledge Artefact.

Relationship Aggregates are intended to improve:

```text
Lookup Performance

Traversal Performance

Recovery Performance

Operational Scale
```

without altering the conceptual Relationship model.

### Example

```text
ASSERT-01

        ↓

ASSERT-01-REL
```

### Candidate Structure

Relationship Aggregate

├─ Aggregate Id
├─ Linked Artefact Id
├─ Outgoing Relationships
├─ Incoming Relationships
├─ Aggregate Metadata
└─ Last Rebuilt

### Principle

Relationships remain independent first-class artefacts.

Relationship Aggregates are operational stewardship structures maintained by Synaptic.

### Operational Behaviour

Creation of a Relationship may require:

```text
Relationship Creation
        ↓
Update Source Aggregate
        ↓
Update Destination Aggregate
```

in order to support efficient retrieval of relationship participation data.

### Finding F:3.13

Relationship Aggregates may be maintained as operational optimisation structures.

Relationship Aggregates do not replace Relationships as first-class Synaptic artefacts.

### Finding F:3.14

Relationship stewardship and relationship storage representation are independent concerns.


# Important Principle

```text
Assertions
    represent knowledge

Relationships
    represent meaning between knowledge

Engrams
    represent understanding of knowledge

Synaptic
    maintains meaning

Lattice
    maintains knowledge
```

# Future Concerns Register
F3-FC1
Relationship Governance Framework


Deferred to Governance interviews.


# Open Questions

F3-OQ10

Relationship Aggregate Materialisation

Should Relationship Aggregates be:

```text
Persisted

Rebuilt

Cached

Snapshot Included
```

or some combination thereof?

Deferred to ADR extraction.
# ECOS-F Shared Understanding

## F:6 - Understanding Model

### Version 1

**Status:** Discovery Draft

**Purpose:** Establish a shared conceptual understanding of Understanding, Understanding Events, Reasoning Goals, Understanding Providers, Understanding Governance, Understanding Replay and how Understanding transforms Knowledge into Engrams.

---

# 1. Scope

This interview focuses on:

```text
What Understanding is.

What Understanding is not.

What Understanding consumes.

What Understanding produces.

How Understanding operates.

How Understanding is governed.

How Understanding is replayed.

How Understanding interacts with:

- Perspectives
- Lenses
- Assertions
- Relationships
- Engrams
- External Context
- Lattice
- Synaptic
```

The purpose of this document is not to define implementation.

The purpose is to establish a stable conceptual model for Understanding.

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

Perspectives represent:

```text
Why Understanding Occurs
```

Lenses represent:

```text
How Understanding Is Shaped
```

Reasoning Goals represent:

```text
What Understanding Is Trying To Achieve
```

Understanding represents:

```text
Reasoning Applied To Knowledge
```

Engrams represent:

```text
What Was Understood
```

---

# 3. Understanding Definition

## F:6.1

Understanding is a governable reasoning process.

Understanding consumes Knowledge, Meaning and Context and applies one or more Perspectives, Lenses and Reasoning Goals to derive Understanding.

---

### Principle

Understanding does not create Knowledge.

Understanding creates:

```text
Interpretation

Significance

Explanation

Prioritisation

Synthesis
```

---

### Conceptual Model

```text
Knowledge
+
Meaning
+
Context

        +

Perspective

        +

Lens Chain

        +

Reasoning Goal

        ↓

Understanding

        ↓

Engram
```

---

## Understanding Is Not

Understanding is not:

```text
Knowledge

Evidence

A Relationship

A Perspective

A Lens

An Engram
```

Understanding is a process.

---

# 4. Understanding Inputs

Understanding may consume:

```text
Assertions

Relationship Assertions

Relationships

Engrams

External Context
```

simultaneously.

---

## Knowledge Inputs

Knowledge inputs include:

```text
Assertions

Relationships

Existing Engrams
```

available within Lattice.

---

## External Context

Understanding is not restricted to Lattice.

Examples:

```text
Books

Files

Documents

Content Stores

Search Results

External Systems
```

may contribute contextual information.

---

### Important Principle

External Context is not automatically converted into Assertions.

Example:

```text
War And Peace
```

may provide contextual support to an Understanding Event without requiring the complete work to be decomposed into Knowledge Assertions.

---

## Context And Knowledge

Knowledge and Context are separate concerns.

```text
Knowledge
```

represents canonical information within the Knowledge Fabric.

```text
Context
```

represents supplemental information which may assist Understanding without becoming Knowledge.

---

# 5. Perspectives And Understanding

Understanding requires one or more Perspectives.

Perspectives provide:

```text
Intent

Viewpoint

Significance Context
```

for the Understanding process.

---

### Example

Given:

```text
Madrid

Rain

Alice

Bob
```

The same input set may produce different Understanding outcomes depending upon:

```text
Family Perspective

Governance Perspective

Travel Perspective

Meteorological Perspective
```

---

# 6. Lens Chains And Understanding

Perspectives influence Understanding through Lens Chains.

Lens Chains contribute:

```text
Filtering

Weighting

Vocabulary

Classification

Significance
```

during Understanding.

---

### Principle

Perspectives answer:

```text
Why
```

Lenses answer:

```text
How
```

Understanding answers:

```text
What Does This Mean?
```

---

# 7. Reasoning Goals

## F:6.2

An Understanding Event requires an explicit Reasoning Goal.

---

### Principle

The same Knowledge, Perspective and Lens Chain may produce different Understanding outcomes when different Reasoning Goals are applied.

---

### Examples

```text
Explain

Summarise

Prioritise

Compare

Validate

Challenge

Correlate

Assess Risk
```

---

### Example

The request:

```text
Explain Excel
```

is not merely content retrieval.

Conceptually:

```text
Reasoning Goal:
    Explain

Perspective:
    Learning

Query:
    Excel
```

produces a different Understanding Event than:

```text
Reasoning Goal:
    Compare

Perspective:
    Learning

Query:
    Excel
```

---

## Governance

Reasoning Goals are expected to be governed artefacts.

Core goals may be provided through:

```text
standard_library
```

with extension through:

```text
Plugins

Workspaces

Collections
```

subject to governance controls.

---

# 8. Understanding Strategies

Reasoning Goals and Understanding Strategies are separate concerns.

---

### Reasoning Goal

Defines:

```text
What
```

Understanding is attempting to achieve.

Examples:

```text
Explain

Validate

Compare
```

---

### Understanding Strategy

Defines:

```text
How
```

the Reasoning Goal should be executed.

Examples:

```text
Educational

Formal

Executive Summary

Conservative

Exploratory
```

---

### Principle

```text
Goal
    =
What

Strategy
    =
How
```

---

# 9. Understanding Providers

Understanding may be performed by:

```text
Human

AI

Deterministic Logic

Hybrid Systems
```

or combinations thereof.

---

## Understanding Provider

An Understanding Provider is responsible for:

```text
Prompt Construction

Perspective Application

Lens Application

Reasoning Goal Application

Understanding Governance
```

---

## Relationship To AI Providers

An Understanding Provider is distinct from an AI Provider.

Conceptually:

```text
Understanding Provider
        ↓

Prompt Construction

Reasoning Construction

Perspective Application

        ↓

AI Provider

        ↓

Reasoning Result
```

---

### Principle

AI performs reasoning.

Understanding determines what reasoning should occur.

---

# 10. Understanding Outputs

The primary output of Understanding is:

```text
Engrams
```

---

However additional candidate outputs may also be produced.

---

### Candidate Outputs

```text
Assertion Candidates

Relationship Candidates

Confidence Adjustment Candidates

Metadata Candidates

Classification Candidates
```

---

### Ownership Principle

Understanding does not directly mutate Lattice or Synaptic.

Instead:

```text
Understanding
```

produces:

```text
Candidates
```

which are subject to acceptance, governance or rejection by the owning subsystem.

---

# 11. Understanding Governance

Understanding is governable.

---

## Governance Scope

Governance may influence:

```text
Allowed Perspectives

Allowed Lens Chains

Allowed Providers

Reasoning Goals

Strategies

Confidence Thresholds

Authority Requirements
```

---

## Governance Purpose

Understanding Governance exists to ensure:

```text
Consistency

Replayability

Auditability

Safety

Trust
```

of Understanding Events.

---

# 12. Understanding Determinism

Understanding does not possess a single determinism model.

Different Understanding Events may adopt different determinism profiles.

---

### Candidate Profiles

```text
Strict

Deterministic

Stable

Probabilistic

Exploratory
```

---

### Principle

Determinism is a property of the Understanding Event rather than the resulting Engram.

---

# 13. Understanding Replay

Understanding may be replayed.

Replay attempts to reconstruct a prior Understanding Event.

---

## Replay Inputs

Candidate replay inputs include:

```text
Knowledge State

Perspective

Lens Chain

Reasoning Goal

Strategy

Understanding Provider

Provider Version

Model Version

Context
```

---

## Replay Outcomes

Replay may produce:

```text
Same Engram

New Engram

Replacement Engram

Branched Engram

Updated Engram
```

depending upon governance and preservation policies.

---

### Principle

Replay is an Understanding concern rather than an Engram concern.

---

# 14. Understanding Lineage

Understanding Events possess lineage.

---

## Lineage Sources

An Understanding Event may be derived from:

```text
Assertions

Relationships

Existing Engrams

External Context
```

---

## Partial Lineage

Complete lineage may not always be available.

Examples:

```text
Archived Knowledge

Expired Context

Decayed Engrams

External References
```

may limit reconstruction.

---

### Principle

Lineage should be preserved where practical.

Partial lineage is considered valid.

---

# 15. Human Understanding

Humans may participate within Understanding.

---

## System-Initiated Activities

Requested by the system.

Examples:

```text
Human Review

Human Validation
```

---

## Human-Initiated Activities

Requested by the human participant.

Examples:

```text
Human Declaration

Human Override

Human Curation
```

---

## Attribution

Human participation must remain attributable.

---

### Principle

Human and machine understanding are complementary rather than mutually exclusive.

---

# 16. Current Understanding Model

Current candidate model:

```text
Assertions
Relationships
Engrams
External Context

        +

Perspective

        +

Lens Chain

        +

Reasoning Goal

        +

Understanding Strategy

        +

Understanding Provider

        ↓

Understanding Event

        ↓

Engram

        +
Candidate Outputs
```

---

## Understanding And Personas

Understanding operates at the Lattice layer.

Personas and Scenas operate above the Lattice layer.

Understanding creates reusable Understanding Artefacts.

Personas and Scenas consume Understanding Artefacts.

Understanding and Personas may utilise the same AI Providers, language models and reasoning systems.

However:

```text
Understanding
    creates understanding.

Personas
    act upon understanding.
```

Therefore Understanding and Personas are complementary architectural concerns rather than competing concerns.

A Persona or Scena may:

- Consume Engrams
- Query Assertions
- Traverse Relationships
- Trigger Understanding Events

but Understanding remains a Lattice capability rather than a Persona capability.

---

### Candidate Promotion

Candidates generated by Understanding are not automatically accepted.

Promotion of:

- Assertion Candidates
- Relationship Candidates
- Metadata Candidates

is performed by the responsible subsystem.

Examples:

```text
Lattice

Synaptic

Governance
```

Understanding may propose.

Owning systems decide.

---

## Understanding Events

An Understanding Event represents a specific execution of Understanding.

An Understanding Event combines:

```text
Inputs

Perspective

Lens Chain

Reasoning Goal

Understanding Strategy

Understanding Provider
```

and produces:

```text
Engrams

Understanding Candidates
```

An Understanding Event is an execution artefact rather than a Registry Artefact.

---

## Understanding Registry Artefacts

The Understanding Model depends upon four Registry Artefact classes:

```text
Perspective
Lens
Reasoning Goal
Understanding Strategy
```

Perspective and Lens definitions are established within:

```text
F:4 - Perspective Model
```

and are considered authoritative within that document.

Reasoning Goal and Understanding Strategy are introduced by the Understanding Model and are defined below.

All Understanding Registry Artefacts inherit the standard Registry model including:

```text
Identity

Versioning

Governance

Lifecycle

Activation

Scope

Lineage

Ownership

Provenance

Discovery
```

Understanding-specific metadata extends the Registry model and does not replace it.


## Reasoning Goal Definition

### Purpose

A Reasoning Goal defines:

```text
What Understanding is attempting to achieve.
```

The same Knowledge, Perspective and Lens Chain may produce different Understanding outcomes when different Reasoning Goals are applied.

### Candidate Structure

```text
Reasoning Goal
├─ Id
├─ Name
├─ Version
├─ Description
├─ Purpose
├─ Prompt Preamble
├─ Expected Outcome
├─ Input Constraints
├─ Output Constraints
├─ Governance
├─ Scope
├─ Lifecycle
└─ Metadata
```

## Understanding Strategy Definition

### Purpose

An Understanding Strategy defines:

```text
How a Reasoning Goal should be executed.
```

Reasoning Goal defines:

```text
What
```

Understanding Strategy defines:

```text
How
```

### Candidate Structure

```text
Understanding Strategy
├─ Id
├─ Name
├─ Version
├─ Description
├─ Reasoning Style
├─ Determinism Profile
├─ Confidence Behaviour
├─ Conflict Behaviour
├─ Escalation Behaviour
├─ Replay Behaviour
├─ Governance
├─ Scope
├─ Lifecycle
└─ Metadata
```


---

### Important Observation

Understanding Providers are not currently considered Registry Artefacts.

Understanding Providers are execution capabilities analogous to:

```text
AI Providers

Memory Providers

Plugin Providers
```

rather than reusable Understanding Definitions.

---

# Findings Register

## F:6.1

Understanding is a governable reasoning process which transforms Knowledge, Meaning and Context into Understanding.

---

## F:6.2

An Understanding Event requires an explicit Reasoning Goal.

Different Reasoning Goals may produce different Understanding outcomes from identical inputs.

---

## F:6.3

Understanding may consume Assertions, Relationships, Engrams and External Context simultaneously.

---

## F:6.4

Knowledge and Context are separate concerns.

External Context does not need to be converted into Assertions before participating in Understanding.

---

## F:6.5

Understanding Providers are distinct from AI Providers.

Understanding determines what reasoning should occur. AI performs the reasoning operation.

---

## F:6.6

Understanding may generate Engrams and Understanding Candidates without directly mutating Lattice or Synaptic structures.

---

## F:6.7

Understanding Governance controls the permitted inputs, providers, goals, strategies and execution boundaries of Understanding Events.

---

## F:6.8

Determinism is a property of an Understanding Event rather than the resulting Engram.

---

## F:6.9

Replay is the reconstruction of an Understanding Event using recorded Understanding metadata and knowledge state.

---

## F:6.10

Human participation may be system-initiated or human-initiated and remains attributable throughout the Understanding process.

---

# Open Questions Register

## F6-OQ1 - Reasoning Goal Data Model

The existence of Reasoning Goals has been established.

The complete governance and schema model remains under investigation.

Current Status:

Open

---

## F6-OQ2 - Understanding Strategy Semantics

The distinction between:

```text
Reasoning Goal

and

Understanding Strategy
```

has been established.

The complete set of standard Understanding Strategies remains undefined.

Current Status:

Open

---

## F6-OQ3 - Determinism Taxonomy

Candidate determinism profiles have been identified:

```text
Strict

Deterministic

Stable

Probabilistic

Exploratory
```

Further classification work may be required.

Current Status:

Open

---

## F6-OQ4 - Replay Governance

The replayability of Understanding Events has been established.

The governance model determining:

```text
Replace

Version

Branch

Update
```

behaviour remains unresolved.

Current Status:

Open


# Future Concerns Register

## F6-FC1

Reasoning Goal Standard Library

Definition and governance of core Understanding Goals.

---

## F6-FC2

Understanding Provider Framework

Capabilities, contracts and interoperability of Understanding Providers.

---

## F6-FC3

Human Understanding Workflows

Review, validation, override and curation workflows.

---

## F6-FC4

Understanding Replay Infrastructure

Replay, audit and historical reconstruction of Understanding Events.

---

## F6-FC5

Cross-Mesh Understanding

Sharing Understanding Events and Engrams across distributed meshes.

---

## F6-FC6

Understanding Security Boundaries

Governance and safety controls around Context, Perspectives and Reasoning Goals.

---

## F6-FC7

Understanding Cost Optimisation

Materialisation, caching and replay strategies for large Understanding workloads.

---

## F6-FC8

Persona And Scena Integration

The interaction patterns between:

```text
Personas

Scenas

Understanding

Engrams
```

remain intentionally outside the current scope and should be explored in future architecture interviews.
