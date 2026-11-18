**Candidate Number:** CAND-0128
**Status:** Dispositioned
**Created:** 2026-11-11
**Provenance:**
  Origin: programme (ECOS-F — ECOS-ecosystem-expansion)
  Source Refs:
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; Understanding operates at the Lattice layer; stewardship boundaries are the seam map for all subsequent ADRs)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge; One Assertion, Many Interpretations; interpretation never mutates knowledge; assertions are self-contained and globally authoritative; assertions may reference Collections)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status belongs to knowledge; behaviour profiles Deterministic/Governed/Experiential/Adaptive define mutability, authority, evidence requirements, reconstruction and lifecycle; behaviour is distinct from ownership and multiple collections may share a behaviour profile)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent artefacts; relationship acceptance is distinct from assertion acceptance; linkage is service-mediated and never embedded)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; RegistryHub stewards definitions, Governance accepts definitions; vocabulary entries are registry artefacts with ratified acceptance discipline)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — storage represents, never defines; materialised forms are non-authoritative; canonical records remain authoritative under all materialisation strategies)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; Perspectives and Lenses are registered interpretation configuration artefacts; composition is the only reuse mechanism; interpretation never mutates knowledge)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; Engram Acceptance State distinct from Fact Status; Exactly-One-Perspective when attributed; May-Exist-Without; reconstruction classes Full/Partial/Unavailable; evolution = Understanding Event, never aggregation)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — Understanding Event as canonical execution construct; Understanding Event execution is not Governance; Understanding consumes discovery outputs rather than performing discovery)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — Governance = Authority Fabric; Four-Zone Stewardship Model; Admissibility ≠ Acceptance; six authority classes and four governing instruments (Visibility, Promotion, Challenge, Delegation); Ownership/Stewardship/Visibility are independent axes; role-based authority with Collection Owner as a ratified governance role; identity-based attribution; Collection Governance Profile routing — F7-OQ6 routed to CAND-0128 (collection governance variation); Determination 10 successor map: CAND-0128 consumes D1 (governance surface), D2 (authority model), D3 (acceptance surfaces))
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0128 entry — scope: Lattice primary; RegistryHub, Pathfinder, Synaptic, Synthesis, Governance Framework consumers; confidence: settled for the ten accepted decisions F8-D1–D10; hierarchy, defaults precedence and lifecycle state list Provisional; subscription eventing Open F8-OQ3; collection relationship vocabulary Open F8-OQ4; recommendation/ranking Open F8-OQ2; governance-aware discovery interaction Future F8-FC5; analytics Future F8-FC6; provider model Future F8-FC3; dynamic membership Future F8-FC4; federation and cross-lattice Future F8-FC1/F8-FC7)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (Collections family assignment)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (CAND-0128 dependencies on CAND-0117/0119/0123/0126; consumer set)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (Wave 6 — Collections positioning; direction that F8-OQ1/OQ4/OQ5 are resolved within this ADR; subscription-as-interest settled here with eventing deferred to the optional eventing ADR)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/collection-model.md` (F:8 primary source, read in full — §2 foundational principle: Assertions represent Knowledge, Relationships represent Meaning, Engrams represent Understanding, Collections represent Scope And Purpose; Collection Principle: collections do not own Knowledge or Understanding, they organise, expose and govern references; §3/F:8.1 first-class artefact representing a scoped and purpose-driven body of knowledge providing organisation, navigation, discovery, governance context and visibility boundaries; explicitly not a database, storage partition, knowledge store or physical container — logical structures; §4/F:8.2 reference sets — references to Assertions, Relationships, Engrams; One Assertion / Many Collections / No Duplication; One Engram / Many Collections / No Duplication; authoritative artefacts remain within the Knowledge Fabric; §5/F:8.3 many-to-many membership without duplication; membership does not alter the underlying artefact; §6/F:8.4 independent identity — collections exist independently of members, may exist empty, must exist before attribution; candidate structure (System Id, Name, Purpose, Scope, Parent Collection, Governance Policy, Visibility Policy, Behaviour Defaults, Stewardship, Membership Rules, Lifecycle, Metadata); §7 behaviour defaults — governance, visibility, audit, lifecycle defaults apply when artefacts first enter a collection; artefact behaviour overrides collection defaults where conflicts occur; §8/F:8.5 collections as knowledge domains — hierarchical, purpose-driven, governance-aware views without altering underlying relationships; human navigation layer; §9/F:8.6 visibility — pre-understanding filter; users access artefacts only through collections they can access; relationship traversal constrained by collection visibility; visibility operates before Understanding, Discovery and Traversal; §10 hierarchies — one parent, many children; parent queries may aggregate child results; §11/F:8.7 discovery — collections are discoverable artefacts; discovery subject to governance and visibility; collection discovery primarily a Registry concern; §12/F:8.8 subscription — interest, not membership; subscribers (users, personas, Scenas, understanding services, discovery services, external systems) observe membership, assertion, engram, lifecycle and governance events subject to visibility; subscribers gain no stewardship, membership or governance authority; §13/F:8.9 collections are first-class relationship participants within Synaptic (related_to, depends_on examples); §14/F:8.10 lifecycle Draft/Active/Restricted/Archived/Retired, independent of artefact lifecycle — archiving a collection does not archive referenced artefacts; §15/F:8.11 split operates on membership references, knowledge artefacts unchanged; §16/F:8.12 merge operates on memberships, lineage preserved where practical (Merged From / Supersedes / Derived From); §17/F:8.13 population manual or query-derived; queries need not persist while membership references persist independently; §18 current model diagram; Addendum A working data model ("Not Final") — 14-field Collection (System Id, Name, Description, Purpose, Scope, Parent Collection, Governance Policy, Visibility Policy, Behaviour Defaults, Stewardship, Membership Rules, Lifecycle, Relationships, Metadata) and 8-field Collection Membership (Collection Id, Artefact Id, Artefact Type, Membership Type, Attribution Source, Created By, Created On, Metadata); membership types Manual / Rule Derived / Query Derived / Imported; attribution sources User / Understanding / Search Result / Governance Process / Import; membership references are authoritative for membership, knowledge artefacts remain authoritative within the Knowledge Fabric; Findings F:8.1–F:8.13; Open Questions F8-OQ1 (default resolution across multiple collections — artefact behaviour overrides collection defaults, further resolution open), F8-OQ2 (recommendation/ranking/suggestion/popularity undefined), F8-OQ3 (subscription eventing model undefined — notifications, triggers, understanding activation, persona updates), F8-OQ4 (collection relationship vocabulary unresolved — contains/related_to/depends_on/extends), F8-OQ5 (hierarchy constraints — one parent/many children preference, alternatives unexplored); Decisions F8-D1–D10 all accepted; Future Concerns F8-FC1 (multiple lattices, cross-lattice and federated collections), F8-FC2 (recommendation services), F8-FC3 (collection provider model — local/distributed/mesh-managed), F8-FC4 (dynamic membership driven by rules/policies/understanding/synaptic correlation), F8-FC5 (governance-aware collection discovery), F8-FC6 (collection analytics), F8-FC7 (cross-mesh collection federation))
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2.2 Knowledge Collections — a collection is an independently governed body of knowledge; collections are not required to share the same behaviour; F:2.3 behaviour models Deterministic/Governed/Experiential/Adaptive define mutability, authority, evidence requirements, reconstruction, lifecycle; knowledge ownership and knowledge behaviour are distinct concerns; multiple collections may share the same behaviour profile; Lattice provides Multiple Knowledge Collections behind One Logical Knowledge Surface; assertions may reference Collections enabling cross-collection and cross-mesh composition)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/governance-model.md` (F:7 — §5 role-based authority including Collection Owner as a governance role; authority sources include Collection as an authority source exercised through roles; §16 Governance And Collections — collections may influence governance behaviour (visibility, auditability, acceptance rules, promotion policies, review policies); different collections may operate under different governance policies while participating in the same Governance Framework; F7-OQ6 Collection Governance Variation — collections may apply different governance policies; mechanism for Collection Governance Profiles, Policy Overrides, Collection-Specific Rules, Cross-Collection Governance remains undefined, status Open)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (Assertions, Relationships, Engrams and Collections remain independently addressable artefacts; Collection Stewardship section; collection membership and access models in the distributed context; federation deferred to exchange/federation discussions)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-ontology.md` (ontology summary — collection placement in the artefact taxonomy and stewardship roles)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/operational-model.md` (F:12 — knowledge lifecycle signals; Tier-1 governance metadata; Governance Snapshot; operational storage does not participate in authoritative knowledge governance)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/synaptic-model.md` (Synaptic meaning ownership — collection relationships may be discovered, maintained and traversed through Synaptic, F:8.9)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/understanding-model.md` (F:6 — Understanding Event boundary consumed; understanding consumes discovery outputs; collection filters precede discovery execution)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/engram-model.md` (F:5 — Engram boundary consumed; Engram Acceptance State; F5-OQ4 evolution actor classes include Collection Owner initiating review-driven evolution within their collection scope)
    - ECOS-F ADR Authoring Commission — CAND-0128 Collection Model (architect direction, 2026-11-11) — authorising commission; directs the ten required outcomes, the mandatory routed decision F7-OQ6 (collection governance) from ADR-0124, immutable constraints from ADR-0118/0120/0121/0122/0123/0124, explicit non-goals and AC-01…AC-10; the reviewed ECOS-F extraction package (ECOS-F-01…05) fulfils the analysis-package role for this commission
  Disposition Authority: ECOS-F Architecture Authority
  Disposition: Accepted — ratified and promoted as ADR-0125 (ECOS-F Architecture Authority, 2026-11-11)

# CAND-0128 — Collection Model

## Status

**Dispositioned.** Ratified and promoted as **ADR-0125** (Collection
Model) within `docs/adr/` by the ECOS-F Architecture Authority on
2026-11-11 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED).
Quality review 49/50 PASS (DR-01 PASS; Minor findings F-1 and F-2
remediated during authoring); readiness determination Category C, all
determination questions D-01…D-12 satisfied. This candidate is retained
as the historical working record; the authoritative corpus document is
`docs/adr/ADR-0125-collection-model.md`.

## Context

The foundation, interpretation, understanding and governance layers
are ratified:

```text
ADR-0116   Knowledge Assertion Model          — what is known
ADR-0118   Relationship Model                 — how knowledge connects
ADR-0119   Relationship Vocabulary            — what connections mean
ADR-0120   Relationship Storage Representation — how connections persist
ADR-0121   Perspective and Lens Registry      — why and how understanding occurs
ADR-0122   Engram Model                       — what is understood
ADR-0123   Understanding Model                — how understanding occurs
ADR-0124   Governance Stewardship Model       — who governs the fabric
```

The architecture now possesses ratified answers for knowledge,
meaning, interpretation, understanding and governance. It does not
yet possess a ratified model describing:

```text
How Knowledge Is Organised

