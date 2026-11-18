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
