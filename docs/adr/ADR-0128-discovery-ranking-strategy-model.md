
ADR-0128
Discovery Ranking Strategy Model

Status: Ratified
 Date: 2026-11-11
 Category: Knowledge Fabric Architecture — Discovery and Retrieval Model
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model); ADR-0123 (Understanding Model); ADR-0124 (Governance Stewardship Model); ADR-0125 (Collection Model); ADR-0126 (Discovery Model); ADR-0127 (Discovery Context Model)
 Blocks: None (authorises CAND-0137, CAND-0139, CAND-0143, CAND-0144 and future discovery-layer ADRs)
 Source Candidate: .fugue/work/adr-candidates/CAND-0132-discovery-ranking-strategy-model.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-11)
 Numbering: Promoted as ADR-0128 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0128 Authority Disposition (ECOS-F Architecture Authority, 2026-11-11) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0128; authority findings A-01…A-12 satisfied with no ratification-blocking, promotion-impacting or dependency-impacting findings; Ranking = Ordering Discipline Over Candidate Sets ratified as corpus doctrine with Ranking Strategy = Referenced Ordering Configuration, registry stewardship, per-request strategy reference, post-candidate pipeline position (after candidate construction under the governance and collection filters, before the Understanding Input handoff; ranking orders, never filters or narrows) and the six negations (not Discovery, not Governance, not Understanding, not Context Weighting, not Acceptance, not Artefact Property); F9-OQ2 recorded Resolved herein — the nine ADR-0126 input surfaces ratified as read-only with no tenth surface (context-derived signals participate only through ratified provenance and result-metadata mechanisms, amendment path F-4) and Hybrid confirmed a composition class rather than a readable surface; Weighted, Hybrid and Composed composition modes ratified with rules R-1…R-5, mandatory tie-breaking, declared precedence, requester-configuration override boundaries and provenance-complete Ranking Selection as the audit-of-record; F9-FC2 recorded Completed herein — recommendation, suggestion, popularity, novelty and relevance bounded at architectural grade, Ranking Position = Ordering Fact preserved, recommendation independent of acceptance, authority, trust and governance; the ADR-0127 weighting boundary preserved at all required boundary points (context weighting ≠ ranking weighting; context consumed read-only); Subscription = Registered Discovery Interest ratified with subscriber-owned stewardship bounded by requester-class governance (F-1 remediation verified sufficient) and the four-state lifecycle (Registered, Active, Suspended, Retired; retirement permanent, renewal is a new subscription); notification participation ratified — sole trigger the subscription-matched discovery event, delivery-time visibility evaluation (V-1…V-4) mandatory and never cached past the delivery event, fail-closed with content-free denial records, lineage-derived notification state, audit obligations complete, no delivery technology selected; F9-OQ1 and F9-OQ4 remain Resolved (ADR-0126); F9-OQ3 and F9-OQ5 remain Resolved (ADR-0127); F9-FC1, F9-FC3, F9-FC4, F9-FC6, F9-FC7 and F9-FC8 remain Deferred with named venues or conditions; F9-FC5 remains Deferred without an owner until explicitly claimed by a consuming ADR; no successor may assume resolution; Observations O-1 (notification state lineage-derived), O-2 (Hybrid surface is a composition class) and O-3 (subscription volume governance deferred to CAND-0144) recorded — O-1 and O-2 require no authority action; O-3 is flagged for explicit acknowledgment in the CAND-0144 commissioning direction; numbering policy reaffirmed (CAND-0132 → ADR-0128 accepted and intentional)
    - `.fugue/work/adr-candidates/CAND-0132-discovery-ranking-strategy-model-quality-review.md` (quality assessment: 49/50 PASS; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical or Major findings; one Minor finding F-1 — subscription stewardship ownership — remediated during authoring before review close; no outstanding remediation; Observations O-1…O-3 recorded; recommendation READY)
    - `.fugue/work/adr-candidates/CAND-0132-discovery-ranking-strategy-model-readiness-determination.md` (readiness determination: Path A — quality only, no DECOR Assessment Present; Category C — Ready For Ratification; all determination questions D-01…D-12 satisfied; disposition recommendation Recommend Ratification; promotion target ADR-0128 confirmed as the next free corpus identifier; successor guidance recorded for CAND-0139, CAND-0143, CAND-0144 and future ranking-layer ADRs; O-1, O-2 and O-3 authority implications recorded)
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; stewardship boundaries are the seam map for all subsequent ADRs)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge; One Assertion, Many Interpretations; interpretation never mutates knowledge; ranking and subscription consume knowledge as references, never mutate it)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status belongs to knowledge; confidence classes are knowledge-side disciplines consumed as read-only ranking inputs, never altered by ranking or subscription)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent artefacts; Synaptic strength is a relationship-side metadata surface consumed as a read-only ranking input; linkage is service-mediated and never embedded)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; ranking strategy definitions follow the registry disciplines; ranking never interprets predicate meaning)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — storage represents, never defines; no storage or delivery technology is selected herein)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; perspective preferences remain filters and provenance, never ranking authority)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; Engram Acceptance State distinct from Fact Status; Engram Priority is an engram-side metadata surface consumed as a read-only ranking input; ranking never produces Engrams)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — Understanding Event as canonical execution construct; ranking and subscription are not Understanding execution; ranking never performs interpretation)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — Governance = Authority Fabric; four governing instruments (Visibility, Promotion, Challenge, Delegation); Visibility = who may see what, an independent axis; ranking and subscription consume governance constraints and never acquire governance authority)
    - `docs/adr/ADR-0125-collection-model.md` (ratified — Collection = Scope And Purpose; Membership ≠ Ownership; Collection ≠ Authority; collection affinity is an organisational metadata surface; subscriptions are never collection memberships)
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; canonical pipeline Governance Filter → Collection Filter → Discovery Execution → Candidate Set → Understanding Input with monotonic narrowing and fail-closed denial; Ranking Position = Ordering Fact, never an artefact property; eight goal types including Recommend and Subscribe; nine ranking input surfaces ratified as read-only metadata (Determination 7); F9-OQ2 (ranking strategy composition) resolved by this ADR; F9-FC2 partially resolved — boundary fixed, engine architecture completed by this ADR; subscription consumption contract (Determination 9) — subscription interest expressed through discovery semantics, subject to the full visibility pipeline, subscribers gain no authority)
    - `docs/adr/ADR-0127-discovery-context-model.md` (ratified — Discovery Context = Accumulated Discovery State; Context Weighting is a Context Property exercised as Discovery Behaviour, distinct from ranking weighting and operating at a different pipeline position (Determination 5); context-derived signals recorded in context lineage and result provenance may be consumed by ranking strategies as read-only metadata per ADR-0126's nine input surfaces — no new ranking surface; subscription interest may bind to context structures (session or snapshot continuation) through ratified discovery semantics; subscription delivery and notification mechanics are this ADR's; context is not a delivery mechanism; four snapshot Visibility Classes (Private, Shared, Collection, Mesh reserved) unchanged)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0132 entry — source `discovery-model.md` §7 (F:9.3); ranking types Confidence, Recency, Authority, Relationship Strength, Collection Affinity, Engram Priority, Novelty, Popularity, Hybrid; strategy candidate structure; hybrid/weighted/composed mechanics open (F9-OQ2); scope: Pathfinder; consumes Lattice confidence/authority, Synaptic strength, Collection affinity, Engram priority; pluggable per-request ranking configuration, no hard-coded ranking; authority reconciliation (2026-11-11) — register title "Discovery Ranking Strategy Model" confirmed authoritative; the subscription delivery and notification consumption contract attaches as a co-equal authoring outcome)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (Discovery family assignment)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (CAND-0132 blocked by CAND-0130 and CAND-0131; consumers downstream)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (Wave 7 — ranking strategies split from CAND-0130 to CAND-0132)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/discovery-model.md` (F:9 primary source for ranking, read in full — §7 Ranking Strategies (Discovery results may be ranked; ranking is strategy-driven; Discovery does not possess a single ranking model; different Discovery Requests may apply different Ranking Strategies; candidate structure Id/Name/Description/Ranking Type/Inputs/Weighting Rules/Tie Breaking Rules/Metadata; candidate ranking types Confidence, Recency, Authority, Relationship Strength, Collection Affinity, Engram Priority, Novelty, Popularity, Hybrid; F:9.3 — ranking is strategy-driven and may vary between Discovery Requests operating over identical candidate sets); §8 Discovery Results (results are candidate sets rather than Understanding outputs; result structure includes Ranking Strategy by reference); §9 Materialisation (Transient/Session/Persisted/Collection); §17 Discovery Traversal (F:9.5 — iterative Discovery, not filtering against a fixed result set; each traversal may introduce new artefacts); §18 Discovery And Collections (F:9.6 — collections are optional Discovery accelerators rather than mandatory entry points); §19 Discovery Provenance (F:9.10 — Ranking Selection is a provenance class; provenance explains why artefacts appeared within candidate sets); §20 Discovery Storage (Transient Discovery → Materialised Discovery → Lattice Storage; materialised discovery remains a Knowledge Fabric concern rather than a client concern); §21 Discovery And Understanding (F:9.7 — Understanding consumes Discovery outputs; Discovery guarantees Relevant Candidate Knowledge, Understanding guarantees Interpretation); Open Questions F9-OQ2 (Ranking Strategy Composition — the mechanism for hybrid, weighted and composed ranking remains undefined) and F9-OQ4; Future Concerns F9-FC2 (Advanced Recommendation Engines — recommendation based upon Collections, Relationships, Personas, Understanding Activity and Behaviour remains unexplored), F9-FC1, F9-FC3–FC8)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/collection-model.md` (F:8 — collections participate in discovery as organisational scope and accelerators, never as owners; collection affinity is organisational metadata)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/governance-model.md` (F:7 — §3/F:7.1 Governance determines authority, trustworthiness, visibility and acceptance, never creates artefacts; §6/F:7.3 Ownership/Stewardship/Visibility independent axes)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/understanding-model.md` (F:6 — Understanding Input consumption; understanding consumes discovery outputs)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/engram-model.md` (F:5 — Engram boundary consumed; Engram Priority ranking surface)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2 — stewardship split; behaviour models as ranking-consumable metadata surfaces)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (single logical Lattice assumption; distributed ranking and delivery deferred)
    - ECOS-F ADR Authoring Commission — CAND-0132 Discovery Ranking Strategy Model (architect direction, 2026-11-11) — authorising commission; carries the ADR-0127 authority reconciliation (title confirmed authoritative; dual mandate — ranking strategy structures and subscription delivery/notification mechanics must be satisfied together); directs the ten required outcomes, the mandatory routed concerns (F9-OQ2, F9-FC2 completion, the ADR-0127 ranking-consumption and context-weighting boundaries, and the subscription delivery and notification contracts), immutable constraints from ADR-0124/0125/0126/0127, explicit non-goals and AC-01…AC-10; the reviewed ECOS-F extraction package (ECOS-F-01…05) fulfils the analysis-package role for this commission
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0132 is promoted as
ADR-0128, accepting the continuing candidate/corpus offset. The optional-
track candidate CAND-0116 (Declaration, Storage and Execution Independence
— not yet drafted) retains no reserved corpus identifier and shall receive
the next available corpus identifier at the time of its ratification.


## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-11 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion
Status: AUTHORISED as ADR-0128; Effective Date: 2026-11-11). Promoted from
`.fugue/work/adr-candidates/CAND-0132-discovery-ranking-strategy-model.md`
per the promotion authorisation. The quality review recorded no Critical
or Major findings and one Minor finding (F-1, subscription stewardship
ownership) remediated during authoring before review close; the readiness
determination recorded Category C with all D-01…D-12 satisfied; the F-1
remediation was verified sufficient by this authority act; no
promotion-time editorial applications of architectural substance were
outstanding.

This ADR refines ADR-0126 and consumes ADR-0115, ADR-0116, ADR-0117,
ADR-0118, ADR-0119, ADR-0120, ADR-0121, ADR-0122, ADR-0123, ADR-0124,
ADR-0125 and ADR-0127. It must not redefine assertion canonicality, Fact
Status and behaviour-profile discipline, relationship ownership and
independence, vocabulary meaning, the storage contract, the Perspective
and Lens model, Engram identity, the Understanding Event model, the
Authority Fabric, Collection identity as Scope And Purpose with
Membership ≠ Ownership and Collection ≠ Authority, Discovery = Candidate
Knowledge Construction with the canonical pipeline
Governance Filter → Collection Filter → Discovery Execution → Candidate
Set → Understanding Input, or Discovery Context = Accumulated Discovery
State. Successor ADRs (CAND-0137, CAND-0139, CAND-0143, CAND-0144 and
future discovery-layer ADRs) refine this ADR's ranking, subscription and
notification model and must not redefine Ranking = Ordering Discipline
Over Candidate Sets; Ranking Strategy = Referenced Ordering Configuration
with registry stewardship and per-request strategy reference; the six
negations (not Discovery, not Governance, not Understanding, not Context
Weighting, not Acceptance, not Artefact Property); the post-candidate
pipeline position — ranking orders discovery outputs after candidate
construction and never filters, narrows or performs discovery; Ranking
Position = Ordering Fact, never an artefact property; the nine read-only
input surfaces with the no-tenth-surface rule (context-derived signals
participate only through ratified provenance and result-metadata
mechanisms; a tenth surface requires an explicit ADR-0126 amendment); the
three composition modes (Weighted, Hybrid, Composed) with mandatory
tie-breaking, declared precedence and requester-configuration override
boundaries; the recommendation boundary (recommendation and suggestion
influence ordering only and remain independent of acceptance, authority,
trust and governance); the weighting boundary (context weighting ≠
ranking weighting; context consumed read-only through ratified
mechanisms); Subscription = Registered Discovery Interest with
subscriber-owned stewardship, requester-class governance bounds and the
four-state lifecycle (Registered, Active, Suspended, Retired; retirement
permanent, renewal a new subscription); and the notification contract
(sole trigger the subscription-matched discovery event; delivery-time
visibility evaluation mandatory, never cached past the delivery event;
fail-closed with content-free denial records; lineage-derived
notification state; audit obligations) — without an explicit amendment to
this record. F9-OQ2 (Ranking Strategy Composition) is resolved herein;
F9-FC2 (Advanced Recommendation Engines) is completed herein. F9-OQ1 and
F9-OQ4 remain resolved in ADR-0126; F9-OQ3 and F9-OQ5 remain resolved in
ADR-0127. F9-FC1, F9-FC3, F9-FC4, F9-FC6, F9-FC7 and F9-FC8 remain
deferred; F9-FC5 remains deferred without an owner until explicitly
claimed by a consuming ADR. No successor may assume their resolution.
Observations O-1, O-2 and O-3 are recorded; O-1 and O-2 require no
authority action; O-3 (subscription volume governance) is flagged for
explicit acknowledgment in the CAND-0144 commissioning direction.

## Context

The foundation, interpretation, understanding, governance,
organisation, discovery and discovery-context layers are ratified:

```text
ADR-0115    Knowledge Ontology and Stewardship Foundations
ADR-0116    Knowledge Assertion Model
ADR-0117    Fact Status and Behaviour Profiles
ADR-0118    Relationship Model
ADR-0119    Relationship Vocabulary
ADR-0120    Relationship Storage Representation
ADR-0121    Perspective and Lens Registry Model
ADR-0122    Engram Model
ADR-0123    Understanding Model
ADR-0124    Governance Stewardship Model
ADR-0125    Collection Model
ADR-0126    Discovery Model
ADR-0127    Discovery Context Model
```

ADR-0126 ratified Discovery as Candidate Knowledge Construction with
the canonical pipeline Governance Filter → Collection Filter →
Discovery Execution → Candidate Set → Understanding Input, the
Ranking Position = Ordering Fact doctrine, eight discovery goal types
(including `Recommend` and `Subscribe`), nine ranking input surfaces
consumed as read-only metadata, and five provenance classes including
Ranking Selection. ADR-0127 ratified Discovery Context as Accumulated
Discovery State and fixed the weighting boundary: context weighting is
a Context Property exercised as Discovery Behaviour during candidate
construction, never ranking weighting, never governance policy, never
acceptance.

ADR-0126 intentionally routed F9-OQ2 — the mechanics of hybrid,
weighted and composed ranking — to a successor. ADR-0126 partially
resolved F9-FC2 by fixing the recommendation, ranking, suggestion,
popularity and relevance boundaries; the engine architecture remained
deferred to this ADR. ADR-0126 and ADR-0127 further ratified the
subscription consumption contracts: subscription interest is expressed
through discovery semantics, remains subject to the full visibility
pipeline, subscribers gain no authority, and subscription delivery and
notification mechanics belong to this successor.

The architecture now has discovery requests, results, context and
ordering, but lacks a ratified answer to how results are ordered by
strategy, how strategies compose, how recommendations behave, how
ranking consumes context, and how subscription interest becomes
delivered, visibility-constrained notification.

This ADR closes that gap.

## Problem Statement

Five concerns remain architecturally undefined:

```text
1. Ranking Strategy identity — what a ranking strategy IS,
   who owns strategy definitions, and how strategies are
   referenced per request without hard-coding.

