**Candidate Number:** CAND-0119
**Status:** Dispositioned — ACCEPTED / RATIFIED
**Created:** 2026-11-11
**Provenance:**
  Origin: programme (ECOS-F — ECOS-ecosystem-expansion)
  Source Refs:
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — Knowledge Fabric composition F:1 §12; Lattice/Synaptic stewardship split, Determination 4; Knowledge Fabric responsibilities and service identities)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertion structure, Determination 3 (Derived From routed "CAND-0119 / CAND-0130"; Supersedes routed "CAND-0119 supersession vocabulary alignment"; Contradictions routed "CAND-0119 — contradiction formation, modelling and resolution are Synaptic concerns"); Evidence Model, Determination 5 (evidential support as traversable fabric structure is a Relationship); Self-Containment, Determination 4; Fabric Participation and the promotion pipeline, Determination 7)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — confidence boundary classes, Determination 7 and 10; challenge/review/promotion/demotion discipline, Determination 4; "Status Split" review outcome routing; Fact Status global/singular/canonical scope, Determination 5)
    - `.fugue/work/adr-candidates/CAND-0118-fact-status-and-behaviour-profiles-readiness-determination.md` (Output 6 Successor Guidance to CAND-0119: Relationship Confidence Boundary; Derived From promotion-pipeline entry at Supposed; Supersedes status-evolution event alignment; Status Split lineage alignment; Challenge Interaction Rules — two distinct challenge surfaces)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0119 entry — reviewed; Addendum B Working Model field list; open-area routing: A.2/A.4/A.5-partial/A.6/A.7/A.9 resolve within CAND-0119; A.3 → CAND-0120; A.1 formal framework → future GOV programme set per F3-FC1)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (Relationship ADR family: CAND-0119 core model, CAND-0120 vocabulary, CAND-0121 storage — keep-independent ruling)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (CAND-0119 Wave 2 position; downstream dependents CAND-0120/0121/0123/0128/0130/0137)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (Wave 2 authoring order; note 4 — bounded open areas resolve within the parent ADR)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations — F:3 §3 engine-identity framing carries a Provisional Position marker; accepted substance is F3-D1/D2)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/synaptic-model.md` (F:3 — §2 ownership; §3 stewardship and correlation engine framing; §4 relationship origins; §5 relationship candidates; §6 lifecycle; §7 relationship state; §8 derived knowledge; §9 vocabulary layering; §10 discovery and classification; §11 contradiction; §12 relationship metadata; §13 fabric-wide relationships; §14 multi-layer participants; §15 traversal; §16 perspective participation; F3-D1–D10; Addendum A A.1–A.9; Addendum B Relationship Data Model — Working Model, Not Final)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2 — F:2.7 Synaptic and Lattice Ownership; F:2.8/F:2.11 relationship lifecycle independence and perspective dependence)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-ontology.md` (F:1 — §10 asserted vs emergent relationships and first-class persistence; §11 Synaptic responsibilities; F:1.7 relationships across abstraction levels; F:1.8 Engram-level relationships; F:1.9 Engram Conflict ≠ Assertion Conflict; F:1.10 relationship rationale)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/engram-model.md` (F:5.8 — Engram Relationships: Engrams as first-class relationship participants; relationship abstraction; sprawl reduction; Synaptic participation for Engram relationships)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (§F:10.7 — Contradiction Relationship Model: candidate epistemic relationship types)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/operational-model.md` (F:12 Tier-1 — Relationships must persist; bounds open area A.6)
    - ECOS-F ADR Authoring Commission — CAND-0119 Relationship Model (architect direction, 2026-11-11) — authoring authorised; directs the ten required outcomes, the ADR-0117 immovable constraints, and AC-01…AC-10 acceptance criteria; the reviewed ECOS-F extraction package (ECOS-F-01…05) fulfils the analysis-package role for this commission
  Disposition Authority: external — recorded when dispositioned

# CAND-0119 — Relationship Model

## Status

