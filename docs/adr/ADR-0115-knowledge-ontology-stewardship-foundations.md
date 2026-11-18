ADR-0115
Knowledge Ontology and Stewardship Foundations

Status: Ratified
 Date: 2026-11-11
 Category: Knowledge Fabric Architecture — Foundations
 Depends On: None (root ADR)
 Blocks: None (authorises CAND-0117, CAND-0118, CAND-0119, CAND-0122, CAND-0123, CAND-0124)
 Source Candidate: .fugue/work/adr-candidates/CAND-0115-knowledge-ontology-stewardship-foundations.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-11)

Evidence basis (by reference):
    - ECOS-F ADR-0115 Authority Disposition (ECOS-F Architecture Authority, 2026-11-11) — ratifying act; disposition ACCEPTED; RATIFIED with immediate effect; promotion authorised
    - `.fugue/work/adr-candidates/CAND-0115-knowledge-ontology-stewardship-foundations-quality-review.md` (quality assessment: 48/50 PASS; DR-01 PASS; no Critical/Major findings)
    - `.fugue/work/adr-candidates/CAND-0115-knowledge-ontology-stewardship-foundations-readiness-determination.md` (readiness determination: READY; Path A)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` … `ECOS-F-05-architectural-understanding-review.md` (reviewed extraction package; Architectural Understanding phase closed)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-ontology.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/service-nomenclature-and-stewardship-model.md`
The listed references constitute the evidence basis.

# ADR-0115 — Knowledge Ontology and Stewardship Foundations

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on 2026-11-11
(Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion Status:
AUTHORISED; Effective Date: 2026-11-11). Promoted from
`.fugue/work/adr-candidates/CAND-0115-knowledge-ontology-stewardship-foundations.md`
per the promotion authorisation, with the single authorised editorial correction
(dependent-candidate count) applied at promotion.

This ADR is the root of the ECOS-F Knowledge Fabric ADR series. All succeeding
ADRs (CAND-0116 onward) refine this ADR and must not redefine its accepted
terminology or stewardship boundaries without an explicit amendment to this
record.

## Context

The ECOS-F Shared Understanding series (F:1–F:12 plus the Service
Nomenclature and Stewardship Model) has established a complete conceptual
foundation for the Lattice Knowledge Fabric: what knowledge is, how it
differs from content, information, understanding and memory, and which
services steward which concerns. An ADR extraction exercise converted
that corpus into a reviewed candidate register (CAND-0115…CAND-0145), a
clustering analysis, a dependency graph, and an authoring backlog; the
resulting Architectural Understanding Review confirmed the extraction
accurate and closed the Architectural Understanding phase.

