
ADR-0126
Discovery Model

Status: Ratified
 Date: 2026-11-11
 Category: Knowledge Fabric Architecture — Discovery and Retrieval Model
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model); ADR-0123 (Understanding Model); ADR-0124 (Governance Stewardship Model); ADR-0125 (Collection Model)
 Blocks: None (authorises CAND-0131, CAND-0132, CAND-0137, CAND-0139, CAND-0143, CAND-0144 and future discovery-layer ADRs)
 Source Candidate: .fugue/work/adr-candidates/CAND-0130-discovery-model.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-11)
 Numbering: Promoted as ADR-0126 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0126 Authority Disposition (ECOS-F Architecture Authority, 2026-11-11) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0126; authority findings A-01…A-12 satisfied with no ratification-blocking, promotion-impacting or dependency-impacting findings; F8-OQ2 (routed from ADR-0125) recorded Resolved herein; F8-FC2 (routed from ADR-0125) recorded Partially Resolved — the boundary is fixed herein and engine mechanics route to CAND-0132; the multi-collection visibility semantics and the Governance Filter → Collection Filter → Discovery ordering obligation recorded Resolved; F9-OQ1 and F9-OQ4 recorded Resolved; F9-OQ2, F9-OQ3 and F9-OQ5 recorded Routed (CAND-0132, CAND-0131, CAND-0131); F9-FC1, F9-FC3, F9-FC4, F9-FC6, F9-FC7 and F9-FC8 recorded Deferred with named venues or conditions; F9-FC2 recorded Partially Resolved; F9-FC5 recorded Deferred without an owner until explicitly claimed; the CAND-0132 title divergence recorded as a register-level matter requiring authority reconciliation prior to CAND-0132 commissioning; numbering policy reaffirmed (CAND-0130 → ADR-0126 accepted and intentional)
    - `.fugue/work/adr-candidates/CAND-0130-discovery-model-quality-review.md` (quality assessment: 49/50 PASS; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical/Major findings; Minor findings F-1 (Determination 8 structure-block column-wrap ambiguity, rewritten as explicit vertical enumerations of the nine ratified responsibilities) and F-2 (Understanding → Engrams scope mapping presented without inline rationale, rationale added after the scope table) both remediated during authoring before review close; Observations O-1 (CAND-0132 title divergence — ECOS-F-01 titles CAND-0132 the Discovery Ranking Strategy Model while the authoring commission additionally directs a subscription consumption contract against it) and O-2 (single-lattice assumption correctly fenced, R-4/F-5) recorded)
    - `.fugue/work/adr-candidates/CAND-0130-discovery-model-readiness-determination.md` (readiness determination: Category C — Ready For Ratification; all determination questions D-01…D-12 satisfied; disposition recommendation Recommend Ratification; promotion target ADR-0126 confirmed as the next free corpus identifier; successor guidance recorded for CAND-0132, CAND-0139 and future discovery-layer ADRs; the CAND-0132 title divergence recorded as register-level and non-blocking, requiring authority reconciliation before CAND-0132 commissioning)
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; Understanding operates at the Lattice layer; stewardship boundaries are the seam map for all subsequent ADRs)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge; self-contained and globally authoritative; One Assertion, Many Interpretations; discovery results are references and discovery never mutates knowledge)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status belongs to knowledge; behaviour profiles Deterministic/Governed/Experiential/Adaptive; confidence classes are knowledge-side disciplines consumed as read-only ranking inputs)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent artefacts; linkage is service-mediated and never embedded; traversal consumes relationships without owning them; Synaptic strength is a ranking input surface)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; RegistryHub stewards definitions, Governance accepts definitions; discovery never interprets predicate meaning)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — storage represents, never defines; materialised forms are non-authoritative; no storage technology is selected herein)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; Perspectives and Lenses are registered interpretation configuration artefacts; perspective preferences apply in discovery as filters and provenance, never interpretation)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; Engram Acceptance State distinct from Fact Status; Engram Priority is an engram-side metadata surface consumed as a ranking input; discovery never creates Engrams)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — Understanding Event as canonical execution construct; Understanding Event execution is not Governance; the Understanding Input contract (Discovery Tree, Current Activation State, Candidate Set, Perspectives, Lens Chain, Reasoning Goal, Understanding Strategy) is the ratified handoff discovery discharges at pipeline stage 5; F9-OQ1 Discovery Goal / Understanding Goal relationship owned by CAND-0130 and resolved herein)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — Governance = Authority Fabric; Four-Zone Stewardship Model; Admissibility ≠ Acceptance; six authority classes and four governing instruments (Visibility, Promotion, Challenge, Delegation); Visibility = who may see what, an independent axis from Ownership and Stewardship; role-based authority, identity-based attribution; Determination 10 successor map — CAND-0130 consumes governance bounds on discovery; the governance filter precedes discovery and discovery cannot self-authorise)
    - `docs/adr/ADR-0125-collection-model.md` (ratified — Collection = Scope And Purpose; organisation artefact class; typed membership; Membership ≠ Ownership; Collection ≠ Authority; single-parent acyclic hierarchy; Determination 9 standing principles — collection visibility is a pre-understanding filter operating before Understanding, Discovery and Traversal; collections are optional accelerators, never mandatory boundaries — visibility, not collection existence, defines reachability; multi-collection visibility union/intersection semantics and the Governance Filter → Collection Filter → Discovery ordering obligation routed to CAND-0130 and discharged herein; F8-OQ2 and F8-FC2 routed here)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0130 entry — scope: Pathfinder primary; Governance Framework filters, Lattice, Synaptic, Synthesis contract; confidence: settled principles and boundary; structures Provisional (candidate schemas); goal relationship Open (F9-OQ1); provenance detail Open (F9-OQ4); provider architecture Future (F9-FC6); dependency on CAND-0117/0119/0123/0128/0126/0124)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (Discovery family assignment)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (CAND-0130 blocked by CAND-0128 and CAND-0124; aligned with CAND-0117/0119/0123/0126; consumers CAND-0131, CAND-0132)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (Wave 7 — Discovery positioning; CAND-0130 fixes the Pathfinder boundary and the Understanding Input contract consumption; sessions/activation/snapshots split to CAND-0131; ranking strategies split to CAND-0132)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/discovery-model.md` (F:9 primary source, read in full — §2 foundational principle: Discovery represents Candidate Knowledge Construction; Discovery is not Search, Understanding, Storage, Explanation or Interpretation although it may participate in all; Discovery purpose — Locate Knowledge, Traverse Meaning, Construct Context, Assemble Candidate Sets, Prepare Understanding Inputs; §3/F:9.1 Discovery is the progressive construction of contextual knowledge states through query, traversal, activation and context accumulation; Discovery finds, Understanding interprets, Persona communicates; model ordering Discovery Request → Governance Filter → Collection Filter → Discovery → Candidate Set → Understanding → Response; §4 Discovery Request candidate structure; §5/F:9.2 Discovery Scope a first-class concern; §6 Discovery Goals distinct from Understanding Goals; §7/F:9.3 ranking is strategy-driven with no single ranking model; §8 Discovery Results are candidate sets rather than Understanding outputs; §9 materialisation policies Transient/Session/Persisted/Collection; §10–16 sessions, activation states, chains, trees, accumulation, decay, snapshots; §17/F:9.5 Discovery Traversal is iterative Discovery; §18/F:9.6 Collections are optional Discovery accelerators rather than mandatory boundaries; §19/F:9.10 Discovery Provenance explains why artefacts appeared in candidate sets; §20 Discovery Storage; §21/F:9.7 Understanding consumes Discovery outputs — Understanding Input contract; §22 model diagram; Findings F:9.1–F:9.14; Addendum A Activation Chain Semantics (Candidate Model — reconciled at CAND-0131 authoring); Open Questions F9-OQ1–OQ5; Future Concerns F9-FC1–FC8)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/collection-model.md` (F:8 — §9/F:8.6 visibility as pre-understanding filter; relationship traversal constrained by collection visibility; §11/F:8.7 collection discovery primarily a Registry concern subject to governance and visibility; §10 hierarchies — parent queries may aggregate child results)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/governance-model.md` (F:7 — §3/F:7.1 Governance determines authority, trustworthiness, visibility and acceptance, never creates artefacts; §6/F:7.3 Ownership/Stewardship/Visibility independent axes; §13/F:7.10 policy-driven automation)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2 — stewardship split; behaviour models as discovery-consumable metadata surfaces)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-ontology.md` (ontology summary — discovery placement in the artefact taxonomy and stewardship roles)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (fabric stack positioning; single logical Lattice assumption; distributed discovery deferred to distributed fabric discussions)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/operational-model.md` (F:12 — knowledge lifecycle signals; operational storage does not participate in authoritative knowledge governance)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/understanding-model.md` (F:6 — Understanding Input consumption; understanding consumes discovery outputs; goal classes)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/engram-model.md` (F:5 — Engram boundary consumed; Engram Priority ranking surface)
    - ECOS-F ADR Authoring Commission — CAND-0130 Discovery Model (architect direction, 2026-11-11) — authorising commission; directs the ten required outcomes, the mandatory routed concerns (F8-OQ2, F8-FC2, multi-collection visibility semantics, the Governance Filter → Collection Filter → Discovery ordering obligation, and ADR-0124 Visibility instrument consumption), immutable constraints from ADR-0122/0123/0124/0125, explicit non-goals and AC-01…AC-10; the reviewed ECOS-F extraction package (ECOS-F-01…05) fulfils the analysis-package role for this commission
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0130 is promoted as
ADR-0126, accepting the continuing candidate/corpus offset. No candidate
numbered CAND-0129 appears in the ECOS-F-01 register; the identifier
holds no reservation and no dependency. The optional-track candidate
CAND-0116 (Declaration, Storage and Execution Independence — not yet
drafted) retains no reserved corpus identifier and shall receive the
next available corpus identifier at the time of its ratification.


## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-11 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion
Status: AUTHORISED as ADR-0126; Effective Date: 2026-11-11). Promoted from
`.fugue/work/adr-candidates/CAND-0130-discovery-model.md` per the
promotion authorisation. The two Minor quality-review findings (F-1,
structure-block column-wrap ambiguity in the Determination 8 structures,
rewritten as explicit vertical enumerations; F-2, missing inline rationale
for the Understanding → Engrams scope mapping, rationale added) were
remediated during authoring before review close; no promotion-time
editorial applications of architectural substance were outstanding.

This ADR refines ADR-0124 and ADR-0125 and consumes ADR-0115, ADR-0116,
ADR-0117, ADR-0118, ADR-0119, ADR-0120, ADR-0121, ADR-0122 and ADR-0123.
It must not redefine assertion canonicality, Fact Status and
behaviour-profile discipline, relationship ownership and independence,
vocabulary meaning, the storage contract, the Perspective and Lens
model, Engram identity, the Understanding Event model, the Authority
Fabric, or Collection identity as Scope And Purpose with
Membership ≠ Ownership and Collection ≠ Authority. Successor ADRs
(CAND-0131, CAND-0132, CAND-0137, CAND-0139, CAND-0143, CAND-0144 and
future discovery-layer ADRs) refine this ADR's discovery model and must
not redefine Discovery = Candidate Knowledge Construction, the capability
identity (Discovery is not an artefact class, a governance authority or
an execution construct), the canonical pipeline Governance Filter →
Collection Filter → Discovery Execution → Candidate Set → Understanding
Input (canonical, non-reorderable, monotonic narrowing, fail-closed),
the multi-collection visibility enforcement semantics (scope intersects,
visibility unions, denial fails closed), the five provenance classes
(Match Basis, Scope Basis, Traversal Path, Filter Trail, Ranking
Selection), the nine ranking input surfaces as read-only metadata, or
the ranking must-not boundary without an explicit amendment to this
record. F9-OQ1 (Discovery Goal registry) and F9-OQ4 (result
explainability) are resolved herein; F9-OQ2 is routed to CAND-0132;
F9-OQ3 and F9-OQ5 are routed to CAND-0131; F9-FC1, F9-FC3, F9-FC4,
F9-FC6, F9-FC7 and F9-FC8 are deferred with named venues or recorded
conditions; F9-FC2 is partially resolved with the boundary fixed herein
and engine mechanics deferred; F9-FC5 is deferred without an owner until
explicitly claimed by a consuming ADR. No successor may assume their
resolution. The CAND-0132 title divergence (ECOS-F-01 titles CAND-0132
the Discovery Ranking Strategy Model; the authoring commission
directs a subscription consumption contract against it; the readiness
commission labels it Subscription Model) is a register-level matter
requiring authority reconciliation before the CAND-0132 authoring
commission issues; the two contracts are architecturally independent
and no semantic conflict arises.

## Context

The foundation, interpretation, understanding, governance and
organisation layers are ratified:

```text
ADR-0116   Knowledge Assertion Model          — what is known
ADR-0118   Relationship Model                 — how knowledge connects
ADR-0119   Relationship Vocabulary            — what connections mean
ADR-0120   Relationship Storage Representation — how connections persist
ADR-0121   Perspective and Lens Registry      — why and how understanding occurs
ADR-0122   Engram Model                       — what is understood
ADR-0123   Understanding Model                — how understanding occurs
ADR-0124   Governance Stewardship Model       — who governs the fabric
ADR-0125   Collection Model                   — how artefacts are organised
```

The architecture now possesses ratified answers for knowledge, meaning,
interpretation, understanding, governance and organisation. It does not
yet possess a ratified model describing:

```text
How Artefacts Are Found