How Artefacts Are Grouped

How Curated Contexts Persist

How Governance Applies To Groupings

How Membership Is Represented
```

Collections are repeatedly implied across the ratified corpus:

```text
ADR-0116     assertions may reference Collections
ADR-0117     multiple collections may share a behaviour profile
ADR-0124     Collection Owner is a ratified governance role;
             collections are a governance surface
ADR-0122     Collection Owner initiates review-driven evolution
             within their collection scope
CAND-0130    collection filters precede discovery execution
```

but no authoritative architectural definition of a Collection exists.
The source material (`collection-model.md`, F:8) carries ten accepted
decisions (F8-D1…D10), a working data model, five open questions and
seven future concerns awaiting architectural ratification.

This ADR supplies that definition.

## Problem Statement

The Knowledge Fabric requires a ratified organisation layer that:

1. Groups knowledge and understanding artefacts around coherent
   purpose without duplicating or mutating them.
2. Provides navigational and discovery structure without becoming
   storage, interpretation, understanding or governance.
3. Participates in governance — accepting per-collection policy
   variation — without acquiring governance authority.
4. Persists membership and lineage with historical integrity while
   remaining independent of member lifecycle.
5. Resolves the ADR-0124 routing F7-OQ6: how collections may operate
   under different governance policies while participating in one
   Governance Framework.
6. Establishes membership, hierarchy, lifecycle, structure and
   stewardship at responsibility grade, storage-neutral, ready for
   discovery, exchange, persistence and durability consumers.

Without this model, discovery cannot consume collections as ratified
boundaries, governance cannot exercise per-collection variation
through a defined surface, and every organisational concern remains
an unratified convention.

## Decision Drivers

```text
DD-1   Collections must be first-class, independently addressable
       artefacts (distributed-fabric model).

