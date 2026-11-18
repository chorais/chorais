ADR-0122
Engram Model

Status: Ratified
 Date: 2026-11-11
 Category: Knowledge Fabric Architecture — Engram Model
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model)
 Blocks: None (authorises CAND-0124, CAND-0126, CAND-0130, CAND-0137; concept-grade consumption by CAND-0143 and CAND-0144)
 Source Candidate: .fugue/work/adr-candidates/CAND-0123-engram-model.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-11)
 Numbering: Promoted as ADR-0122 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0122 Authority Disposition (ECOS-F Architecture Authority, 2026-11-11) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0122; authority findings A-01…A-12 satisfied with no ratification-blocking, promotion-impacting or dependency-impacting findings; F5-OQ2 recorded Resolved, F5-OQ1 routed to CAND-0124 and F5-OQ3/OQ4/OQ5 routed to CAND-0126; numbering policy reaffirmed (CAND-0123 → ADR-0122 accepted and intentional)
    - `.fugue/work/adr-candidates/CAND-0123-engram-model-quality-review.md` (quality assessment: 49/50 PASS; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical/Major findings; Minor finding F-1 (Materialised terminology overlap) remediated during authoring before review close; Observations O-1…O-3 recorded)
    - `.fugue/work/adr-candidates/CAND-0123-engram-model-readiness-determination.md` (readiness determination: Category C — Ready For Ratification; all determination questions D-01…D-12 satisfied; disposition recommendation Recommend Ratification; promotion target ADR-0122 confirmed; successor guidance recorded for CAND-0124 and CAND-0126)
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root; refined, not redefined — stewardship separation and fabric vocabulary consumed; the Engram is placed as an Understanding-layer artefact, never a Knowledge artefact)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified; refined, not redefined — One Assertion, Many Interpretations preserved by construction; engrams reference rather than hold; no engram pathway can acquire or alter Fact Status)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified; refined, not redefined — Fact Status ownership preserved; the source Engram trust-field list corrected from "Fact Status" to Engram Acceptance State following the ADR-0118 Addendum-B correction precedent)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified; refined, not redefined — Engrams consumed as first-class relationship participants (Assertion ↔ Engram, Engram ↔ Engram) without reopening relationship semantics; engram-level relationship abstraction remains a Synaptic concern; challenge separation preserves the independence principle by construction)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified; refined, not redefined — registry-owns-meaning preserved; relationship-type vocabulary expressed by or over Engrams resolves through the registry; no competing semantics)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified; refined, not redefined — canonical records remain authoritative under all materialisation strategies; the Materialisation classification is non-authoritative; engrams never become replacement stores; storage technology explicitly declined)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified; refined, not redefined — Engram = What Is Understood supplied with its ratified model; exactly-one-perspective-when-attributed, may-exist-without, version recording, composition and no-removal obligations fully consumed; F4-OQ4/F4-FC4 deferrals carried forward)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` … `ECOS-F-05-architectural-understanding-review.md` (reviewed extraction package; register confidence grades adopted — settled principles ratified directly, Provisional lifecycle/preservation-mode and data-model positions elevated to responsibility grade with recorded elevation, Open questions explicitly dispositioned)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/engram-model.md` (F:5 primary source — §§1–15 consumed; F5-OQ2 resolved by Determination 4; F5-OQ1 routed to CAND-0124 and F5-OQ3/OQ4/OQ5 routed to CAND-0126; F5-FC1…FC8 remain recorded future concerns with no owner and no successor assumptions)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/perspective-model.md` (§F:4.13 Engram Data Model consumed at candidate grade with recorded elevation to responsibility grade, including the Evolved-From/Merged-From lineage correction; Finding F:4.13 adopted)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/understanding-model.md` (F:6 — determinism as a property of the Understanding Event recorded on the Engram; replay inputs and outcome classes consumed; partial lineage valid; human participation and attribution consumed)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-ontology.md` (F:1.8–F:1.11 — engram divergence and cognitive dissonance (Engram Conflict ≠ Assertion Conflict); relationships across abstraction levels; Engrams as first-class Understanding Artefacts)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2 stewardship split)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/synaptic-model.md` (Synaptic relationship stewardship boundaries consumed by the understanding layer)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (distribution context for engram persistence and synchronisation)
    - ECOS-F ADR Authoring Commission — CAND-0123 Engram Model (architect direction, 2026-11-11) — authorising commission; ten required outcomes, immutable constraints from ADR-0116…ADR-0121, explicit Non-Goals and AC-01…AC-10
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0123 is promoted as ADR-0122,
accepting the continuing candidate/corpus offset. The optional-track
candidate CAND-0116 (Declaration, Storage and Execution Independence — not
yet drafted) retains no reserved corpus identifier and shall receive the
next available corpus identifier at the time of its ratification.

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-11 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion
Status: AUTHORISED as ADR-0122; Effective Date: 2026-11-11). Promoted from
`.fugue/work/adr-candidates/CAND-0123-engram-model.md` per the promotion
authorisation. The single Minor quality-review finding (F-1, Materialised
terminology overlap) was remediated during authoring before review close;
no promotion-time editorial applications of architectural substance were
outstanding.

