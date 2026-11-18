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