How Discovery Works

How Discovery Boundaries Apply

How Discovery Consumes Visibility

How Discovery Consumes Collection Structure

How Discovery Produces Results
```

The ratified corpus already anticipates discovery:

```text
ADR-0123    Understanding consumes discovery outputs rather than
            performing discovery; the Understanding Input contract
            names its discovery-side inputs
ADR-0124    Discovery consumes governance bounds on discovery and
            classification; the Visibility instrument governs
            what may be seen
ADR-0125    Collections participate in discovery as optional
            accelerators; visibility is a pre-understanding
            filter; the multi-collection visibility semantics and
            the Governance Filter → Collection Filter → Discovery
            ordering are routed here
CAND-0131   Discovery context structures (sessions, activation
            states, trees, snapshots) await the discovery
            foundation
CAND-0132   Ranking strategy structures await the discovery
            foundation
```

but no authoritative architectural definition of Discovery exists. The
source material (`discovery-model.md`, F:9) carries a settled
principle set and boundary (F:9.1–F:9.14), candidate structures, five
open questions and eight future concerns awaiting architectural
ratification.

This ADR supplies that definition.

## Problem Statement

The Knowledge Fabric requires a ratified discovery layer that:

1. Constructs candidate knowledge sets through query, traversal,
   activation and context accumulation without ever becoming Search,
   Understanding, Storage, Explanation or Interpretation.
2. Consumes governance visibility as a precondition rather than
   owning, redefining or bypassing it — with the
   Governance Filter → Collection Filter → Discovery ordering made
   canonical.
3. Consumes collections as optional accelerators and organisational
   scope without making them mandatory discovery boundaries or
   transferring authority to them.
4. Resolves multi-collection visibility semantics (union,
   intersection, conflict handling) as enforcement consumption of the
   governance Visibility instrument — fail-closed, with no
   downstream stage able to widen visibility.
5. Establishes recommendation, ranking, suggestion and popularity as
   bounded discovery behaviour — strategy-driven, non-mutating,
   incapable of influencing acceptance, authority or trust.
6. Ratifies the discovery side of the Understanding Input contract —
   discovery guarantees relevant candidate knowledge; understanding
   guarantees interpretation.
7. Establishes requests, results, scopes, goals and provenance at
   responsibility grade, storage-neutral, ready for the discovery
   context, ranking, subscription, re-evaluation, persistence and
   durability consumers.

Without this model, understanding has no ratified input source,
collections have no ratified discovery participation semantics, the
routed visibility and ordering obligations from ADR-0125 remain
undischarged, and the discovery-family ADRs (CAND-0131, CAND-0132)
have no foundation to author against.

## Decision Drivers

```text
DD-1  Discovery constructs candidate knowledge; it never creates
      Understanding (F:9.1, F:9.7)