This ADR refines ADR-0116, ADR-0118, ADR-0120 and ADR-0121 and must not
redefine assertion canonicality, Fact Status ownership, relationship
semantics, vocabulary semantics or the storage contract. Successor ADRs
(CAND-0124, CAND-0126, CAND-0130, CAND-0137, and concept-grade CAND-0143
and CAND-0144) refine this ADR's Engram model and must not redefine
Engram identity, the knowledge boundary, the perspective-participation
rules, the version-recording obligations or the challenge-separation
discipline without an explicit amendment to this record. F5-OQ1 is routed
to CAND-0124; F5-OQ3, F5-OQ4 and F5-OQ5 are routed to CAND-0126; no
successor may assume their resolution. F5-FC1…FC8 and the ADR-0121
deferrals (F4-OQ4 Paradigm, F4-FC4 Chord) remain deliberately deferred.

## Context

The fabric foundation and interpretation layer are ratified:

```text
ADR-0118   Relationship Model              — what Relationships are
ADR-0119   Relationship Vocabulary         — what Relationships mean
ADR-0120   Relationship Storage            — how Relationships are represented
ADR-0121   Perspective and Lens Registry   — why and how Understanding occurs
```

ADR-0121 ratifies the interpretation identity on which this ADR is built:

```text
Assertion    =   What Is Known
Engram       =   What Is Understood
Lens         =   How Understanding Occurs
Perspective  =   Why Understanding Occurs
```

It also names its successor obligation: the Shared Understanding
repeatedly references Engrams as first-class interpretation artefacts,
but no authoritative architectural model of the Engram exists. This ADR
supplies that model.

The primary source material is consistent on the core nature:

- **Persistent understanding trace (F:5.1, F:4.13, F:1.9).** An Engram
  records the outcome of an Understanding Event performed over
  Assertions, Relationships and existing Engrams. It is the persistent
  record of understanding derived from Knowledge — not Knowledge itself.
- **Divergence is expected (F:1.9).** Multiple Engrams may coexist over
  the same assertions while reaching different conclusions, priorities
  or interpretations. Engram Conflict is not Assertion Conflict: the
  underlying assertions may remain entirely valid while the
  interpretation, significance or weighting differs.
- **Knowledge remains authoritative (F:5.5, F:4.13).** Engrams reference
  rather than copy; Assertions remain authoritative within Lattice; an
  Engram must not become an independent source of truth.

What the source leaves unresolved is exactly what this ADR must decide:
the responsibility-grade structure of an Engram, its lifecycle and
preservation semantics, its governance position, and the disposition of
five open questions (F5-OQ1…OQ5).

## Problem Statement

The Knowledge Fabric currently possesses ratified models for knowledge
(Assertions, Fact Status), meaning (Relationships, Vocabulary) and
interpretation mechanics (Perspectives, Lenses), but no ratified answer
to:

```text
What is an Engram?

How does an Engram differ from Knowledge?

How is an Engram structured?

When does an Engram exist, evolve and retire?

Who governs Engrams?

What must an Engram record so that
historical understanding can be reproduced?

Where do Engram concerns end and
Knowledge, Relationship, Vocabulary,
Governance and Understanding concerns begin?
```

Until these are answered, CAND-0124 (Understanding Model) cannot define
its primary output artefact, CAND-0126 cannot define engram governance,
and CAND-0130/CAND-0137 cannot reason about understanding-bearing
artefacts.

## Decision Drivers

```text
DD-1   Engrams must be first-class, independently
       addressable artefacts (F:1.11, F:5.8)

DD-2   Assertions remain canonical knowledge;
       Engrams must never acquire Fact Status
       (ADR-0116, ADR-0117)

DD-3   Relationships remain independent artefacts;
       Engrams reference, never own (ADR-0118)

DD-4   Registry owns meaning; Engrams must not
       create competing semantics (ADR-0119)

DD-5   Canonical records remain authoritative;
       Engrams never become replacement stores
       (ADR-0120)

DD-6   Engram = What Is Understood; exactly-one-perspective
       when attributed and version recording are
       mandatory inputs (ADR-0121)

DD-7   Divergence between Engrams over shared
       Assertions is natural, not an error
       condition (F:1.9)

DD-8   Composition and evolution occur through
       Understanding Events, not structural
       aggregation (F:5.2, F:5.7)

DD-9   Governance independence — Engrams are
       governable independently of their source
       Assertions (F:5.11 source §11)

DD-10  Historical reproducibility — understanding
       must be reconstructable where the fabric
       claims it is (ADR-0121, F:5 source §14)

DD-11  Register confidence grades: definition,
       referential integrity, governance independence,
       single-perspective boundary, evolution-as-
       understanding-event and challenge separation
       are settled; lifecycle/preservation modes and
       the data model are Provisional

DD-12  Open questions F5-OQ1…OQ5 must each be
       explicitly dispositioned, not silently resolved
```

## Options Considered

### OC-1 — Engram As Knowledge Artefact

Treat the Engram as a knowledge-bearing artefact carrying Fact Status,
eligible for the same acceptance ladder as Assertions.

