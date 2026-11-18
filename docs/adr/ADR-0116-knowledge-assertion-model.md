ADR-0116
Knowledge Assertion Model

Status: Ratified
 Date: 2026-11-11
 Category: Knowledge Fabric Architecture — Knowledge Model
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations)
 Blocks: None (authorises CAND-0118, CAND-0119, CAND-0122, CAND-0123, CAND-0124)
 Source Candidate: .fugue/work/adr-candidates/CAND-0117-knowledge-assertion-model.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-11)
 Numbering: Promoted as ADR-0116 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0116 Authority Disposition Commission (ECOS-F Architecture Authority, 2026-11-11) — ratifying act; disposition ACCEPTED; RATIFIED; promotion authorised as ADR-0116 (Option A)
    - `.fugue/work/adr-candidates/CAND-0117-knowledge-assertion-model-quality-review.md` (quality assessment: 49/50 PASS; DR-01 PASS; no Critical/Major findings; R-1 applied at promotion)
    - `.fugue/work/adr-candidates/CAND-0117-knowledge-assertion-model-readiness-determination.md` (readiness determination: READY; Path A; Category C)
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root; refined, not redefined)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` … `ECOS-F-05-architectural-understanding-review.md` (reviewed extraction package)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-ontology.md` (F:1)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (F:10.3, F:10.4)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/synaptic-model.md` (F3-D3 — cited at promotion for the Determination 5 boundary ruling)
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): corpus numbers follow ratification order,
not candidate-reservation order. CAND-0117 is promoted as ADR-0116, accepting
a permanent candidate/corpus offset: the optional-track candidate CAND-0116
(Declaration, Storage and Execution Independence — not yet drafted) will take
corpus number ADR-0117 if later ratified. Rationale: corpus numbering gaps
would imply phantom records and block Wave 2 continuation; the optional
candidate is unscheduled and may never be taken; candidate numbers are working
reservations per the reviewed backlog numbering discipline (ECOS-F-04, note 5).

# ADR-0116 — Knowledge Assertion Model

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on 2026-11-11
(Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion Status:
AUTHORISED as ADR-0116; Effective Date: 2026-11-11). Promoted from
`.fugue/work/adr-candidates/CAND-0117-knowledge-assertion-model.md` per the
promotion authorisation, with the recommended traceability correction (R-1)
applied at promotion.

This ADR refines ADR-0115 and must not redefine its accepted ontology,
terminology or stewardship boundaries without an explicit amendment to
ADR-0115. Successor ADRs (CAND-0118, CAND-0119, CAND-0122, CAND-0123,
CAND-0124) refine this ADR's structure and must not redefine assertion
responsibilities without an explicit amendment to this record.

## Context

ADR-0115 (ratified 2026-11-11) established the canonical ontology and
stewardship model of the Lattice Knowledge Fabric. It fixed the Knowledge
Assertion as the atomic unit of Knowledge (F1-D3, Accepted), placed
Assertions, Knowledge Lifecycle, Authority, Provenance and Fact Status within
Lattice's stewardship, and ratified the Lattice/Synaptic separation: Lattice
owns facts; Synaptic owns meaning between facts (F:2.7; ADR-0115
Determination 4).

The corpus records the Assertion's structure, canonicality and
self-containment across three documents at different grades of confidence:

- **F:2.5 / Addendum B** record the assertion structure (Statement, Evidence,
  Provenance, Authority, Confidence, Behaviour, References, Perspective
  Interpretations, Metadata; Addendum B extends this to Id, Fact Status,
  Canonical Confidence, Perspective Confidence Profiles, Derived From,
  Supersedes, Contradictions). Addendum B is explicitly marked Provisional.
- **F:2.6 / F:2.13A** record the canonicality principle: Assertions exist
  once; Perspectives interpret rather than duplicate; canonical confidence
  belongs to the Assertion while perspective confidence evaluates it.
- **F:10.3 / F:10.4** record the distributed position: Knowledge Artefacts
  are globally authoritative mesh objects; Assertions, Relationships, Engrams
  and Collections are independently addressable; Assertions are
  self-contained and should not maintain direct references to Relationships,
  Engrams or Collections, which are discovered through Fabric Services.

Every Wave 2–4 candidate (Fact Status, Relationship Model, Perspective and
Lens Registry, Engram Model) authors against assertion structure. None of
the above is yet a ratified architectural record, and the reference question
is stated differently in F:2.5 ("Assertions may reference … Collections")
and F:10.4 ("should not maintain direct references to … Collections").

## Problem Statement

Without a ratified Assertion Model ADR:

- The primary data model of the Knowledge Fabric — the structure every other
  fabric artefact ADR aligns to (ECOS-F-03: "all artefact ADRs align to
  assertion-grade metadata") — exists only as a Provisional interview
  addendum and prose tables, and cannot be cited by downstream ADRs.
- The canonicality principle (one Assertion, many interpretations) is
  recorded only in interview narrative; without a ratified record it remains
  re-litigable, and the protection it provides against fact drift, knowledge
  divergence, update inconsistency and lifecycle fragmentation (F:2.6) has no
  architectural standing.
- The self-containment boundary is internally inconsistent at source level:
  F:2.5 permits Assertions to reference Collections while F:10.4 prohibits
  direct references to them. Downstream ADRs cannot author linkage semantics
  against an unreconciled boundary.
- CAND-0118 (Fact Status and Behaviour Profiles) has no structural host: the
  Fact Status and Behaviour fields exist in Addendum B, but there is no
  ratified structure to which status semantics and behaviour profiles can be
  attached.

## Decision Drivers

1. ADR-0115 is ratified and normative. This ADR refines it and never
   redefines it: the Assertion remains "the smallest identified unit of
   Knowledge" per ADR-0115 Determination 2 and F1-D3 (Accepted).
2. The extraction package assigns CAND-0117 the structural decision:
   assertion structure, self-containment, evidence and provenance
   (ECOS-F-02 §2.6), with fact-status governance and behaviour-profile
   governance deliberately separated into CAND-0118 because their change
   drivers differ (structure is settled; F1-OQ3 status governance is open).
3. Addendum B is Provisional at data-model grade. This ADR ratifies the
   **architectural responsibilities and information ownership** of the
   assertion fields, not their implementation representation; the backlog
   authoring note directs that linkage and interpretation fields be authored
   against ontology vocabulary here and refined by the upstream-refining
   ADRs (CAND-0118, CAND-0119, CAND-0122, CAND-0126).
4. F:10.3/F:10.4 are the final distributed positions and supersede earlier
   provisional framing: Assertions are self-contained, globally authoritative
   mesh objects, and fabric structure (Relationships, Engrams, Collections)
   is service-mediated rather than embedded.
5. Where source documents differ, later and reviewed positions govern: the
   reviewed extraction register (CAND-0117 entry) reconciles F:2.5 and
   F:10.4 by distinguishing references (permitted) from embedding
   (prohibited).

## Options Considered

1. **Ratify the canonical Assertion Model** — atomic, canonical, structured
   per Addendum B's field set at responsibility grade, self-contained with
   service-mediated linkage.
2. **Perspective-owned duplicated Assertions** — each Perspective materialises
   its own Assertion instances, so interpretations become assertions.
3. **Embedded Relationship Model** — Assertions carry their Relationships,
   Engram participation and Collection membership inline ("fat assertions").
4. **Minimal Statement-only Model** — Assertions carry only Id and Statement;
   authority, evidence, provenance and behaviour are handled out-of-band.
5. **Single combined ADR** — ratify assertion structure together with Fact
   Status assignment governance and behaviour profiles.

## Decision

**Adopt Option 1.** Ratify the Knowledge Assertion as the atomic, canonical,
self-contained, globally authoritative unit of Knowledge in Lattice, with the
information responsibilities defined below, as seven determinations.

### Determination 1 — Assertion Definition and Atomicity

A **Knowledge Assertion** is the smallest authoritative unit of Knowledge
stored within Lattice: a single concern expressed as a subject-verb-object
statement (F1-D3 Accepted; F:1 §8; F:2.4).

Assertions are **atomic**: one Assertion represents one knowledge concern.
"Project Atlas is governed by ADR-0114" is a single concern and a single
Assertion; concerns are not bundled into compound assertions.

Assertions may originate from Content, Users, Systems, Inference, Correlation
or External Sources; not all Assertions originate from content (F:1 §8).

A single Assertion is valid Knowledge. Knowledge is not dependent upon
Relationships; the Knowledge Fabric is (F:1 §12; ADR-0115 Determination 2).
Assertions are Knowledge; they are distinct from Content, Understanding,
Relationships, Facets and Projections (F:2.4).

### Determination 2 — Canonical Knowledge Principle

**Assertions exist once. Perspectives do not duplicate Assertions.**
(F:2.6; ADR-0115 Determination 3.)

The ratified model is **One Assertion, Many Interpretations**, explicitly
avoiding many Assertions for one fact. Assertions are canonical; Perspective
Interpretations are derived (F:2.6, F:2.13A). This principle prevents:

```text
Fact Drift            — copies of one fact diverging in wording or scope
Knowledge Divergence  — competing "truths" for the same concern
Update Inconsistency  — one copy updated while others are not
Lifecycle Fragmentation — one fact having many, unsynchronised lifecycles
```

When an Assertion changes, its Perspective Interpretations may be
invalidated and recomputed (F:2.6). Canonical Confidence belongs to the
Assertion; perspective-specific confidence is an alternative evaluation of
the same Assertion and never creates a new Assertion instance (F:2.5,
F:2.13A).

### Determination 3 — Assertion Information Structure

The Assertion carries the following information responsibilities (Addendum B
field set, ratified at responsibility grade). "Owner" is the stewarding
service per ADR-0115 Determination 4; "Refined By" names the successor ADR
that authors the field's detailed semantics.

| Field | Architectural Responsibility | Owner | Refined By |
|---|---|---|---|
| **Id** | Global identity; independent addressability within the fabric | Lattice | — |
| **Statement** | The single subject-verb-object concern; the Assertion's content | Lattice | — |
| **Fact Status** | Placement on the facthood ladder; the field is ratified as part of the structure, its ladder values and status-assignment governance are not | Lattice | CAND-0118 (F1-OQ3) |
| **Canonical Confidence** | The Assertion's own confidence in its statement | Lattice | CAND-0118 (confidence semantics) |
| **Perspective Confidence Profiles** | Derived evaluations of the same Assertion by Perspectives; never new Assertion instances | Lattice (host); RegistryHub-stewarded Perspectives evaluate | CAND-0122 |
| **Evidence** | The supporting basis for the Assertion | Lattice | CAND-0118 (evidence requirements per behaviour) |
| **Provenance** | Origin class of the Assertion: Declared, Inferred, Correlated, Experiential, External | Lattice | CAND-0126 (governance of provenance) |
| **Authority** | Who or what is authoritative for the Assertion (e.g. Ratified, Governance, User Owned, External Authority) | Lattice | CAND-0126 (authority regime) |
| **Behaviour** | Lifecycle characteristics profile: Deterministic, Governed, Experiential, Adaptive | Lattice | CAND-0118 (behaviour profiles) |
| **Perspective Interpretations** | Derived interpretation linkage (confidence, classification, significance, weighting, relevance) held out-of-band against the Assertion | Lattice (host); interpretation layer is CAND-0122's | CAND-0122 |
| **Derived From** | Lineage for Assertions arising from inference, correlation or derivation | Lattice | CAND-0119 / CAND-0130 (promotion pipeline consumes it) |
| **Supersedes** | The Assertion's supersession chain | Lattice | CAND-0119 (supersession vocabulary alignment) |
| **Contradictions** | The Assertion's recorded awareness of contradiction | Lattice | CAND-0119 (contradiction formation, modelling and resolution are Synaptic concerns) |
| **Metadata** | Extension point; non-normative auxiliary information | Lattice | — |

Two structural notes are normative:

- **Referenced By Engrams is not a stored field.** F:2.5's draft structure
  listed it; the final distributed position (F:10.4) requires Engram
  participation to be discovered through Fabric Services rather than carried
  on the Assertion. Engram participation is service-mediated, not embedded.
- The **Implementation representation** of these fields — serialisation,
  storage, indexing — is not established by this ADR. The concern ratified
  here is architectural responsibility and information ownership.

### Determination 4 — Self-Containment and Global Addressability

Assertions are **self-contained and globally authoritative mesh objects**
(F:10.3, F:10.4). Nodes may author Assertions; nodes do not exclusively own
them; once an Assertion is admitted into the mesh, the broader Lattice Fabric
assumes responsibility for its stewardship and evaluation (F:10.3).

Authorship, authority, ownership and stewardship are independent concerns
(F:10.4):

```text
Authorship  = who created the Assertion
Authority   = how the Assertion is evaluated
Stewardship = who is responsible for maintaining it
Ownership   = who introduced or controls it
```

Assertions may carry **references** to Content, Collections, External
Systems and other Assertions, enabling composition of knowledge across
Collections and across the mesh (F:2.5). Assertions must not **embed**
Relationships, Engrams or Collection ownership (F:10.4); linkage to fabric
structure is service-mediated. The ratified distinction:

```text
Reference = a provenance or derivation anchor, carried on the Assertion
Embedding = structural containment of fabric artefacts, prohibited
```

Collection membership is a Collection Model concern, not an Assertion field
(CAND-0128); a reference to a Collection of origin is provenance, not
membership.

### Determination 5 — Evidence Model

**Evidence is itself Knowledge** (F:1 §13). An Assertion may support another
Assertion while remaining a first-class Assertion — "ADR-0114 exists" is
Knowledge, and may act as evidence for "Project Atlas is governed by
ADR-0114", which is also Knowledge.

The Evidence field records the Assertion's supporting basis and must maintain
**traceability**: evidence entries resolve to identified artefacts
(Assertions, Content, External Systems), preserving the chain from statement
to basis. Evidence evaluation contributes to Fact Status and authority
assessment; it does not assign them — status assignment is CAND-0118's
concern and authority is Lattice's, refined by CAND-0126.

Where evidential support is modelled as traversable fabric structure between
Assertions, that structure is a Relationship and falls to CAND-0119. This is
an explicit boundary ruling, anchored to F3-D3 (content ingestion produces
both Knowledge Assertions and Relationship Assertions); its detailed
mechanics are deferred to CAND-0119. The Evidence field itself remains the
Assertion-recorded basis.

### Determination 6 — Assertion Boundaries

Using ADR-0115 as the normative reference, an Assertion is not:

- **A Relationship.** Relationships connect knowledge structures, have an
  independent lifecycle, and may evolve while the Assertion remains unchanged
  (F:2.11; F:1 §10). Lattice owns facts; Synaptic owns meaning between facts
  (F:2.7). A Relationship may be *stated within* an Assertion's text ("Atlas
  is governed by ADR-0114"); the statement is Assertion content, while
  relationship formation, classification and lifecycle from that content are
  Synaptic's responsibility (CAND-0119).
- **A Fact.** A Fact is an Assertion together with an assigned Fact Status
  (F1-D5); it is not a separate ontology object. The facthood ladder and
  status-assignment governance are CAND-0118's (F1-OQ3).
- **An Engram.** Engrams are understanding traces derived from Assertions;
  they never replace Assertions as the authoritative knowledge source
  (F:2.13). Engram participation is service-mediated, not embedded.
- **A Perspective or Lens.** Perspectives determine significance and
  interpret Assertions; they are Registry Artefacts stewarded by RegistryHub,
  never Knowledge Fabric artefacts (ADR-0115 Determinations 3 and 4).
- **A Collection.** Collections are independently governed bodies of
  knowledge that organise the Fabric (F:2.2); membership and visibility are
  the Collection Model's concerns, not the Assertion's.
- **Understanding.** Understanding is a process, never an artefact
  (ADR-0115 Determination 2); the Assertion is not its output — the Engram
  is.

### Determination 7 — Fabric Participation

Assertions are the **first identified canonical output representation of
Lattice** and are not considered the only one (F:2.11, F:2.12). Graphs,
relationship structures, knowledge paths, evidence views, facets and
projections remain intentionally undefined as additional output
representations.

Assertions participate in the Knowledge Fabric as independently addressable
artefacts: Knowledge may exist as a single Assertion; the Knowledge Fabric is
Assertions and Relationships distributed and organised within Lattice
(F:1 §12). Assertion mutation, lifecycle, authority, evidence, provenance and
archival are Lattice concerns (F:2.7). The promotion of derived knowledge —
Synaptic evolving confidence and Lattice storing the resulting knowledge —
is a successor concern reserved to CAND-0119 and CAND-0130; Derived From and
Supersedes are the fields through which promoted knowledge enters.

### Non-Goals

CAND-0117 does **not** define:

- Fact Status assignment rules, ladder semantics, per-collection status
  values or confidence semantics (CAND-0118; F1-OQ3).
- Knowledge behaviour profile governance (mutability, authority mechanics,
  reconstruction, lifecycle machinery — CAND-0118).
- Relationship structure, lifecycle, classification, confidence, strength,
  decay, vocabulary, participants or storage aggregates (CAND-0119, CAND-0120,
  CAND-0121).
- Engram structure, understanding flows, reasoning goals or strategies
  (CAND-0123, CAND-0124).
- Perspective and Lens registry model or interpretation linkage semantics
  (CAND-0122).
- Governance authority model and provenance governance (CAND-0126).
- Collection membership, collection visibility or cross-collection
  governance (CAND-0128).
- Discovery behaviour or candidate identification (CAND-0130, CAND-0131).
- Distributed fabric behaviour: membership, replication, placement,
  re-evaluation (CAND-0134 through CAND-0137).
- Storage representation, serialisation, indexing or store implementation
  (implementation concerns).
- Chord declaration syntax for Assertions (representability is recorded by
  CAND-0116; syntax remains exploratory — F:2.9, F:2.10).
- The derived-knowledge promotion pipeline (CAND-0119, CAND-0130).

## Consequences

**Benefits.**

- The primary data model of the Knowledge Fabric becomes a citable ratified
  record; every Wave 2–4 ADR authors against it instead of a Provisional
  addendum.
- The canonicality principle gains architectural standing, making fact drift,
  knowledge divergence, update inconsistency and lifecycle fragmentation
  structurally preventable rather than discouraged.
- The self-containment boundary is reconciled: references and embedding are
  distinguished, resolving the F:2.5 / F:10.4 divergence with a single
  normative rule.
- CAND-0118 acquires a structural host for Fact Status and Behaviour fields.

**Costs and trade-offs.**

- Interpretation invalidation and recomputation on Assertion change is a
  standing cost of canonicality: derived artefacts are never free.
- Self-containment trades local traversal convenience for independent
  addressability: no consumer can obtain an Assertion's relationships,
  engram participation or collection membership without service mediation,
  and that indirection is a permanent feature of the model, not an
  optimisation gap.
- The fourteen-field responsibility envelope must be respected by every
  producer of Assertions (content ingestion, understanding, exchange,
  user declaration); thinner producer-side records must be completed to
  full responsibility grade at admission.

**Risks.**

- *Field creep* — the Metadata extension point and field set inviting the
  Assertion to become a dumping ground for concerns owned elsewhere.
  Mitigated by Determination 6's boundary table and the amendment path:
  new information responsibilities require amendment of this ADR, not
  silent field addition.
- *Interpretation staleness* — Perspective Interpretations lagging Assertion
  changes. Mitigated by the invalidation-and-recompute principle
  (Determination 2); the recomputation mechanism itself is CAND-0122's.
- *Contradictions field over-reading* — the field being read as a
  contradiction-resolution mechanism. Mitigated by explicit deferral:
  formation, modelling and resolution are Synaptic concerns (CAND-0119);
  the field records awareness only.
- *Structure drift against CAND-0118* — the shared fields (Fact Status,
  Canonical Confidence, Evidence, Behaviour) being semantically redefined
  downstream. Mitigated by the refine-not-redefine contract: CAND-0118
  attaches semantics to the ratified fields; it cannot alter their
  responsibilities without amending this ADR.

## Alternatives Rejected

- **Option 2 — Perspective-owned duplicated Assertions.** Duplicating
  Assertions per Perspective reintroduces exactly the failure modes the
  corpus prohibits: fact drift, knowledge divergence, update inconsistency
  and lifecycle fragmentation (F:2.6). It also breaks the stewardship model —
  Perspectives are RegistryHub-stewarded Registry Artefacts (ADR-0115
  Determination 3) and cannot own Knowledge Fabric artefacts without
  collapsing the Registry/Knowledge separation ratified at root.
- **Option 3 — Embedded Relationship Model.** Embedding Relationships, Engram
  participation and Collection membership inside Assertions couples
  lifecycles the corpus deliberately keeps independent: an Assertion may
  remain unchanged while its Relationships evolve (F:2.11), and relationship
  lifecycle never mutates Assertions (F3-D4). Embedding also contradicts the
  Artefact Independence Principle (F:10.4), would force relationship
  proliferation into every assertion record, and would make cross-mesh
  composition dependent on fat-object transfer rather than independent
  addressability.
- **Option 4 — Minimal Statement-only Model.** Without authority, evidence,
  provenance and behaviour, an Assertion could not function as the
  *authoritative* unit of Knowledge: authority and provenance are what make
  it evaluable, evidence is what makes it supportable, and behaviour is what
  makes its lifecycle governable (F:2.5). Authority and evidence evaluation
  feed the facthood ladder (CAND-0118); removing them from the structure
  would leave CAND-0118 with nothing to attach semantics to.
- **Option 5 — Single combined ADR with Fact Status governance.** Structure
  and governance share the assertion boundary but have different change
  drivers: the structural model is settled, while status-assignment
  governance (F1-OQ3) and behaviour-profile governance are open and likely
  to move independently (ECOS-F-02 §2.6). Combining them would couple a
  stable structural decision to an evolving governance one, forcing
  re-review of the structure every time the governance ladder moves.

## Follow-On Considerations

- CAND-0118 (Fact Status and Behaviour Profiles) attaches ladder semantics,
  status-assignment governance and behaviour profiles to the ratified
  fields without redefining their responsibilities.
- CAND-0119 (Relationship Model) authors reference/linkage semantics against
  this ADR's vocabulary; assertion-to-relationship support structure and
  contradiction mechanics fall there.
- CAND-0122 (Perspective and Lens Registry Model) authors the interpretation
  layer, including the recomputation mechanism for Perspective
  Interpretations and Perspective Confidence Profiles.
- CAND-0126 (Governance Stewardship Model) refines the authority and
  provenance governance consuming Determinations 3 and 5.
- The derived-knowledge promotion pipeline (CAND-0119, CAND-0130) consumes
  Derived From and Supersedes; promotion is not defined here.
- Assertion storage representation, serialisation and indexing remain
  implementation concerns, deliberately open.
- Assertion declarations as first-class Chord artefacts remain a
  representability position (CAND-0116); no syntax is ratified here.

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 (ADR Reconciliation, Understanding Output
Doctrine & Artefact Authority Determination), dispositions D-1 and D-9,
executing ACA-08 conditions AC-08-1 and AC-08-4 (conflicts ADR-C01,
ADR-C16). Addendum-only: the body of this ADR above is preserved
unaltered as historical record. Where an annotation below conflicts
with the body, the annotation prevails for the scoped clause only; all
other Determinations retain full authority.*

### ACA-09 D-1 — Supersedence Annotation: Determination 6, Understanding Output Clause (ADR-C01, Critical)

**Superseded clause.** The final bullet of Determination 6 — Assertion
Boundaries (body lines 301–303), specifically the output-attribution
tail:

```text
the Assertion is not its output — the Engram is.
```

**Superseding authority.** ACA-09 D-1; ACA-07 D-5 (via ontology
Addendum C C-R1); IA-05 §13 (Engram Construction) and §14 (Understanding
Result Is Not Engram).

**Authoritative position.** Understanding does not directly produce
Engrams. The authoritative model is:

```text
Understanding Event
    ↓