DD-2  Governance visibility precedes discovery; discovery consumes
      the Visibility instrument, never owns it (ADR-0124, ADR-0125)
DD-3  Collections are optional accelerators, never mandatory
      boundaries; discovery must operate directly against the
      Fabric (F:9.6, ADR-0125)
DD-4  Discovery is context accumulative and path-sensitive, not
      stateless query answering (F:9.4)
DD-5  Ranking is strategy-driven; no single ranking model exists
      (F:9.3)
DD-6  Results are reference-based candidate sets; canonical
      artefacts are never copied or mutated (ADR-0116, ADR-0120)
DD-7  Storage neutrality — structures at responsibility grade;
      no technology selected (ADR-0120)
DD-8  Every routed concern from ADR-0124 and ADR-0125 must be
      discharged without boundary leakage
```

## Options Considered

### OC-1 — Discovery As Search Endpoint

Treat discovery as a thin search interface over the Fabric: query in,
results out, no session, no context, no pipeline.

Why interesting: minimal surface; trivially implementable; matches
familiar search-engine mental models.

### OC-2 — Discovery As Stateless Query Service

Retain query semantics but add scopes, filters and provenance while
keeping discovery stateless: every request evaluated independently.

Why interesting: avoids session-state complexity; horizontally
scalable; preserves result reproducibility.

### OC-3 — Collection-Mediated Discovery

Make collections the mandatory discovery boundary: all discovery is
scoped through collections, inheriting their visibility and governance
profiles.

Why interesting: strong organisational coupling; simple enforcement
story; aligns discovery reachability with curation.

### OC-4 — Discovery As Understanding Subsystem

Fold discovery into the understanding layer as the candidate-set
construction phase of the Understanding Event.

Why interesting: one pipeline; the Understanding Input contract
becomes an internal handoff; no separate discovery identity to
govern.

### OC-5 — Ungoverned Discovery Fabric

Let discovery operate directly over the Fabric with visibility and
policy applied as post-discovery result filtering.

Why interesting: maximises discovery performance; defers governance
cost to the result stage; simple pipeline.

### OC-6 — Capability-Model Discovery With Precedence Pipeline, Union Visibility And Strategy-Driven Ranking (Selected)

Define Discovery as a first-class architectural capability — the
progressive construction of contextual candidate knowledge states —
exercised through Discovery Requests within the canonical pipeline
Governance Filter → Collection Filter → Discovery execution →
Candidate Set. Visibility is consumed from the governance Visibility
instrument as a fail-closed precondition; collections participate as
optional accelerators and organisational scope with union visibility
semantics; ranking is strategy-driven and bounded; results are
reference-based candidate sets with responsibility-grade provenance;
and the discovery side of the Understanding Input contract is
ratified as the handoff to ADR-0123. Context structures (sessions,
activation states, trees, snapshots) are authored by CAND-0131;
ranking strategy structures by CAND-0132.

## Decision

The architecture adopts OC-6. Ten determinations establish the
Discovery Model.

### Determination 1 — Discovery Identity

**Discovery is the progressive construction of contextual candidate
knowledge states through query, traversal, activation and context
accumulation** (F:9.1).

Discovery is ratified as a first-class **architectural capability**
of the Knowledge Fabric — not an artefact class, not a governance
authority, not an execution construct. The capability is exercised
through Discovery operations and produces first-class artefacts
(requests, results and — authored by CAND-0131 — context structures).
Discovery is:

```text
Discovery   =   Candidate Knowledge Construction

not Search            although search-like matching may
                      participate within it
not Understanding     although it prepares Understanding inputs
not Storage           although its artefacts may be materialised
not Explanation       although it produces provenance
not Interpretation    although it may apply perspective
                      preferences as filters
```

**Purpose** — Discovery exists to:

```text
Locate Knowledge
Traverse Meaning
Construct Context
Assemble Candidate Sets
Prepare Understanding Inputs
```

**Principle:**

```text
Discovery    finds
Understanding interprets
Persona      communicates
```

**Stewardship.** Discovery is stewarded within the Discovery layer
(brand: Pathfinder, per ECOS-F-01 nomenclature). The Discovery layer
owns discovery behaviour — requests, scopes, goals, ordering,
results, provenance and ranking boundaries. It does not own what it
consumes:

```text
Knowledge          ADR-0116
Relationships      ADR-0118
Meaning            ADR-0119
Storage contract   ADR-0120
Interpretation     ADR-0121
Engrams            ADR-0122
Understanding      ADR-0123
Governance         ADR-0124
Collections        ADR-0125
```

**Lifecycle position.** Discovery sits between organisation and
understanding in the canonical flow:

```text
Governance Filter → Collection Filter → Discovery →
Candidate Set → Understanding → Response
```

**Relation to Understanding.** Discovery creates candidate knowledge
sets; it never creates Understanding (F:9.1, F:9.7). A discovery
operation is not an Understanding Event (ADR-0123) and possesses no
execution semantics of that layer.

**Relation to Engrams.** Discovery references and ranks Engrams; it
never produces them (ADR-0122).

**Relation to Governance.** Discovery consumes governance constraints
— visibility, policy, acceptance state — and never owns, redefines or
grants governance authority (ADR-0124). Governance never creates
discovery artefacts; it constrains their reachability.

**Relation to Collections.** Collections participate in discovery as
optional accelerators and organisational scope; discovery consumes
collection structure and never redefines it (ADR-0125).

### Determination 2 — Discovery Request Model

Every discovery operation begins with a **Discovery Request**. A
request establishes intent; it does not perform Understanding.

The Discovery Request is ratified at responsibility grade with the
following representation responsibilities:

```text
Identity              unique request identity
Intent                the query or intent expression
Requester             the acting party
Discovery Goal        what should be found
Discovery Scope       which artefact classes participate
Collection Scope      optional organisational constraint
Perspective Inputs    optional perspective preferences
Ranking Strategy      optional strategy reference
Pagination            result window expectations
Materialisation       result persistence policy
Policy
Visibility Context    the requester's governance visibility
                      context