Rejected: violates DD-2 and ADR-0116/0117. Interpretation cannot assign,
modify or remove Fact Status. See AR-1.

### OC-2 — Engram As Derived View Only

Treat the Engram as a non-addressable derived view or cache entry,
recomputable at will, with no identity, lineage or governance position of
its own.

Rejected: contradicts F:1.11 and F:5.8 (engrams participate in
relationship formation, discovery, correlation, navigation and
governance as first-class artefacts) and DD-1. Non-authoritative
materialised forms are already accommodated by ADR-0120's aggregate
principle; the Engram is more than that — it carries provenance,
attribution, perspective identity and version recording that derived
views do not.

### OC-3 — Engram As Copy-Holding Store

Allow Engrams to hold copies of Assertions and Relationships in situ,
so that an Engram is self-contained.

Rejected: contradicts F:5.5 (references-not-copies), DD-3 and DD-5.
Copies create competing stores and hidden coupling between
understanding and knowledge evolution. The lookup-efficiency penalty of
pure referencing acknowledged by the source is an implementation
concern, addressable by non-authoritative cached forms under the ADR-0120
materialisation discipline, not by redefining what an Engram holds.

### OC-4 — Engram As Relationship Subtype

Model Engrams as a special class of Relationship.

Rejected: collapses two independently ratified artefact classes.
Relationships connect participants (ADR-0118); Engrams are themselves
valid relationship participants (Assertion ↔ Engram, Engram ↔ Engram).
A participant cannot be a kind of the relation that connects it.

### OC-5 — Minimal Engram

Define only identity and a knowledge reference set, deferring
provenance, attribution, trust metadata, preservation modes and version
recording to later ADRs.

Rejected: starves DD-6 and DD-10. Without version recording and
provenance at the model level, CAND-0124 cannot satisfy ADR-0121's
reproducibility obligations and historical understanding becomes
unreconstructable — a boundary failure, not a deferral.

### OC-6 — Responsibility-Grade Engram Model (Selected)

Define the Engram as a first-class Understanding artefact with a
responsibility-grade structure (identity, perspective participation,
referenced source knowledge, understanding-event record, provenance,
attribution, trust metadata, preservation modes, validity, lineage),
lifecycle and evolution through Understanding Events, governance
independence, and explicit historical-reproducibility requirements —
with policy concerns routed to CAND-0126 and execution concerns routed
to CAND-0124.

Selected: satisfies DD-1 through DD-12; consumes every ratified
obligation; leaves execution, governance workflow, discovery and
persistence mechanics to their owners.

## Decision

The authority-grade decisions of this ADR are recorded as ten
determinations.

### Determination 1 — Engram Identity

An Engram is:

```text
Engram
=
Persistent
Understanding
Trace
```

It records the outcome of an Understanding Event performed over one or
more of:

```text
Assertions
Relationships
Existing Engrams
```

Classification:

```text
An Engram is:
    an Understanding artefact
    a first-class, independently
    addressable Fabric artefact
    a valid relationship participant
    governable in its own right

An Engram is not:
    Knowledge
    an Assertion
    a Relationship
    a Lens or a Perspective
    a derived view
    a replacement store for Knowledge
```

This realises the ratified interpretation identity:

```text
Assertion    =   What Is Known
Engram       =   What Is Understood
```

Engrams may function as understanding trace, artefact, rollup, cache,
input or output depending on configuration; these are behavioural roles
of the same artefact class, not separate types.

Grade: **Settled** (register: definition; F:5.1, F:4.13, F:1.11).

### Determination 2 — Knowledge Boundary

The boundary between Engrams and Knowledge is referential:

```text
Engrams reference.
Lattice owns.
```

Rules:

```text
An Engram references Assertions,
Relationships and existing Engrams.
It does not copy them in situ
as authoritative content.

Assertions remain authoritative
within Lattice.

Every reference is traceable.
An Engram must not rest on
untraceable or locally invented
"assertions".

One Assertion, Many Interpretations
remains valid: multiple Engrams may
reference the same assertion set
while reaching different
understandings.

Engram Conflict is not
Assertion Conflict.

Engrams never become replacement
stores for Assertions or
Relationships (ADR-0120).
```

Divergence between Engrams sharing source knowledge is a natural and
expected characteristic of the fabric — including agreement, overlap,
support, reinforcement, competition, divergence and contradiction — and
never requires modification of the underlying Assertions (F:1.9).

Grade: **Settled** (register: referential integrity; F:5.5, F:1.9).

### Determination 3 — Perspective Participation

Engrams consume ADR-0121 interpretation obligations:

```text
Exactly-One-Perspective Rule:

An Engram that carries perspective
attribution belongs to exactly one
Perspective.

May-Exist-Without Rule:

An Engram may exist without a
Perspective. "None" is a valid
attribution state, supporting
reference collections, accepted
knowledge groups and shared
understanding structures that
require no viewpoint.
```

These are consistent readings of one rule: attribution, when present,
is singular; absence of attribution is explicitly valid.

Perspective Contributors record the Perspectives which contributed to
the Understanding Event:

```text
Perspective Contributors
=
Provenance

not

Ownership
```

Contributors never redefine the owning Perspective and never transfer
stewardship of the Engram.