DD-2   Collections organise references; they never own, duplicate or
       mutate knowledge and understanding artefacts (F8-D2/D3/D5;
       ADR-0116 canonicality).

DD-3   Membership must be many-to-many and non-mutating (F8-D3/D4).

DD-4   Collection lifecycle must be independent of member lifecycle
       (F8-D8).

DD-5   Governance variation across collections must occur within one
       Governance Framework, without fragmenting authority
       (governance-model §16; F7-OQ6; ADR-0124).

DD-6   Collections must not acquire governance authority, ownership,
       interpretation or execution semantics (ADR-0121/0122/0123/0124
       boundaries).

DD-7   Vocabulary meaning remains Registry-owned (ADR-0119); collection
       relationship participation must route through the ratified
       vocabulary model.

DD-8   Storage represents; it does not define (ADR-0120). The model
       must remain implementation-neutral.

DD-9   Discovery consumes collections; collections do not perform
       discovery (CAND-0130 boundary; F8-D9 Registry concern).

DD-10  Subscription represents interest, never membership or authority
       (F8-D10).
```

## Options Considered

### OC-1 — Collection As Storage Partition

Collections as physical containers: membership moves artefacts into
per-collection stores; organisation and storage coincide. Rejected —
violates DD-1/DD-2 and the distributed-fabric finding that
Assertions, Relationships, Engrams and Collections remain
independently addressable artefacts; conflicts with ADR-0116
canonicality and ADR-0120 storage neutrality; F:8 explicitly rules
out database/storage-partition framing.

### OC-2 — Collection As Knowledge Artefact

Collections as a subclass of knowledge: collections become
authoritative fabric artefacts whose membership is part of the
knowledge record. Rejected — knowledge authority belongs to
Assertions (ADR-0116); membership would then require knowledge-side
mutation on every curation act, violating membership independence
(DD-3) and conflating organisation with knowledge (F8-D2).

### OC-3 — Collection As Governance Authority

Collections as governance actors: each collection exercises
acceptance, review or escalation authority over its members.
Rejected — governance authority is owned by the Authority Fabric
(ADR-0124); per-collection authority would fragment the single
governance surface (F:7.11) and violate DD-5/DD-6. ADR-0124 routes
F7-OQ6 to this ADR precisely so variation can be ratified without
authority fragmentation.

### OC-4 — Collection As Interpretation Or Understanding Artefact

Collections as interpretation constructs (perspective-like scopes) or
as products of understanding. Rejected — interpretation configuration
is owned by ADR-0121 and understanding outputs by ADR-0122; a
collection must remain valid with no interpretation or understanding
having ever occurred (F:8.4 empty-collection validity).

### OC-5 — Permissive Untyped Membership

Any fabric artefact may be a member of any collection, with
membership as a single generic reference type and multi-parent
hierarchies permitted. Rejected — untyped membership would allow
Perspectives, Lenses, Vocabulary entries and Understanding Events to
be collected, importing interpretation, registry and execution
semantics into the organisation layer (DD-6); multi-parent
hierarchies create ambiguous aggregation semantics and cycle risk
without a ratified need (F8-OQ5 preference is single-parent).

### OC-6 — Reference-Set Organisation Artefact With Typed Membership, Single-Parent Hierarchy And Governance-Profile Configuration (Selected)

Collections are first-class organisation artefacts representing scope
and purpose. They hold typed membership references to Assertions,
Relationships and Engrams; nesting occurs exclusively through a
single-parent hierarchy; each collection carries a Governance Profile
— a configuration surface consuming ADR-0124 policy classes — that
varies governance behaviour within one Governance Framework; lifecycle,
lineage and membership history are preserved independently of members.
This option is selected and ratified in the Determinations below.

## Decision

### Determination 1 — Collection Identity

A **Collection** is a first-class, independently addressable
organisation artefact representing a scoped, purpose-driven body of
knowledge within the Knowledge Fabric.

```text
F8-D1   ratified    Collections are first-class artefacts
F8-D2   ratified    Collections represent Scope and Purpose,
                    not storage
F:8.4   ratified    Collections possess independent identity,
                    purpose and lifecycle regardless of
                    current membership
```

Architectural position:

```text
Assertions      represent Knowledge          (ADR-0116)
Relationships   represent Meaning            (ADR-0118/0119)
Engrams         represent Understanding      (ADR-0122)
Governance      represents Authority         (ADR-0124)
Collections     represent Scope And Purpose  (this ADR)
```

A Collection is a **distinct artefact class**: it is not Knowledge,
not Interpretation, not Understanding, not Governance and not a
storage or execution construct. It is an **organisation artefact** —
a logical structure that organises, exposes and governs *references
to* Knowledge and Understanding artefacts (Collection Principle,
F:8 §2).

Identity properties:

```text
Independent identity    a Collection exists independently of its
                        members
Immutable System Id     stable internal identifier used for
                        referencing, persistence and lineage
Queryable Name          human-readable identifier participating
                        in search and discovery
Empty validity          a Collection is valid with zero members;
                        collections must exist before artefacts may
                        be attributed to them (F:8.4)