Metadata              provenance and extension surface
```

**Requester classes** are ratified:

```text
User
Persona
Scena
Understanding Process
External System
```

Requester identity participates in governance attribution — authority
is role-based and attribution is identity-based (ADR-0124). A
requester never carries authority into discovery; the requester's
governance context determines what the Visibility instrument permits
the request to see.

**Discovery Scope** is a first-class discovery concern (F:9.2): not
every request requires every artefact class to participate. Scope
classes are ratified as mappings onto ratified artefact classes:

```text
Assertions      Assertions            (ADR-0116)
Relationships   Relationships         (ADR-0118)
Engrams         Engrams               (ADR-0122)
Collections     Collections           (ADR-0125)
Knowledge       Assertions + Relationships
Understanding   Engrams
Everything      all participating classes
```

Scoping exists to improve efficiency, relevance and traversal
precision. Scope constrains participation; it never widens visibility
— an out-of-scope artefact is merely excluded from participation, and
an in-scope artefact remains subject to the full visibility pipeline.

The Understanding scope maps onto Engrams deliberately: the ratified
understanding artefacts of the Fabric are Engrams (ADR-0122) — no
separate understanding-artefact class exists to scope. The compound
Knowledge and Understanding scopes exist for request concision; they
add no artefact classes beyond their ratified expansions.

**Discovery Goals** describe the objective of discovery and are
ratified as goal types:

```text
Find
Explore
Traverse
Recommend
Recall
Subscribe
Investigate
Expand
```

**F9-OQ1 resolution — Discovery Goal identity.** The Discovery Goal
and the Understanding Goal (Reasoning Goal, ADR-0123) are ratified as
**distinct goal classes** with distinct responsibilities:

```text
Discovery Goal     =  what should be found
Understanding Goal =  what should be explained
```

The Discovery Goal is ratified as a **Registry Artefact class at
responsibility grade**, inheriting the standard Registry model —
identity, versioning, governance, lifecycle, activation, scope,
lineage, ownership, provenance, discovery — exactly as ADR-0123
ratified for the Reasoning Goal and Understanding Strategy classes.
RegistryHub stewards Discovery Goal definitions; Governance accepts
them (ADR-0119 discipline). The formal convergence of Discovery Goals
and Understanding Goals into a shared goal framework is **explicitly
deferred** (F9-FC1): no forced convergence is ratified, and no
successor may assume one. Requests reference goals by Registry
identity; requests do not embed goal definitions.

**Relationship to governance and collections.** A request declares
its Collection Scope and Visibility Context as *inputs* to the
pipeline (Determination 4). The request cannot self-authorise: the
governance filter evaluates the requester's visibility context
against the Authority Fabric's Visibility instrument, independently
of what the request asserts.

### Determination 3 — Discovery Result Model

Discovery produces **Discovery Results**: candidate sets of
references, never Understanding outputs, never value copies.

The Discovery Result is ratified at responsibility grade with the
following representation responsibilities:

```text
Identity               unique result identity
Request Linkage        the originating request identity
Result References      references to Assertions,
                       Relationships, Engrams,
                       Collections (ADR-0116/0118/0122/0125)
Ranking Strategy       the strategy applied, by reference
                       (CAND-0132 structures)
Visibility Context     the visibility context under which
                       the result was constructed
Materialisation Policy Transient / Session / Persisted /
                       Collection
Expiry                 result validity horizon
Provenance             explainability record
                       (Determination 3 provenance classes)
Metadata               extension surface
```

**Reference discipline.** Result references are references to
canonical artefacts (ADR-0116 canonicality, ADR-0120 storage
neutrality). Discovery never copies, mutates, re-derives or embeds
the artefacts it finds. A result containing a reference to an
Assertion makes no claim about that Assertion's acceptance state
beyond what the governance layers already ratified; a result
containing a reference to an Engram makes no claim about that
Engram's Acceptance State.

**Results are candidate sets.** A result is a candidate construction
for downstream consumption — principally by Understanding (ADR-0123)
— and carries no epistemic authority of its own. Discovery results
are not Engrams, not interpretations, not acceptance decisions and
not governance acts.

**Result provenance — F9-OQ4 resolution.** Discovery Provenance
exists to explain why artefacts appeared within candidate sets
(F:9.10). Provenance is ratified at responsibility grade with five
classes:

```text
Match Basis        why the artefact matched — keyword match,
                   semantic participation, goal alignment
Scope Basis        which scope and collection memberships
                   contributed the artefact
Traversal Path     the relationship path by which traversal
                   reached the artefact (references to
                   Relationships, ADR-0118)
Filter Trail       the governance and collection filters
                   applied, including denials
Ranking Selection  the ranking strategy applied and its
                   inputs at selection time
```

Provenance supports explainability, auditability and result
interpretation. The field-level materialisation of provenance is an
implementation and persistence concern (CAND-0143); the five
responsibility classes are the ratified contract. Provenance records
acts on other owners' artefacts — they are discovery-layer records,
never claims about the referenced artefacts themselves.

**Materialisation.** Result materialisation policies are ratified as
classes:

```text
Transient    exists only during request execution
Session      exists for the lifetime of a Discovery Session
             (CAND-0131)
Persisted    stored for future reuse within the Fabric
Collection   result references are attributed into a
             Collection via ADR-0125 membership
```

The query need not persist; the result may persist independently
(F:9.9). Collection-class materialisation participates in ADR-0125
membership — attribution follows collection governance, and
membership never transfers ownership (ADR-0125). Materialised
discovery remains a Knowledge Fabric concern rather than a client
concern (F:9 §20).

### Determination 4 — Discovery Ordering (Canonical Pipeline)

The routed obligation from ADR-0125 is discharged. The canonical
discovery pipeline is ratified:

```text
1. Governance Filter     governance visibility and policy
                         constraints applied first —
                         fail-closed

2. Collection Filter     organisational scoping applied
                         second — narrows; never widens

3. Discovery Execution   query, traversal, activation and
                         context accumulation against the
                         post-filter space

4. Candidate Set         ranked, provenance-stamped result
                         (Determination 3)

5. Understanding Input   handoff to the ratified
                         Understanding Input contract
                         (ADR-0123)
```

**Responsibility boundaries:**

```text
Governance Filter   enforced by the Authority Fabric
                    (ADR-0124) through the Visibility
                    instrument and governance policy —
                    never by discovery itself. Discovery
                    cannot self-authorise.

Collection Filter   applied by discovery, consuming
                    ADR-0125 membership, hierarchy and
                    governance-profile configuration.
                    Collections do not perform the
                    filtering; discovery applies their
                    structure.

Discovery           the Discovery layer's own behaviour —
Execution           matching, traversal, activation,
                    context accumulation, ranking,
                    provenance.
```

**Failure behaviour:**

```text
Governance denial      fail-closed — the artefact is absent
                       from the candidate space; the result
                       is empty or narrowed; the Filter
                       Trail provenance class records the
                       denial. Governance denial is final
                       within the request.

Collection-scope       fail-closed — a request scoped to a
denial                 collection not visible to the
                       requester produces no results through
                       that path; non-visible collections
                       are boundaries within the filter
                       (ADR-0125).