**F5-OQ1 disposition (composite perspective identity).** The question of
how composite understandings attribute identity when several
Perspectives contribute remains Open in the source. This ADR settles the
Engram-side record — an Engram records its owning Perspective Identity
(or none) and its Perspective Contributors as separate fields — and
routes the semantics of composite attribution at creation time to
CAND-0124 (Understanding Model), which owns Understanding Event
execution. No composite-identity semantics are ratified here, and no
successor may assume an inheritance-like resolution (ADR-0121 closes
structural perspective inheritance).

Grade: **Settled** for the Engram-side rules; **routed** for composite
attribution semantics (F5-OQ1 → CAND-0124).

### Determination 4 — Version Recording

Engrams consume ADR-0121's version-recording obligations. To support
replay, audit and historical understanding reconstruction, an Engram
records:

```text
Lens Version Recording

the Lens Chain applied during the
Understanding Event, with the
version of each Lens in the chain
and its ordering (F:5.10)

Perspective Version Recording

the version of the owning
Perspective (or explicit "none")

Understanding Event Record

the Understanding Event itself —
strategy, flow type, reasoning goal,
determinism profile, provider and
model versions where applicable
(F:6 source §12–13)
```

**F5-OQ2 disposition (lens provenance persistence).** Resolved. Lens
provenance capture admits three states:

```text
Full

the complete lens chain and versions
are recorded

Partial

a recorded subset, with the gap
explicitly marked

Unavailable

no lens provenance survives;
the gap is explicitly marked
```

The requirement is tied to reconstructability class (Determination 5 and
Determination 8):

```text
An Engram claiming reconstructability
must record Full lens provenance.

Partial provenance is permitted only
where the Engram does not claim
full historical reconstruction.

Unavailable provenance is permitted
but must be explicit, never silent.
```

This aligns with ADR-0121's historical-reproducibility requirement and
with the source principle that partial lineage is valid but should be
preserved where practical.

Grade: **Settled** (obligations mandatory per ADR-0121; F5-OQ2 resolved
by this determination).

### Determination 5 — Engram Structure

The Engram carries the following representation responsibilities. This
is a responsibility-grade model: it defines what an Engram must be able
to account for, not storage technology (ADR-0120 owns representation;
CAND-0143/CAND-0144 own persistence mechanics concept-grade).

```text
Identity                  unique identifier and
                          human-readable name

Version                   the Engram's own version;
                          Engrams evolve independently
                          of source Knowledge

Perspective Identity      owning Perspective, or "none"

Perspective Contributors  contributing Perspectives,
                          provenance only

Source Knowledge          references to Assertions,
                          Relationships and referenced
                          Engrams used during the
                          Understanding Event

Understanding Event       the record of how the
                          understanding occurred

Provenance                origin class (for example:
                          AI Generated, Human Curated,
                          Imported, Hybrid Generated,
                          Understanding Derived)

Attribution               responsible actors: Created By,
                          Updated By, Curated By,
                          Approved By, Authorised By;
                          every Engram should be
                          attributable

Trust Metadata            the Engram's own trust state,
                          independent of the trust of
                          its source Assertions

Preservation Mode         mutability behaviour
                          (Determination 6)

Materialisation           persistence behaviour
                          (transient / materialised /
                          snapshot), non-authoritative
                          forms per ADR-0120

Reconstructability        rebuildable / partially
                          rebuildable / non-rebuildable

Validity                  current validity state
                          (Determination 6)

Lineage                   evolution history:
                          Derived From, Evolved From,
                          Expanded From, Reconstructed From

Generated At              creation timestamp

Metadata                  extension point
```

**Source correction (load-bearing).** The source trust-metadata candidate
field list includes "Fact Status". That field cannot exist on an Engram:

```text
Fact Status belongs to knowledge (ADR-0117).
Interpretation cannot assign, modify
or remove Fact Status (commission constraint).
```

Consistent with the ADR-0118 precedent correcting the Addendum-B
"Fact Status" field to Relationship Acceptance State, this ADR corrects
the Engram trust field list to:

```text
Engram Trust Metadata:
    Engram Confidence
    Engram Acceptance State
    Authority
    Approval State
```

`Engram Acceptance State` records the Engram's own standing under
governance. It is distinct from Fact Status (knowledge standing), from
Relationship Acceptance State (relationship standing) and from
Confidence (which it may inform through governance review, never
directly).

Grade: **Provisional elevated** — the register marks the data model
Provisional; it is elevated to responsibility grade here with the
elevation recorded, consistent with the ADR-0118 Addendum-B precedent.
Storage representation of these responsibilities remains owned by
ADR-0120's successor path (CAND-0143/CAND-0144 concept-grade).

### Determination 6 — Lifecycle and Evolution

Engrams are created by Understanding Events. Their evolution follows the
same rule:

```text
Engram evolution
=
an Understanding Event

not

structural aggregation
```

Composition of Engrams produces a single resulting Engram through an
Understanding Event (F:5.7) — there is no combinatorial explosion of
merged artefacts, and `Merged From` is intentionally replaced by
`Evolved From` in the lineage model because composition is an act of
understanding, not a structural merge.