2. Ranking composition (F9-OQ2) — the mechanism for weighted,
   hybrid and composed ranking; how weights, fusions and
   strategy pipelines combine; conflict and tie handling;
   override boundaries.

3. Recommendation and suggestion behaviour (F9-FC2 remainder) —
   the architectural model for recommendation as discovery
   behaviour; the treatment of popularity, novelty and
   relevance; what ranking may and must never influence.

4. Context consumption boundaries — how ranking consumes
   activation states, chains, snapshots, windows and lineage
   without collapsing the ADR-0127 boundary that context
   weighting is not ranking weighting.

5. Subscription and notification participation — how
   subscription interest is registered, scoped, lifecycle-
   managed and visibility-constrained; how discovered events
   become deliverable notifications with lineage and audit
   expectations; without choosing delivery technologies or
   acquiring governance authority.
```

Without these, ranking strategies cannot be authored, referenced or
composed; recommendation remains an unbounded label; and the
subscription contracts ratified by ADR-0126 and ADR-0127 have no
architectural implementation surface.

## Decision Drivers

```text
D-1   F9-OQ2 is routed here by ADR-0126 Determination 10 and must
      be resolved without redefining discovery behaviour.
D-2   The F9-FC2 remainder (recommendation engines) must be
      completed at architectural grade; the boundary fixed by
      ADR-0126 Determination 7 must be preserved, not reopened.