Purpose and Scope       mandatory at creation — the purpose for
                        which the collection exists and the domain
                        it intends to organise (F:8 §3)
```

The human navigation role is ratified (F8-D6, F:8.5): collections
provide hierarchical, purpose-driven, governance-aware views over the
Knowledge Fabric without altering underlying knowledge relationships.

### Determination 2 — Membership Model

**Collection Membership** is an independent, typed, recorded reference
between a Collection and a member artefact.

Membership reference responsibilities:

```text
Collection Membership
├─ Collection Id          the collection granting membership
├─ Artefact Id            the referenced artefact
├─ Artefact Type          Assertion | Relationship | Engram
├─ Membership Type        Manual | Rule Derived | Query Derived |
                          Imported
├─ Attribution Source     how membership was established
├─ Created By             identity attribution (ADR-0124 discipline)
├─ Created On             attribution time
└─ Metadata               extension area
```

Membership semantics:

```text
F8-D4   ratified    many-to-many — one artefact may belong to
                    many collections simultaneously
F8-D3   ratified    no duplication — membership references the
                    authoritative artefact; it never copies it
F:8.3   ratified    membership does not alter the underlying
                    knowledge artefact
F:8.13  ratified    population is manual or query-derived;
                    queries need not persist while membership
                    references persist independently of the
                    query that produced them
```

What may be collected:

```text
Assertions      canonical knowledge (ADR-0116)
Relationships   meaning artefacts (ADR-0118)
Engrams         understanding artefacts (ADR-0122)
```

What may not be collected as members:

```text
Perspectives and Lenses    interpretation configuration owned by
                           ADR-0121 — globally registered artefacts,
                           not scope/purpose targets; collecting them
                           would import interpretation configuration
                           into the organisation layer

Vocabulary entries         registry artefacts owned by ADR-0119 —
                           vocabulary meaning is global and
                           Registry-stewarded, never collection-scoped

Understanding Events       execution constructs owned by ADR-0123 —
                           audit records of execution, not
                           organisation targets; their *outputs*
                           (Engrams) are collectable

Content and external       outside the ratified membership type set;
system references          association is the member artefact's own
                           reference concern (ADR-0116)
```

Nested collections: **permitted, exclusively through the ratified
hierarchy** (Determination 8). Collection-in-collection containment is
a structural parent reference, not a membership reference — membership
references remain typed to the three non-collection artefact classes.
This keeps containment semantics (acyclic, single-parent) distinct
from membership semantics (many-to-many, non-hierarchical) and
prevents cycles through membership.

Membership independence (F8-D4, F:8.3, Collection Principle):

```text
Membership ≠ Ownership      membership confers no ownership of the
                            member artefact
Membership ≠ Mutation       joining or leaving a collection never
                            mutates the member artefact's knowledge
                            content, Fact Status, Acceptance State
                            or interpretation record
Membership ≠ Authority      membership confers no governance,
                            stewardship or visibility authority over
                            the member artefact beyond what the
                            collection's ratified policies express
```

### Determination 3 — Collection Boundaries

The boundary record between Collections and ratified artefact classes:

```text
Boundary                 Rule
----------------------   ------------------------------------------
Collection / Knowledge   membership references assertions; the
                         assertion remains canonical and globally
                         authoritative (ADR-0116). One Assertion /
                         Many Collections / No Duplication.

Collection /             membership references relationships; the
Relationship             relationship remains an independent
                         artefact (ADR-0118). Collection membership
                         must not transfer ownership.

Collection / Perspective collections are not interpretation
                         artefacts (ADR-0121). Perspective ≠
                         Collection is preserved unchanged.

Collection / Engram      membership references engrams; the engram
                         remains What Is Understood (ADR-0122),
                         with its own acceptance state and
                         reconstruction classes untouched by
                         membership.

Collection /             understanding events are execution
Understanding Event      constructs (ADR-0123); collections are
                         not execution constructs and never are.

Collection / Governance  governance is the Authority Fabric
                         (ADR-0124); collections participate in
                         governance processes but possess no
                         inherent governance authority.
```

Two boundary principles are ratified:

```text
Membership ≠ Ownership

    A membership reference is authoritative *for membership*.
    The Knowledge Fabric remains authoritative *for knowledge*
    (F:8 Addendum A). Membership never becomes ownership, custody
    or duplication.

Collection ≠ Authority

    A collection exercises no governance authority of its own. Any
    governance-shaped effect a collection appears to have is either
    (a) configuration input to a governance instrument, or
    (b) authority expressly delegated through governance under
    ADR-0124's Delegation instrument. Collection Owner is a
    *governance role* (ADR-0124 Determination 2) held by an actor,
    never a power inherent in the artefact.
```

Visibility is likewise bounded: a collection's Visibility Policy is a
configuration input consumed by the governance Visibility instrument
(ADR-0124). Enforcement belongs to the governance/visibility fabric;
the collection defines *what is expressed*, never *who enforces*.

### Determination 4 — Stewardship Model

Collections carry an explicit stewardship record. Stewardship is the
maintenance authority for the collection as an artefact — distinct
from governance (which owns authority) and from member ownership
(which is untouched by membership).

Stewardship responsibilities:

```text
Creation                the Collection Steward creates the
                        collection with purpose and scope
Maintenance             keeps name, description, purpose, scope,
                        profile and defaults accurate
Membership Curation     establishes and retires membership
                        references per the Membership Rules
Review                  initiates and responds to review of the
                        collection and its configuration
Supersession            manages split, merge and supersession
                        lineage (Determination 7)
Retirement              manages archival and retirement without
                        invalidating members
```

Stakeholder classes:

```text
Collection Steward      responsible maintenance authority
                        (Collection Owner / Collection Curator /
                        Knowledge Steward per F:8 Addendum A) —
                        the human or service role accountable for
                        the collection

Collection Contributor  proposes membership candidates, lifecycle
                        transitions and configuration changes;
                        proposes; never decides acceptance