Candidate lifecycle states ratified at responsibility grade:

```text
Draft
Active
Materialised
Stale
Reconstructed
Archived
```

Validity and staleness states:

```text
Valid
Stale
Review Required
Rebuild Eligible
Affected
```

Challenge discipline, consuming ADR-0121's no-auto-invalidation rule and
F:5.9:

```text
A challenge to Knowledge
does not directly challenge
the Engram.

A challenge to an Engram
never challenges the source
Assertions.

Engram staleness marks
understanding for review
or rebuild.

It never mutates Assertions
or Relationships.
```

This preserves by construction:

```text
Relationships evolve.
Assertions remain unchanged.   (ADR-0118)

Interpretation never assigns,
modifies or removes Fact Status.   (ADR-0116, ADR-0117)
```

Preservation modes are ratified at responsibility grade:

```text
Mutable
Immutable
Historical
Snapshot
Transient
Reconstructable
```

With the governing rule from the source:

```text
History is retained even for
Mutable Engrams.
```

Preservation mode governs how an Engram may evolve; it never governs
whether its references remain traceable (Determination 2 applies
unconditionally).

Terminology note (load-bearing): `Materialised` appears both as a
lifecycle state and within the Materialisation classification. The two
are distinct concerns — the lifecycle state records where an Engram
stands in its evolution; the Materialisation classification records
persistence behaviour and remains non-authoritative per ADR-0120. The
shared name is retained from the source and carries no semantic overlap.

Partitioning and composition boundaries (F:5.12) preserve references:
where an Engram is partitioned under a parent or umbrella structure, the
original references remain preserved; composition always yields engrams,
never assertion rearrangements.

**F5-OQ3 disposition (reconstitution strategy).** The Engram model
ratifies the states and obligations — Reconstructed is a lifecycle
state, Rebuild Eligible is a validity state, lineage records
Reconstructed From. The policy for when reconstitution occurs, and by
whose authority, is a governance concern routed to CAND-0126 (Governance
Stewardship Model). Execution mechanics remain with CAND-0124.
No reconstitution policy is ratified here.

**F5-OQ4 disposition (evolution governance actors).** Who may authorise
engram evolution, supersession and archival is a governance-workflow
concern routed to CAND-0126. This ADR records only that evolution occurs
through Understanding Events (Determination 6) and that every Engram
should be attributable (Determination 5).

Grade: **Settled** for evolution-as-understanding-event, challenge
separation and the no-mutation rules (register grades); **Provisional
elevated** for lifecycle, validity and preservation mode sets (register:
Provisional, elevated with recorded elevation).

### Determination 7 — Governance and Stewardship

Engrams are governable independently of their source Assertions:

```text
Accepted Assertions
+
Experimental Engram

is a valid combination.
```

Engram trust is independent of source-assertion trust
(Determination 5). Governance of an Engram does not feed back into the
standing of its source knowledge, and vice versa.

Ownership roles recorded by the source are provenance roles, not
stewardship grants:

```text
Creator
Understanding Engine
Collection
Lattice
```

**F5-OQ5 disposition (materialisation policy).** Which Engrams are
materialised, cached or held transient — and under what policy — is a
governance and operational concern. This ADR classifies the
materialisation states (transient / materialised / snapshot) and their
non-authoritative character under ADR-0120; the selection policy is
routed to CAND-0126 (governance posture) with the operational material
belonging to the operational track (CAND-0143/CAND-0144, concept-grade).
No materialisation policy is ratified here.

Engram stewardship remains within the Understanding layer, subject to
the ratified stewardship separation:

```text
Lattice      owns Knowledge
Synaptic     owns Meaning Between Knowledge
RegistryHub  owns canonical definitions
Governance   determines acceptance

Understanding owns
the interpretation of Knowledge —
never Knowledge itself
```

Grade: **Settled** (register: governance independence).

### Determination 8 — Historical Reproducibility

Engrams carry the record required to reproduce historical
understanding:

```text
Audit

provenance, attribution and
trust metadata account for
who produced and approved
an understanding

Replay

an Understanding Event may be
replayed against its recorded
inputs — Knowledge State,
Perspective and version, Lens
Chain and versions, Reasoning
Goal, Strategy, Provider and
Model versions, Context

Interpretive Traceability

every understanding claim in an
Engram traces to referenced
source knowledge and the
recorded Understanding Event

Historical Understanding
Reconstruction

an Engram may be reconstructed
when its preservation mode,
recorded versions and lineage
support it
```

Replay outcomes (same, new, replacement, branched or updated Engram) are
governed by preservation mode and governance policy — and replay is an
Understanding concern rather than an Engram concern:

```text
Replay execution        →  CAND-0124
Replay authorisation    →  CAND-0126
```

Partial lineage is valid and must be explicitly marked (Determination 4
discipline). Determinism is a property of the Understanding Event rather
than the resulting Engram; the Engram records the determinism profile
under which it was produced so that consumers know what a replay may
guarantee.

Grade: **Settled** for requirements; execution and policy routed.

### Determination 9 — Successor Consumption Map

CAND-0123 provides the following authoring contracts.