D-3   The authority-reconciled dual mandate: ranking strategy
      structures and subscription delivery/notification mechanics
      are co-equal outcomes of this ADR.
D-4   Ranking is strategy-driven (F:9.3): no single ranking model;
      different requests may apply different strategies over
      identical candidate sets; no hard-coded ranking.
D-5   Ranking Position = Ordering Fact, never an artefact property
      (ADR-0126); popularity and novelty are never acceptance or
      trust signals.
D-6   Context Weighting = Context Property = Discovery Behaviour
      (ADR-0127); ranking must not redefine context weighting and
      no new ranking input surface is created for context signals.
D-7   Subscriptions remain subject to the full visibility pipeline;
      subscribers gain no authority (ADR-0126 Determination 9,
      ADR-0125 Determination 9).
D-8   Implementation neutrality: no ranking algorithms, machine-
      learning models, notification infrastructure or delivery
      platforms are selected (commission non-goals).
D-9   Governance = Authority Fabric (ADR-0124): ranking and
      subscription consume governance constraints and never acquire
      governance authority.
```

## Options Considered

### OC-1 — Single Canonical Ranking Model

One fixed ranking model ranked all discovery results. Rejected: it
contradicts F:9.3 (ranking is strategy-driven, no single model) and
D-4; it hard-codes ranking where ADR-0126 requires per-request
strategy references.

### OC-2 — Ranking As Governance Policy

Ranking strategies governed as policy instruments, with governance
selecting and weighting ranking per request. Rejected: ranking is not
a governance instrument (ADR-0124); governance bounds the space and
never the influence (ADR-0127 Determination 5); strategy selection is
requester configuration within governance-bounded admissibility, not
a governance act.

### OC-3 — Ranking Position As Artefact Property

Ranking position persisted onto the ranked artefacts as a sortable
property. Rejected: it directly violates ADR-0126 (Ranking Position =
Ordering Fact, not an artefact property) and would let ordering
outcome leak into canonical knowledge, mutating artefact semantics
across strategies.

### OC-4 — Recommendation As Promotion Or Acceptance Act

Recommendation treated as a trust decision — a promoted, accepted or
endorsement-bearing artefact class. Rejected: recommendation is
discovery behaviour under the Recommend goal (ADR-0126 Determination
7); acceptance and promotion are governance instruments (ADR-0124);
popularity is never acceptance or trust.

### OC-5 — Subscription As Collection Membership

Subscriptions modelled as ADR-0125 collection memberships — the
subscriber becomes a member of a collection whose membership defines
delivery. Rejected: Membership ≠ Ownership and Collection ≠ Authority
(ADR-0125); subscriptions are discovery-layer interest registrations
expressed through discovery semantics (ADR-0126 Determination 9), not
organisation artefacts; collection membership cannot carry delivery
semantics without redefining the Collection model.

### OC-6 — Strategy-Registry Ranking With Composition Modes, Provenance-Complete Ordering And Visibility-Evaluated Subscription Delivery (Selected)

Ranking Strategy is a referenced, registry-stewarded configuration
construct applied per request at the Candidate Set ordering position.
Composition is ratified in three modes (Weighted, Hybrid, Composed)
with mandatory tie-breaking, declared precedence and provenance-
complete selection records. Recommendation is bounded discovery
behaviour under the Recommend goal. Subscription interest is a
discovery-layer registration consuming ratified discovery semantics;
delivery evaluates the subscriber's visibility at delivery time and
fails closed. Context-derived signals enter ranking only through the
existing provenance and result-metadata surfaces. No technology is
selected.

## Decision

### Determination 1 — Ranking Identity

**Ranking is the ordering discipline applied to candidate sets.**
Ranking orders discovery outputs; ranking does not perform discovery.
Ranking is ratified as a **composition construct exercised through
referenced strategies** — a Strategy whose definition is stewarded and
a Capability (the ordering discipline) exercised within the canonical
pipeline. Ranking is not a policy, not an artefact class and not an
execution construct.

```text
Ranking  =  Ordering Discipline Over Candidate Sets