Understanding Results
Understanding Candidates
Understanding Signals
    ↓
Engram Construction
    ↓
Engram Candidate
    ↓
Governance
    ↓
Engram
```

**Retained authority.** The remainder of Determination 6 is unaffected
and retains full authority, including: the process-boundary half of the
same bullet ("Understanding is a process, never an artefact") and the
Assertion's non-identity with Relationships, Facts, Engrams,
Perspectives, Lenses and Collections. This annotation supersedes only
the claim that the Engram is the output of Understanding.

### ACA-09 D-9 — Clarification: Determination 6, Collections Bullet (ADR-C16, Low)

The Determination 6 Collections bullet (body lines 298–300) describes
Collections as "independently governed bodies of knowledge that
organise the Fabric". For consistency with ACA-07 D-3 and knowledge-
foundations.md Addendum C C-R1: Collections are **Reference Structures**
which organise and expose relationships between artefacts; they do not
own Knowledge and may contain references to Assertions, Relationships,
Engrams and other Collections without being their authoritative owner.
The bullet's operative conclusion — that membership and visibility are
the Collection Model's concerns, not the Assertion's — is unaffected
and stands. This is a phrasing clarification, not a supersedence.

### Provenance

```text
Executed:      2026-11-18
Authority:     ECOS-F ACA-09 D-1, D-9
Review basis:  ACA-08 execution record (O2 ADR-C01, ADR-C16;
               O4 supersedence register; AC-08-1, AC-08-4)
Mutation type: Addendum annotation only; zero body-text changes
```