```text
CAND-0124   Understanding Model

consumes the Engram as the primary
output artefact of Understanding
Events; owns understanding execution,
composition execution, determinism
profiles, replay execution and
composite perspective attribution
semantics (F5-OQ1); treats Engram
Confidence as recorded understanding
state, never Fact Status

CAND-0126   Governance Stewardship Model

owns engram governance operations —
acceptance, supersession authority,
review, archival, reconstitution
policy (F5-OQ3), evolution governance
actors (F5-OQ4), materialisation
policy (F5-OQ5), replay authorisation;
consumes Engram Acceptance State as
the governed standing of an Engram

CAND-0130   Discovery Model

owns discovery and retrieval
behaviour over Engrams, including
understanding-first retrieval and the
understanding-cache / knowledge-rollup
/ prefetched-set roles; consumes
reference and lineage invariants
without redefining them

CAND-0137   Mesh Re-Evaluation and
            Contradiction

consumes Engram validity and staleness
states and the challenge-separation
rule; engram-level divergence is
expected and is distinct from
Assertion Conflict and from
Relationship Contradiction
(ADR-0118); mesh re-evaluation may
mark Engrams Affected/Stale/
Review Required/Rebuild Eligible
but never mutates Assertions or
Relationships

CAND-0122 (delivered)   Perspective and Lens
                        Registry Model

already consumed: perspective identity
rules, version-recording obligations,
composition rules, no-removal
invariant, historical reproducibility

CAND-0143 / CAND-0144   Persistence and
                        Snapshot (operational
                        track, concept-grade)

consume preservation modes and
materialisation states as ratified
classes; own persistence and snapshot
mechanics
```

Grade: **Settled** as a consumption map; successor content remains
governed by each successor's own commission.

### Determination 10 — Boundary Integrity

The layer separation established across the corpus is preserved and
completed by this ADR:

```text
Content          =   Artefact            (ADR-0115)
Knowledge        =   Assertions          (ADR-0116)
Fact Status      =   Knowledge standing  (ADR-0117)
Relationships    =   Meaning between
                     Knowledge           (ADR-0118)
Vocabulary       =   Relationship meaning (ADR-0119)
Storage          =   Representation      (ADR-0120)
Perspective/Lens =   Why/How of
                     Understanding        (ADR-0121)
Engram           =   What Is Understood   (this ADR)
Understanding    =   Process/Execution    (CAND-0124)
Governance       =   Acceptance           (CAND-0126)
```

Confirmed boundaries:

```text
Engrams do not redefine Knowledge.

Engrams do not own Relationships;
they participate in them as
first-class participants
(Assertion ↔ Engram, Engram ↔ Engram),
a participation consumed from
ADR-0118 and never redefined here.

Engrams do not create competing
semantics; any relationship-type
vocabulary an Engram expresses
resolves through the ADR-0119 registry.

Engrams do not acquire Fact Status.

Engrams do not become replacement
stores for Assertions or
Relationships.

Engram Conflict is not Assertion
Conflict and is not Relationship
Contradiction; cognitive dissonance
between Engrams is expected divergence,
distinct from both ratified concern
classes.

Engram-level relationship abstraction
(F:1.8, F:1.10) is a consequence of
this model — higher-order relationships
between coherent understandings reduce
relationship sprawl — and remains a
Synaptic concern under ADR-0118.
```

Grade: **Settled** (boundary discipline is the highest-order validation
rule; every boundary above traces to a ratified ADR or source finding).

## Non-Goals

This ADR does not define:

```text
Understanding Execution

lens-chain evaluation, composition
execution, replay execution,
determinism semantics

Owned by CAND-0124.
```

```text
Relationship Semantics
Relationship Vocabulary
Relationship Storage

Owned by ADR-0118, ADR-0119, ADR-0120.
```

```text
Governance Workflow
RBAC
Escalation Mechanics
Reconstitution Policy
Materialisation Policy
Evolution Governance Actors

Owned by CAND-0126.
```

```text
Discovery Algorithms
Classification Algorithms
Retrieval Heuristics

Owned by CAND-0130.
```

```text
Databases
Storage Products
Processing Engines
Runtime Technologies
Snapshot Mechanics

Implementation and operational
mechanics remain out of scope.
```

```text
Paradigm
Chord Representation

Deliberately deferred by ADR-0121
(F4-OQ4, F4-FC4). No successor may
assume either.
```

Deferred future concerns from the source (F5-FC1 biological analogues,
F5-FC2 distributed synchronisation, F5-FC3 compression, F5-FC4 replay
framework, F5-FC5 discovery heuristics, F5-FC6 boundary analysis,
F5-FC7 cross-perspective dynamics, F5-FC8 Chord) remain unowned and
undefined by this ADR.

## Consequences

### Benefits

```text
The Understanding layer gains its
identity artefact, completing the
ratified chain:

What Is Known      → ADR-0116
What It Means      → ADR-0118/0119
How It Is Stored   → ADR-0120
Why/How Understood → ADR-0121
What Is Understood → this ADR

CAND-0124 can now define Understanding
against a ratified output artefact.

Historical reproducibility has a
concrete carrier: version recording,
provenance, attribution and lineage
are Engram responsibilities, so
understanding can be audited and
replayed.

Divergence is legitimised: multiple
Engrams over shared Assertions are a
modelled, expected condition, enabling
perspective-specific reasoning and
explicit modelling of disagreement
without knowledge mutation.

Knowledge protection is structural:
no engram pathway can assign, modify
or remove Fact Status, mutate
Assertions, or create competing
canonical stores.

Relationship sprawl has a sanctioned
relief valve: engram-level relationship
abstraction under ADR-0118.
```