Discovery-stage        failure produces an empty or partial
failure                result with provenance — it never
                       relaxes upstream filters.
```

**Constraint propagation.** Constraint propagation is **monotonic
narrowing**: each pipeline stage may only narrow the candidate space;
no stage may widen, rescue or bypass the constraints of a preceding
stage. Visibility constraints propagate through traversal — a
traversal step cannot reach through a relationship into an artefact
the governance filter excludes; relationship traversal is constrained
by collection visibility (F:8.6) and by artefact-level governance
visibility (ADR-0124).

**Ordering is canonical, not optional.** The
Governance Filter → Collection Filter → Discovery ordering is a
ratified architectural requirement for every discovery operation
operating over the Fabric. No consumer may reorder it. (Post-discovery
consumer-side filtering by downstream layers is not discovery and is
not prohibited; it simply never substitutes for the pipeline.)

### Determination 5 — Collection Participation (F8-OQ2 Resolved)

Collections participate in discovery as **optional accelerators and
organisational scope** — never as mandatory boundaries (F:9.6,
ADR-0125 Determination 9). Discovery must remain capable of operating
directly against the Knowledge Fabric; visibility, not collection
existence, defines reachability.

Ratified participation forms:

```text
Collection Scoping    a request may declare a Collection
                      Scope constraining discovery to the
                      membership of the named collections
                      and, per request semantics, their
                      hierarchy descendants (Determination 6
                      hierarchy participation)

Collection Filtering  the Collection Filter stage applies
                      collection structure — membership,
                      hierarchy, governance-profile
                      configuration — as an organisational
                      constraint; collections do not perform
                      the filtering themselves

Membership           discovery references members through
Participation        ADR-0125 membership references;
                     membership contributes the Scope Basis
                     provenance class; membership never
                     transfers ownership

Hierarchy            collection hierarchy participates as
Participation        organisational structure: scoping to a
                     collection may aggregate its hierarchy
                     descendants per F:8.10, within
                     governance bounds; hierarchy is a
                     containment reference, never a
                     relationship (ADR-0125)

Collection           collections may act as discovery
Acceleration         accelerators — entry points and
                     organisational shortcuts that improve
                     efficiency and relevance; acceleration
                     is an optimisation and never alters
                     visibility, authority or results'
                     epistemic standing

Collection Discovery discovering collections as artefacts is
                     primarily a Registry concern (F8-D9):
                     RegistryHub surfaces collection
                     discoverability subject to governance
                     and visibility; discovery consumes
                     that surface
```

**F8-OQ2 resolution.** Collection participation in discovery —
filtering, scoping, hierarchy, membership and acceleration — is
resolved herein as consumption of ADR-0125 structure within the
canonical pipeline. Collections participate; they do not own
discovery behaviour. No collection semantics are redefined.

**F8-FC5 boundary (governance-aware collection discovery).** The
governance bounds are already fixed by ADR-0125 Determination 5
(Collection Governance Profile — configuration variation permitted,
authority variation prohibited). Discovery consumes those bounds;
the discovery mechanics of governance-aware collection discovery are
owned here and are discharged by Determinations 4 and 5.

### Determination 6 — Visibility Consumption (Multi-Collection Semantics Resolved)

Visibility is consumed, never owned. The governance Visibility
instrument (ADR-0124) defines who may see what; visibility policy
mechanics are authored by CAND-0139. Discovery is an enforcement
consumer:

```text
Visibility precedes discovery — visibility operates as a
pre-understanding filter before Understanding, Discovery and
Traversal (F:8.6, ADR-0125 Determination 9)

The Governance Filter evaluates the requester's visibility
context against the Visibility instrument before any
discovery execution (Determination 4)

Discovery never defines, redefines, grants or widens
visibility policy or authority
```

**Multi-collection visibility semantics — routed resolution.** The
union/intersection semantics routed from ADR-0125 are resolved as
follows:

```text
Membership scope        intersection semantics — a request
semantics               scoped to multiple collections
                        constrains results to artefacts
                        satisfying the stated membership
                        scope: the scope is a conjunction of
                        constraints expressed by the request

Visibility context      union semantics — an artefact held by
semantics               several collections is discoverable
                        when at least one visibility context
                        legitimately exposing it to the
                        requester is satisfied. Multiple
                        collection paths are alternative
                        routes, not cumulative requirements

Direct-fabric           discovery operating without a
semantics               Collection Scope evaluates visibility
                        against the governance instrument
                        alone — collection existence neither
                        grants nor denies reachability
                        (visibility, not collection
                        existence, defines reachability —
                        ADR-0125)

Fail-closed denial      non-visible collections are boundaries
                        within the filter (ADR-0125): a
                        non-visible collection never grants
                        visibility, never rescues a
                        governance-denied artefact, and a
                        request scoped to non-visible
                        collections fails closed

Conflict handling       denial wins at the governance layer
                        and is final within the request; no
                        downstream stage may widen visibility
                        (monotonic narrowing — Determination 4)
```

The ratified summary: **scope intersects, visibility unions, denial
fails closed.** An artefact visible through one collection while
simultaneously held by a non-visible collection remains discoverable
through the legitimate path — the non-visible holding neither denies
the legitimate path nor leaks through it. These are enforcement
semantics of discovery consuming the Visibility instrument; they do
not redefine the instrument, whose policy mechanics remain owned by
ADR-0124 and CAND-0139.

**Traversal constraint.** Relationship traversal is constrained by
collection visibility and artefact-level governance visibility: a
traversal path may not transit through visibility boundaries
(F:8.6). The Traversal Path provenance class records the path
actually taken within the permitted space.

### Determination 7 — Recommendation, Ranking And Suggestion Boundaries (F8-FC2 Resolved)

Ranking is strategy-driven (F:9.3): discovery does not possess a
single ranking model. Different Discovery Requests may apply
different Ranking Strategies over identical candidate sets.

**Ranking inputs.** Ranking consumes ratified metadata surfaces as
inputs — never as authorities:

```text
Confidence              ADR-0117 knowledge-side discipline
Recency                 artefact temporal metadata
Authority               ADR-0124-derived authority metadata
Relationship Strength   Synaptic strength surface (ADR-0118)
Collection Affinity     ADR-0125 organisational metadata
Engram Priority         ADR-0122 engram-side metadata
Novelty                 discovery-observed signal
Popularity              discovery-observed signal
Hybrid                  composition of the above
                        (mechanics — CAND-0132)