exercised through

Ranking Strategy  =  Referenced Ordering Configuration
```

**Pipeline position.** Ranking occupies the Candidate Set ordering
position: after Discovery Execution has constructed the candidate set
under the governance and collection filters, and before the
Understanding Input handoff (ADR-0126 Determination 4). Ranking never
re-opens the pipeline stages before it: it introduces no new
artefacts, applies no scope or visibility filtering (those filters
have already run with fail-closed denial), and never reorders the
pipeline. Ranking narrows nothing; it orders. Monotonic narrowing
discipline is untouched — ranking selects an ordering of the
candidates, not a sub-population defined by unranked criteria.

**Ranking Strategy is a Registry Artefact class.** Strategy
definitions (names, inputs, weighting rules, tie-breaking rules) are
stewarded under the ratified registry disciplines (ADR-0119/ADR-0123
pattern): RegistryHub stewards definitions; Governance accepts them.
Strategies are referenced per request (ADR-0126 Determination 2,
Ranking Strategy responsibility); no request embeds an ad-hoc
strategy; no ranking is hard-coded into discovery behaviour.

**What Ranking is not:**

```text
not Discovery             ranking orders discovery outputs; it
                          never constructs candidates (ADR-0126)
not Governance            ranking is not an instrument of the
                          Authority Fabric; governance bounds
                          strategy admissibility, never influence
                          (ADR-0124)
not Understanding         ranking never interprets; it never
                          performs or substitutes Understanding
                          (ADR-0123)
not Context Weighting     ranking weights ordering within a
                          candidate set; context weighting shapes
                          which activated context participates in
                          candidate construction — distinct concerns
                          at different pipeline positions
                          (ADR-0127 Determination 5)
not Acceptance            ranking position never alters acceptance,
                          Fact Status, authority or visibility
                          (ADR-0117/0124)
not Artefact Property     ranking position is an ordering fact about
                          a result, never a property of the ranked
                          artefacts (ADR-0126)
```

**Stewardship.** Strategy definitions carry registry stewardship
(RegistryHub stewards, Governance accepts). Strategy *use* is
requester configuration: requesters and sessions reference strategies
within governance-bounded admissibility. Governance determines which
strategies are admissible for which requester classes and discovery
goals (an ADR-0124 admissibility surface consumed read-only); it does
not select weights.

### Determination 2 — Ranking Inputs (F9-OQ2 Part 1)

Ranking consumes the nine input surfaces ratified by ADR-0126
Determination 7 as read-only metadata, never as authorities. The
surfaces and their owners are consumed unchanged:

```text
Confidence              ADR-0117 knowledge-side discipline
Recency                 artefact temporal metadata
Authority               ADR-0124-derived authority metadata
Relationship Strength   Synaptic strength surface (ADR-0118)
Collection Affinity     ADR-0125 organisational metadata
Engram Priority         ADR-0122 engram-side metadata
Novelty                 discovery-observed signal
Popularity              discovery-observed signal
Hybrid                  composition class — resolved in
                        Determination 3
```

**Input classification.** No input surface is universally mandatory:
strategy configuration determines which surfaces a strategy reads
(fewer inputs is a valid strategy — recency-only ordering is a
strategy). What is mandatory is not an input but a discipline: every
strategy records its input readings in the Ranking Selection
provenance class (ADR-0126 Determination 3). Prohibited inputs:

```text
Prohibited
    Visibility state as a ranking weight     visibility is a filter
                                             that has already run
                                             fail-closed; it is never
                                             a score (ADR-0124/0126)
    Acceptance or Engram Acceptance State    trust is governance- and
    as ranking weight                        understanding-owned
                                             (ADR-0124/0122)
    Understanding outcomes                   understanding has not
    (interpretations, engrams produced)      executed at the ranking
                                             position; ranking never
                                             consumes downstream
                                             outputs
    Context weighting parameters             context weighting is a
    as ranking weights                       distinct concern
                                             (ADR-0127); the two
                                             weightings never share
                                             parameters
    Artefact content or meaning              ranking consumes metadata
                                             surfaces, never knowledge
                                             or meaning content
                                             (ADR-0116/0119)
```

**Context-derived signals.** Per the ADR-0127 Determination 9
contract: context-derived signals (activation relevance, window
state, chain position) are recorded in context lineage and result
provenance and may be consumed by ranking strategies as read-only
metadata through the existing provenance and result-metadata surfaces
— **no new ranking input surface is ratified herein**. Adding a
tenth surface requires an explicit amendment to ADR-0126. A ranking
strategy may, for example, read activation relevance recorded in a
result's provenance exactly as it reads any recorded metadata; it may
not reach into live context state as a private input channel.

**Novelty and Popularity.** Both are discovery-observed behavioural
signals: observed traversal, activation and result-selection
frequency recorded in discovery-layer observation records. They are
legitimate ranking inputs and never acceptance, trust, promotion or
quality signals (ADR-0126 Determination 7 preserved).

### Determination 3 — Ranking Composition (F9-OQ2 Resolved)

F9-OQ2 asks for the mechanism of hybrid, weighted and composed
ranking. Resolved at responsibility grade with three composition
modes. All three are configuration of a Ranking Strategy's
**Composition Model**; all are registry-stewarded strategy
definitions, referenced per request.

**Mode 1 — Weighted Ranking.** A single strategy assigns explicit
weights over the input surfaces it reads and produces one ordering.

```text
Weighted Ranking
    one strategy
    declared weights over selected input surfaces
    deterministic ordering given inputs + weights
    weights are strategy configuration (registry-stewarded),
    never governance policy and never context weighting
    parameters (ADR-0127 boundary)
    weight configuration is recorded in Ranking Selection
    provenance
```

**Mode 2 — Hybrid Ranking.** A single strategy fuses multiple
ranking types into one ordering through a declared fusion model
(e.g. interleaving, score fusion, tiered dominance).

```text
Hybrid Ranking
    one strategy
    multiple ranking types fused by a declared fusion model
    the fusion model is part of the strategy definition
    fusion precedence is declared, never implicit
    fusion outcome is deterministic given inputs + definition
```

**Mode 3 — Composed Ranking.** An ordered pipeline of strategy
stages, each producing a sub-ordering of the candidate set; the
final ordering is the composition output.

```text
Composed Ranking
    one strategy whose composition model is an ordered
    stage pipeline
    each stage references strategy behaviour (possibly
    another strategy definition, by reference)
    stage order is declared; precedence is explicit
    a stage may partition or tier the candidate set;
    it may never add, remove or re-filter candidates —
    the candidate set is closed at the ranking position
