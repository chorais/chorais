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