```

Ranking inputs are metadata surfaces owned by their originating
layers. Discovery consumes them read-only.

**Recommendation.** Recommendation is a Discovery Goal type
(`Recommend`) producing suggestion results that remain candidate
reference sets with full provenance. A recommendation is a discovery
outcome — never an acceptance act, never a promotion, never a trust
assertion.

**What discovery may do:**

```text
Order candidate sets by strategy references
Consume ranking inputs as read-only metadata surfaces
Produce suggestion results under the Recommend goal
Apply per-request ranking configuration
Record ranking selection in provenance
```

**What discovery must not do:**

```text
Mutate any artefact or ranking input
Alter acceptance, Fact Status, authority or visibility
Treat popularity or novelty as acceptance or trust
signals
Promote artefacts or influence governance review
Perform interpretation or understanding
Create Engrams
Acquire governance authority through ranking position
```

Ranking position is an ordering fact about a result, not a property
of the ranked artefacts. A high-ranked assertion is not a
better-accepted assertion; a popular Engram is not a
better-understood Engram.

**F8-FC2 resolution.** Collection recommendation services are
bounded herein at architectural grade: recommendation is discovery
behaviour under the Recommend goal, subject to the same pipeline,
visibility and provenance disciplines as every other discovery
operation. The mechanics of ranking strategy composition (hybrid,
weighted, composed) — F9-OQ2 — are **explicitly routed to
CAND-0132** (Discovery Ranking Strategy Model), which authors
ranking strategy structures against the input surfaces ratified
here. Advanced recommendation engine architectures remain **deferred**
(F9-FC2 remainder): the boundary is fixed; the engines are not.

### Determination 8 — Discovery Structure

The Discovery Model is ratified at responsibility grade, storage-
neutral. Three structures carry the layer's representation
responsibilities.

**Discovery Request** (Determination 2) — the intent artefact.
Representation responsibilities:

```text
Identity
Purpose
Scope
Constraints
Collection Context
Visibility Context
Governance Context
Lineage
Metadata
```

**Discovery Result** (Determination 3) — the candidate artefact.
Representation responsibilities:

```text
Identity
Purpose
Scope
Constraints
Collection Context
Visibility Context
Governance Context
Lineage
Metadata
```

**Discovery Context** — the evolving contextual state within which
discovery operates. Discovery is not stateless (F:9 §10): it
operates within Discovery Sessions whose structure is authored by
CAND-0131. At responsibility grade, this ADR ratifies the context
responsibilities and their ownership:

```text
Session                 the evolving contextual knowledge
                        journey        → CAND-0131
Activation State        the fundamental unit of
                        discovery context → CAND-0131
Activation Chain        context accumulation across
                        operations     → CAND-0131
Discovery Tree          branching exploratory pathways
                                       → CAND-0131
Snapshot                preserved discovery state
                                       → CAND-0131
Activation Window       contextual control over chains
                                       → CAND-0131
```

The Discovery Context representation responsibilities — identity,
scope, constraints, collection context, visibility context,
governance context, lineage, metadata — apply to all context
structures CAND-0131 authors.

**Discovery guarantees; Understanding guarantees:**

```text
Discovery      guarantees Relevant Candidate Knowledge
Understanding  guarantees Interpretation
```

The Understanding Input contract (ADR-0123) is consumed as the
canonical handoff: Discovery Tree, Current Activation State,
Candidate Set, Perspectives, Lens Chain, Reasoning Goal,
Understanding Strategy. Discovery ratifies its provider-side
obligation to populate the discovery-side inputs of that contract
(Determination 3 result, plus the CAND-0131 context structures);
Understanding consumes them (ADR-0123). Perspectives and Lens Chains
participate as request inputs and provenance classes (perspective
filtering, F:9 §19) — discovery applies perspective preferences as
filters and never interprets.

**No storage technology is selected.** The fabric-side discovery
storage hierarchy (F:9 §20 — Transient Discovery → Materialised
Discovery → Lattice Storage, with user namespaces as temporary
working spaces) is ratified as an architectural concern boundary:
materialised discovery is a Knowledge Fabric concern, not a client
concern. Persistence mechanics belong to CAND-0143.

### Determination 9 — Successor Consumption Contracts

Ratified contracts for the discovery family and downstream consumers:

**CAND-0131 — Discovery Context Model.** Authors Discovery Sessions,
Activation States, Activation Chains, Discovery Trees, Snapshots,
Activation Windows, decay modes and logical/physical pruning against
the request, result and context responsibilities ratified here.
Activation States are immutable; context accumulates; discovery is
path-sensitive (F:9.4). CAND-0131 receives **F9-OQ3** (activation
weighting across states, relationships, collections and engrams) and
**F9-OQ5** (snapshot visibility rules — private, shared, collection,
mesh — consuming ADR-0124 visibility and CAND-0139 mechanics).
Physical pruning is a governance-gated operational concern (F:9.13).

**CAND-0132 — Discovery Ranking Strategy Model.** Authors ranking
strategy structures — ranking types, inputs, weighting rules, tie
breaking — and the composition mechanics for hybrid, weighted and
composed ranking, receiving **F9-OQ2**. Consumes the ranking input
surfaces ratified in Determination 7 as read-only metadata. Ranking
strategies are referenced per request; no hard-coded ranking.

**Subscription consumption.** Discovery ratifies the `Subscribe`
goal type and the query, scope and visibility semantics that
subscription interest registration consumes: subscription interest
is expressed through discovery semantics and remains subject to the
full visibility pipeline. Subscribers gain no authority and observe
only visibility-constrained events (ADR-0125 Determination 9).
*Register note:* ECOS-F-01 titles CAND-0132 as the Discovery Ranking
Strategy Model; this commission additionally directs a subscription
consumption contract against CAND-0132. Both contracts are recorded
here; the numbering/title divergence is an authority-level register
matter, flagged for reconciliation — no semantic conflict arises
because the two contracts are independent.

**CAND-0137 — Mesh Re-Evaluation and Contradiction.** Re-evaluation
is event-driven (ADR-0123 Follow-On F-3). Contract: mesh
re-evaluation may originate Discovery Requests through the ratified
pipeline; discovery results are candidate knowledge states and never
constitute contradiction findings, re-evaluation verdicts or
governance acts. Contradiction semantics remain owned by CAND-0137.

**CAND-0139 — Visibility Model.** Owns visibility policy mechanics
for the ADR-0124 Visibility instrument. Contract: the
scope-intersects / visibility-unions / denial-fails-closed semantics
ratified here are enforcement semantics at the discovery layer;
CAND-0139 authors the policy mechanics those semantics consume
without redefining either side.

**CAND-0143 — Persistence and Recovery.** Materialised discovery
artefacts (results, snapshots, sessions) persist within the fabric
storage hierarchy under ADR-0120 neutrality; recovery of materialised
discovery state is a CAND-0143 concern. The provenance classes and
result structures ratified here are the persistence contract surface.

**CAND-0144 — Operational Durability.** Delivery and operational
mechanics for discovery operations; supports operational retention
policies behind governance-gated physical pruning (F:9.13). Discovery
history preservation is preferred: preserve history, prune
activation, retain lineage, avoid deletion.

**Discovery Goal registry consumption.** Discovery Goal definitions
are Registry Artefacts (Determination 2); their registry governance
follows the ADR-0119/ADR-0123 registry disciplines — RegistryHub
stewards, Governance accepts. The GOV programme's registry policy
mechanics apply when ratified.

### Determination 10 — Open-Question Dispositions, Successor Routing Record and Boundary Preservation Record

Every source open question and future concern carries an explicit
class and owner. None is silently resolved.

```text
F9-OQ1  Resolved      Determination 2 — Discovery Goals and
        (goal         Understanding Goals are distinct Registry
        registry)     Artefact classes; the Discovery Goal is
                      ratified at responsibility grade; shared
                      framework convergence explicitly deferred
                      (F9-FC1).

F9-OQ2  Routed        CAND-0132 (Ranking Strategy Model) —
        (ranking      hybrid, weighted and composed ranking
        composition)  mechanics.

F9-OQ3  Routed        CAND-0131 (Discovery Context Model) —
        (activation   activation weighting across states,
        weighting)    relationships, collections, engrams.