```

**Composition rules.**

```text
R-1  Every strategy declares its composition model —
     Weighted, Hybrid or Composed. No implicit composition.
R-2  Every strategy declares tie-breaking rules. Ties are
     resolved deterministically within the strategy; an
     unbroken tie is a strategy definition defect, not a
     runtime behaviour.
R-3  Conflicts between inputs or stages are resolved by
     declared precedence within the strategy definition.
     There is no silent aggregation and no default
     precedence.
R-4  Composition is provenance-complete: the effective
     composition, the stages or fusion model applied, and
     the input readings are recorded in Ranking Selection
     provenance (ADR-0126 Determination 3).
R-5  Strategies reference other strategies only by
     reference (Composed mode); composition never merges
     strategy definitions or mutates them.
```

**Override boundaries.**

```text
Requester    may reference a strategy and supply
             request-scoped parameters the strategy
             declares as overridable (recorded in
             provenance); may not redefine strategy
             internals inline, introduce undeclared
             inputs, or disable provenance recording
Governance   determines strategy admissibility for
             requester classes and goals (read-only
             admissibility surface consumed by the
             request pipeline); never sets weights,
             never composes strategies, never ranks
Strategy     may not mutate inputs, artefacts or
             context; may not expand the candidate
             set; may not reorder the pipeline
```

Per-request ranking configuration (ADR-0126 Determination 7) is
ratified as: strategy reference plus declared overridable parameters
plus the session-carried strategy reference (the Activation State
Ranking Strategy field, ADR-0127) — nothing else. Ranking is
pluggable and per-request; it is never hard-coded and never
free-form.

### Determination 4 — Recommendation And Suggestion Model (F9-FC2 Completed)

ADR-0126 Determination 7 fixed the boundary; this ADR completes the
architectural model. **Recommendation is discovery behaviour under
the `Recommend` goal.** A recommendation request traverses the same
canonical pipeline as every other discovery operation — governance
filter, collection filter, discovery execution, candidate
construction — and produces **suggestion results**: candidate
reference sets with full provenance.

**Recommendation inputs.** Recommendation strategies are ranking
strategies whose input profile emphasises the behavioural and
organisational surfaces: Popularity, Novelty, Collection Affinity,
Relationship Strength, Engram Priority, plus context-derived signals
read through provenance (Determination 2). Recommendation based on
Personas and Understanding Activity (F9-FC2's enumerated sources) is
ratified as bounded: persona and understanding-activity signals may
participate only as discovery-observed metadata surfaces recorded in
provenance — they are read through the same read-only discipline as
every other input, they are never acceptance or trust signals, and
understanding-activity observations never flow backwards into
understanding or governance semantics.

**What ranking may influence:**

```text
The ordering of a candidate set
Which candidates a requester sees first
Suggestion composition under the Recommend goal
Subscription evaluation, as an ordering and
    relevance input (Determination 6)
```

**What ranking must never influence:**

```text
Acceptance, promotion, challenge or delegation
    (ADR-0124 instruments)
Fact Status, confidence classes, behaviour profiles
    (ADR-0117)
Engram Acceptance State (ADR-0122)
Visibility (ADR-0124; visibility is a filter, not a score)
Collection membership or governance state (ADR-0125)
Interpretation or understanding outcomes (ADR-0121/0123)
Knowledge, meaning or artefact content (ADR-0116/0119)
The candidate set's population (ranking orders; it
    never adds or removes)
```

**Popularity, relevance and the ordering-fact doctrine.** Reaffirmed
unchanged (ADR-0126): ranking position is an ordering fact about a
result, not a property of the ranked artefacts. A high-ranked
assertion is not a better-accepted assertion; a popular Engram is not
a better-understood Engram; a frequently recommended Collection is
not a more authoritative Collection. Popularity and relevance are
discovery-observed ordering signals with no epistemic authority.

**F9-FC2 disposition.** Completed at architectural grade: the
recommendation boundary (ADR-0126) plus the recommendation behaviour
model, input disciplines and suggestion-result semantics (this
Determination) together close the concern. Recommendation-engine
*algorithm internals* — scoring functions, learning methods,
relevance models — remain implementation concerns excluded by this
commission's non-goals; the architectural boundary does not depend on
them and no technology is selected.

### Determination 5 — Context Consumption Boundaries

Ranking consumes context only through the ADR-0127-ratified surfaces,
read-only:

```text
Activation States    the session- or request-carried Ranking
                     Strategy reference (the Activation State
                     Ranking Strategy field) is consumed as
                     configuration, not as an input weight;
                     per-request strategy configuration may be
                     session-scoped (ADR-0127 Determination 9)
Activation Chains    chain-derived signals (activation relevance,
                     chain position) participate only as recorded
                     provenance and result metadata (Determination 2)
Snapshots            a snapshot may be a configuration source: a
                     subscription or request may bind to a snapshot
                     continuation, and a snapshot's recorded ranking
                     configuration may be reused by reference;
                     snapshot Visibility Classes (Private, Shared,
                     Collection, Mesh reserved) govern who may bind
                     to what — unchanged (ADR-0127 Determination 6)
Activation Windows   window state is recorded in context lineage and
                     may be read as provenance metadata; window
                     movement never alters ranking behaviour
                     retroactively — ranking records what it read
                     at selection time
Context Lineage      lineage is the audit surface for every
                     context-derived signal ranking consumed;
                     ranking never mutates lineage
```

**The weighting boundary, restated and enforced.** Context Weighting
(ADR-0127 Determination 5) and Ranking Weighting (this ADR,
Determination 3) are distinct concerns:

```text
Context Weighting    shapes which activated context participates
                     in candidate construction — a property of
                     the chain or session, exercised as Discovery
                     Behaviour, parameters in context configuration,
                     recorded in context lineage

Ranking Weighting    orders an already-constructed candidate set —
                     a property of the strategy definition, exercised
                     as Ranking Behaviour, parameters in strategy
                     configuration, recorded in Ranking Selection
                     provenance

The two never share parameters, never execute at the same
pipeline position, and never substitute for one another.
Ranking must not redefine context weighting; context must not
define ranking.
```

### Determination 6 — Subscription Model

**A Subscription is a registered expression of discovery interest.**
The `Subscribe` goal type (ADR-0126 Determination 2) is completed with
the subscription model. Subscription interest is expressed **through
discovery semantics** (ADR-0126 Determination 9): a subscription
registers a Discovery Request template whose future matches are of
interest to the subscriber.

```text
Subscription  =  Registered Discovery Interest

not Knowledge            a subscription is a discovery-layer
                         artefact, never a knowledge artefact
not Collection           a subscription is never an ADR-0125
                         membership; subscribers are not members
                         and collections are not delivery lists
                         (Membership ≠ Ownership; Collection ≠
                         Authority)
not Governance           a subscription acquires no governance
                         authority (ADR-0124)
not Context              a subscription may bind to context
                         structures for continuation (ADR-0127
                         Determination 9) but context is not a
                         delivery mechanism
