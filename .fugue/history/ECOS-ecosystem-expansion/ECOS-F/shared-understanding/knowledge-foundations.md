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