F9-OQ4  Resolved      Determination 3 — five provenance classes
        (result       ratified at responsibility grade (Match
        explain-      Basis, Scope Basis, Traversal Path, Filter
        ability)      Trail, Ranking Selection); field-level
                      materialisation to persistence consumers.

F9-OQ5  Routed        CAND-0131 (snapshot semantics) consuming
        (snapshot     ADR-0124 visibility and CAND-0139 policy
        visibility)   mechanics.

F9-FC1  Deferred      Discovery Goal Framework convergence — a
                      shared goal architecture; deferred until a
                      ratified demand emerges; no successor may
                      assume convergence.

F9-FC2  Partially     Advanced recommendation engines — the
        resolved      boundary is fixed here (Determination 7);
        (engines)     engine architecture remains deferred to
                      CAND-0132 and future demand.

F9-FC3  Deferred      Cross-lattice discovery — single logical
                      Lattice assumed; federated discovery to
                      the exchange foundations (Wave 9).

F9-FC4  Deferred      Distributed discovery execution across
                      nodes/meshes/providers — to the
                      distributed fabric discussions (Wave 8).

F9-FC5  Deferred      Discovery analytics (telemetry, activation
                      analysis, traversal analytics, heatmaps) —
                      outside the discovery layer's architectural
                      responsibility; deferred without an owner
                      until a consuming ADR explicitly claims it.

F9-FC6  Deferred      Discovery provider architecture (graph,
                      collection, semantic, hybrid) — an
                      implementation-form concern; deferred to
                      the operations wave; storage neutrality
                      preserved meanwhile.

F9-FC7  Deferred      Discovery and personas/scenas interaction —
                      future exploration.

F9-FC8  Deferred      Persistent cognitive workspaces (personal,
                      shared, collaborative discovery spaces) —
                      future exploration.

F8-OQ2  Resolved      Determination 5 — collection participation
        (routed       in discovery discharged without redefining
        from          collection semantics.
        ADR-0125)

F8-FC2  Partially     Determination 7 — recommendation, ranking
        resolved      and suggestion boundaries fixed at
        (routed       architectural grade; engine mechanics
        from          deferred (F9-FC2 remainder, CAND-0132).
        ADR-0125)

Multi-   Resolved     Determination 6 — scope intersects,
collection routed     visibility unions, denial fails closed;
visibility            enforcement consumption of the ADR-0124
(routed               Visibility instrument; policy mechanics
from                  remain ADR-0124/CAND-0139.
ADR-0125)

Governance  Resolved  Determination 4 — the canonical pipeline
Filter →              Governance Filter → Collection Filter →
Collection  (routed   Discovery is ratified with monotonic
Filter →    obligation narrowing and fail-closed denial.
Discovery   from
ADR-0125)
```

**Boundary preservation record** — ratified invariants consumed
unchanged:

```text
ADR-0116    Results are references; canonicality preserved;
            discovery never mutates knowledge.
ADR-0117    Confidence and behaviour profiles are consumed as
            ranking inputs; discovery never alters Fact Status.
ADR-0118    Traversal consumes Relationships as independent
            artefacts; linkage is service-mediated, never
            embedded.
ADR-0119    Predicate meaning is Registry-owned; discovery
            never interprets meaning.
ADR-0120    Storage represents; it does not define. No storage
            technology is selected herein.
ADR-0121    Perspective inputs are filters and provenance, never
            interpretation; Perspective ≠ Discovery.
ADR-0122    Engram Priority is a ranking surface; discovery
            never creates Engrams; Engram = What Is Understood,
            unchanged.
ADR-0123    The Understanding Input contract is consumed; a
            discovery operation is not an Understanding Event;
            Understanding Event = Execution Construct,
            unchanged.
ADR-0124    Governance = Authority Fabric, unchanged. The
            governance filter precedes discovery; discovery
            consumes visibility and never owns governance.
ADR-0125    Collection = Scope And Purpose, unchanged.
            Membership ≠ Ownership and Collection ≠ Authority
            remain unchanged; collections participate, they do
            not own discovery.
```

## Non-Goals

Do not redefine:

```text
Assertions
Relationships
Vocabulary
Perspectives
Lenses
Engrams
Understanding Events
Governance
Collections
```

owned by ratified ADRs.

Do not define:

```text
Visibility Policy
Visibility Authority
```

owned by ADR-0124 and CAND-0139.

Do not define:

```text
Mesh Re-Evaluation
Contradiction Semantics
```

owned by CAND-0137.

Do not define:

```text
Discovery Session Structures
Activation State Structures
Snapshot Structures
Pruning Mechanics
```

owned by CAND-0131.

Do not define:

```text
Ranking Strategy Structures
Ranking Composition Mechanics
```

owned by CAND-0132.

Do not define:

```text
Search Engines
Indexes
Databases
Ranking Algorithms
Machine-Learning Models
Runtime Technologies
```

implementation remains out of scope.

## Consequences

**Benefits.**

```text
Discovery becomes a ratified architectural capability with a
settled boundary — the Pathfinder layer can be authored
against fixed semantics rather than inferred ones.

The Understanding Input contract gains its ratified provider
side; the Discovery → Understanding handoff is no longer an
informal understanding-layer assumption.

The routed obligations from ADR-0124 and ADR-0125 are
discharged: the canonical pipeline, multi-collection
visibility semantics, collection participation and
recommendation boundaries all carry explicit ratification.

The fail-closed pipeline gives governance real enforcement
teeth at the discovery boundary while keeping discovery
capable of operating directly against the Fabric.

CAND-0131 and CAND-0132 can author against stable request,
result and context responsibilities.
```

**Trade-offs.**

```text
The pipeline is normative: every discovery operation pays the
governance and collection filter stages, even requests that
would be trivially served without them. This is accepted as
the cost of fail-closed governance.

Union visibility semantics mean reachability is the union of
legitimate paths — requester mental models that assume
collection-scoped denial (intersection everywhere) will
observe broader results than expected. The Filter Trail
provenance class mitigates surprise by recording which
filters applied.

Splitting context structures (CAND-0131) and ranking
strategies (CAND-0132) from this foundation means the
discovery layer is not complete until both author; interim
implementations must respect the ratified boundaries without
the full structures.
```

**Costs.**

```text
Every discovery result carries provenance responsibilities —
storage and computation overhead accepted as the price of
explainability and auditability (F:9.10).

The five-class provenance contract must be maintained across
all discovery paths, including collection-accelerated paths.

The registry artefact status of Discovery Goals adds registry
governance obligations (stewardship, acceptance) to goal
management.
```

## Risks

```text
R-1  Ranking-signal leakage: popularity or novelty could be
     misread as trust or acceptance downstream. Mitigation:
     Determination 7's explicit prohibitions and the
     provenance Ranking Selection class; ranking position is
     an ordering fact, never an artefact property.

R-2  Visibility semantics drift: implementers may conflate
     scope intersection with visibility union, producing
     silent over- or under-exposure. Mitigation: the ratified
     summary (scope intersects, visibility unions, denial
     fails closed) plus the Filter Trail provenance class.

R-3  Discovery scope proliferation: eight goal types and seven
     scope classes may invite combinatorial growth. Mitigation:
     goals and scopes are Registry-governed artefact classes
     and closed enumerations at responsibility grade;
     extension follows the Registry acceptance process.

R-4  Single-lattice assumption: cross-lattice and distributed
     discovery are deferred (F9-FC3/FC4); successors must not
     build on assumed federation semantics. Mitigation:
     explicit deferral with named venues.