```

**Subscription registration.** A subscription registers: a subscriber
identity (requester classes per ADR-0126 Determination 2), a
Discovery Request template (intent, discovery scope, collection
scope, optional strategy reference, optional perspective inputs), an
optional context binding (session or snapshot continuation, per
ADR-0127), and delivery expectations (Determination 7). Registration
is a discovery-layer act; it performs no discovery itself and
acquires no visibility beyond the subscriber's own.

**Subscription scope.** The template's scope classes map onto the
ratified artefact classes exactly as a Discovery Request's scope does
(ADR-0126 Determination 2). A subscription may scope by artefact
class, collection scope, goal class and strategy reference. Scope is
a filter on interest, never an authority grant: a subscription
matches only what the pipeline would have shown the subscriber
anyway, under the subscriber's own visibility.

**Subscription lifecycle.**

```text
Registered    the subscription exists; it matches nothing
              and delivers nothing until activated
Active        the subscription is evaluated against
              discovery events
Suspended     evaluation paused; the subscription and its
              lineage persist; no delivery occurs
Retired       permanently withdrawn; preserved for lineage
              and audit; never reactivated (a renewal is a
              new subscription)
```

Transitions: Registered → Active (activation is a subscriber act
within governance-bounded admissibility), Active ↔ Suspended, Active →
Retired, Suspended → Retired. Every transition is recorded in
subscription lineage. There is no approval-free escalation path:
activation may be bounded by the same admissibility surfaces that
bound requests; denial fails closed.

**Subscription stewardship.** A subscription is a per-subscriber
artefact, not a Registry Artefact: the subscriber owns it, and
lifecycle transitions are subscriber acts (or requester-class
delegate acts under ADR-0124 identity-based attribution). Stewardship
oversight — suspension or retirement for governance or operational
cause — follows the requester-class governance the subscriber sits
under; it is bounded by the same admissibility surfaces and never
grants the overseer authority over delivery content. Registry
stewardship (RegistryHub stewards, Governance accepts) applies to
Ranking Strategy and Discovery Goal definitions, not to
subscriptions.

**Subscription visibility participation.** Unchanged from the ratified
contracts: subscriptions remain subject to the full visibility
pipeline; subscribers gain no authority and observe only visibility-
constrained events (ADR-0126 Determination 9, ADR-0125 Determination
9). Visibility is evaluated at delivery time under the subscriber's
own governance context (Determination 7) — never at registration time
alone, because visibility is an independent axis that moves
independently of subscription state (ADR-0124).

### Determination 7 — Notification Participation

**Notification Participation** is the architectural contract by which
a discovery event becomes a deliverable, visibility-constrained,
lineage-complete notification. It defines *what must be true of a
notification*; it does not define delivery technology.

**Delivery triggers.** The ratified trigger class is the
**subscription-matched discovery event**: the emission of a Discovery
Result whose content matches an Active subscription's template.
Trigger evaluation is itself a discovery evaluation: the subscription
template is evaluated with the same scope, goal and strategy
disciplines as a request, and produces a candidate set for delivery.
A trigger is never: a knowledge mutation event (knowledge-side change
events belong to their owning layers and are out of scope), a
governance act, or an understanding output.

**Delivery scope.** A notification delivers **references to the
matched discovery result** — never copies of knowledge, never
interpretations, never engrams. The notification is a discovery-layer
record pointing at the result; the subscriber consumes it under the
same reference discipline as any discovery output (ADR-0116/0120).

**Visibility constraints.**

```text
V-1  Visibility is evaluated at delivery time under the
     subscriber's own governance context — not registration
     time, not trigger time.
V-2  Denial fails closed: if the matched result is not visible
     to the subscriber at delivery time, no notification is
     delivered, and the denial is recorded (without content).
V-3  Context bindings (snapshot continuation) inherit the
     ADR-0127 snapshot Visibility Classes and fail-closed
     resumption: a subscriber may bind only to snapshots
     their visibility permits, and resumption occurs under
     the resumer's own visibility.
V-4  Visibility evaluation consumes ADR-0124/ADR-0126
     semantics and CAND-0139 policy mechanics; subscription
     and notification never define visibility rules.
```

**Lineage expectations.** Every notification carries lineage to: the
subscription identity and its current template state, the triggering
discovery event (result identity), the underlying result's provenance
(including the Ranking Selection class), and the visibility
evaluation outcome. A notification without lineage is defective.

**Audit expectations.** Delivery attempts, successes, denials and
failures are recorded as discovery-layer audit records — records
about the subscription and notification constructs, never claims
about the referenced knowledge artefacts. Audit records are
themselves subject to visibility: notification audit reveals
subscription activity, so audit records participate in the
subscriber's visibility context. Notification mechanics never alter
Fact Status, acceptance, authority or visibility (ADR-0117/0124).

**No delivery technology is selected.** Channels, transports,
guarantees, batching and fan-out mechanics are implementation
concerns (commission non-goals); the operational-durability contract
is CAND-0144's.

### Determination 8 — Ranking And Subscription Structures

Four responsibility-grade structures carry the layer's representation
responsibilities. Storage-neutral; no technology is selected.

**Ranking Strategy** (registry-stewarded definition):

```text
Identity                unique strategy identity
Definition              name, description, version
Composition Model       Weighted / Hybrid / Composed
                        (Determination 3)
Input Surfaces          which of the nine ratified surfaces
                        the strategy reads
Weighting Rules         declared weights (Weighted mode)
Fusion Model            declared fusion and precedence
                        (Hybrid mode)
Stage Pipeline          declared ordered stages, by
                        reference (Composed mode)
Tie-Breaking Rules      mandatory (R-2)
Overridable Parameters  request-scoped parameters the
                        strategy declares overridable
Constraints             admissibility surface references
                        (governance-bounded)
Registry Governance     RegistryHub stewards; Governance
                        accepts (ADR-0119/0123 pattern)
Lineage                 definition history and
                        supersession
Metadata                extension surface
```

**Ranking Context** (per-execution record of a ranking application):

```text
Identity                unique ranking-context identity
Request Linkage         the originating discovery request
Strategy References     the strategy (and stage strategies)
                        applied, by reference
Effective Composition   the composition actually applied,
                        including overridable parameters
                        supplied at request time
Input Readings          the surfaces read and their
                        observed values
Tie-Break Outcomes      ties encountered and resolutions
Provenance Record       the Ranking Selection class content
                        (ADR-0126 Determination 3)
Metadata                extension surface
```

**Subscription**:

```text
Identity                unique subscription identity
Subscriber              acting party (requester classes,
                        ADR-0126 Determination 2)
Template                the Discovery Request template:
                        intent, discovery scope, collection
                        scope, strategy reference,
                        perspective inputs
Context Binding         optional session or snapshot
                        continuation (ADR-0127 contract)
State                   Registered / Active / Suspended /
                        Retired (Determination 6)
Stewardship             subscriber-owned, per-subscriber
                        artefact; oversight bounded by
                        requester-class governance
                        (Determination 6)
Visibility Context      the subscriber's governance
                        visibility context
Delivery Expectations   trigger profile and audit
                        expectations (Determination 7)
Lineage                 lifecycle transitions and
                        registration history
Metadata                extension surface
```

**Notification Contract**:

```text
Identity                unique notification identity
Subscription Linkage    the subscription and its template
                        state at trigger time