### Costs

```text
Every Engram carries a wider
responsibility surface than a derived
view — provenance, attribution, version
recording, preservation mode and
lineage must be populated and
maintained, including for mutable and
transient engrams.

Pure referencing imposes a lookup cost
 acknowledged by the source; efficient
retrieval depends on non-authoritative
cached forms governed by ADR-0120's
materialisation discipline and policy
yet to be set by CAND-0126.

Lifecycle and preservation mode sets
are ratified at responsibility grade
from Provisional register positions;
successors must treat them as
authoritative but may request formal
amendment if execution reveals gaps.
```

### Trade-offs

```text
Governance independence (engrams
governable separately from source
Assertions) is preserved at the cost
of a second acceptance surface that
CAND-0126 must design for.

Reconstructability is a claim an Engram
must earn (full provenance) rather than
a default; this trades ubiquity of
replay for honesty about what the
fabric can actually reproduce.

Composite perspective attribution is
routed to CAND-0124 rather than settled
here; this keeps the Engram model clean
at the cost of one known open dependency
for the successor.
```

## Risks

```text
R-1   Successor assumption leakage —
      successors may assume composite
      attribution semantics (F5-OQ1),
      reconstitution policy (F5-OQ3),
      evolution actors (F5-OQ4) or
      materialisation policy (F5-OQ5)
      are settled. Mitigation: all four
      are explicitly routed with named
      owners in Determinations 3, 6 and 7,
      and the deferral is recorded in
      Follow-On Considerations.

R-2   Engram sprawl — the low cost of
      creating Engrams may flood the
      fabric with low-value understanding
      traces. Mitigation: materialisation
      and decay are modelled states;
      selection policy is a named CAND-0126
      concern; discovery (CAND-0130) owns
      retrieval prioritisation.

R-3   Trust-metadata drift — consumers may
      conflate Engram Acceptance State or
      Engram Confidence with Fact Status
      or Canonical Confidence. Mitigation:
      the corrected field list is explicit
      and load-bearing (Determination 5);
      the separation is restated in
      Determination 10.

R-4   Reconstruction overclaim — replay
      against probabilistic understanding
      events may not reproduce the original
      Engram. Mitigation: determinism is an
      Understanding Event property recorded
      on the Engram (Determination 8);
      replay guarantees are therefore a
      CAND-0124 responsibility, explicitly
      not ratified here.

R-5   Mode-set insufficiency — the
      preservation mode set is elevated from
      Provisional; an execution path may
      require a mode not listed. Mitigation:
      the elevation is recorded as
      amendable-by-formal-process, not
      silently canonical.
```

## Alternatives Rejected

### AR-1 — Engram As Knowledge Artefact

Rejected because interpretation cannot hold Fact Status (ADR-0116,
ADR-0117; commission constraint). Accepting this alternative would let
understanding assign knowledge standing, collapsing the ratified
knowledge/interpretation boundary and reintroducing the exact stewardship
conflict ADR-0118's Addendum-B resolution removed for relationships.

### AR-2 — Engram As Pure Derived View

Rejected because Engrams participate in governance, relationship
formation, discovery and correlation as first-class artefacts (F:1.11,
F:5.8) and carry reproducibility obligations (ADR-0121) that derived
views do not bear. Derived, non-authoritative cached forms remain
available under ADR-0120 where the Engram role is cache-like — the
distinction between role and artefact class is preserved rather than
collapsed.

### AR-3 — Engram As Self-Contained Copy Store

Rejected because copies create competing stores and hidden coupling
between understanding and knowledge evolution (DD-5, F:5.5). ADR-0120's
principle — canonical records remain authoritative under all
materialisation strategies — would be structurally violated, and
knowledge correction would no longer propagate coherently to
understanding.

### AR-4 — Engram As Relationship Subtype

Rejected because ADR-0118 already ratified Engrams as relationship
participants; a subtype collapses the participant/relation distinction
and would require reopening ratified relationship semantics, which this
ADR may not do.

### AR-5 — Minimal Engram With Deferred Reproducibility

Rejected because version recording and perspective obligations are
mandatory ADR-0121 inputs (DD-6). Deferring them would make historical
understanding unreconstructable by design and would transfer an
unsolvable obligation to CAND-0124. Reproducibility requirements belong
in the artefact model; execution belongs to the Understanding Model.

## Follow-On Considerations

