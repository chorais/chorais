# AUTHORITY OPENING DETERMINATION
## AD-REGISTRY-ARCHITECTURE-OPEN-01

**Programme:**
REGISTRY-ARCHITECTURE

**Authority Basis:**
- AD-FCQR-CYCLE-CLOSE-01
- FCQR Current State
- FCQR-1 Prioritisation Review
- RegistryHub Reference Implementation
- FM-M7

**Status:**
APPROVED TO OPEN

---

# 1. Authority Statement

The Authority determines that the governance closure sequence is complete.

The Authority further determines that no governance blocker remains
which would prevent formal registry architecture work.

Accordingly:

```text
REGISTRY-ARCHITECTURE

OPEN
```

---

# 2. Background

The completed programmes:

```text
ALPHA-DEMO

DEMO-ALIGNMENT
```

and the subsequent:

```text
FCQR
```

review cycles have demonstrated the value of a common registry model
through the Chorais RegistryHub implementation.

The Authority observes that RegistryHub has evolved into a foundational
capability serving:

```text
Personas

Plugins

Tools

Authorities

Evidence

Runtime Components

Lenses

Perspectives

Clusters

Knowledge Objects
```

yet the architecture is presently embodied within an implementation.

The next phase is therefore to extract and formalise the registry
architecture itself.

---

# 3. Programme Purpose

REGISTRY-ARCHITECTURE exists to:

```text
Recover

Extract

Formalise

Specify
```

the canonical registry architecture independent of language,
runtime, platform, or implementation.

The programme shall define:

```text
The Model

The Taxonomy

The Contracts

The Relationships

The Federation Rules

The Compliance Rules
```

required for future registry implementations.

---

# 4. Programme Mission

The mission of REGISTRY-ARCHITECTURE is:

```text
To define the canonical registry
architecture shared by Chorais,
Lattice, Multi-Lattice, and future
registry implementations.
```

---

# 5. Success Definition

Programme success shall not be defined as:

```text
One Registry Model

Many Implementations
```

alone.

Instead success is defined as:

```text
One Registry Model

Many Implementations

capable of being

One Logical Registry Surface

Composed of Many Implementations

Across Many Nodes
```

The Authority considers this the governing design objective of the
programme.

---

# 6. Architecture Principles

## RA-P1

```text
RegistryHub is the
reference implementation.

RegistryHub is not
the specification.
```

---

## RA-P2

```text
Specification precedes
implementation.
```

---

## RA-P3

```text
Federation is a first-class
architectural concern.
```

---

## RA-P4

```text
The logical registry surface
takes precedence over any
single implementation.
```

---

## RA-P5

```text
Implementation language
is not architecture.
```

---

# 7. Programme Structure

The programme shall proceed through five tranches.

---

## RA:1

Registry Core

Outputs:

```text
registry-core-v1

registry-object-v1

registry-identity-v1
```

---

## RA:2

Registry Taxonomy

Outputs:

```text
registry-taxonomy-v1

registry-family-v1

registry-type-v1
```

---

## RA:3

Registry Relationships

Outputs:

```text
registry-relationships-v1
```

---

## RA:4

Registry APIs

Outputs:

```text
registry-api-v1
```

---

## RA:5

Registry Federation

Outputs:

```text
registry-federation-v1

registry-convergence-v1

registry-compliance-v1
```

---

# 8. Explicit Non-Goals

This programme shall not:

```text
Implement a Go registry

Implement Lattice

Implement Multi-Lattice

Replace RegistryHub

Perform Runtime Migration
```

Implementation authority remains reserved to successor programmes.

---

# 9. Expected Successor Programmes

Successful completion may enable:

```text
ECOS-F

Lattice Runtime

Registry Fabric

Multi-Lattice

Future Registry Implementations
```

but authorises none of them.

---

# 9A. Supporting Architecture Corpus

The Authority recognises that substantial registry-related design,
architecture, taxonomy, federation, and platform analysis has already
been performed across multiple historical work streams.

The purpose of REGISTRY-ARCHITECTURE is not to rediscover that work.

The purpose is to extract, reconcile, validate, formalise, and where
necessary extend it.

Accordingly, the programme shall treat the following bodies of work as
supporting architecture sources.

---

## SAC-1 Historical Fugue Records

Review all relevant historical records including:

```text
ALPHA-DEMO

DEMO-ALIGNMENT

FCQR

ADR-GOV

Prior RegistryHub discussions

Prior registry-related reviews
```

where registry architecture concepts have already been analysed.

---

## SAC-2 ADR Corpus

Review Architectural Decision Records where registry structure,
federation, authority, runtime topology, knowledge organisation,
identity, or lineage have been discussed.

The programme shall catalogue:

```text
Still Valid

Superseded

Open

Requires Reassessment
```

rather than treating every ADR as automatically authoritative.

---

## SAC-3 ECOS-F Platform Decisions

The Authority specifically identifies:

```text
.fugue/history/
ECOS-ecosystem-expansion/
ECOS-F/
platform-decisions/
```

as a primary supporting architecture corpus.

The programme shall review the contents of this decision estate during
early analysis.

---

## SAC-4 Lattice Foundation Analysis

The programme shall review previous Lattice foundation work including
all registry, fabric, federation, convergence, topology, and node
relationship discussions already performed during:

```text
ECOS-F

Lattice Foundations

RegistryHub Expansion

Multi-Lattice exploration
```

where such records exist.

---

## SAC-5 Registry Design Corpus

The programme shall collect previously-recorded conclusions relating to:

```text
Registry Hub

Registry Families

Registry Taxonomies

Registry Relationships

Registry Authority

Registry Discovery

Registry Federation

Registry Fabric
```

and classify each conclusion as:

```text
Accepted

Modified

Rejected

Deferred
```

within the resulting architecture record.

---

## Architecture Reuse Principle

The Authority adopts the following principle:

```text
Prior analysis shall be
reused wherever valid.

Prior conclusions shall be
re-evaluated where necessary.

Prior work shall not be
ignored without reason.
```

---

## Required Deliverable

RA:1 shall produce:

```text
registry-architecture-corpus-review.md
```

containing:

```text
Historical Sources Reviewed

Key Conclusions Recovered

Applicable Decisions

Outdated Decisions

Architecture Inputs Accepted
```

The purpose of this review is to establish a single authoritative
input set for the remainder of the programme.

---

## Success Condition

The programme shall not require a second historical deep-dive to
recover previously established registry concepts unless new evidence
materially contradicts the recovered architecture corpus.


---

# 10. Opening Determination

The Authority determines:

```text
REGISTRY-ARCHITECTURE

OPEN
```

and commissions work toward a canonical registry architecture capable
of supporting:

```text
One Logical Registry Surface

Across Many Implementations

Across Many Nodes
```

while preserving:

```text
Truthfulness

Authority

Evidence

Lineage

Federation
```

as first-class concerns.

---

**PROGRAMME STATUS:**
OPEN

**NEXT AUTHORITY EVENT:**
RA-1 Registry Core Commission

---
END OF DETERMINATION

---

*Filed verbatim 2026-11-25 at
`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-REGISTRY-ARCHITECTURE-OPEN-01.md`
by `programme-open` (Phase 8) as the opening authority record. Presented
verbatim by the Authority in the opening session; content unedited.
Subsequent amendment: AD-REGISTRY-ARCHITECTURE-A1 (separate verbatim
receipt, same directory).*