F:1 records the ontology with an accepted decision register (F1-D1…D5)
and eleven findings (F:1.1…F:1.11). F:2 records the Lattice model,
including the Lattice/Synaptic ownership separation (F:2.7) and the
one-assertion/many-interpretations principle (F:2.6). The Service
Nomenclature and Stewardship Model is an **Authoritative Naming
Convention** that supersedes generic historical naming ("Discovery
Service", "Understanding Service", "Preservation Service") with seven
canonical service identities (N:2) and states that the Knowledge Fabric
is composed of independent stewardship services with clearly defined
responsibility boundaries (N:1).

None of this is yet a ratified architectural record. The ontology, the
stewardship decomposition and the terminology exist only as interview
documents, and every dependent candidate in the register (CAND-0116
onward) consumes this vocabulary.

## Problem Statement

Without a ratified foundational ADR:

- The dependent ADR series has no citable root. Each of the 23 numbered
  dependent candidates plus deferred futures would have to restate foundational definitions
  (what an Assertion, Relationship, Engram, Perspective, Lens or
  Understanding is; which service stewards which concern), inviting
  divergence across the series.
- The stewardship seams — Lattice/Synaptic, Pathfinder/Synthesis,
  Iceberg, RegistryHub, Governance Framework — are recorded only in
  interview prose, leaving the primary decomposition of the ecosystem
  without an architectural record that later design and review can cite.
- Generic historical naming can resurface and conflict with the
  authoritative naming convention, since the mapping that supersedes it
  is not part of any ratified record.
- Settled ontological decisions (F1-D1…D5) remain re-litigable, because
  nothing distinguishes them from the exploratory narrative that
  surrounds them in the interview documents.

## Decision Drivers

1. F1-D1…D5 are **Accepted** decisions: Understanding is a process, not
   an artefact; the output of Understanding is an Engram; the Assertion
   is the atomic unit of Knowledge; an Engram is a perspective-derived
   collection of Assertions; Facts are Assertions plus Fact Status.
2. The Service Nomenclature and Stewardship Model is an **Authoritative
   Naming Convention** (N:2, N:3) that supersedes earlier generic naming
   and fixes responsibility, not deployment.
3. The Architectural Understanding Review closed the extraction phase
   and confirmed the register entry for this ADR as accurate, making
   this the first authoring position in the reviewed backlog (Wave 1).
4. The commissioned scope is foundational: *what the things are* and
   *who owns them* — not how they are implemented, and not the detailed
   models reserved for later ADRs in the series.
5. Where later Shared Understanding documents clarify earlier positions,
   the later wording prevails (e.g. Registry stewardship of Lenses and
   Perspectives per the authoritative naming convention; Engrams as
   understanding artefacts, never knowledge, per F:2.13).

## Options Considered

1. **Ratify a single foundational ADR** establishing the ontology
   progression, terminology, core artefact classes, and the seven-service
   stewardship decomposition together.
2. **Fragment into two ADRs** — one ontology/terminology ADR and one
   stewardship/nomenclature ADR — ratifying each dimension separately.
3. **Ratify from F:2 only** (the Lattice Model as the root ADR), treating
   the nomenclature model as an administrative naming document outside
   the ADR corpus.
4. **No ADR** — rely on the Shared Understanding documents themselves as
   the operating record for vocabulary and stewardship.

## Decision

**Adopt Option 1.** Ratify the ECOS-F Knowledge Ontology and the
seven-service Stewardship Model as the foundational vocabulary and seam
map of the Lattice Knowledge Fabric, as six determination areas.

### Determination 1 — Ontology Progression

The canonical conceptual progression is:

```text
Content → Information → Perspective → Lens Chain → Understanding → Engram

Assertions + Relationships → Knowledge Fabric
```

Not all stages are stored; not all stages are artefacts. Some stages are
processes (Understanding); some are outputs (Engrams). This ordering is
the accepted-decision structure of F:1 §2 together with F1-D1 and F1-D2.

### Determination 2 — Terminology Definitions

The following definitions are normative for the entire ecosystem.

- **Content** — an artefact (document, image, audio recording, video,
  website, transcript, dataset). Content exists independently of
  understanding; it is raw material from which information may be
  extracted. Content is not knowledge and not understanding. (F:1 §3)
- **Information** — the collection of observations and derivations
  available from content or existing knowledge; the broadest category in
  the ontology. Information may originate from Content Ingestion,
  Knowledge Derivation, External Systems, or User Declaration. It is not
  necessarily accepted as true and may be incomplete, uncertain or
  provisional. (F:1 §4)
- **Observation** — a specialised form of Information derived directly
  from content. Observations are inputs into Understanding and are not
  automatically Knowledge. (F:1 §4)
- **Perspective** — defines what is important, relevant or significant.
  A Perspective does not create knowledge; it determines significance.
  The same information may produce different outcomes under different
  perspectives. (F:1 §5)
- **Lens** — the behavioural definition of *how* understanding occurs:
  goals, filters, vocabulary, relationship preferences, weighting and
  fact/confidence thresholds. A Lens is a governed Registry Artefact —
  persisted, versioned and discoverable — and is never a Knowledge
  Artefact and never a participant in the Knowledge Fabric. Detailed
  Lens behaviour and composition semantics are established by later
  ADRs in this series. (F:4.5, F:4.16 — final position)
- **Lens Chain** — an ordered composition of one or more Lenses through
  which a Perspective is applied. (F:1 §2; F:4.19)
- **Understanding** — a process, not knowledge and not an artefact: the
  application of a Perspective to an Information Set in order to derive
  meaningful output. (F:1 §6; F1-D1 Accepted)
- **Engram** — a persistent understanding trace that records the outcome
  of an Understanding Event over Assertions, Relationships and
  optionally existing Engrams, and may participate as input to future
  Understanding Events. An Engram is composite, perspective-derived, and
  represents a coherent understanding viewed through a particular
  Perspective. An Engram is not an Assertion and is not knowledge: the
  Assertion remains the canonical knowledge source, and an Engram is
  never an independent source of truth. Because Assertions are shared
  while Understanding is not, multiple Engrams may coexist over the same
  Assertions and may agree, overlap, compete, diverge or contradict —
  Engram Conflict is distinct from Assertion Conflict, and divergence is
  a natural characteristic of a knowledge system rather than an error
  condition. (F1-D2, F1-D4 Accepted; F:1.4, F:1.5, F:1.9, F:1.11; F:2.13)
- **Knowledge Assertion** — the smallest identified unit of Knowledge: a
  single concern expressed as a subject-verb-object statement. Assertions
  are atomic; an Engram is composite. Assertions may originate from
  content, users, systems, inference, correlation or external sources.
  (F1-D3 Accepted; F:1.5; F:2.4)
- **Fact** — not a separate ontology object: a Fact is an Assertion
  together with an assigned Fact Status (Supposed, Accepted, Evidenced,
  Authorised, Incontrovertible). Facthood is not binary and is governed
  by confidence, authority, evidence and governance. This ADR fixes only
  the definition; status-assignment governance is resolved by later ADRs.
  (F1-D5 Accepted)
- **Relationship** — a connection between knowledge structures, distinct
  from Assertions, with an independent lifecycle. Relationships may
  connect Assertion↔Assertion, Assertion↔Engram and Engram↔Engram. Some
  relationships are asserted (stated within an Assertion itself); others
  emerge through correlation and may not be explicitly stated anywhere.
  Relationships may operate across multiple abstraction levels;
  Engram-level relationships reduce relationship proliferation while
  improving explainability, enabling perspective-specific reasoning and
  explicit modelling of divergence. An Assertion may remain unchanged
  while its Relationships evolve. (F:1 §10; F:1.7, F:1.8, F:1.10; F:2.11)
- **Knowledge** — may exist as a single Assertion. Knowledge is not
  dependent upon Relationships. (F:1.1)
- **Knowledge Fabric** — the combination of Assertions and Relationships
  distributed and organised within Lattice. The Knowledge Fabric *is*
  dependent upon Relationships, unlike Knowledge itself. (F:1 §12)
- **Evidence** — itself a form of Knowledge. Evidence may support other
  Assertions while remaining Knowledge. (F:1 §13)
- **Memory** — Runtime Memory (execution state) and Storage Memory
  (persistent storage and retrieval capability). Knowledge is distinct
  from Memory: Knowledge may be stored, but is not Memory, and
  persistence does not redefine Engrams as Memory. (F:1 §14)

### Determination 3 — Core Artefact Classes

Assertions, Relationships and Engrams are first-class artefacts of the
Knowledge Fabric. Engrams are first-class Understanding Artefacts and
participate alongside Assertions and Relationships in relationship
formation, understanding, discovery, correlation, navigation and
governance (F:1.11).

Assertions exist once and are canonical. Perspectives do not duplicate
Assertions; they interpret them — one Assertion, many interpretations —
preventing fact drift, knowledge divergence, update inconsistency and
lifecycle fragmentation. Perspective Interpretations are derived;
Assertions are canonical (F:2.6).

Perspectives and Lenses are governed Registry Artefacts stewarded by
RegistryHub, not Knowledge Fabric artefacts. Understanding is a process,
never an artefact.

Collections are first-class, Lattice-stewarded bodies of knowledge that
organise the Fabric (F:2.2). This ADR establishes only their existence
and stewardship; the Collection Model is out of scope.

Assertions are the first identified canonical output representation of
Lattice, and are not considered the only output representation (F:2.12).

### Determination 4 — Stewardship Decomposition

The Knowledge Fabric ecosystem is decomposed into seven stewardship
services (N:1, N:2). A stewardship boundary represents ownership of a
conceptual concern, not an implementation technology.

| Service | Stewardship Responsibility | Owns | Principle |
|---|---|---|---|
| **Lattice** | Knowledge Stewardship | Assertions, Collections, Knowledge Lifecycle, Persistence, Authority, Provenance, Fact Status, Knowledge Classification | Lattice owns knowledge. Lattice does not own meaning between knowledge. |
| **Synaptic** | Relationship Stewardship | Relationship Formation, Discovery, Classification, Confidence, Strength, Decay, Contradiction, Lifecycle | Synaptic owns meaning between knowledge. Synaptic does not own knowledge. |
| **Pathfinder** | Discovery Stewardship | Discovery Sessions, Knowledge Traversal, Knowledge Navigation, Knowledge Exploration, Candidate Identification, Collection Navigation, Discovery Context | Pathfinder finds knowledge. Pathfinder does not create knowledge. |
| **Synthesis** | Understanding Stewardship | Understanding, Perspective Evaluation, Lens Evaluation, Reasoning, Engram Generation, Engram Refresh, Understanding Provenance | Synthesis transforms knowledge into understanding. Synthesis does not create authoritative facts. |
| **Iceberg** | Preservation Stewardship | Snapshots, Archives, Backups, Recovery, Rehydration, Retention, Dark Tier, Preservation Catalogues | Iceberg preserves knowledge through time. Iceberg does not own knowledge semantics. |
| **RegistryHub** | Registry Stewardship | Perspectives, Lenses, Goals, Strategies, Capabilities, Registrations, Definitions | RegistryHub provides canonical definitions consumed by Knowledge Fabric services. |
| **Governance Framework** | Governance Stewardship | Trust, RBAC, Classification, Retention Policies, Exchange Policies, Federation Policies, Governance Decisions | Governance determines what may occur. Services determine how it occurs. |

Two stewardship separations are normative consequences of this table:

- **Lattice / Synaptic** — Lattice owns facts; Synaptic owns meaning
  between facts. Relationship formation, discovery, confidence, strength,
  decay, contradiction and correlation are Synaptic concerns; assertion
  lifecycle, authority, evidence, provenance and mutation are Lattice
  concerns (F:2.7).
- **Governance / services** — Governance is a stewardship concern in its
  own right, not a feature of individual services: it determines what
  may occur, while services determine how it occurs.

### Determination 5 — Stewardship Relationships

The principal fabric seams are:

```text
Lattice     ↔ Synaptic      (knowledge and meaning)
Pathfinder  ↔ Lattice / Synaptic / Synthesis   (discovery and navigation)
Synthesis   ↔ Lattice / Synaptic / RegistryHub (interpretation and Engram creation)
Iceberg     ↔ Lattice / Synaptic / Synthesis   (preservation and recovery)
```

These seams are the responsibility boundaries later ADRs author against;
they are not interface specifications.

### Determination 6 — Naming Discipline

Service names establish responsibility boundaries but do not prescribe
deployment, implementation or scaling models (N:3). The seven service
names are the preferred conceptual decomposition for the Knowledge Fabric
ecosystem (N:2), and historical generic names are equivalent to the
canonical names per the terminology mapping: Discovery Service /
Discovery Engine ⇒ Pathfinder; Understanding Service / Understanding
Engine ⇒ Synthesis; Preservation Service / Snapshot Service / Archive
Service ⇒ Iceberg (N §11). Where earlier ECOS-F documents use generic
naming, this ADR's canonical names govern.

### Non-Goals

ADR-0115 does **not** define:

- The Assertion, Relationship or Engram data models.
- The Perspective/Lens model, Lens composition semantics or conflict
  resolution.
- The Collection Model, Discovery Model, Distributed Fabric Model,
  Knowledge Exchange Model or Operational Model.
- Understanding processes, goals, strategies, providers or flows.
- Chord declaration representation of any artefact class.
- Governance mechanisms (RBAC design, policy representation, workflows,
  audit profiles).
- Deployment, implementation or scaling models for any service (N:3).
- Resolution of the Paradigm and Heuristic hypotheses (F1-OQ1, F1-OQ2)
  or Fact Status assignment governance (F1-OQ3).

## Consequences

**Benefits.**

- Every dependent ADR in the series authors against a single ratified
  vocabulary and seam map, eliminating per-ADR restatement and divergence.
- The stewardship decomposition becomes a citable architectural record:
  responsibility boundaries can be referenced in design, review and
  implementation decisions without returning to interview narrative.
- Misframing of Lattice as a graph database, knowledge base or knowledge
  store is foreclosed: Lattice is a Knowledge Fabric providing multiple
  Knowledge Collections behind one logical Knowledge Surface (F:2.1).
- Accepted ontological decisions (F1-D1…D5) become distinguishable from
  surrounding exploratory narrative and are no longer re-litigable.

**Costs and trade-offs.**

- The terminology is load-bearing: any future amendment to a definition
  or service boundary ripples across the entire dependent ADR series and
  requires coordinated review.
- Stewardship boundaries are deliberately abstract — ownership of
  conceptual concerns, not technologies — so the mapping from stewardship
  to concrete deployment remains an open design activity for later ADRs
  and implementation, and that indirection is a permanent feature of the
  vocabulary rather than a gap to be closed here.
- Ratifying interview-stage language as the root record means later ADRs
  must refine within it rather than redefine it; where a later ADR
  genuinely requires a different concept boundary, this ADR must be
  amended first.
- Several ontology areas are intentionally left open (Paradigms,
  Heuristics, Fact Status governance), so the ontology is stable but not
  complete; the open items are recorded, not resolved.

**Risks.**

- *Terminology drift* — historical generic names resurfacing in later
  documents and implementation. Mitigated by recording the terminology
  mapping as normative (Determination 6).
- *Stewardship read as deployment* — the seven services being interpreted
  as a mandated runtime decomposition. Mitigated by N:3 as a normative
  constraint: names fix responsibility, not deployment, implementation
  or scaling.
- *Open-concept perturbation* — if Paradigm/Heuristic exploration later
  changes the ontology progression, dependent ADRs authored in the
  interim may need review. Mitigated by explicitly recording those
  concepts as out of scope and unresolved rather than silently omitting
  them.
- *Fact Status over-reading* — the Fact definition could be read as
  implying a status-assignment mechanism. The definition is definitional
  only; assignment governance is deferred.

## Alternatives Rejected

- **Option 2 — Fragment into two ADRs (ontology; stewardship).** The
  ontology's later stages are defined jointly by conceptual role and
  stewardship owner: Perspective, Lens and Understanding are meaningful
  only in relation to Synthesis (which performs understanding) and
  RegistryHub (which stewards their definitions), and Engram is
  meaningful only in relation to Lattice (which persists) and Synthesis
  (which generates). Splitting the two dimensions would force each root
  ADR to reference definitions owned by the other, creating a circular
  definition dependency between two root documents and duplicating the
  terminology table. The corpus itself separates the documents (F:1, F:2,
  N) but does not separate the decisions.
- **Option 3 — Ratify from F:2 only.** F:2 predates the authoritative
  stewardship decomposition and uses generic naming; ratifying the
  Lattice Model as the sole root would embed superseded terminology and
  omit the six other service identities that every later ADR depends on.
  The Service Nomenclature and Stewardship Model is the authoritative
  naming convention and must be part of the ratified record, not an
  administrative side document.
- **Option 4 — No ADR; rely on the Shared Understanding documents.** The
  interview documents are exploratory records with mixed confidence
  markers and superseded naming; they cannot be cited as ratified
  decisions, cannot be amended under an ADR lifecycle, and would leave
  the accepted decision registers (F1-D1…D5) indistinguishable from
  surrounding narrative. Every dependent ADR requires a citable root.

## Follow-On Considerations

- The dependent candidate series (CAND-0116…CAND-0145) authors against
  this ADR's vocabulary per the reviewed authoring backlog; each
  subsequent ADR refines one artefact class or stewardship concern
  without redefining foundational terminology.
- Paradigms (F1-OQ1; future concern F1-FC1) and Heuristics (F1-OQ2)
  remain intentionally unresolved; any future definition would arrive as
  an amendment to this ADR or as a future ontology ADR, not silently.
- Fact Status assignment governance (F1-OQ3) resolves within the
  assertion and fact-status ADRs of the series.
- Terminology evolution is governed here: changes to ontology terms or
  the seven service identities require amendment of this ADR and
  downstream review of dependent ADRs, because this vocabulary is the
  root contract for the series.
- Assertions are the first identified canonical output representation of
  Lattice; additional output representations (graphs, relationship
  structures, knowledge paths, evidence views, facets, projections) are
  intentionally undefined and may emerge as future concerns.