**Dispositioned.** Accepted and ratified by the ECOS-F Architecture Authority
(2026-11-11). Promoted to the ratified corpus as
`docs/adr/ADR-0118-relationship-model.md` under the reaffirmed Option A
numbering policy (corpus numbers follow ratification order; candidate/corpus
offset accepted — see the ratified ADR's Numbering Note). Quality review:
49/50 PASS, DR-01 PASS; the Minor finding (F-1) was remediated during
authoring. Readiness determination: READY (Path A, Category C). This
candidate is retained as the source-of-record association for the ratified
ADR; the ratified text governs.

## Context

The Knowledge Core is ratified:

```text
ADR-0115   Knowledge Ontology and Stewardship Foundations
ADR-0116   Knowledge Assertion Model
ADR-0117   Fact Status and Behaviour Profiles
```

ADR-0115 defines the Knowledge Fabric as Assertions and Relationships
distributed and organised within Lattice (F:1 §12), and ratifies the
stewardship split: **Lattice owns knowledge; Synaptic owns meaning between
knowledge** (F:2.7, F3-D1/D2, ADR-0115 Determination 4). ADR-0116 defines the
Assertion as the canonical unit of Knowledge and explicitly reserves
relationship structure, lifecycle, confidence, strength, decay, vocabulary,
participants and storage aggregates as non-goals (ADR-0116 Non-Goals), routing
Derived From, Supersedes and Contradictions semantics to this ADR
(ADR-0116 Determination 3). ADR-0117 ratifies Fact Status as Assertion
semantics, establishes the confidence boundary classes, and fixes the
challenge discipline: relationship-side conflict is evidence for review, never
direct demotion (ADR-0117 Determinations 4, 7, 10).

What remains unresolved is the connective tissue itself. The Synaptic Shared
Understanding (F:3) establishes the positions this ADR ratifies:

- **Ownership (F3-D1, F3-D2, accepted):** Lattice owns Assertions; Synaptic
  owns Relationships.
- **Engine framing (F:3 §3):** Synaptic is a fabric-wide Relationship
  Stewardship and Understanding Correlation Engine — not a graph database or
  independent knowledge store. Per the ECOS-F-05 calibration, the
  engine-identity formulation carries a Provisional Position marker; the
  accepted architectural substance is F3-D1/D2 (ownership) and F3-D5
  (relationship confidence and evidence are relationship state, not
  Knowledge).
- **Participants (F3-D6, accepted):** Relationships may connect
  Assertion ↔ Assertion, Assertion ↔ Engram, and Engram ↔ Engram, with
  openness to further fabric structures (F:5.8; Addendum B Participants).
- **Independent lifecycle (F3-D4, accepted):** Relationships strengthen,
  weaken, decay, contradict, merge, split, are superseded and are archived
  without requiring mutation of the underlying Assertions (F:3 §6; F:2.11).
- **State, not Knowledge (F3-D5, accepted):** Relationship confidence,
  strength, evidence count, supporting and contradictory relationships are
  Synaptic-maintained relationship state (F:3 §7).
- **Derived knowledge (F:3 §8):** Synaptic evolves confidence; Lattice stores
  resulting knowledge.
- **Discovery and classification (F3-D9, accepted):** Synaptic may discover
  and classify relationships independently; the two responsibilities are
  separate (F:3 §10), with human escalation where automatic classification is
  insufficient.
- **Perspective participation (F3-D8, accepted):** Perspectives contribute
  relationship vocabulary, preference, weighting and classification context
  without owning relationships (F:3 §16).
- **Traversal (F3-D7, accepted):** The relationship fabric is traversable
  independently of original content (F:3 §15).
- **Fabric-wide correlation (F3-D10, provisionally accepted):** Correlation
  across Collections, Domains and Mesh Nodes is the preferred architectural
  direction (F:3 §13).
- **Metadata (F:3 §12; Addendum B — Working Model, Not Final):** Relationships
  require metadata richness comparable to Assertions: Id, Type, Participants,
  Fact Status (annotated in the source as "Relationship acceptance state"),
  Confidence, Strength, Evidence, Provenance, Authority, Behaviour, Lifecycle,
  Classification, Perspective Context, Derived From, Contradictions, Metadata.

The source leaves open areas A.1–A.9 (F:3 Addendum A). Per the reviewed
extraction register, A.2 (candidate acceptance policy), A.4 (contradiction
mechanics), A.5 (correlation governance/visibility — bounded), A.6
(persistence strategy — bounded by the F:12 Tier-1 final position that
Relationships must persist), A.7 (provenance representation) and A.9
(reasoning-over-relationships promotion) resolve **within** this ADR;
A.3 (vocabulary governance) resolves within CAND-0120; A.1's formal
governance framework defers to the future GOV programme set (F3-FC1).

## Problem Statement

Without a ratified Relationship Model, the Knowledge Fabric is half-defined:

1. **The Fabric has no ratified connective structure.** ADR-0115 names
   Relationships as half of the Knowledge Fabric (F:1 §12), but no
   architectural record defines what a Relationship is, what it connects, or
   who owns its state. Every downstream consumer — vocabulary (CAND-0120),
   storage (CAND-0121), Engrams (CAND-0123), Collections (CAND-0128),
   Discovery (CAND-0130), Mesh contradiction (CAND-0137) — currently authors
   against an unratified concept.
2. **Evidential support has no architectural home.** ADR-0116 Determination 5
   rules that evidential support modelled as traversable fabric structure
   between Assertions *is* a Relationship and defers its mechanics here. Until
   ruled on, "Evidence is Knowledge" (ADR-0116) and "Evidence is relationship
   state" (F3-D5) appear contradictory rather than complementary.
3. **Lineage fields exist without an owner of their semantics.** ADR-0116
   ratified Derived From and Supersedes as Assertion fields and routed their
   semantics to this ADR; the promotion pipeline ("Synaptic evolves
   confidence; Lattice stores resulting knowledge") has no ratified entry
   path, and ADR-0117's "Status Split" review outcome has no ratified lineage
   representation.
4. **Contradiction is unrepresented.** ADR-0117 establishes that
   relationship-side conflict feeds review but never demotes directly; F:3
   §11 establishes that contradiction differs from uncertainty; F:10.7
   supplies candidate epistemic relationship types. Nothing yet rules on how
   contradiction is represented, who models it, or how it interacts with the
   challenge discipline.
5. **The Addendum B "Fact Status" field creates an owner conflict.** The
   working relationship data model lists a "Fact Status" field, annotated in
   the source itself as "Relationship acceptance state". Ratified unchanged,
   this would either redefine ADR-0117's Fact Status (Forbidden — Fact Status
   is Assertion semantics, Lattice-owned, global/singular/canonical) or leave
   relationship standing undefined. The conflict must be resolved explicitly.

## Decision Drivers

1. **F3-D1 / F3-D2 (accepted):** Lattice owns Assertions; Synaptic owns
   Relationships. The stewardship split is settled and immovable.
2. **F3-D4 (accepted):** Relationships possess an independent lifecycle and
   never mutate Assertions.
3. **F3-D5 (accepted):** Relationship confidence and evidence are relationship
   state, not Knowledge.
4. **F3-D6 (accepted):** Relationships connect Assertions and Engrams across
   abstraction levels (F3-D6; F:1.7, F:1.8, F:5.8).
5. **F3-D7 (accepted):** Relationships are traversable independently of
   original content.
6. **F3-D9 (accepted):** Discovery and classification are separate Synaptic
   responsibilities.
7. **F:2.11 / F:2.8:** Relationship lifecycle is independent of the
   Assertion's; Assertions are non-perspective-dependent, relationships may be
   perspective-dependent.
8. **ADR-0116 (ratified, immovable):** Assertions are canonical, exist once,
   are self-contained, and never embed Relationships, Engrams or Collection
   ownership; fabric structure is service-mediated (ADR-0116 Determinations
   2, 4).
9. **ADR-0117 (ratified, immovable):** Relationship Confidence is distinct
   from Canonical Confidence and never alters Fact Status directly; conflicts
   on the relationship side are evidence for review, never direct demotion
   (ADR-0117 Determinations 4, 7, 10; readiness Output 6).
10. **F:7 §8 / F:7.2:** Engines (including Synaptic) may propose; Governance
    determines acceptance. The proposal/decision split governs any acceptance
    policy.
11. **F:12 Tier-1:** Relationships must persist. Per-relationship persistence
    strategy remains open (bounded A.6).
12. **F3-D10 (provisionally accepted):** Fabric-wide correlation is the
    preferred architectural direction.
13. **F:1.8 / F:1.10 / F:5.8:** Engram-level relationship abstraction reduces
    relationship sprawl, aids explainability, enables perspective-specific
    reasoning and models divergence explicitly.
14. **F3-FC1:** Formal relationship governance models defer to the future GOV
    programme set; this ADR resolves bounded acceptance mechanics only.

## Options Considered

- **Option A — Independent first-class Relationship artefacts (Synaptic
  stewarded).** Relationships are independent, globally addressable fabric
  artefacts with assertion-grade metadata, an independent lifecycle, and
  polymorphic participants. Matches F3-D1/D2/D4/D6/D7; aligns with ADR-0116's
  self-containment ruling (structure is service-mediated, not embedded) and
  the F:1 §10 position that relationships remain first-class regardless of
  storage representation.
- **Option B — Relationships as Assertion-embedded properties.** Connections
  carried inside the Assertions they link. Rejected at ADR-0116 (Alternatives
  Rejected, Option 3) and structurally incompatible with F3-D4: relationship
  evolution would force Assertion mutation.
- **Option C — Relationships as on-demand derived views.** Connections
  computed from content at query time rather than persisted artefacts.
  Rejected: contradicts F:12 Tier-1 (Relationships must persist), F3-D7
  (traversal independent of content), and F3-D4 (relationships possess
  lifecycle state that cannot be recomputed from content alone).
- **Option D — Synaptic as a standalone graph store with independent
  knowledge authority.** The relationship fabric becomes a second knowledge
  repository. Rejected: contradicts the F:3 §3 framing (Synaptic is not a
  knowledge store), F3-D5 (relationship state is not Knowledge), and
  ADR-0115's single-steward decomposition — Lattice remains the sole Knowledge
  steward.
- **Option E — Assertion-only relationships.** Restrict participants to
  Assertion ↔ Assertion. Rejected: contradicts F3-D6, F:5.8 and F:1.8; loses
  the Engram-level abstraction rationale (sprawl reduction, explainability,
  perspective-specific reasoning, divergence modelling).
- **Sub-options on relationship acceptance (open area A.2):**
  - *Confidence-only auto-acceptance* — a relationship becomes accepted when
    its confidence crosses a threshold. Rejected as sole policy: F:3 §5
    establishes that at candidate stage "correlation exists; meaning may
    still be uncertain", and F:7.2's admissibility/acceptance split forbids
    treating a numeric state as an acceptance decision.
  - *Governance approval for every relationship* — no relationship exists
    without an explicit governance act. Rejected: unscalable for the
    correlation volumes F:3 §13 anticipates, and inconsistent with F:3 §10's
    separation of discovery/classification with escalation only where
    classification is insufficient.
  - *Admissibility-gated acceptance with escalation (chosen)* — detailed in
    Determination 8.

## Decision

### Determination 1 — Relationship Definition and First-Class Independence

A **Relationship** is:

```text
An independent, first-class Knowledge Fabric artefact
that represents meaning between two or more
Knowledge Structures.
```

Ratified properties (F:3 §2; F:2.7; F:1 §12; F:2.4):

- A Relationship is a fabric artefact, not a property of any other artefact.
- A Relationship is **not an Assertion**. It is not Knowledge, carries no
  Statement, and possesses no canonical Fact Status (Determination 8).
- A Relationship is **not a derived view**. It persists as an independently
  addressable artefact with its own identity (F:12 Tier-1; F:3 §15).
- A Relationship is stewarded by **Synaptic** (F3-D2). Lattice remains the
  sole steward of Assertions; no relationship act mutates an Assertion
  (Determination 3).
- A Relationship may be *stated within* an Assertion's text; the statement is
  Assertion content, while relationship formation, classification and
  lifecycle arising from that content are Synaptic's responsibility
  (ADR-0116 Determination 6; F3-D3 — content ingestion produces both
  Knowledge Assertions and Relationship Assertions).

This determination refines and gives effect to ADR-0115 Determination 4's
allocation of Relationship Stewardship to Synaptic; it does not redefine any
ADR-0115 term.

### Determination 2 — Polymorphic Participants

Relationships may connect:

```text
Assertion ↔ Assertion

Assertion ↔ Engram

Engram ↔ Engram
```

(F3-D6, accepted). Participants are identified by reference:

- Participants **may** additionally include Relationships themselves and
  future Knowledge Fabric structures (F:3 §4 Synaptic-Derived scope; Addendum
  B Participants: "Assertion, Relationship, Engram or future Knowledge Fabric
  structures"). Relationship-as-participant (e.g. one relationship refining
  or superseding another) is ratified as a valid participation form; its
  vocabulary values are reserved to CAND-0120.
- **Engrams are first-class participants, not containers** (F:5.8; F:3.12).
  Engram-level relationships are motivated by relationship-sprawl reduction,
  explainability, perspective-specific reasoning and explicit divergence
  modelling (F:1.8, F:1.10, F:5.8).
- Engram Conflict is distinct from Assertion Conflict (F:1.9): a contradiction
  between Engrams does not imply an Assertion-level contradiction, and
  resolving it never mutates either.
- Participants are **referenced, never embedded**. A Relationship holds
  references to its participants; Assertions and Engrams hold no embedded
  relationship structure, preserving ADR-0116 Determination 4
  (self-containment) and ADR-0115's service-mediated fabric structure.

### Determination 3 — The Relationship Independence Principle

Assertions may remain unchanged while Relationships evolve.

```text
Relationship lifecycle operations:
    Strengthen · Weaken · Decay · Contradict
    Merge · Split · Be Superseded · Be Archived
```

all operate **on the Relationship only** and never require mutation of the
underlying Assertions or Engrams (F3-D4; F:3 §6; F:2.11).

The Relationship lifecycle is independent of:

- the Assertion lifecycle (Lattice),
- the Engram lifecycle (Synthesis / CAND-0123),
- the Collection lifecycle (CAND-0128).

Assertions are non-perspective-dependent; relationships may be
perspective-dependent (F:2.11) — a relationship's salience, weighting and
context may vary by Perspective (recorded as Perspective Context, Determination
10) without any change to the participant Assertions.

### Determination 4 — Relationship Confidence

**Relationship Confidence** is the Synaptic-owned epistemic state of the
connection itself: how strongly the fabric believes the meaning the
relationship expresses (F:3 §6; F:3 §7; F3-D5).

Relationship Confidence is a distinct confidence class, separated from every
class ratified in ADR-0117 Determinations 7 and 10:

| Confidence Class | Subject | Owner | Record |
|---|---|---|---|
| Canonical Confidence | an Assertion's statement | Lattice | ADR-0117 D7 |
| **Relationship Confidence** | **a connection between structures** | **Synaptic** | **this ADR** |
| Perspective Confidence | a derived evaluation of an Assertion | RegistryHub-stewarded Perspectives | CAND-0122 |
| Understanding Confidence | understanding outputs and Engrams | Synthesis | CAND-0123/0124 |
| Governance Confidence | governance evaluations | Governance Framework | CAND-0126 |

Boundaries held immovable from ADR-0117:

- Relationship Confidence **never alters Fact Status directly**. It may
  contribute evidence toward a Fact Status review outcome (ADR-0117 D4), and
  challenge thresholds may weigh it (F:7 §10), but the two scales remain
  separate.
- Relationship Confidence is **relationship state, not Knowledge** (F3-D5).
  It lives in Synaptic's stewardship domain and is not a Knowledge Artefact.
- Confidence evolution follows the promotion principle (F:3 §8): **Synaptic
  evolves confidence; Lattice stores resulting knowledge** (Determination 9).

### Determination 5 — Relationship Strength

**Relationship Strength** represents the importance, weight or significance of
the connection within the fabric (Addendum B Strength; F:3 §7).

- Strength and Confidence are **intentionally separate** (Addendum B):
  - *Confidence* is epistemic — how strongly the connection is believed.
  - *Strength* is structural — how load-bearing the connection is in
    traversal, correlation and knowledge organisation.
- The separation permits all four states: high-confidence/low-strength
  connections (believed but not structurally significant) and
  low-confidence/high-strength connections (structurally prominent but
  epistemically weak, e.g. a hub relationship under active challenge) are
  both valid.
- Strength is Synaptic-owned relationship state (F3-D5). It interacts with
  confidence and decay (Determination 7) but has no effect on Fact Status,
  which concerns Assertions only.
- Strength semantics at value-grade (scales, normalisation, computation) are
  authored-semantics and are refinable by successor ADRs without amendment
  here.

### Determination 6 — The Contradiction Model

**Contradiction differs from uncertainty** (F:3 §11):

- *Uncertainty*: two candidate positions may coexist; neither is necessarily
  contradictory.
- *Contradiction*: two **Accepted** Assertions cannot simultaneously be true
  within the same context (F:3 §11; F:1.9 bounds the Engram-level analogue).

The ratified model:

- **Synaptic models contradiction; Synaptic does not necessarily resolve it**
  (F:3 §11). Contradiction is first-class relationship state, recorded
  explicitly (Addendum B Contradictions: "explicit contradictory
  relationships").
- Contradiction is **represented as relationships** with epistemic types. The
  candidate epistemic set from F:10.7 — Contradicts, Challenges, Supports,
  Corroborates, Supersedes, Refines — and the core set's `contradicts`,
  `supports` (F:3 §9) are recognised as the contradiction-adjacent
  vocabulary; **the vocabulary values themselves are reserved to CAND-0120**.
  This ADR ratifies the representation mechanism (contradiction as typed
  relationship state), not the type list.
- **Contradiction is evidence for review, never direct demotion** (ADR-0117
  Determination 4 and its immovable ruling). Relationship-side conflict may
  constitute evidence input to a Fact Status review; forming, classifying or
  resolving relationship contradiction never directly demotes an Assertion.
- **Two challenge surfaces remain distinct** (CAND-0118 readiness Output 6,
  Challenge Interaction Rules):
  - challenges *against relationships* follow governance challenge rules
    (F:7.3) and are Synaptic-facing;
  - challenges *against Assertions* route through ADR-0117 Determination 4.
  A relationship-level contradiction never masquerades as an Assertion-level
  challenge, and vice versa.
- Uncertainty does **not** create contradiction relationships. Modelling
  uncertainty remains confidence's role (Determination 4); contradiction
  requires the accepted-position conflict condition above.

### Determination 7 — Relationship Decay

**Relationship Decay** is the weakening of a relationship's currency,
strength or relevance over time or through disuse (F:3 §6).

- Decay is a **Relationship concern**. Decay is **not a Fact Status concern**:
  Fact Status has no decay path (ADR-0117 — statuses change only through
  governed evolution), and relationship decay never demotes, weakens or
  otherwise affects an Assertion's status.
- Decay is Synaptic-owned. It interacts with Relationship Confidence and
  Strength (both may reduce under decay) and with the lifecycle
  (Determination 8: decay feeds re-evaluation and retirement).
- Decay is reversible: renewed evidence, traversal relevance or corroboration
  may strengthen a decayed relationship (F:3 §6 Strengthen/Weaken).
- Decay policy (rates, triggers, thresholds) is operational and is reserved to
  successor operational ADRs; this ADR ratifies decay as an architectural
  lifecycle operation with Synaptic ownership.

### Determination 8 — Lifecycle, Acceptance and Relationship Acceptance State

#### Lifecycle stages

Relationships pass through ratified lifecycle stages (F:3 §6; Addendum B
Lifecycle):

```text
Proposed (Candidate)
    → Accepted (Active)
        → Evolving (Strengthen / Weaken / Re-Evaluation)
            → Decay
                → Retirement (Superseded / Archived / Expired)
```

with lifecycle events Merge, Split and Supersede operating at any active
stage (F:3 §6). Merge, split and supersede are relationship-lineage events
whose lineage is expressed through the supersession model (Determination 9).

#### The candidate-to-accepted policy (resolves A.2)

Relationships do not necessarily become accepted immediately (F:3 §5): a
relationship may initially exist as a **Relationship Candidate** in which
"correlation exists; meaning may still be uncertain". The ratified policy
applies the corpus-wide proposal/acceptance split (F:7 §8; F:7.2):

```text
Synaptic discovers and classifies (F3-D9).
Synaptic proposes candidates.
Governance determines acceptance.
Synaptic records and stewards the result.
```

Specifically:

- **Admissibility is Synaptic's determination.** Synaptic assesses evidence,
  confidence, provenance and classification sufficiency to decide whether a
  candidate is admissible for acceptance consideration.
- **Acceptance policy is governance's determination.** Governance owns the
  rules by which admissible candidates become accepted relationships; formal
  governance models defer to the GOV programme set (F3-FC1), which consumes
  this ADR's acceptance-state concept by reference.
- **Human escalation** occurs where automatic classification is insufficient
  (F:3 §10): a Relationship Candidate may be escalated for human review.
- **Confidence alone does not cause acceptance**; neither does evidence alone
  (A.2 open questions — resolved: both are admissibility inputs, never
  acceptance decisions).
- **Different Collections may apply different acceptance rules** to the one
  relationship's standing, consistent with the ADR-0117 Determination 5
  pattern: the relationship has a single canonical acceptance state; rules
  are domain-scoped; contextual acceptance evaluations are derived
  interpretations, never reassignments. Collection-level acceptance-rule
  ownership is reserved to CAND-0128.

#### Relationship Acceptance State (resolves A.1)

Relationships do **not** possess canonical Fact Status. The Addendum B field
labelled "Fact Status" is hereby ratified as the **Relationship Acceptance
State**: the epistemic standing of the relationship itself within Synaptic's
stewardship.

```text
Relationship Acceptance State — candidate ladder:
    Proposed
    Supposed
    Accepted
    Evidenced
    Authorised
    Incontrovertible
```

(Candidate values per Addendum B "Fact Status — Relationship acceptance
state"; adopted at authored-semantics grade, refinable by CAND-0126 without
amendment here.)

The boundary is explicit:

| Property | Fact Status (ADR-0117) | Relationship Acceptance State |
|---|---|---|
| Subject | an Assertion's statement | a connection's standing |
| Owner | Lattice | Synaptic (under governance rules) |
| Ladder identity | the ratified Fact Status ladder | a distinct relationship ladder |
| Scope | global, singular, canonical | per-relationship, Synaptic stewarded |
| Mutation | governed evolution only (ADR-0117 D4) | governed acceptance evolution |

The lexical alignment of ladder rungs is deliberate: where the epistemic
discipline is analogous (e.g. Authorised, Incontrovertible), the same
*discipline* applies — graduated assignment authority, evidence expectations,
governance acceptance for the top rungs, and the challenge model (challenge
creates review; challenge never automatically changes state). Where the
discipline differs, the relationship ladder follows its own semantics: the
base rung for relationships is **Proposed** (the candidate state, F:3 §5),
which has no Fact Status analogue because Assertions are never "proposed" —
they are created as Knowledge.

Answering A.1's open questions directly:

- *Can Relationships possess Fact Status?* **No.** Fact Status is Assertion
  semantics (ADR-0117); relationships carry Relationship Acceptance State.
- *Can Relationships be Ratified?* **Yes** — as a classification status
  (Addendum B Classification: Automatic / Human Reviewed / Governed /
  Ratified) and as acceptance-state rungs (Authorised, Incontrovertible),
  governed independently of Assertions.
- *Can Relationships be Authorised?* **Yes** — on the relationship ladder,
  under governance acceptance rules.
- *Can Relationships be governed independently of Assertions?* **Yes** —
  governance requirements may differ per relationship type and per
  relationship ladder rung, exactly as the source anticipates ("Alice
  travelling_with Bob" and "Project Atlas depends_on ADR-0114 may represent
  relationships with very different governance requirements", F:3 A.1).
  Per-type governance policy is reserved to CAND-0126 / the GOV set.

#### Relationship metadata (structure ratification)

The relationship information structure is ratified at responsibility grade
(Addendum B Working Model, with Determination 8's field correction):

| Field | Architectural Responsibility | Owner |
|---|---|---|
| **Id** | Global identity; independent addressability | Synaptic |
| **Type** | The relationship's meaning (vocabulary values → CAND-0120) | Synaptic |
| **Participants** | Referenced participant structures (Determination 2) | Synaptic |
| **Relationship Acceptance State** | Standing of the connection (this Determination) | Synaptic |
| **Confidence** | Epistemic state of the connection (Determination 4) | Synaptic |
| **Strength** | Structural significance (Determination 5) | Synaptic |
| **Evidence** | Supporting Assertions, Relationships or Engrams (state, not Knowledge — F3-D5) | Synaptic |
| **Provenance** | Origin class and classification actor (Determination 10) | Synaptic |
| **Authority** | The authority responsible for accepting the relationship (System / Governance / User / External Authority) | Synaptic (recorded); Governance (accepted-by) |
| **Behaviour** | Relationship lifecycle discipline (Static / Governed / Adaptive / Experiential per the working model); distinct from ADR-0117's Assertion behaviour profiles, which govern Assertions | Synaptic |
| **Lifecycle** | Current lifecycle stage (this Determination) | Synaptic |
| **Classification** | Classification status: Automatic / Human Reviewed / Governed / Ratified (F:3 §10) | Synaptic |
| **Perspective Context** | Perspectives that influenced creation or classification (F3-D8 — contributed, never owned) | Synaptic (host); Perspectives contribute |
| **Derived From** | Lineage: Assertions, Relationships or Engrams the relationship derives from (Determination 9) | Synaptic |
| **Contradictions** | Explicit contradictory relationships (Determination 6) | Synaptic |
| **Metadata** | Extension metadata | Synaptic |

No implementation representation is ratified. Field-level storage and
serialisation belong to CAND-0121 and implementation concerns.

### Determination 9 — Derived From, Supersedes and the Promotion Pipeline

This determination resolves the ownership and behaviour of Derived From and
Supersedes routed to CAND-0119 by ADR-0116 Determination 3, and the
promotion pipeline reserved by ADR-0116 Determination 7.

#### The promotion pipeline

```text
Synaptic evolves confidence.
Lattice stores resulting knowledge.
```

(F:3 §8, ADR-0116 Determination 7). The ratified pipeline:

1. Relationship state evolves in Synaptic (confidence, evidence, corroboration
   — Determinations 4–5).
2. Where the evolution of relationship state justifies the creation of a new
   Assertion (F:3 §7), the derived Assertion is created as a **Lattice**
   artefact — an Assertion like any other, never a special class.
3. The promotion enters through the Assertion's **Derived From** field
   (ADR-0116 Determination 3), which records the lineage (Assertions,
   Relationships, Engrams) from which the derived Assertion arose.
4. Promoted derived knowledge admits at **Supposed** Fact Status, regardless
   of the confidence that produced the promotion — confidence does not
   pre-assign status (CAND-0118 readiness Output 6, Derived From entry).
   Promotion to higher rungs follows ADR-0117's normal evolution discipline.
5. The relationship evidence remains a Synaptic concern; the newly created
   Assertion becomes a Lattice concern (F:3 §8). The pipeline therefore
   crosses the stewardship boundary exactly once, through Derived From.

#### Relationship-side lineage

- A Relationship's own **Derived From** field (Addendum B) records lineage for
  the relationship itself: the Assertions, Relationships or Engrams from
  which the connection was derived (content-derived, understanding-derived or
  synaptic-derived origins, F:3 §4).
- Where lineage between knowledge structures is modelled as **traversable
  fabric structure**, it is a Relationship (ADR-0116 Determination 5 boundary
  ruling). Supersession, refinement and derivation *as connective meaning*
  are relationships; Derived From and Supersedes as Assertion *fields* remain
  Lattice-owned lineage records. The two representations are complementary:
  fields record lineage on the artefact; relationships express lineage as
  traversable meaning.

#### Supersedes and status-evolution alignment

- **Supersession vocabulary values are reserved to CAND-0120** (core set
  includes `supersedes`, F:3 §9). This ADR ratifies the semantics: a
  supersession relationship records that one structure replaces another,
  preserving the lineage chain.
- Supersession events affecting an Assertion's Fact Status are
  **status-evolution events** and inherit ADR-0117 Determination 4's
  recording discipline: reasons recorded, no rung skipping, status history
  preserved. The supersession vocabulary shall remain aligned with the
  status-evolution event classes (promotion, demotion, challenge, review
  outcome).
- **Status Split alignment** (ADR-0117 Determination 4's "Status Split"
  review outcome): when review splits one Assertion's concern into multiple
  Assertions, the split lineage is expressed through the supersession and
  refinement relationship family — the split Assertions record their
  relationship to the original and to each other as fabric structure.
  CAND-0119 authors this expressiveness; ADR-0117 claims it not.

### Determination 10 — Provenance, Evidence and Fabric Participation

#### Provenance (resolves A.7 at architectural grade)

Relationship provenance is **mandatory metadata** recording:

```text
Origin class:
    Content Derived · Understanding Derived · Synaptic Derived · User Created

Classification actor:
    Human Classified · AI Classified
```

(Addendum B Provenance; F:3 §4). Provenance is the load-bearing discipline
for relationship authority and admissibility: acceptance consideration
consumes provenance (Determination 8), and promotion-pipeline traceability
consumes it (Determination 9). Record structure and serialisation are
successor concerns.

#### Evidence

Relationship Evidence comprises the supporting Assertions, Relationships or
Engrams for the connection (Addendum B Evidence). Evidence is relationship
state, not Knowledge (F3-D5). This complements, and does not contradict,
ADR-0116's "Evidence is Knowledge" ruling: an Assertion's own evidence field
records its Knowledge basis (ADR-0116 Determination 5); where evidential
support between structures is modelled as traversable fabric structure, that
structure is a Relationship whose evidence is Synaptic state. The two
evidence notions are therefore nested, not competing:

```text
Assertion Evidence      — the Assertion's recorded Knowledge basis (Lattice)
Relationship Evidence   — the connection's recorded support basis (Synaptic)
```

#### Fabric participation, correlation and persistence

- The relationship fabric is **traversable independently of original
  content** (F3-D7): traversal, correlation and reasoning may operate over
  relationships without resolving participant content.
- Relationships are **fabric-wide**: they may span Collections, Domains and
  Mesh Nodes (F:3 §13).
- **Fabric-wide correlation is the preferred architectural direction**
  (F3-D10, carried at its provisionally-accepted grade). Correlation results
  are Synaptic state, not Knowledge (F3-D5); correlation visibility and
  escalation for consequential acceptance are governance policy, reserved to
  CAND-0126 (bounded resolution of A.5).
- **Relationships must persist** (F:12 Tier-1 — bounded resolution of A.6).
  Per-relationship persistence strategy (materialisation, aggregation,
  caching) is reserved to CAND-0121; Relationship Aggregates remain
  operational optimisation structures that never alter the conceptual model
  (F:3.13, F:3.14).

### Non-Goals

This ADR does not define:

- **Relationship vocabulary values, the layered vocabulary model, vocabulary
  governance or naming authority** — CAND-0120 (F:3 §9; A.3).
- **Fact Status semantics, the Fact Status ladder, status assignment for
  Assertions, challenge workflows for Assertions** — ADR-0117 (immutable
  inputs; refined, never redefined).
- **Storage representation, aggregates, materialisation strategy or
  persistence technology** — CAND-0121 (F:3 Addendum B Relationship
  Aggregates; F3-OQ10).
- **Perspective semantics, Perspective Confidence or interpretation models**
  — CAND-0122 (Perspectives contribute relationship context here; they own
  nothing of the relationship model).
- **Engram structure, Engram lifecycle or Understanding Confidence** —
  CAND-0123, CAND-0124 (Engram participation is ratified here as
  participants; Engram internals are not).
- **Governance policy models, RBAC, governance workflows or per-relationship
  governance policy** — CAND-0126 / the GOV programme set (F3-FC1); this ADR
  ratifies the acceptance-state concept and the proposal/acceptance split
  only.
- **Collection membership, visibility or collection acceptance rules** —
  CAND-0128.
- **Discovery behaviour or discovery provider architecture** — CAND-0130
  (discovery/classification separation is ratified here; discovery mechanics
  are not).
- **Mesh contradiction resolution, re-evaluation placement or exchange
  behaviour** — CAND-0137 and the exchange ADR family.
- **Implementation design** — data structures, serialisation, storage
  engines, query mechanisms, scaling.

## Consequences

**Benefits**

- The Knowledge Fabric is now fully defined at the conceptual grade:
  Assertions (ADR-0116) and Relationships (this ADR) together compose the
  fabric (F:1 §12), with a ratified steward for each.
- Every Wave 2–4 dependent (CAND-0120/0121/0123/0128/0130/0137) may author
  against a ratified relationship model instead of an open working document.
- The Derived From / Supersedes handoffs from ADR-0116 close: lineage fields
  have ratified semantics, the promotion pipeline has a ratified entry path
  and admission status, and the "Status Split" review outcome has a ratified
  lineage representation.
- The Addendum B "Fact Status" owner conflict is resolved without touching
  ADR-0117: relationships carry Relationship Acceptance State, a distinct
  ladder with a distinct owner and subject.
- The independence principle gives the fabric its central flexibility:
  meaning evolves without mutating knowledge, preserving canonicality
  (ADR-0116) and status integrity (ADR-0117) simultaneously.

**Costs and trade-offs**

- Service-mediated structure is a permanent indirection: no consumer obtains
  an Assertion's relationships without Synaptic mediation (the ADR-0116
  trade-off now extends fully to the relationship side).
- Two ladders with lexically aligned rungs (Fact Status, Relationship
  Acceptance State) impose a permanent terminology-discipline burden on
  authors and implementers; drift between them is the most likely future
  defect.
- Candidate-state relationships mean the fabric must reason over uncertain
  connections: consumers encounter Proposed/Supposed relationships and must
  handle them (filtering, weighting, display) rather than receiving only
  accepted structure.
- Contradiction-as-state means the fabric deliberately retains unresolved
  conflict rather than converging on a single view — a cost paid for
  explainability and perspective fidelity (F:3 §11).

**Risks**

- **Ladder conflation** — implementations treating Relationship Acceptance
  State as Fact Status would violate ADR-0117's canonical scope. Mitigation:
  the Determination 8 boundary table; successor ADRs cite the table by
  reference.
- **Confidence leakage** — relationship confidence (or strength) influencing
  Fact Status directly. Mitigation: ADR-0117's immovable ruling, restated in
  Determinations 4 and 6.
- **Promotion-pipeline abuse** — promoted Assertions entering above Supposed
  on the strength of relationship confidence. Mitigation: Determination 9's
  admission rule (confidence does not pre-assign status).
- **Vocabulary divergence** — ad-hoc relationship types outside CAND-0120's
  layered model. Mitigation: type values reserved to CAND-0120; this ADR
  ratifies mechanism only.
- **Governance vacuum** — acceptance policy is governance-owned but the GOV
  set is future work; interim acceptance operates on the F:7 §8 / F:7.2
  split at concept grade. Mitigation: bounded resolution recorded here;
  CAND-0126 consumes the concept by reference.

## Risks

The significant risks are enumerated in the preceding section with
mitigations. Residual architectural risks after mitigation:

- The relationship ladder's authored-semantics grade (rung definitions beyond
  Proposed/Accepted are commissioned-ratified working values) may require
  refinement by CAND-0126; this is recorded as expected refinement, not a
  defect.
- Fabric-wide correlation is carried at F3-D10's provisionally-accepted
  grade; a future programme may revise the direction without invalidating
  this ADR's per-relationship model.

## Alternatives Rejected

- **Option B — Assertion-embedded relationships.** Coupled lifecycles
  ADR-0116 already rejected; would force Assertion mutation on every
  relationship evolution, violating F3-D4 and the canonicality principle
  (one Assertion, many interpretations — a mutated assertion cannot serve
  as the stable canonical unit under evolving meaning).
- **Option C — On-demand derived views.** Relationships would have no
  persistent identity, no lifecycle state, and no traversability independent
  of content (F3-D7) — contradicting F:12 Tier-1 and reducing the
  relationship fabric to a query-time computation. Contradiction modelling
  (first-class state, Determination 6) is impossible without persistence.
- **Option D — Synaptic as a standalone graph store.** Would create a second
  knowledge authority, breaking ADR-0115's single-steward decomposition and
  F3-D5's state-not-Knowledge ruling; the "Synaptic is not a graph database"
  framing (F:3 §3) encodes exactly this rejection.
- **Option E — Assertion-only participants.** Would forfeit the Engram-level
  abstraction rationale (F:1.8, F:1.10, F:5.8): sprawl reduction,
  explainability, perspective-specific reasoning and divergence modelling all
  depend on Engram-level and above-Assertion relationships.
- **Confidence-only auto-acceptance (A.2).** Treats a numeric epistemic state
  as an acceptance decision, collapsing the admissibility/acceptance split
  (F:7.2) and ignoring F:3 §5's warning that candidate-stage meaning may be
  uncertain regardless of correlation strength.
- **Governance approval for every relationship (A.2).** Unscalable against
  F:3 §13's fabric-wide correlation direction and unnecessary under F:3 §10's
  escalation-only-where-insufficient discipline.
- **Ratifying the Addendum B "Fact Status" field verbatim.** Would either
  redefine ADR-0117's ratified Fact Status scope (Assertions, Lattice,
  global/singular/canonical) or strand relationship standing without an
  owner. Resolved instead as Relationship Acceptance State (Determination 8),
  faithful to the source's own annotation ("Relationship acceptance state").

## Follow-On Considerations

- **CAND-0120 (Layered Relationship Vocabulary)** authors immediately against
  this ADR: it owns the type values (core, extended, emergent), the epistemic
  set (Contradicts, Challenges, Supports, Corroborates, Supersedes, Refines),
  vocabulary governance (A.3) and the supersession vocabulary values, aligned
  with the status-evolution event classes per Determination 9.
- **CAND-0121 (Relationship Storage Representation and Aggregates)** owns
  persistence materialisation (F3-OQ10, F12-OQ2) within the F:12 Tier-1
  persist requirement (Determination 10).
- **CAND-0123 (Engram Model)** authors Engram internals against this ADR's
  participant model (Determination 2) and ADR-0117's confidence classes; it
  must not redefine relationship behaviour.
- **CAND-0126 (Governance Stewardship Model)** consumes the Relationship
  Acceptance State concept and the proposal/acceptance split by reference and
  owns per-relationship governance policy; refinements to the relationship
  ladder's rung semantics route there without amendment to this ADR.
- **Relationship Behaviour class alignment.** The Behaviour field's
  relationship lifecycle disciplines (Static / Governed / Adaptive /
  Experiential, Addendum B) are distinct from ADR-0117's ratified Assertion
  behaviour profiles (Deterministic / Governed / Experiential / Adaptive).
  Alignment or reconciliation of the two behaviour-class families is owned by
  CAND-0126 (governance of lifecycle disciplines); neither family redefines
  the other.
- **CAND-0128 (Collection Model)** owns collection-level acceptance rules and
  visibility over the single canonical acceptance state (Determination 8).
- **CAND-0130 (Discovery Model)** consumes the discovery/classification
  separation (F3-D9) and the promotion pipeline's Discovery-facing inputs.
- **CAND-0137 (Mesh Re-Evaluation and Contradiction Model)** authors mesh
  contradiction resolution against Determination 6's model and challenge
  surfaces.
- **CAND-0130 / future reasoning ADRs** own reasoning-over-relationships
  promotion (A.9's open remainder beyond the pipeline resolved in
  Determination 9).
- **Future GOV programme set (F3-FC1)** owns the formal relationship
  governance framework (A.1's open remainder beyond the bounded resolutions
  here).