R-5  Pipeline bypass pressure: performance optimisations may
     be tempted to fuse or reorder filter stages. Mitigation:
     the ordering is ratified as canonical and non-optional
     (Determination 4); only downstream consumer-side
     filtering is outside the pipeline.
```

## Alternatives Rejected

### AR-1 — Discovery As Search Endpoint (OC-1)

Why not: discovery is not search (F:9 §2). A search endpoint has no
session, no context accumulation, no activation, no traversal and no
provenance contract — every ratified discovery property would be
lost, and the Understanding Input contract would have no provider.

### AR-2 — Discovery As Stateless Query Service (OC-2)

Why not: discovery is context accumulative and path-sensitive
(F:9.4) — Spain → Madrid is not equivalent to Madrid executed
independently. Statelessness would collapse activation chains,
sessions and trees, and contradict the ratified understanding that
discovery constructs contextual knowledge states progressively.

### AR-3 — Collection-Mediated Discovery (OC-3)

Why not: collections are optional accelerators, never mandatory
boundaries (F:9.6, ADR-0125 Determination 9); discovery must operate
directly against the Fabric, and visibility — not collection
existence — defines reachability. Mandatory collection mediation
would transfer organisational structure into discovery authority,
violating Collection ≠ Authority (ADR-0125).

### AR-4 — Discovery As Understanding Subsystem (OC-4)

Why not: discovery creates candidate knowledge sets; it never
creates Understanding (F:9.1, F:9.7). Folding discovery into the
understanding layer would make discovery subject to Understanding
Event execution semantics (ADR-0123), erase the
Discovery-finds/Understanding-interprets separation, and reopen
settled layer boundaries. The Understanding Input contract exists
precisely because the two layers are distinct.

### AR-5 — Ungoverned Discovery Fabric (OC-5)

Why not: visibility is a pre-understanding filter that operates
before Understanding, Discovery and Traversal (F:8.6, ADR-0125);
governance is the Authority Fabric and discovery consumes its
constraints (ADR-0124). Post-discovery filtering would let
discovery execution traverse artefacts the requester may never see,
leak visibility through traversal paths and provenance, and violate
the fail-closed enforcement posture. The Governance Filter →
Collection Filter → Discovery ordering is a routed obligation, not
a design preference.

## Follow-On Considerations

```text
F-1  CAND-0131 (Discovery Context Model) is the immediate
     next-wave consumer: it authors sessions, activation
     states, chains, trees, snapshots, windows and pruning
     against the responsibilities ratified here, and receives
     F9-OQ3 and F9-OQ5.

F-2  CAND-0132 (Discovery Ranking Strategy Model) authors
     ranking strategy structures and composition mechanics,
     receives F9-OQ2, and consumes the ranking input surfaces.
     The ECOS-F-01 register titles CAND-0132 as the Discovery
     Ranking Strategy Model while this commission additionally
     directs a subscription consumption contract against
     CAND-0132; the divergence is recorded in Determination 9
     for authority reconciliation.

F-3  CAND-0139 (Visibility Model) owns visibility policy
     mechanics; the enforcement semantics ratified here must
     remain stable across whatever policy mechanics it authors.

F-4  CAND-0137 (Mesh Re-Evaluation) consumes discovery as a
     candidate-source through the ratified pipeline;
     re-evaluation remains event-driven and never a discovery
     outcome.

F-5  Cross-lattice and federated discovery (F9-FC3, F9-FC4)
     author against the Wave 8 distributed-fabric and Wave 9
     exchange foundations; this ADR's single-lattice
     assumption must be revisited there, not silently extended.

F-6  Discovery analytics (F9-FC5) has no owner; a future
     commission must claim it explicitly if pursued.

F-7  Discovery provider architecture (F9-FC6) is an
     implementation-form concern for the operations wave;
     storage neutrality (ADR-0120) and the ratified
     responsibility structures constrain it meanwhile.

F-8  Persona/scena discovery interaction (F9-FC7) and persistent
     cognitive workspaces (F9-FC8) remain future exploration;
     requester classes and materialisation policies ratified
     here are their consumption surfaces.
```

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 D-9 (Controlled ADR Reconciliation Pass), executing ACA-08 condition AC-08-4. Addendum-only: the body of this ADR above is preserved unaltered as historical record.*

### ACA-09 D-9 Clarification — Traversal Regime Naming (ADR-C08, Medium)

Two traversal regimes operate over the same Fabric graph. They are disjoint policy planes, and the shared word "traversal" is polysemous across them. This annotation names the regimes explicitly:

- **Discovery Traversal** — this ADR's Determination 4 discovery-side traversal (body L640–654): visibility constraints propagate monotonically through traversal, constrained by collection visibility (F:8.6) and artefact-level governance visibility (ADR-0124), under the ratified canonical Governance Filter → Collection Filter → Discovery ordering.

- **Impact Analysis Traversal** — IA-09's mesh re-evaluation impact regime: degree traversal (IA-09 §10 Degrees Of Separation, `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-09-registry-federation-and-mesh-resolution-contract.md`, L613–675 — bounded, maximum-degree-enforced traversal) and relationship traversal scoped to impact analysis (IA-09 §11, L677–715; §11.1 at L679: "Not every relationship participates equally in impact analysis"; §11.4: traversal behaviour is determined by policy).

Naming the regimes creates no new concepts and merges no policies: Discovery Traversal remains governed by this ADR's pipeline disciplines; Impact Analysis Traversal remains governed by IA-09 §10/§11. Neither regime redefines the other's traversal semantics.

### ACA-10 Scoping Annotation — Resolution Failure Doctrine Boundary (ADR-C11 / AR-02 closed; ACA-08 AC-08-2 closed)

This ADR's fail-closed doctrine — the Failure behaviour block (body L618–638: governance denial, collection-scope denial, discovery-stage failure) and monotonic constraint propagation (L640–647) — retains full authority unchanged.

ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02 Authority Determination) establishes the Lattice Resolution Failure Doctrine and resolves the prior finding AR-02 / ADR-C11 recorded by the ACA-08 review: Discovery, Visibility and Governance are protection disciplines and fail closed (ACA-10 D-1, D-2, D-3); Resolution — reference resolution, address resolution, locator resolution, knowledge resolution and knowledge materialisation — is an availability discipline and may degrade according to policy (ACA-10 D-4), as expressed by PSU-006.16–.18 and PSU-007.15. The two postures are complementary planes, not contradictory doctrines (ACA-10 D-6: fail-closed governs Authority, Visibility, Discovery Scope, Governance, Access Control, Authorisation; graceful degradation governs Resolution, Retrieval, Location, Materialisation, Availability).

Composition discipline: the discovery-stage failure semantics at L635–637 ("an empty or partial result with provenance — it never relaxes upstream filters") stand unchanged and compose with ACA-10 D-5 — any degraded resolution outcome returned by an availability-plane mechanism must remain explicitly identifiable as Partial / Fallback / Incomplete / Unresolved / Stale, and resolution degradation never relaxes, widens or bypasses this ADR's fail-closed filter, authorisation or visibility disciplines, and never constitutes discovery success.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-10 (D-4, D-5, D-6, D-7); Review basis ACA-08 execution record §3 (ADR-C11; prior finding AR-02; cited locators Failure behaviour L621–647 re-verified), ACA-09 execution record §10 (AC-08-2 not discharged); Mutation type: addendum only, zero body-text changes.