Collection Consumer     discovers, navigates, traverses and
                        subscribes to collections; consumes via
                        ratified discovery and visibility
                        instruments; gains no stewardship or
                        authority (F:8.8 subscriber principle)
```

Consumption of ADR-0124 (Determination 2 axes and roles):

```text
Collection Owner        a ratified governance role held by an actor
                        (ADR-0124); the Collection Steward is the
                        artefact-side record of who holds that role
                        for this collection

Ownership / Stewardship / Visibility remain independent axes
(ADR-0124 F:7.3). Stewardship of a collection implies neither
knowledge ownership of members nor visibility authority over
consumers.
```

Subscribers, consumers and contributors never acquire stewardship:
interest (subscription) and contribution (proposal) are recorded
concerns, not authority (F:8.8).

### Determination 5 — Governance Participation (F7-OQ6 Resolved)

ADR-0124 routed **F7-OQ6 (collection governance variation)** to this
ADR. This determination discharges that routing without reopening
governance identity, authority semantics or acceptance semantics.

**Ratified: the Collection Governance Profile** — a configuration
surface on every Collection, at responsibility grade.

```text
Different collections may operate under different governance
policies while participating in the same Governance Framework
(governance-model §16) is ratified as an architectural principle.
```

The profile consumes ADR-0124's ratified policy classes and expresses
per-collection configuration for:

```text
Governance Policy class     Private | Shared | Governed | Regulated
                            (F:8 Addendum A) — selecting how the
                            collection participates in governance
Admissibility inputs        evidence, confidence and authority
                            expectations applied to membership and
                            lifecycle proposals for this collection
Review requirements         which collection acts require governance
                            review under ADR-0124's Review Authority
Visibility defaults         the Visibility Policy expression
                            (F:8 Addendum A) consumed by the
                            Visibility instrument
Audit tier                  No Audit / Basic Audit / Governed Audit /
                            Regulated Audit as expressed for this
                            collection (ADR-0124 audit taxonomy)
Automation class            automatic / conditional / mandatory
                            human review treatment for collection
                            membership and lifecycle events
                            (ADR-0124 automation principle)
```

Boundary guarantees:

```text
The profile is configuration, not authority.

    The profile selects and parametrises governance behaviour; it
    never exercises Acceptance, Review, Approval, Escalation, Replay
    or Evolution Authority. Governance owns authority (ADR-0124);
    collections configure inputs to it.

One Governance Framework.

    Profile variation never fragments the governance surface
    (F:7.11). All collection governance acts are acts of the same
    Authority Fabric under the same instruments.

Acceptance semantics untouched.

    Collections themselves are Candidate Artefacts under ADR-0124's
    promotion flow (Candidate → Admissibility → Governance Review →
    Accepted). Member acceptance semantics remain owned by their
    source ADRs (ADR-0116/0117 assertions and fact status; ADR-0122
    Engram Acceptance State; ADR-0119 vocabulary acceptance).
    Collection membership is not acceptance: joining a collection
    never advances, demotes or substitutes any artefact's acceptance
    state.

Mechanics ownership unchanged.

    Policy precedence between profiles and other policies routes to
    CAND-0136 (per ADR-0124 Determination 10 F-3). The formal policy
    model, policy overrides, collection-specific rule mechanics and
    cross-collection governance machinery remain GOV programme
    concerns (F7-OQ1/OQ4 discipline preserved). This ADR fixes the
    surface and its authority boundary; it defines neither policy
    schemas nor precedence algorithms.
```

F7-OQ6 is thereby **resolved**: collection governance variation is the
Collection Governance Profile — permitted variation of governance
*configuration* within one Governance Framework, with zero variation
of governance *authority*.

### Determination 6 — Collection Structure

The responsibility-grade structure of a Collection (storage-neutral;
representation, not technology — ADR-0120 discipline):

```text
Collection
├─ Identity              immutable System Id; queryable Name;
│                        human-readable Description
├─ Purpose               why the collection exists (mandatory)
├─ Scope                 the domain it organises — Personal /
│                        Project / Organisation / Mesh (F:8
│                        Addendum A)
├─ Stewardship           Collection Steward record and the
│                        Contributor/Consumer classes (Determination 4)
├─ Governance Profile    governance policy class, admissibility
│                        inputs, review requirements, automation
│                        class (Determination 5)
├─ Visibility Policy     visibility expression consumed by the
│                        Visibility instrument (Determination 3)
├─ Behaviour Defaults    governance, visibility, audit and lifecycle
│                        defaults applied at attribution time
├─ Membership Rules      how membership may be established —
│                        Manual / Rule Derived / Query Derived /
│                        Hybrid (F:8 Addendum A)
├─ Lifecycle             current lifecycle state (Determination 7)
├─ Lineage               Parent Collection, Merged From, Split From,
│                        Supersedes, Derived From (Determination 8)
└─ Metadata              reserved extension area
```

Behaviour defaults discipline (F:8 §7):

```text
Defaults apply when artefacts first enter a collection.

Artefact behaviour overrides collection defaults where conflicts
occur (F:8 §7 principle). Behaviour profiles themselves are owned by
ADR-0117; collection defaults are attribution-time inputs only.

F8-OQ1 resolution: collection defaults do not persist as competing
per-collection authorities after attribution. Because defaults are
applied once, at attribution, into the artefact's own authoritative
behaviour record, two collections can never hold conflicting
persistent claims over the same artefact — there is no
cross-collection default state to resolve. The ratified precedence
is:

    Artefact Behaviour  >  Collection Defaults

with the artefact's behaviour record (ADR-0117) as the single
authoritative outcome of any attribution-time default application.
```

### Determination 7 — Lifecycle and Evolution

Collection lifecycle is independent of member lifecycle (F8-D8).

```text
Draft       created, purpose and scope recorded; not yet
            generally discoverable
Active      normal operation; membership curation proceeds
Restricted  discoverability or curation limited by governance
            action (a governance outcome, not a self-act)
Archived    read-only by policy; references and lineage retained;
            members are unaffected
Retired     permanently withdrawn; membership references released;
            lineage retained for historical integrity
