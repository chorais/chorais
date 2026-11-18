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
