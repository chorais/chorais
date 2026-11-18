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