```text
F-1   CAND-0124 (Understanding Model) must
      resolve F5-OQ1 (composite perspective
      attribution semantics) and own replay
      execution and determinism semantics.

F-2   CAND-0126 (Governance Stewardship Model)
      must resolve F5-OQ3 (reconstitution
      policy), F5-OQ4 (evolution governance
      actors) and F5-OQ5 (materialisation
      policy), and design the Engram
      acceptance surface around Engram
      Acceptance State.

F-3   CAND-0130 (Discovery Model) authors
      retrieval behaviour against the engram
      roles (trace, rollup, cache, input,
      output) without redefining the artefact.

F-4   CAND-0137 (Mesh Re-Evaluation) consumes
      staleness and challenge-separation
      semantics; engram-level contradiction
      remains distinct from Relationship
      Contradiction.

F-5   The operational track (CAND-0143/
      CAND-0144, concept-grade) owns
      persistence and snapshot mechanics for
      the ratified preservation modes.

F-6   On ratification, this candidate is
      promoted as ADR-0122 under the
      established ratification-order
      numbering policy, following the
      ADR-0116…ADR-0121 promotion pattern.

F-7   F5-FC1…FC8 remain recorded future
      concerns with no owner and no
      successor assumptions permitted.

F-8   Quality review follows immediately
      under the established ECOS-F method
      (Q-01…Q-10, DR-01, AP-01…AP-10);
      no readiness determination is
      performed under this commission.
```

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 D-8/D-9 (Controlled ADR Reconciliation Pass), executing ACA-08 condition AC-08-4 (conflicts ADR-C07 / ADR-C13 as applicable). Addendum-only: the body of this ADR above is preserved unaltered as historical record.*

### ACA-09 D-8 Enhancement — Engram Lifecycle Extension (ADR-C07)

**Predates, not contradicts.** The ADR body ratifies a candidate
lifecycle state set (Determination 6, L613–622: Draft, Active,
Materialised, Stale, Reconstructed, Archived) and a validity and
staleness state set (Determination 6, L624–632: Valid, Stale, Review
Required, Rebuild Eligible, Affected). Both sets predate the IA-08
(Engram Lifecycle & Maturity) dormancy/rehydration doctrine. ACA-08
conflict ADR-C07 (Medium, Boundary) classifies the relationship as
incomplete rather than contradictory: IA-08 **extends** this ADR's
lifecycle — it does not replace it, and no body state is removed,
renamed or re-graded by this enhancement.

**Lifecycle extension — Dormant state plus hydration/rehydration
transitions, owned by IA-08.** Per ACA-09 D-8 (L474–498), the Engram
lifecycle is extended with a Dormant state and hydration/rehydration
transitions. Ownership is Engram Lifecycle & Maturity (IA-08), per the
ACA-07 D-2 ownership determination. The governing IA-08 authorities,
with locators verified in this pass:

- IA-08 §1.4 Reversibility Principle (L99–115): Engrams may Mature,
  Stabilise, Regress, Become Dormant and Be Revisited throughout their
  lifecycle.
- IA-08 §2.4 Lifecycle (L168–186): lifecycle represents operational
  activity, with example states Active, Dormant, Archived, Rehydrated.
- IA-08 §11 Lifecycle Relationship (L622–655): Lifecycle and Maturity
  are separate concerns (§11.1, L624–626); Dormancy is a Lifecycle
  State and is not a Maturity State (§11.2, L630–634).
- Foundations C-R6 (L736–741): the Engram lifecycle (IA-08 §11,
  extending F:5.10) — Engrams may be materialised, hydrated, dormant,
  rehydrated, archived and pruned according to policy.
- ADR-0123 Determination 3 (L502–512): Engram Rehydration is a
  ratified Understanding Event execution flow type.

The Dormant state and the hydration/rehydration transitions are
additive members of the lifecycle plane recorded at L613–622; the
validity state set at L624–632 is unchanged.

**Maturity and Dissonance — IA-08-owned assessed dimensions, adjacent
to (never folded into) the validity state set.** Maturity (the observed
stability of an Understanding, IA-08 §2.2) and Dissonance (observed
conflict surrounding an Understanding, IA-08 §2.3) are IA-08-owned
ASSESSED DIMENSIONS per ACA-07 D-2 and Foundations C-R4 (L704–723).
They are adjacent to the validity state set at L624–632, never folded
into it: they evaluate the stability of an Understanding — they are
not lifecycle states of the Engram record, and no dimension may be
inferred solely from another (IA-08 §1.3 Independent Dimension
Principle, L91–96).

**Naming alignment.** Where the ADR body says "cognitive dissonance"
(e.g. Determination 10, L940–946, consuming F:1.9), the ratified term
is "Dissonance" (IA-08 §2.3, L156–164). The naming difference is
acknowledged here; the body text is untouched, and the semantic
distinction the body draws (Engram Conflict ≠ Assertion Conflict ≠
Relationship Contradiction) is unaffected by the rename.

**Flagged note: none.** No clarification in this enhancement demanded
a new architectural concept: Dormancy, hydration, rehydration,
Maturity and Dissonance are all already recorded in IA-08, the
Foundations Addendum C or ACA-07 D-2, and the extension is expressly
authorised by ACA-09 D-8 under its no-new-concepts constraint.

### Provenance

```text
Executed:      2026-11-18
Authority:     ECOS-F ACA-09 D-8/D-9
Review basis:  ACA-08 execution record (ADR-C07, O3 enhancement register)
Mutation type: addendum only, zero body-text changes
```
