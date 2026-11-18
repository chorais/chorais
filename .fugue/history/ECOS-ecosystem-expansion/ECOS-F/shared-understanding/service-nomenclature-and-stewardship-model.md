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