Trigger Event           the matched discovery event
                        (result identity)
Result References       references to the matched
                        Discovery Result — never content
                        copies
Visibility Evaluation   the delivery-time visibility
                        outcome, including denials
                        (fail-closed, content-free)
Delivery Scope          what the notification carries
                        (references, provenance pointers)
Lineage                 trigger → result → provenance →
                        visibility chain
Metadata                extension surface
```

The eight representation responsibilities ratified for discovery
artefacts (identity, scope, constraints, collection context,
visibility context, governance context, lineage, metadata) are
represented across these structures: collection context lives in the
subscription template's collection scope and strategy Collection
Affinity readings; governance context lives in the admissibility
constraints and visibility contexts.

### Determination 9 — Successor Consumption Contracts

```text
CAND-0137 (Mesh Re-Evaluation and Contradiction)
    Mesh re-evaluation may originate Discovery Requests
    through the ratified pipeline (ADR-0126 contract,
    unchanged). Ranking never consumes contradiction
    findings or re-evaluation verdicts as ranking inputs —
    verdicts are governance-adjacent knowledge states, not
    popularity signals; re-evaluation events are not
    novelty or popularity events. Subscriptions may observe
    re-evaluation-driven discovery results only through
    ratified subscription semantics and delivery-time
    visibility evaluation.

CAND-0139 (Visibility Model)
    Authors visibility policy mechanics for the ADR-0124
    instrument (ADR-0126/0127 contracts, unchanged). The
    delivery-time visibility evaluation ratified herein
    (Determination 7) consumes those mechanics; the
    subscription audit tiers and snapshot-sharing
    authorisations CAND-0139 authors are the policy side of
    the V-1…V-4 constraints. Subscription and notification
    never define visibility rules.

CAND-0143 (Persistence and Recovery)
    Subscriptions, ranking contexts and notification
    records persist within the fabric storage hierarchy
    under ADR-0120 neutrality. The structures ratified in
    Determination 8 are the persistence contract surface.
    Recovery of subscription state and notification
    lineage is a CAND-0143 concern; ranking contexts are
    provenance-complete by construction and recoverable
    with their results.

CAND-0144 (Operational Durability)
    Delivery mechanics for the Notification Contract —
    channels, transports, guarantees, batching, fan-out,
    retry — are operational concerns behind the ratified
    contract. The fail-closed visibility discipline
    (V-1…V-4) is architectural and bounds every delivery
    mechanism: no operational posture may deliver what
    visibility denies or silently drop without the
    content-free denial record.
```

**Discovery Goal registry consumption.** The `Recommend` and
`Subscribe` goal definitions are Registry Artefacts (ADR-0126
Determination 2); their registry governance follows the
ADR-0119/ADR-0123 disciplines. Ranking Strategy definitions join the
same registry pattern (Determination 1).

### Determination 10 — Open-Question Dispositions, Successor Routing Record and Boundary Preservation Record

Every routed concern carries an explicit class and owner. None is
silently resolved.

```text
F9-OQ2  Resolved      Determination 3 — the three composition
        (ranking      modes (Weighted, Hybrid, Composed) with
        composition)  declared fusion/precedence, mandatory
                      tie-breaking, provenance-complete
                      composition, and override boundaries;
                      strategy definitions are registry-
                      stewarded, referenced per request.

F9-FC2  Resolved      Determination 4 — the recommendation
        (advanced     boundary (ADR-0126) completed with the
        recommenda-   recommendation behaviour model, input
        tion engines) disciplines and suggestion-result
                      semantics; persona and understanding-
                      activity signals bounded as read-only
                      provenance surfaces; algorithm internals
                      remain implementation concerns excluded
                      by the commission's non-goals. No
                      successor may reopen the boundary without
                      amending ADR-0126 or this record.

F9-OQ1  Resolved      ADR-0126 Determination 2 (goal registry) —
        (inherited)   unchanged; Recommend and Subscribe are
                      Registry Artefact classes.

F9-OQ3  Resolved      ADR-0127 Determination 5 (activation
        (inherited)   weighting) — unchanged; the context/ranking
                      weighting boundary is restated and
                      enforced in Determinations 2, 3 and 5.

F9-OQ4  Resolved      ADR-0126 Determination 3 (provenance
        (inherited)   classes) — unchanged; Ranking Selection
                      provenance is the composition audit
                      surface.

F9-OQ5  Resolved      ADR-0127 Determination 6 (snapshot
        (inherited)   visibility) — unchanged; snapshot binding
                      inherits the four Visibility Classes and
                      fail-closed resumption (Determination 5).

F9-FC1  Deferred      Goal framework convergence — unchanged
                      (ADR-0126); no successor may assume it.

F9-FC3  Deferred      Cross-lattice discovery — single logical
                      Lattice assumed; federated ranking and
                      delivery to the exchange foundations.

F9-FC4  Deferred      Distributed discovery execution —
                      distributed ranking and notification
                      delivery to the distributed fabric
                      discussions.

F9-FC5  Deferred      Discovery analytics — remains unowned
                      until a consuming ADR explicitly claims
                      it; ranking contexts and notification
                      audit records are telemetry-adjacent
                      surfaces but no analytics semantics are
                      ratified herein.

F9-FC6  Deferred      Discovery provider architecture — ranking
                      and delivery field-level mechanics
                      (scoring functions, fusion implementations,
                      delivery infrastructure) remain
                      implementation-form concerns.

F9-FC7  Deferred      Discovery and personas/scenas interaction —
                      persona signals bounded in Determination 4;
                      deeper interaction deferred.

F9-FC8  Deferred      Persistent cognitive workspaces — unchanged;
                      snapshot-bound subscriptions (Determination
                      5) provide a consumption seam without
                      ratifying workspace semantics.
```

**Boundary preservation record** — ratified invariants consumed
unchanged:

```text
ADR-0116    Ranking and subscription consume knowledge as
            references; canonicality preserved; neither ever
            mutates knowledge.
ADR-0117    Confidence and behaviour profiles are read-only
            ranking inputs; neither ranking nor notification
            alters Fact Status.
ADR-0118    Relationship Strength is a relationship-side
            metadata surface consumed read-only; linkage is
            service-mediated, never embedded.
ADR-0119    Registry Owns Meaning; strategy and goal
            definitions follow the registry disciplines;
            ranking never interprets predicate meaning.
ADR-0120    Storage represents; it does not define. No
            storage, ranking or delivery technology is
            selected herein.
ADR-0121    Perspective inputs remain filters and provenance,
            never ranking authority.
ADR-0122    Engram Priority is a read-only ranking surface;
            ranking never creates Engrams; Engram = What Is
            Understood, unchanged.
ADR-0123    Ranking and subscription are not Understanding
            Events; Understanding Event = Execution
            Construct, unchanged; notification never carries
            interpretation.
ADR-0124    Governance = Authority Fabric, unchanged. Ranking
            and subscription consume admissibility and
            visibility and never acquire governance
            authority; popularity is never acceptance.
ADR-0125    Collection = Scope And Purpose, unchanged.
            Membership ≠ Ownership and Collection ≠ Authority
            remain unchanged; Collection Affinity is
            organisational metadata; a subscription is never
            a collection membership.