```

Lifecycle rules:

```text
Archiving a collection never archives referenced artefacts.
Removing or retiring a collection never invalidates referenced
artefacts. Collections and referenced artefacts evolve
independently (F:8.10 principle).
```

Evolution operations:

```text
Growth        membership accumulation through ratified Membership
              Rules; each change is a recorded curation event with
              attribution (Determination 2)

Revision      configuration change (profile, visibility, defaults,
              scope text); recorded, and subject to governance
              review where the profile requires it

Split         partitions a collection into successor collections;
              operates on membership references — knowledge
              artefacts remain unchanged (finding F:8.11);
              resulting memberships may be determined using
              purpose, scope, membership rules and classification
              rules; lineage records Split From

Merge         combines collections into a successor; membership
              references are combined, artefacts unchanged (F:8.12);
              lineage records Merged From / Supersedes /
              Derived From

Supersession  a collection may supersede prior collections; lineage
              is preserved where practical and retained at minimum
              as historical record

Archival /
Retirement    per the lifecycle states above; membership history is
              retained (retirement releases live references, never
              history)
```

Historical integrity and version expectations:

```text
Collections are mutable organisation artefacts with recorded
lineage — not versioned knowledge records. What is preserved:

    immutable identity (System Id never re-pointed)
    membership history (attribution, actor, timestamps)
    lineage (split/merge/supersession chains)
    configuration change history sufficient for audit

Membership change is a curation act, never an epistemic act:
adding or removing membership never changes Fact Status,
Engram Acceptance State, or any artefact's knowledge content.
Interaction with governance review: lifecycle transitions and
profile changes pass through ADR-0124's promotion and review
flow as configured by the collection's own profile; Restricted,
Archived and Retired states are governance-informed outcomes.
```

### Determination 8 — Relationships and Hierarchies

Collections are first-class relationship participants (finding
F:8.9): collections may participate directly in Synaptic
relationship modelling — discovered, maintained and traversed through
Synaptic.

**Hierarchy ratified (F8-OQ5 resolved):**

```text
A Collection may possess One Parent and Many Children.

    The parent reference is a structural containment reference on
    the collection record (Lineage.Parent Collection), not a
    Synaptic relationship and not a membership reference.

    Hierarchy is acyclic: a collection may never be its own
    ancestor. Parent queries may aggregate results from child
    collections (F:8 §10).

Rationale: single-parent containment preserves unambiguous
aggregation semantics and cycle-freedom at architectural grade.
Multi-parent (DAG) hierarchies remain an explicit deferral
(Determination 10) — no ratified demand exists, and the cost of
ambiguous aggregation is paid by every consumer.

Nesting is therefore expressed as: containment via hierarchy;
association via relationships; co-membership via membership. The
three mechanisms remain distinct.
```

**Collection relationship vocabulary (F8-OQ4 resolved as to
mechanism and authority):**

```text
Collections participate in relationships as independent artefacts
under ADR-0118. The meaning of every relationship predicate —
including collection-to-collection predicates such as related_to,
depends_on and extends — is owned by the Registry under ADR-0119:
RegistryHub stewards definitions; Governance accepts them.

This ADR fixes participation and authority, and adds one
architectural ruling:

    containment is NOT a relationship.

    Parent/child containment is expressed by the hierarchy
    reference (Determination 8 above), never by a 'contains'
    relationship. This keeps the ratified relationship vocabulary
    free of a predicate that would duplicate containment semantics
    and risk cycles that hierarchy rules already prevent.

Collection-specific vocabulary entries (if demanded) are created,
stewarded and accepted through the ratified Registry vocabulary
process (ADR-0119, ADR-0124 acceptance authority) — no new
vocabulary authority is created here, and no predicate set is
ratified in this ADR.
```

Association rules:

```text
Collection-to-Collection    hierarchy (containment, single parent)
                            and Synaptic relationships (association)
                            from Registry-vocabulary predicates

Collection-to-Knowledge     membership references only (Determination 2)

Collection-to-Engram        membership references only; engram
                            boundaries (ADR-0122) untouched

Collection-to-Perspective   none. Perspectives are interpretation
                            configuration (ADR-0121); they are never
                            members, never attributes, and never
                            children of a collection. A perspective
                            may be *used over* a collection's
                            membership during understanding
                            execution (ADR-0123), but that
                            participation belongs to the
                            understanding layer, not to the
                            collection.
```

### Determination 9 — Discovery and Consumption Contracts

Collections organise and expose the Fabric; they do not perform
discovery, contradiction resolution, persistence or durability.

**Standing principles ratified for all consumers:**

```text
Pre-understanding filter    collection visibility acts as a
                            pre-understanding filter on the Fabric
                            and directly influences discoverability
                            and traversability (F8-D7, F:8.6).
                            Visibility operates before
                            Understanding, Discovery and Traversal;
                            enforcement belongs to the governance
                            Visibility instrument (Determination 3).

Optional accelerators       collections are accelerators and entry
                            points (finding F:8.7), never
                            mandatory boundaries — discovery must
                            operate directly against the Fabric;
                            visibility, not collection existence,
                            defines reachability

Multi-collection            an artefact may be visible through one
collection visibility       collection while simultaneously held
                            by a non-visible collection; the union
                            or intersection semantics for such
                            cases are enforcement semantics of the
                            governance Visibility instrument
                            (ADR-0124) and discovery filtering
                            (CAND-0130), explicitly routed there.
                            This ADR fixes only the ratified
                            principle: visibility operates as a
                            pre-understanding filter; non-visible
                            collections are boundaries within that
                            filter (F:8.6)

Registry concern            collection discovery is primarily a
                            Registry concern (F8-D9): RegistryHub
                            surfaces collection discoverability
                            subject to governance and visibility

Interest, not membership    subscription represents interest in a
                            collection (F8-D10): subscribers observe
                            membership, assertion, engram, lifecycle
                            and governance events subject to
                            visibility, and gain no stewardship,
                            membership or governance authority