ADR-0126    Discovery = Candidate Knowledge Construction,
            unchanged. The canonical pipeline, Ranking
            Position = Ordering Fact, the nine read-only
            input surfaces, the five provenance classes and
            the goal registry are consumed unchanged.
ADR-0127    Discovery Context = Accumulated Discovery State,
            unchanged. Context Weighting = Context Property
            = Discovery Behaviour, unchanged; no new ranking
            input surface; snapshot Visibility Classes and
            fail-closed resumption unchanged; context is not
            a delivery mechanism.
```

## Non-Goals

This ADR does not redefine:

```text
Discovery Requests, Results, Goals or the canonical
    pipeline (ADR-0126)
Discovery Context, context weighting, snapshots, windows
    or lineage (ADR-0127)
Collections, membership or collection governance
    (ADR-0125)
Governance authority, instruments or visibility policy
    (ADR-0124; policy mechanics remain CAND-0139's)
Understanding, interpretation or Engrams (ADR-0121/0122/0123)
Knowledge, meaning or vocabulary (ADR-0115/0116/0119)
```

This ADR does not define:

```text
Ranking algorithms, scoring functions or machine-learning
    models (implementation)
Recommendation-engine internals (F9-FC2 remainder is
    architecturally closed; mechanics are implementation)
Notification infrastructure, channels, transports or
    delivery platforms (CAND-0144 and implementation)
Search engines, indexes or databases (implementation)
Contradiction semantics or mesh re-evaluation behaviour
    (CAND-0137)
Visibility policy mechanics (CAND-0139)
```

## Consequences

### Benefits

```text
B-1  Ranking strategies become first-class, registry-
     stewarded, per-request referenced constructs —
     pluggable ordering without hard-coding (D-4).
B-2  F9-OQ2 closes: hybrid, weighted and composed ranking
     have declared mechanisms with deterministic tie
     handling and provenance-complete composition.
B-3  F9-FC2 closes: recommendation is bounded discovery
     behaviour with explicit input disciplines; popularity
     can never masquerade as trust.
B-4  The context/ranking weighting boundary is restated and
     enforced at three determination points, protecting the
     ADR-0127 ratification.
B-5  The reconciled dual mandate is discharged coherently:
     subscriptions express interest through discovery
     semantics, and delivery is visibility-evaluated, fail-
     closed and lineage-complete.
B-6  Successors (CAND-0137/0139/0143/0144) receive explicit
     contracts without reopening ranking, subscription or
     notification semantics.
```

### Trade-offs

```text
T-1  Mandatory tie-breaking and declared precedence make
     strategy authorship more demanding — implicit or
     emergent ranking behaviour is deliberately impossible.
T-2  Composition is provenance-complete, which grows result
     provenance volume; explainability is purchased with
     record size.
T-3  Delivery-time visibility evaluation means subscription
     outcomes can change as visibility moves independently
     of subscription state — correct per ADR-0124, but
     subscribers observe denial without content.
T-4  No new ranking input surface for context signals:
     context-derived ranking behaviour is confined to what
     provenance already records, trading expressive power
     for boundary stability until an explicit amendment.
T-5  Subscriptions are deliberately weaker than collections
     for organising interest (no membership semantics), so
     interest aggregation patterns must be built atop
     subscriptions, not inherited from ADR-0125.
```

### Costs

```text
C-1  Four new responsibility-grade structures (strategy,
     ranking context, subscription, notification contract)
     enter the discovery layer's representation surface.
C-2  Registry stewardship extends to strategy definitions —
     a new Registry Artefact class requiring stewardship
     and acceptance workflow.
C-3  Subscription lifecycle, lineage and audit records
     impose persistent record-keeping obligations on the
     discovery layer ahead of CAND-0143/0144.
```

## Risks

```text
R-1  Boundary pressure: demand for context-derived ranking
     may push toward a tenth input surface; the amendment
     path (ADR-0126) is explicit and must be used — silent
     surface growth is the failure mode to watch.
R-2  Popularity drift: behavioural signals (popularity,
     novelty) are legitimate inputs but could be
     misread as quality or trust downstream; the ordering-
     fact doctrine and provenance labelling are the
     defences, and consumer education is an operational
     obligation.
R-3  Subscription sprawl: unbounded active subscriptions
     could create evaluation load; lifecycle states and
     admissibility bounds exist, but volume governance is
     an operational concern for CAND-0144.
R-4  Composition complexity: Composed mode's stage
     pipelines could grow into undeclared execution
     graphs; R-5 (reference-only composition, no merging)
     and provenance completeness are the containment.
R-5  Delivery-time visibility re-evaluation cost: evaluating
     the subscriber's visibility per delivery may be
     expensive at scale; the architecture requires it
     (V-1) and operational optimisation belongs to
     CAND-0144 without weakening the discipline.
R-6  Scope proliferation: subscriptions add a third
     interest-registration surface alongside requests and
     collections; the non-overlap (subscriptions are
     neither requests nor memberships) is stated, but
     consumer confusion is a live risk.
```

## Alternatives Rejected

### AR-1 — Single Canonical Ranking Model (OC-1)

Contradicts F:9.3 and the per-request strategy doctrine; hard-codes
ranking. A single model cannot serve the eight goal types' differing
ordering needs and would concentrate ordering authority discovery was
designed to distribute.

### AR-2 — Ranking As Governance Policy (OC-2)

Makes weights governance instruments, collapsing the ADR-0127
distinction between bounding the space and determining influence, and
giving governance an influence channel over candidate ordering it
never ratified. Governance bounds admissibility; it does not rank.

### AR-3 — Ranking Position As Artefact Property (OC-3)

Directly violates ADR-0126's ordering-fact doctrine and would mutate
canonical artefact semantics per strategy run — an impossible
requirement when multiple strategies order the same candidate set.

### AR-4 — Recommendation As Promotion Or Acceptance Act (OC-4)

Creates a trust channel outside ADR-0124's instruments and lets
popularity acquire epistemic authority — precisely the leak
ADR-0126 Determination 7 was written to prevent.

### AR-5 — Subscription As Collection Membership (OC-5)

Violates Membership ≠ Ownership and Collection ≠ Authority, would
make collections delivery lists (a governance-state change through
the back door), and would force delivery semantics into an
organisation artefact that owns none. Subscriptions are discovery-
layer interest, expressed through discovery semantics per the
ratified contracts.

## Follow-On Considerations

```text
F-1  Quality review is the immediate follow-on; readiness
     determination is excluded from this commission.
F-2  CAND-0137 (Mesh Re-Evaluation and Contradiction) and
     CAND-0139 (Visibility Model) consume Determination 9
     contracts; CAND-0139's policy mechanics complete the
     policy side of V-1…V-4.
F-3  CAND-0143 (Persistence and Recovery) and CAND-0144
     (Operational Durability) receive the Determination 8
     structures and the delivery contract as their
     consumption surfaces.
F-4  A tenth ranking input surface (e.g. a first-class
     context-relevance surface) requires an explicit
     amendment to ADR-0126; no successor may assume one.
F-5  The CAND-0132 title reconciliation is settled by the
     ADR-0127 authority disposition and recorded in
     ECOS-F-01; the dual mandate is discharged by this
     draft and no further register action is required.
F-6  Cross-lattice subscription and federated delivery
     remain deferred (F9-FC3); this ADR assumes a single
     logical Lattice for ranking and delivery semantics.
```