```

**Successor consumption map:**

```text
CAND-0130   Discovery Model
            consumes: the Governance Filter → Collection Filter →
            Discovery ordering (collection filter consumes
            membership + visibility policy); collections as
            optional accelerators; collection discoverability as a
            Registry concern; receives F8-OQ2 (collection
            recommendation/ranking model) as routed owner.

CAND-0132   Discovery Ranking Strategy Model
            consumes: collection Name/Description/Purpose/Scope as
            ranking-eligible metadata; receives no authority over
            membership or governance.

CAND-0137   Mesh Re-Evaluation and Contradiction
            consumes: collections are not evidence of truth;
            contradiction and re-evaluation operate on fabric
            artefacts, and membership follows artefact outcomes
            only through recorded curation acts. Membership is
            never auto-mutated by re-evaluation (no-auto-invalidation
            discipline preserved — membership change remains a
            stewardship/governance act).

CAND-0139   Knowledge Exchange Modes and Agreements
            consumes: collection identity, scope and lineage as the
            exchange unit for collection-bearing exchanges;
            cross-mesh collection federation remains deferred
            (F8-FC7) to the exchange/foundation ADRs.

CAND-0143   Persistence and Recovery
            consumes: collection records and membership references
            persist within Lattice storage; recovery must restore
            identity, membership, lineage and configuration;
            membership references are authoritative for membership
            and must survive recovery.

CAND-0144   Operational Durability
            consumes: visibility enforcement availability
            expectations and subscription event delivery as
            operational concerns; receives the operational half of
            F8-OQ3 (event delivery mechanics).

CAND-0116   Declaration, Storage and Execution Independence
            (optional track) — consumes collections for registry
            discovery of declared artefacts, per the register
            dependency record.
```

### Determination 10 — Open-Question Dispositions, Successor Map and Boundary Preservation Record

Every source open question and future concern carries an explicit
class and owner. None is silently resolved.

```text
F8-OQ1  Resolved      Determination 6 — defaults are
        (default      attribution-time inputs; artefact behaviour
        resolution)   overrides collection defaults; no
                      cross-collection default state exists.

F8-OQ2  Routed        CAND-0130 (Discovery Model) —
        (recommendation, ranking, suggestion, popularity are
        discovery behaviour).

F8-OQ3  Partially     Interest registration ratified here
        resolved      (Determination 9). The full subscription
        (eventing)    eventing model (notifications, triggers,
                      understanding activation, persona updates)
                      is Explicitly Deferred to the optional
                      Eventing ADR identified in the authoring
                      backlog; operational delivery mechanics to
                      CAND-0144. Interim boundary fixed: subscribers
                      gain no authority; all events are visibility-
                      constrained.

F8-OQ4  Resolved      Determination 8 — collections participate
        (relationship as first-class relationship participants;
        vocabulary)   predicate meaning is owned by the Registry
                      under ADR-0119; containment is a hierarchy
                      reference, never a relationship; any
                      collection-specific entries flow through the
                      ratified Registry vocabulary process.

F8-OQ5  Resolved      Determination 8 — one parent / many children,
        (hierarchy)   acyclic. Multi-parent (DAG) models Explicitly
                      Deferred: reopenable by a future
                      organisational-architecture ADR only upon a
                      ratified multi-parent demand; not silently
                      dropped.

F8-FC1  Deferred      Multiple lattices, cross-lattice and
                      federated collections — to the distributed-
                      fabric and exchange foundations (CAND-0134,
                      CAND-0139).

F8-FC2  Routed        Collection recommendation services —
                      CAND-0130 (with F8-OQ2).

F8-FC3  Deferred      Collection provider model (local/distributed/
                      mesh-managed) — an implementation-form concern;
                      deferred to the operations wave; storage
                      neutrality (ADR-0120) preserved meanwhile.

F8-FC4  Deferred      Dynamic continuously-evaluated membership —
                      requires ratified discovery goals (CAND-0130)
                      and governance policy mechanics (GOV
                      programme, F7-OQ1/OQ5); deferred to their
                      completion.

F8-FC5  Routed        Governance-aware collection discovery —
                      the CAND-0130 / ADR-0124 interplay; the
                      governance bounds are fixed here
                      (Determination 5), discovery mechanics are
                      CAND-0130's.

F8-FC6  Deferred      Collection analytics — outside the
                      organisation layer's architectural
                      responsibility; deferred without an owner
                      until a consuming ADR claims it.

F8-FC7  Deferred      Cross-mesh collection federation —
                      CAND-0139/CAND-0140 (exchange and federation
                      trust).

F7-OQ6  Resolved      Determination 5 — Collection Governance
        (routed       Profile; variation of configuration within
        from          one Governance Framework; zero variation of
        ADR-0124)     authority. Discharged without reopening
                      governance identity, authority or acceptance
                      semantics.
```

**Boundary preservation record** — ratified invariants consumed
unchanged:

```text
ADR-0118    Relationships remain independent artefacts;
            membership never transfers ownership.
ADR-0120    Storage represents; it does not define. No storage
            technology is selected herein.
ADR-0121    Perspective ≠ Collection, unchanged. Collections are
            not interpretation artefacts.
ADR-0122    Engram = What Is Understood, unchanged. Collections
            are not understanding artefacts.
ADR-0123    Understanding Event = Execution Construct, unchanged.
            Collections are not execution constructs.
ADR-0124    Governance = Authority Fabric, unchanged. Collections
            participate in governance; they possess no inherent
            governance authority.
```

## Non-Goals

Do not define (owned elsewhere):

```text
Discovery algorithms, ranking, search behaviour, recommendation
    → CAND-0130 / CAND-0132

Contradiction resolution, mesh re-evaluation behaviour
    → CAND-0137

Knowledge, relationships, vocabulary, perspectives, lenses,
engrams, understanding events, governance
    → ADR-0116/0117/0118/0119/0121/0122/0123/0124

Storage engines, databases, indexes, physical persistence
technologies
    → implementation concerns (ADR-0120 discipline)

Policy schemas, precedence mechanics, RBAC, workflow automation
    → GOV programme / CAND-0136 (ADR-0124 discipline)
```

## Consequences

### Benefits

```text
A ratified organisation layer: grouping, curation and navigation
become architectural facts rather than per-implementation
conventions.

Zero-duplication organisation: One Assertion / Many Collections /
No Duplication preserves ADR-0116 canonicality and Fabric
single-authority.

Governance variation without fragmentation: per-collection policy
variation is expressible through the Collection Governance Profile
while authority remains singular (ADR-0124).

Discovery, exchange, persistence and durability consumers receive
stable contracts (Determination 9), unblocking Waves 7–10.

Historical integrity: lineage, membership history and independent
lifecycles make organisational evolution auditable without
epistemic side effects.
```

### Costs

```text
A new first-class artefact class with its own lifecycle,
stewardship and governance participation must be implemented,
persisted and audited.

Governance Profile configuration adds a governance surface that
must be reviewed, versioned and audited per collection.

Typed membership and the containment/membership/relationship
three-way split impose validation obligations (type checks,
acyclicity, single-parent enforcement) on every curation path.

Membership history retention imposes permanent storage and audit
overhead proportional to curation activity.
```

### Trade-offs

```text
Single-parent hierarchy is deliberately less flexible than DAG
models in exchange for unambiguous aggregation and cycle
freedom; the deferral is recorded, not forgotten (F8-OQ5).

Typed membership excludes some intuitively "collectable" things
(perspectives, vocabulary, understanding events) in exchange for
clean ownership boundaries; association remains available through
the ratified relationship model where genuinely needed.

Defaults-as-attribution-inputs is deliberately weaker than
persistent per-collection behaviour in exchange for eliminating
cross-collection conflict resolution entirely (F8-OQ1).
```

## Risks

```text
R-1  Profile sprawl: many collections with divergent profiles could
     erode governance coherence.
     Mitigation: one Governance Framework is a ratified invariant;
     precedence mechanics route to CAND-0136; profile classes are
     bounded by ADR-0124's ratified policy classes.

R-2  Membership staleness: query-derived memberships may drift from
     the queries that produced them.
     Mitigation: ratified as intended behaviour (F:8.13 — queries
     need not persist); Membership Rules and review obligations
     surface drift as a stewardship concern.

R-3  Visibility misconfiguration: an over-permissive Visibility
     Policy could expose artefacts beyond intent.
     Mitigation: enforcement is fabric-side under the Visibility
     instrument (ADR-0124); profiles are governance-reviewable
     configuration.

R-4  Hierarchy rigidity: single-parent containment may not fit
     every organisational need.
     Mitigation: association via Registry-vocabulary relationships
     remains available; the DAG deferral is recorded with a
     reopen condition.

R-5  Authority confusion: the Collection Owner role name may be
     misread as artefact-inherent authority.
     Mitigation: Collection ≠ Authority is a ratified boundary
     principle; the role is an actor-held governance role per
     ADR-0124.
```

## Alternatives Rejected

### AR-1 — Collection As Storage Partition (OC-1)

Why not: membership-as-storage would duplicate or relocate
authoritative artefacts, violating ADR-0116 canonicality, ADR-0120
neutrality and the independently-addressable-artefacts finding. It
would also make collection lifecycle transitively mutate member
availability — exactly what F8-D8 forbids.

### AR-2 — Collection As Knowledge Artefact (OC-2)

Why not: making membership part of the knowledge record turns every
curation act into a knowledge mutation, collapses the
membership/knowledge boundary (F:8 Addendum A), and gives collections
epistemic standing they must never have.

### AR-3 — Collection As Governance Authority (OC-3)

Why not: authority is owned by the Authority Fabric (ADR-0124).
Per-collection authority would fragment the single governance
surface, contradict F7-OQ6's routing intent, and recreate the
ownership ambiguity ADR-0124 eliminated. Variation must be
configuration, not authority.

### AR-4 — Collection As Interpretation Or Understanding Artefact (OC-4)

Why not: ADR-0121/0122/0123 own interpretation, understanding and
execution respectively. A collection must be valid before any
interpretation or understanding has ever occurred; folding it into
those layers would break empty-collection validity and re-open
settled boundaries.

### AR-5 — Permissive Untyped Membership With Multi-Parent Hierarchies (OC-5)

Why not: untyped membership imports registry, interpretation and
execution artefacts into the organisation layer; multi-parent
hierarchies create ambiguous aggregation and cycle risk with no
ratified demand. Typed membership and single-parent containment cost
less and preserve every ratified boundary.

## Follow-On Considerations

```text
F-1  CAND-0130 (Discovery Model) is the next-wave consumer: it must
     author the Governance Filter → Collection Filter → Discovery
     ordering, receive F8-OQ2/F8-FC2, and define multi-collection
     visibility filtering semantics (Determination 9).

F-2  The optional Eventing ADR owns subscription eventing (F8-OQ3
     remainder); CAND-0144 owns operational delivery. Until then,
     subscription remains ratified as interest registration only.

F-3  The GOV programme owns formal policy schemas, precedence
     mechanics (with CAND-0136) and cross-collection governance
     machinery that the Collection Governance Profile consumes.

F-4  CAND-0139/CAND-0140 own cross-mesh collection federation
     (F8-FC7, F8-FC1).

F-5  Dynamic membership (F8-FC4) becomes authorable once CAND-0130
     discovery goals and GOV policy mechanics are ratified.

F-6  Collection analytics (F8-FC6) has no owner; a future
     commission must claim it explicitly if pursued.

F-7  Multi-parent hierarchy (F8-OQ5 remainder) reopens only via a
     future organisational-architecture ADR upon ratified demand.

F-8  The Addendum A data model in the source material is a working
     model, "Not Final": the responsibility-grade structure in
     Determination 6 is the ratified replacement; field-level
     materialisation belongs to persistence consumers.
```
