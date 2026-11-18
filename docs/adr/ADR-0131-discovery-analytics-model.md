ADR-0131
Discovery Analytics Model

Status: Ratified
 Date: 2026-11-12
 Category: Knowledge Fabric Architecture — Discovery and Retrieval Model
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model); ADR-0123 (Understanding Model); ADR-0124 (Governance Stewardship Model); ADR-0125 (Collection Model); ADR-0126 (Discovery Model); ADR-0127 (Discovery Context Model); ADR-0128 (Discovery Ranking Strategy Model); ADR-0129 (Distributed Discovery Model); ADR-0130 (Federated Discovery Exchange Model)
 Blocks: None (authorises CAND-0144, CAND-0145, CAND-0137 and future analytics consumers)
 Source Candidate: .fugue/work/adr-candidates/CAND-0136-discovery-analytics-model.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-12)
 Numbering: Promoted as ADR-0131 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0131 Authority Disposition (ECOS-F Architecture Authority, 2026-11-12) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0131; authority findings A-01…A-10 satisfied with no ratification-blocking, promotion-impacting or dependency-impacting findings; Discovery Analytics ratified at architectural grade as the read-only observation capability over the discovery layer — a capability, not an artefact class, policy, execution construct or pipeline stage; the four F9-FC5 disciplines (Discovery Telemetry, Activation Analysis, Traversal Analytics, Knowledge Heatmaps) ratified as analytic disciplines within the single capability; F9-FC5 removed from the deferred-concern register — the unowned status recorded at ADR-0126, re-confirmed at ADR-0127 and ADR-0128, is removed by this record and no successor may reopen the analytics identity, source, visibility or governance boundaries without amending this record or the owning ADRs; the Analytics Observation Record and Aggregate Observation Record record classes ratified with their complete negative-space definitions — never an Assertion, Registry definition, Engram, Collection, Ranking Strategy, governance record, Discovery Result, Understanding output or knowledge artefact; the source-anchoring rule ratified (every observation resolves to a ratified record surface — the five ADR-0126 provenance classes, ADR-0127 context lineage, or ADR-0128 notification lineage and lifecycle records — and an observation with no ratified source surface is not recorded); the observational-only and read-only disciplines ratified at every layer; the V-A…V-D aggregate visibility rules ratified as corpus doctrine — aggregate eligibility (composed only from observations the aggregating context is visibility-permitted to hold), fail-closed divergence (excluded, never summarised), re-identification prohibition (an aggregate must not expose what none of its permitted sources exposes) and consumption-time visibility (never wider than the intersection of source visibilities, evaluated at consumption) — forming the composite fail-closed discipline with ADR-0128's V-1…V-4 delivery-time rules; the no-tenth-surface feedback prohibition ratified (no analytics pathway into ranking weighting, admissibility or strategy definition without an explicit ADR-0126 amendment via DA-FC1's F-4 path); analytics produces no decisions, permissions, authority or governance outcomes; the operational boundary ratified — knowledge-health metrics, vitality scoring, lifecycle management and AI-assisted governance are CAND-0145's under F:12.12–12.13, consumed by reference only; DA-FC1 (analytics-informed configuration feedback) recorded Deferred, owned by the ECOS-F Architecture Authority with the claiming requirement and F-4 amendment path, outside current doctrine; the routed-venue label mapping recorded — historical pre-reconciliation references to "CAND-0135 (Node and Mesh Membership)" and "CAND-0134 (Distributed Fabric Foundations)" read under Register Reconciliation Act 2026-01 and the ratified corpus as the Federated Discovery Exchange concern (CAND-0135 re-titled, ratified as ADR-0130) for the cross-lattice analytics remainder and the Distributed Discovery concern (CAND-0134 re-titled, ratified as ADR-0129) for distributed analytics execution; F:9 and F:12 remain unratified corpus consumed by reference and never ratified or redefined herein; no silent resolution, no boundary leakage
    - `.fugue/work/adr-candidates/CAND-0136-discovery-analytics-model-quality-review.md` (quality assessment: 48/50 PASS — Strong ADR; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical findings; no Major findings; two Minor findings F-1 (V-A…V-4 shorthand declared at first use) and F-2 (capability-granularity alternative recorded in Determination 1) — both remediated during authoring with the remediation record appended to the sidecar; no outstanding remediation; Observations O-1…O-3 recorded; effective recommendation READY)
    - `.fugue/work/adr-candidates/CAND-0136-discovery-analytics-model-readiness-determination.md` (readiness determination: Path A — quality only, no DECOR Assessment Present; readiness findings RD-01…RD-10 all PASS/SUITABLE; READINESS STATUS: READY; candidate advanced to Authority Disposition; promotion target ADR-0131 confirmed as the next free corpus identifier; both remediations verified landed in the candidate text; register reconciliation verified complete for all five drift classes; carried observations — DA-FC1 venue to be assigned promptly at the next register reconciliation, the F:9.13 + ADR-0127 dual-citation note for any future Determination 4 revision, the routed-venue label mapping recorded at disposition, and ADR-0130's NQ4 (cross-lattice exchange-record telemetry) now claimable against this ADR's analytics model)
    - ECOS-F Register Reconciliation Act 2026-01 (ECOS-F Architecture Authority) — register reconciliation act; Wave 8 commissioning identities declared authoritative (CAND-0136 = Discovery Analytics Model); former Group DF entry displaced to DF-C (Placement Policy Framework) as an uncommissioned Recommissioned Concern with attached F10-OQ4/OQ5 returned Unassigned (Determination 4); CAND-0136 recorded in the Discovery architecture track (Determination 6); dependency graph reconciled (ADR-0126 → CAND-0134/0135/0136; CAND-0136 → future analytics consumers; the historical Group DF chain superseded; the former CAND-0135 ↔ CAND-0136 placement interplay displaced to DF-B/DF-C) (Determination 5); wave authoring retired in favour of serial single-candidate commissioning
    - ECOS-F Wave 8 ADR Authoring Commissioning Plan — CAND-0136 commission (architect direction, 2026-11-11) — authorising commission; formally claims F9-FC5 (Discovery Analytics), which remains intentionally unowned through ADR-0128, and removes its unowned status; re-titles CAND-0136 from the Group DF placement concern to the Discovery-layer analytics concern; directs the ten required outcomes (D-1…D-10), the immutable constraints (pipeline, context, ranking, governance, collection, validation and technology-neutrality invariants), the explicit non-goals including the CAND-0145 knowledge-health boundary, and the successor contracts for CAND-0144 and future analytics consumers
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; stewardship boundaries are the seam map for all subsequent ADRs; analytics holds no canonical-definition, stewardship or acceptance authority)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge; One Assertion, Many Interpretations; analytics observation records and aggregate observation records are never Assertions, never knowledge artefacts and never participate in knowledge; observation never mutates knowledge)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status belongs to knowledge; confidence classes are knowledge-side disciplines consumed as read-only metadata; analytics observes their recorded provenance surfaces and never alters Fact Status or behaviour profiles)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent artefacts; linkage is service-mediated and never embedded; traversal analytics observes traversal over relationships without owning, mutating or re-weighting them)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; analytics never interprets predicate meaning; observation is not interpretation)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — storage represents, never defines; no analytics storage, telemetry or aggregation technology is selected herein)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; analytics observes their recorded application and never performs interpretation)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; analytics never produces Engrams and never alters Engram Acceptance State; the Full/Partial/Unavailable reconstructability pattern is consumed for lineage analytics)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — Understanding Event as canonical execution construct; analytics is not Understanding execution, never performs interpretation and never consumes interpretation internals beyond their ratified provenance surfaces)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — Governance = Authority Fabric; four governing instruments (Visibility, Promotion, Challenge, Delegation) and six authority classes; analytics consumes governance constraints and visibility and never acquires governance authority; exercises no instrument; analytics records are governed artefacts failing closed; visibility authority remains ADR-0124 / CAND-0139)
    - `docs/adr/ADR-0125-collection-model.md` (ratified — Collection = Scope And Purpose; Membership ≠ Ownership; Collection ≠ Authority; aggregate observation records are never collections and never populate collections)
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; canonical pipeline Governance Filter → Collection Filter → Discovery Execution → Candidate Set → Understanding Input, canonical, non-reorderable, monotonic narrowing, fail-closed; eight discovery goal types; five provenance classes (Match Basis, Scope Basis, Traversal Path, Filter Trail, Ranking Selection); nine ranking input surfaces as read-only metadata; Ranking Position = Ordering Fact; F9-FC5 recorded Deferred without an owner until explicitly claimed by a consuming ADR — claimed, owned and resolved by this ADR; analytics occupies no pipeline position)
    - `docs/adr/ADR-0127-discovery-context-model.md` (ratified — Discovery Context = Accumulated Discovery State; six-class context family; immutable-state discipline; four-mode decay taxonomy; weighting boundary — context weighting is a Context Property exercised as Discovery Behaviour, never governance policy, ranking or acceptance; snapshot Visibility Classes (Private, Shared, Collection, Mesh reserved); Full/Partial/Unavailable lineage reconstructability — the primary observation substrate for activation and lineage analytics, consumed read-only and never reconstructed by analytics)
    - `docs/adr/ADR-0128-discovery-ranking-strategy-model.md` (ratified — Ranking = Ordering Discipline Over Candidate Sets with the six negations, the nine read-only input surfaces and the no-tenth-surface rule; three composition modes; Subscription = Registered Discovery Interest with the four-state lifecycle; notification contract with delivery-time visibility evaluation V-1…V-4, fail-closed, content-free denial records, lineage-derived notification state; Observation O-3 — subscription volume governance deferred to CAND-0144; analytics observes the recorded surfaces of all of these and never feeds back into ranking and never governs subscription volume)
    - `docs/adr/ADR-0129-distributed-discovery-model.md` (ratified — Discovery Partition = Node-Local Execution Scope Of One Logical Discovery Concern; one logical candidate set; single-logical-fabric doctrine with cross-lattice discovery routed to ADR-0130; this ADR assumes a single logical Lattice for analytics semantics — distributed analytics execution is the analytics-relevant remainder of F9-FC4, routed to the Distributed Discovery concern (CAND-0134 as re-titled, ratified as ADR-0129))
    - `docs/adr/ADR-0130-federated-discovery-exchange-model.md` (ratified — Federated Discovery Exchange as boundary-composed concern; XB-1…XB-6 boundary rules; per-fabric trust; provenance subclassing within the five ADR-0126 classes; NQ4 — cross-lattice exchange-record telemetry — deferred unowned and now claimable against this ADR's ratified analytics model by a future exchange-analytics successor; the cross-lattice analytics remainder of F9-FC3 routes to the Federated Discovery Exchange concern and the durability/persistence successors)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/discovery-model.md` (F:9 primary source — NOT ratified corpus, consumed by reference; Future Concerns register, F9-FC5 verbatim: "Future support for: Discovery Telemetry / Activation Analysis / Traversal Analytics / Knowledge Heatmaps remains undefined. Deferred."; F:9.5 traversal; F:9.10 provenance; F:9.7 understanding; F:9.13 physical pruning as operational concern)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/operational-model.md` (F:12 — NOT ratified corpus, consumed by reference: F:12.12 knowledge-health metrics — vitality score, decay candidates, relationship density, connectivity, archive candidates, knowledge growth — distinct from infrastructure health; F:12.13 operational governance — operations classified and governed independently from knowledge activities; AI-assisted lifecycle recommendation where explicitly authorised; establishes the boundary consumed herein: knowledge-health metrics and AI-assisted lifecycle recommendation are operational governance (CAND-0145 territory), not discovery analytics)
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0136 is promoted as
ADR-0131, accepting the continuing candidate/corpus offset. The register
placeholders DF-A, DF-B and DF-C (Distributed Fabric Foundations; Node
and Mesh Membership Model; Placement Policy Framework) carry no reserved
corpus identifiers and shall receive the next available corpus
identifiers at the time of their recommissioning and ratification.

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-12 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion
Status: AUTHORISED as ADR-0131; Effective Date: 2026-11-12). Promoted from
`.fugue/work/adr-candidates/CAND-0136-discovery-analytics-model.md`
per the promotion authorisation. The quality review recorded no Critical
or Major findings and two Minor findings (F-1 notation declaration, F-2
capability-granularity alternative) remediated during authoring before
review close; the readiness determination recorded readiness findings
RD-01…RD-10 all PASS with READINESS STATUS READY and verified both
remediations landed in the candidate text; the authoring-time register
divergence was reconciled by Register Reconciliation Act 2026-01 before
readiness — the Wave 8 commissioning title "Discovery Analytics Model" is
authoritative, the former Group DF entry was displaced to DF-C (Placement
Policy Framework) as an uncommissioned concern, and the attached F10-OQ
assignments were returned Unassigned. One promotion-time editorial
application of no architectural substance was made at promotion: the
ratified-baseline block in the Context section was updated to record
ADR-0129 and ADR-0130 as ratified (ADR-0115 through ADR-0130).

This ADR refines the discovery layer at its observational boundary and
consumes ADR-0115 through ADR-0130 without redefining Discovery =
Candidate Knowledge Construction, the canonical pipeline, the provenance
classes, Ranking Position = Ordering Fact, Discovery Context =
Accumulated Discovery State, the snapshot Visibility Classes, Ranking =
Ordering Discipline Over Candidate Sets, the nine input surfaces, the
no-tenth-surface rule, Subscription = Registered Discovery Interest, or
the Authority Fabric. Successor ADRs (CAND-0137, CAND-0139, CAND-0143,
CAND-0144, CAND-0145 and future analytics consumers) refine this ADR's
analytics model and must not redefine the following ratified doctrine
without an explicit amendment to this record: Discovery Analytics = the
read-only observation capability over the discovery layer — a
capability, not an artefact class, policy, execution construct or
pipeline stage, with no position in the canonical pipeline; the four
F9-FC5 disciplines (Discovery Telemetry, Activation Analysis, Traversal
Analytics, Knowledge Heatmaps) as analytic disciplines within the single
capability; the Analytics Observation Record and Aggregate Observation
Record classes with their complete negative-space definitions — never an
Assertion, Registry definition, Engram, Collection, Ranking Strategy,
governance record, Discovery Result, Understanding output or knowledge
artefact; the source-anchoring rule — every observation resolves to a
ratified record surface (the five ADR-0126 provenance classes, ADR-0127
context lineage, or ADR-0128 notification lineage and lifecycle records)
and an observation with no ratified source surface is not recorded; the
V-A…V-D aggregate visibility rules — aggregate eligibility, fail-closed
divergence, the re-identification prohibition and consumption-time
visibility — forming the composite fail-closed discipline with
ADR-0128's V-1…V-4 delivery-time rules; the feedback prohibition — no
analytics pathway into ranking weighting, admissibility or strategy
definition without an explicit ADR-0126 amendment (the F-4 path); the
authority boundary — analytics produces no decisions, permissions,
authority or governance outcomes and exercises no instrument; and the
operational boundary — knowledge-health metrics, vitality scoring,
lifecycle management and AI-assisted governance are CAND-0145's under
F:12.12–12.13, consumed by reference only. F9-FC5 is Resolved by this
ADR and removed from the deferred-concern register — no successor may
treat it as unowned. DA-FC1 (analytics-informed configuration feedback)
remains Deferred, owned by the ECOS-F Architecture Authority with the
claiming requirement and the F-4 amendment path; the feedback
prohibition stands without exception until claimed. The routed-venue
label mapping is authority-recorded: historical pre-reconciliation
references to "CAND-0135 (Node and Mesh Membership)" and "CAND-0134
(Distributed Fabric Foundations)" read, under Register Reconciliation
Act 2026-01 and the ratified corpus, as the Federated Discovery Exchange
concern (CAND-0135 as re-titled, ratified as ADR-0130) for the
cross-lattice analytics remainder of F9-FC3 and the Distributed
Discovery concern (CAND-0134 as re-titled, ratified as ADR-0129) for
distributed analytics execution (the F9-FC4 remainder); no architectural
content transfer is implied. F:9 and F:12 are consumed by reference only
and are never ratified or redefined by this ADR.

## Context

The foundation, interpretation, understanding, governance, organisation,
discovery, discovery-context and ranking layers are ratified:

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
ADR-0128    Discovery Ranking Strategy Model
ADR-0129    Distributed Discovery Model
ADR-0130    Federated Discovery Exchange Model
```

ADR-0126 ratified Discovery as Candidate Knowledge Construction with
the canonical pipeline, the five provenance classes, the nine read-only
ranking input surfaces and the Ranking Position = Ordering Fact
doctrine. ADR-0127 ratified Discovery Context as Accumulated Discovery
State with the six-class context family, the immutable-state
discipline, the four-mode decay taxonomy, the weighting boundary and
the Full/Partial/Unavailable lineage classes. ADR-0128 ratified Ranking
as Ordering Discipline Over Candidate Sets with the no-tenth-surface
rule, Subscription as Registered Discovery Interest with the four-state
lifecycle, and the notification contract with delivery-time visibility
evaluation, content-free denial records and lineage-derived
notification state.

One future concern has been carried unowned through all three
discovery-layer ratifications. The source record (F:9 Future Concerns
register, F9-FC5) states it directly:

```text
F9-FC5 — Discovery Analytics

Future support for: Discovery Telemetry / Activation Analysis /
Traversal Analytics / Knowledge Heatmaps remains undefined. Deferred.
```

ADR-0126 deferred F9-FC5 "without an owner until explicitly claimed by
a consuming ADR"; ADR-0127 and ADR-0128 re-confirmed the same. The
material the concern names has since been ratified in fragmentary form
— discovery provenance, context lineage, ranking selection records,
subscription lifecycle and notification lineage with content-free
denial records. The raw observation substrate exists across the
ratified discovery surfaces; the analytics capability that would
observe it does not.

The operational layer has meanwhile fixed an adjacent boundary any
analytics model must respect: the fabric shall expose Knowledge Health
metrics in addition to operational metrics (F:12.12), and knowledge
lifecycle management is policy-driven operational governance with
AI-assisted recommendation where explicitly authorised (F:12.13) —
material belonging to CAND-0145 (operational governance, not discovery
analytics), consumed here without redefinition. The Wave 8 Commissioning
Plan (2026-11-11) now claims F9-FC5 for this candidate and directs its
resolution; this ADR closes that gap.

## Problem Statement

Nine concerns remain architecturally undefined:

```text
1. Analytics identity — what Discovery Analytics IS and is not; what record
   class it produces; its pipeline position, stewardship class and authority.
2. Analytics sources — what may contribute analytics observations and what
   may never contribute, anchored to the ratified provenance classes.
3. Discovery Telemetry — request-, execution- and result-level telemetry;
   what is recorded at each boundary and what must never be recorded.
4. Context analytics (activation analysis) — read-only analysis over
   ADR-0127 structures, never exposing weighting beyond ratified provenance.
5. Ranking analytics — strategy usage, composition and ranking-selection
   provenance, never feeding back into weighting, admissibility or strategy.
6. Subscription analytics — subscription lifecycle, delivery outcomes and
   denial records; volume observations handed to CAND-0144.
7. Lineage analytics — analysis over ADR-0127/0128 lineage records that
   never mutates lineage and never performs reconstruction.
8. Aggregation boundaries — what aggregation produces and must never create;
   heatmap/traversal status; re-identification and visibility constraints.
9. Governance participation — consuming constraints and visibility without
   acquiring authority; AI recommendation boundary; the CAND-0145 boundary.
```

Without these, F9-FC5 remains an unowned label any successor could
fill with a governance instrument, a knowledge artefact class or a
ranking input — precisely the leaks the ratified corpus was built to
prevent.

## Decision Drivers

```text
D-1   F9-FC5 is claimed here by the Wave 8 Commissioning Plan and must be
      resolved at architectural grade without redefining ratified doctrine.
D-2   Analytics is observational only: never influences ranking weighting,
      admissibility, acceptance, authority, trust or visibility policy.
D-3   A tenth analytics-derived ranking input surface is prohibited
      without an explicit ADR-0126 amendment (the F-4 path, ADR-0128).
D-4   Analytics sources are the ratified provenance and record surfaces
      only — analytics invents no new source surfaces.
D-5   Governance = Authority Fabric (ADR-0124): analytics consumes
      constraints and visibility and never acquires governance
      authority; visibility authority remains ADR-0124 / CAND-0139.
D-6   Analytics sees only what visibility permits, fail-closed — for
      its sources, its records and its aggregates.
D-7   Knowledge canonicality (ADR-0116): analytics records are not
      Assertions; they do not participate in knowledge.
D-8   Knowledge-health metrics (vitality score, decay candidates,
      archival recommendation) are operational governance (CAND-0145
      territory) — the boundary is consumed, not redrawn.
D-9   Subscription volume observations feed CAND-0144 durability by
      reference; the ADR-0128 O-3 obligation is consumed, never redefined.
D-10  Implementation neutrality: no analytics engines, databases,
      time-series stores, machine-learning models or dashboards are
      selected (commission non-goals).
```

## Options Considered

### OC-1 — Analytics As Governance Instrument

Analytics-derived signals (heat, traversal frequency, activation
density) treated as governance inputs. Rejected: analytics would
acquire governance authority it never ratified (ADR-0124); governance
acts through four instruments and observation is not one of them.

### OC-2 — Analytics As Knowledge

Aggregate records (heatmaps, activation distributions) persisted as
first-class knowledge artefacts. Rejected: violates ADR-0116
canonicality — a heatmap is an observation about discovery behaviour,
never knowledge about the world.

### OC-3 — Analytics As Ranking Input Surface

Analytics products routed into ranking as a tenth input surface
(analytics-derived popularity, heat-weighted ordering). Rejected: the
no-tenth-surface rule (ADR-0128) prohibits any new ranking surface
without an explicit ADR-0126 amendment.

### OC-4 — Inline Observational Coupling

Analytics embedded into discovery execution paths — sampling, gating
or altering pipeline behaviour as a side effect of observation.
Rejected: the pipeline is canonical, non-reorderable and monotonic
(ADR-0126); an observer that changes the observed is not observational.

### OC-5 — Unbounded Analytics

Analytics observes everything — artefact content, interpretation
internals, governance deliberation — for maximal fidelity. Rejected:
visibility is fail-closed (ADR-0124); those are not analytics sources
under any posture.

### OC-6 — Read-Only Observational Layer With Derived Aggregates Over Ratified Provenance Surfaces (Selected)

Discovery Analytics is ratified as a read-only observation capability
over the discovery layer. It observes the ratified provenance and
record surfaces, produces derived observational records, and composes
aggregate observation records (knowledge heatmaps, traversal analytics)
that honour the visibility of their sources and fail closed. Analytics
acquires no authority, produces no knowledge, feeds no ranking surface
and holds no pipeline position. Telemetry, activation analysis,
traversal analytics and knowledge heatmaps are analytic disciplines
within this single capability. No technology is selected.

## Decision

### Determination 1 — Analytics Identity

**Discovery Analytics is the read-only observation capability over
the discovery layer.** Analytics observes discovery-layer behaviour as
it occurs and produces derived observational records describing that
behaviour, never participating in the activity it observes. It is
ratified as a **capability** — not an artefact class, not a policy,
not an execution construct, not a pipeline stage.

```text
Discovery Analytics  =  Read-Only Observation Capability
                         Over The Discovery Layer

Analytics Observation Record  =  Derived Record Describing
                                  Observed Discovery-Layer
                                  Behaviour
```

**Capability identity.** Discovery Analytics is a discovery-layer
capability alongside Discovery itself, in the same sense that ADR-0126
ratified Discovery as a capability distinct from Search, Understanding,
Storage, Explanation and Interpretation. The four disciplines named by
F9-FC5 are analytic disciplines within this single capability:

```text
Discovery Telemetry      Determination 3 — request-level,
                         execution-level and result-level observation
Activation Analysis      Determination 4 — read-only analysis over
                         ADR-0127 context structures
Traversal Analytics      Determination 8 — aggregate observation
                         records over traversal behaviour
Knowledge Heatmaps       Determination 8 — aggregate observation
                         records over knowledge-encounter density
```

No discipline is a separate capability; all four inherit the identity,
source, visibility and governance disciplines ratified herein.

**Capability granularity.** An alternative decomposing analytics into
four separate capabilities — one per F9-FC5 discipline — was considered
and rejected. The four disciplines share one identity, one source
model, one visibility posture and one governance posture; splitting
them into separate capabilities would add registry, stewardship and
successor-contract surfaces without architectural gain, and would
invite consumers to treat the disciplines as independently governable
when the aggregate rules require them to compose. A single analytics
concern with four disciplines is ratified instead.

**Pipeline position.** Analytics occupies **no position** in the
canonical pipeline. The pipeline Governance Filter → Collection Filter
→ Discovery Execution → Candidate Set → Understanding Input is
canonical, non-reorderable and monotonic (ADR-0126); analytics neither
inserts itself into a stage nor observes by altering one. It attaches
to ratified observation points — the provenance classes, context
lineage, notification lineage — and records what those surfaces already
carry. An observer that gated, sampled or re-shaped a stage would be a
pipeline participant, and analytics is ratified never to be one.

**The record class.** The Analytics Observation Record is a derived
observational record, stewarded within the discovery layer and subject
to the ratified visibility model — not a canonical knowledge artefact,
not an Assertion (ADR-0116), not a Registry definition (ADR-0119), not
an Engram (ADR-0122), not a Collection (ADR-0125), not a Ranking
Strategy (ADR-0128), not a governance record (ADR-0124). Its only
content is observation of ratified surfaces.

**What Analytics is not:**

```text
not Discovery            never constructs candidates, never executes the
                         pipeline, never performs traversal (ADR-0126)
not Governance           consumes constraints, acquires no authority;
                         not an instrument of the Authority Fabric
                         (ADR-0124)
not Ranking              never orders candidate sets, never contributes
                         a ranking input surface (ADR-0128)
not Understanding        never interprets; observation is not
                         interpretation (ADR-0121/0123)
not Knowledge            records are not Assertions and never participate
                         in knowledge (ADR-0116)
not Context Behaviour    never weights, decays, prunes or accumulates
                         context — weighting is a Context Property
                         exercised as Discovery Behaviour (ADR-0127)
not Operational          knowledge-health metrics, vitality and archival
                         recommendation are CAND-0145's (F:12.12–12.13)
not Subscription         never registers interest, delivers notifications
Or Delivery              or sets delivery rates (ADR-0128; CAND-0144's)
```

**What analytics consumes vs redefines.** Analytics consumes the
ratified discovery semantics read-only — the pipeline, the provenance
classes, the context structures and lineage, the ranking selection
records, the subscription lifecycle and the notification contract. It
redefines nothing. No ratified definition, boundary or doctrine is
edited by this ADR; where a boundary interacts with analytics, the
boundary stands and analytics conforms to it.

### Determination 2 — Analytics Sources

**Analytics observes the ratified discovery-layer record surfaces and
nothing else.** An analytics source is a ratified surface whose
content is already recorded by ratified discovery behaviour; analytics
invents no new source surfaces and reaches into no unrecorded state.

```text
Analytics Source  =  A Ratified Discovery-Layer Record Surface
                     Consumed Read-Only For Observation
```

**What may contribute analytics observations:**

```text
Discovery Requests          request identity, goal type, scope, strategy
                            references, requester class, temporal
                            metadata (ADR-0126 request model)
Discovery Results And       candidate set composition metadata, result
Candidate Sets              provenance, materialisation class
                            (ADR-0126 result model)
Traversal Steps             traversal path provenance; iterative
                            traversal events; newly introduced artefact
                            observations (F:9.5; Traversal Path class)
Context States, Chains,     activation states, chain composition,
Snapshots And Windows       snapshot events, window behaviour, decay-mode
                            application — as recorded in context lineage
                            and provenance (ADR-0127)
Ranking Selections          Ranking Selection provenance, composition
                            records, tie-breaker applications (ADR-0128)
Subscription Lifecycle      four-state lifecycle transitions (Registered,
Events                      Active, Suspended, Retired) (ADR-0128)
Notification And Delivery   delivery events, content-free denial records,
Events                      notification lineage (ADR-0128)
Provenance Records          the five ratified classes (ADR-0126), plus
                            ADR-0127 context lineage and ADR-0128
                            notification lineage
```

**What may NOT contribute analytics observations:**

```text
Artefact content beyond      only visibility-permitted metadata surfaces,
visibility-permitted         never assertion statements, relationship
metadata                     payloads or meaning content (ADR-0116/
                             0119/0124)
Understanding                only the ratified provenance surfaces of
interpretation internals     understanding activity; lens chains,
beyond their ratified        strategies and reasoning content are not
provenance surfaces          analytics sources (ADR-0121/0123)
Governance deliberation      governance content, not discovery-layer
                             behaviour; analytics observes governance
                             constraints as consumed, never the
                             deliberation behind them (ADR-0124)
Context weighting            observed only as recorded in ratified
parameters beyond their      provenance and lineage (ADR-0127); live
ratified provenance          weighting internals are not a source
recording                    (Determination 4)
Live ranking surface         the nine input surfaces are observed through
values beyond recorded       their recorded Ranking Selection provenance,
selections                   not through a private live channel (ADR-0128)
Artefact existence or        where visibility denies an artefact to an
identity denied by           observation context, no observation of it is
visibility                   recorded — including its existence (ADR-0124;
                             fail-closed, Determination 9)
```

**Provenance anchoring.** Every analytics observation resolves to a
ratified record surface: one of the five ADR-0126 provenance classes,
ADR-0127 context lineage, or ADR-0128 notification lineage and
lifecycle records. An observation with no ratified source surface is
not recorded. The fabric already records what analytics needs; analytics
adds interpretation of those records, not collection of new ones.

**Fail-closed recording.** An observation is recorded only if
visibility permits it to be recorded in the observing context. Where
ADR-0128 provides content-free denial records, the denial event itself
is an observation record; the denied content never is. Recording
discipline never relaxes the visibility of any source.

### Determination 3 — Discovery Telemetry

**Telemetry is the request-level, execution-level and result-level
observation discipline of Discovery Analytics.** Telemetry records
what discovery did, at three bounded levels, derived entirely from the
ratified provenance and record surfaces.

```text
Discovery Telemetry  =  Request-Level, Execution-Level And
                         Result-Level Observation Of Discovery
                         Behaviour, Recorded As Analytics
                         Observation Records
```

**Request-level telemetry** observes the request as expressed: request
identity and temporal metadata; discovery goal type (ADR-0126 goal
registry); requested scope and collection context; referenced ranking
strategy by reference (ADR-0128 registry stewardship); requester class
within governance-bounded admissibility; session or snapshot binding
where present (ADR-0127).

**Execution-level telemetry** observes the pipeline as it ran:

```text
Filter Trail progression — governance and collection filters as
    they applied (ADR-0126 Filter Trail class)
Discovery execution events and traversal steps (F:9.5;
    Traversal Path class)
Context events — chain extension, window movement, snapshot
    creation or resumption, decay-mode application (ADR-0127)
Candidate construction events
Fail-closed denials, as recorded
```

**Result-level telemetry** observes the result as produced:

```text
Candidate set composition metadata — counts and materialisation class,
    never content
Result provenance completeness (Match Basis, Scope Basis, Traversal
    Path, Filter Trail, Ranking Selection)
Ranking Selection records — composition mode, tie-breaker (ADR-0128)
Materialisation outcome (Transient, Session, Persisted, Collection)
Understanding Input handoff completion (ADR-0126 stage 5)
```

**Provenance-complete by construction.** Every telemetry record is
derived from ratified provenance surfaces and carries its source
provenance references. Telemetry adds no fields to the pipeline,
creates no new record surfaces, and never requires discovery behaviour
to record anything it does not already record. Where a ratified
surface is absent — for example, a transient discovery that produced
no persisted provenance — telemetry observes the absence as an event
rather than reconstructing the missing content.

**What telemetry must never record:**

```text
Artefact content or meaning      only visibility-permitted metadata about
                                 encounters (ADR-0116/0124)
Understanding interpretation     only ratified provenance surfaces
internals                        (ADR-0123)
Governance deliberation or       only the Filter Trail constraint outcomes
decision rationale               (ADR-0124)
Visibility policy internals      observed as applied outcome, never as
                                 policy content (ADR-0124; CAND-0139's)
Anything the source visibility   fail-closed (Determination 2, 9)
does not permit
```

Telemetry never gates, samples, shapes or defers discovery behaviour
(OC-4 rejected). Its records are Analytics Observation Records
(Determination 1) and inherit every discipline that class carries.

### Determination 4 — Context Analytics (F9-FC5: Activation Analysis)

**Activation Analysis is the read-only analysis discipline over
ADR-0127 context structures.** It observes how accumulated discovery
state behaves — as recorded — and never touches the state itself.

```text
Activation Analysis  =  Read-Only Analysis Over Ratified
                         Context Structures And Their
                         Recorded Lineage
```

**Analysis surfaces.** Activation Analysis consumes the ADR-0127
structures and lineage read-only:

```text
Chain Depth Analysis      chain length and depth distributions, branch
                          and merge patterns, inheritance behaviour
                          (ADR-0127 Activation Chain, Discovery Tree)
Window Behaviour          window movement, windowed-context mode
                          application, logical pruning events
                          (ADR-0127 Activation Window; F:9.11/F:9.12)
Snapshot Usage            snapshot creation, resumption, branch origin
                          and materialisation events, by snapshot
                          Visibility Class (ADR-0127 Snapshot; Private,
                          Shared, Collection, Mesh reserved)
Decay-Mode Distribution   application of the four-mode decay taxonomy
                          (No Decay, Weighted Decay, Windowed Context,
                          Explicit Pruning) as lineage-recorded events
                          (ADR-0127)
Activation Frequency      activation of artefacts and context
                          participation patterns as recorded in lineage
                          and provenance
```

**Immutability discipline.** Activation States are immutable
(ADR-0127); analytics never mutates a state, chain, tree, snapshot or
window. Analysis is performed over the recorded lineage of immutable
states; where the lineage record is the only permitted surface,
analytics reads it and nothing beyond it. Physical pruning is a
governance-gated operational concern (F:9.13) and is never an
analytics act; analytics observes pruning events as lineage records.

**Reconstructability discipline.** Context lineage carries the
Full/Partial/Unavailable reconstructability classes (ADR-0127).
Activation Analysis observes the class of every lineage record it
reads: a Full record is analysed as complete; a Partial record only
over its available portion; an Unavailable record is observed as
unavailability — an event in its own right — and never reconstructed.
The reconstruction disciplines are ratified context behaviours, not
analytics functions (Determination 7).

**Weighting boundary.** Context weighting parameters are never exposed
as analytics inputs beyond their ratified provenance recording
(ADR-0127). The weighting boundary ratified at ADR-0127 — context
weighting is a Context Property exercised as Discovery Behaviour,
never governance policy, ranking or acceptance — is preserved
unchanged: analytics reads the recorded provenance of weighting
effects (which windows moved, which states were activated) and never
reads or infers live weighting parameters, weight vectors or scoring
internals as observation channels.

**What Activation Analysis is not:**

```text
not Activation Weighting   weighting is a Context Property exercised as
                           Discovery Behaviour (ADR-0127 Determination 5,
                           unchanged)
not Decay Or Pruning       decay and pruning disciplines are ratified
Control                    context behaviours; analytics observes their
                           application, never decides it
not Context Mutation       states, chains, snapshots and windows are
                           immutable or ratified-behaviour surfaces
                           analytics never alters (ADR-0127)
not Reconstruction         recovery, replay and chain reconstruction are
                           ratified context behaviours, never analytics
                           acts (Determination 7)
```

### Determination 5 — Ranking Analytics

**Ranking Analytics is the read-only analysis of ranking usage and
ranking-selection provenance per ADR-0128.** It observes how ordering
behaves across the ratified strategy system and never participates in
ordering.

```text
Ranking Analytics  =  Read-Only Analysis Of Strategy Usage,
                      Composition Behaviour And Ranking-
                      Selection Provenance
```

**Observed surfaces.** The nine ADR-0126 input surfaces and the
ADR-0128 strategy system are analysed read-only:

```text
Strategy Usage            which strategies were referenced, by which
                          requester classes, per goal type (ADR-0128
                          registry stewardship and per-request reference)
Composition Behaviour     Weighted, Hybrid and Composed mode application,
                          fusion and precedence declarations, tie-breaker
                          application (ADR-0128 composition modes)
Ranking-Selection         Ranking Selection provenance as the audit-of-
Provenance Analysis       record: which input surfaces were read, with
                          what recorded readings (ADR-0128; ADR-0126
                          Ranking Selection class)
Override Patterns         requester-configuration behaviour within
                          governance-bounded admissibility (ADR-0128)
Ordering Outcome          ordering facts about results — Ranking Position
                          = Ordering Fact, never an artefact property
                          (ADR-0126)
```

**The feedback prohibition.** Analytics must never feed back into
ranking weighting, admissibility or strategy definitions:

```text
Prohibited
    Analytics-derived signals    no tenth input surface; analytics-derived
    as ranking weights or        aggregates are prohibited ranking inputs
    surfaces                     without an ADR-0126 amendment (F-4 path)
    Analytics as                 admissibility is a governance surface
    admissibility input          (ADR-0124); observation never bounds
                                 configuration
    Analytics as strategy-       strategy definitions are registry-stewarded
    definition input             (ADR-0119/0123); observation never authors
                                 strategy
    Analytics-driven automatic   no analytics pathway may alter ratified
    retuning of weighting or     behaviour; see the routed remainder below
    configuration
```

**Popularity and novelty.** Popularity and Novelty are discovery-
observed signals already ratified within the nine input surfaces
(ADR-0126). Ranking Analytics observes the *observation* of those
surfaces — their recorded readings in Ranking Selection provenance —
and creates nothing new: no new surface, no new signal class, no new
authority. The ordering-fact doctrine stands unchanged: a popular
artefact is not a better-accepted artefact, and an analytics-derived
measure of popularity is not a quality, trust or acceptance signal.

**Routed remainder.** Whether analytics-derived observations may ever
inform governance-bounded configuration — requester-class strategy
defaults, admissibility profiles — is a future concern, not resolved
here. It is recorded as DA-FC1 in Determination 10 with explicit
ownership and venue. Until a consuming ADR claims it and any amendment
path is exercised, the feedback prohibition stands without exception.

**What Ranking Analytics is not:**

```text
not Ranking                  it never orders; Ranking = Ordering Discipline
                             Over Candidate Sets (ADR-0128, unchanged)
not A Ranking Input          never contributes a tenth surface (ADR-0128
                             no-tenth-surface rule)
not Admissibility            governance bounds the space; analytics never
                             does (ADR-0124)
not Strategy Authorship      registry disciplines own strategy definitions
                             (ADR-0119/0123/0128)
not Acceptance Or Trust      popularity is never acceptance or trust
                             (ADR-0126/0128)
```

### Determination 6 — Subscription Analytics

**Subscription Analytics is the read-only observation of subscription
lifecycle, delivery outcomes and denial records per ADR-0128.**

```text
Subscription Analytics  =  Read-Only Observation Of Subscription
                            Lifecycle Events, Delivery Outcomes
                            And Denial Records
```

**Observed surfaces.**

```text
Lifecycle Transitions      Registered → Active → Suspended → Retired as
                           they occur (ADR-0128 four-state lifecycle;
                           retirement permanent, renewal a new subscription)
Delivery Outcomes          delivery events and outcomes — delivered, denied
                           — as recorded in notification lineage (ADR-0128)
Denial Records             content-free denial records from fail-closed
                           delivery-time visibility evaluation (V-1…V-4);
                           the denial event is observed, the denied content
                           never is
Notification Lineage       lineage-derived notification state — trigger
                           events, evaluation outcomes, delivery records
                           (ADR-0128)
Binding Patterns           session and snapshot continuation bindings
                           through ratified discovery semantics
                           (ADR-0127/0128)
```

**Volume observations and the CAND-0144 handoff.** Subscription and
notification volume — delivery rates, denial rates, subscriber load,
fan-out pressure — are observed as analytics records. Those records
feed CAND-0144 (Operational Durability) as a **consumed-by-reference**
successor contract: CAND-0144 owns the operational governance of
subscription volume — rates, quotas and load controls — under the
authority flag recorded at the ADR-0128 disposition (Observation O-3,
flagged for explicit acknowledgment in the CAND-0144 commissioning
direction). This candidate acknowledges O-3 again as consumed-by-
reference and contributes the observational records CAND-0144 will
consume; it imposes no rate, quota or load control itself.

**What Subscription Analytics is not:**

```text
not Subscription Management  lifecycle transitions are subscriber-owned,
                             governance-bounded acts (ADR-0128); analytics
                             never registers, suspends, retires or renews
not Delivery                 delivery mechanics, channels, transports and
                             guarantees are behind the ratified contract
                             (CAND-0144 and implementation); analytics
                             never delivers, retries or reroutes
not Volume Governance        rates, quotas and load controls are CAND-0144's
                             (O-3 authority flag); analytics observes
                             volume, never governs it
not Visibility Evaluation    delivery-time visibility evaluation is a
                             ratified delivery discipline (V-1…V-4);
                             analytics observes its outcomes, never
                             performs it
```

### Determination 7 — Lineage Analytics

**Lineage Analytics is the read-only analysis over ratified lineage
records.** Two lineage systems exist: ADR-0127 context lineage with the
Full/Partial/Unavailable reconstructability classes, and ADR-0128
notification lineage with lineage-derived notification state.

```text
Lineage Analytics  =  Read-Only Analysis Over Ratified Lineage
                      Records — Context Lineage (ADR-0127) And
                      Notification Lineage (ADR-0128)
```

**Observed surfaces.**

```text
Lineage Completeness       distribution of Full, Partial and Unavailable
                           reconstructability across context lineage
                           (ADR-0127)
Reconstructability         which lineage records are recoverable by which
Distribution               ratified reconstruction discipline, as recorded
Lineage Gap Observation    absence or unavailability of lineage, observed
                           as an event — never reconstructed, never inferred
Notification Lineage       trigger-to-delivery chains, denial records, and
Integrity                  lineage-derived notification state (ADR-0128)
Provenance Chain Health    continuity and completeness of the five provenance
                           classes across materialised discovery (ADR-0126)
```

**Analytics never mutates lineage.** Lineage is a ratified record
obligation of discovery and context behaviour; analytics consumes it
and never writes it, amends it, prunes it or back-fills it. A gap in
lineage is observed as a gap; it is never silently repaired,
interpolated or reconstructed by an analytics act.

**Analytics never reconstructs.** The ratified reconstruction
disciplines — Snapshot Recovery, Discovery Replay, Chain
Reconstruction, Materialised Discovery Results (ADR-0127) — are
discovery and context behaviours. Analytics may observe their outcomes
as lineage events; it never performs reconstruction. An Unavailable
lineage record remains Unavailable to analytics: unavailability is
itself a durable observation, and treating reconstruction as an
analytics function would convert an observational capability into an
operational one.

**What Lineage Analytics is not:**

```text
not Lineage Authorship       lineage obligations belong to ratified
                             discovery and context behaviour (ADR-0126/0127)
not Lineage Mutation         analytics never writes or amends lineage
                             records
not Reconstruction           recovery, replay and chain reconstruction are
                             ratified context behaviours, never analytics
                             acts (ADR-0127)
not Persistence Or Recovery  lineage persistence, snapshot and backup
                             mechanics are CAND-0143/CAND-0144 concerns;
                             analytics observes lineage state, never
                             preserves it
```

### Determination 8 — Aggregation Boundaries (F9-FC5: Knowledge Heatmaps And Traversal Analytics)

**Aggregation composes derived observational records from observation
records.** Traversal Analytics and Knowledge Heatmaps — the two F9-FC5
disciplines whose product is inherently aggregate — are aggregate
observation records.

```text
Aggregation  =  The Composition Of Aggregate Observation
                Records From Analytics Observation Records

Aggregate Observation Record  =  A Derived Observational Record
                                  Composed From Observation Records,
                                  Honouring The Visibility Of Its
                                  Sources
```

**Named aggregates.** The F9-FC5 disciplines produce these aggregate
observation records:

```text
Traversal Analytics        aggregate records over traversal behaviour —
                           path frequency, traversal depth distributions,
                           newly introduced artefact patterns (F:9.5) — from
                           Traversal Path provenance and execution-level
                           telemetry
Knowledge Heatmaps         aggregate records over knowledge-encounter
                           density — which artefacts participate in discovery
                           behaviour, at what observed frequency, in which
                           scopes — from provenance and result-level telemetry
Activation Distributions   aggregate records over activation and context-
                           participation patterns (Determination 4 surfaces,
                           composed)
```

**What aggregation must not create.** Aggregation produces derived
observational records and nothing else:

```text
Prohibited Aggregation Products
    Ownership                an aggregate never owns, stewards or holds
                             the artefacts it describes (ADR-0115/0124)
    Authority                an aggregate never carries or confers
                             governance authority (ADR-0124)
    Knowledge                never an Assertion, never participates in
                             knowledge (ADR-0116)
    Artefact-Like Objects    never a Registry definition, Engram,
                             Collection or any canonical artefact class
                             (ADR-0119/0122/0125)
    Ranking Inputs           never a ranking input surface — no tenth
                             surface (ADR-0128; amendment path required)
    Governance Signals       never a promotion, challenge, delegation or
                             visibility signal (ADR-0124)
    Collection Content       never populates or constitutes a collection
                             (ADR-0125)
    Knowledge-Health         never a vitality score, decay candidate or
    Scores                   archival recommendation — operational
                             governance is CAND-0145's (F:12.12–12.13)
```

Knowledge Heatmaps and Traversal Analytics are therefore **aggregate
observation records — not knowledge, not governance signals, not
ranking inputs** — they describe discovery-layer behaviour and carry no
epistemic, authoritative or ordering force of any kind.

**Visibility and re-identification.** Aggregates honour the visibility
of their sources and fail closed:

```text
V-A   An aggregate may be composed only from observations the
      aggregating context is visibility-permitted to hold
      (Determination 2).
V-B   Where the sources of an aggregate carry divergent visibility,
      the aggregate fails closed: contributions not permitted to a
      consumer of the aggregate are excluded from the consumer's
      view of it, never summarised into it.
V-C   An aggregate must not expose, by composition or inference,
      what none of its permitted sources exposes — re-identification
      through aggregation is a visibility violation and is
      prohibited.
V-D   The visibility of an aggregate is never wider than the
      intersection of the visibilities of its sources, evaluated at
      the time of consumption.
```

Re-identification is the characteristic aggregation failure: many
permitted observations, composed, can disclose an unpermitted fact
about an artefact, a requester or a governance state. The shorthand
V-A…V-4 denotes, jointly, the four aggregate disciplines of this ADR
(V-A…V-D, Determination 8) and the four delivery-time visibility rules
V-1…V-4 ratified by ADR-0128 — the composite fail-closed visibility
discipline. That discipline treats composition itself as a visibility
event; where divergence exists, the aggregate narrows — never widening
what visibility permits.

### Determination 9 — Governance Participation

**Analytics consumes governance constraints and visibility; analytics
itself acquires no governance authority.** Governance = Authority Fabric
(ADR-0124); analytics participates in none of the four instruments.

```text
Analytics Governance Participation  =  Consumption Of Governance
                                       Constraints And Visibility,
                                       With No Authority Acquired
                                       And No Instrument Exercised
```

**What analytics consumes** — read-only: visibility constraints (who
may see what, an independent axis — the boundary of every observation,
record and aggregate); admissibility bounds (governance-bounded
requester-class and goal admissibility as already applied); and
governance filter outcomes (fail-closed denial as recorded in the
Filter Trail).

**Analytics records are governed artefacts within the ratified
governance model.** Every Analytics Observation Record and Aggregate
Observation Record is itself subject to visibility: an observation
about a private discovery session is as private as its source, an
aggregate is never more visible than its sources (V-A…V-4), and
visibility authority remains ADR-0124 / CAND-0139. Analytics never
defines or relaxes visibility rules for its own records and never
claims an observational exemption; analytics records fail closed
exactly as their sources do.

**AI-assisted analytics recommendation boundaries.** Where AI-assisted
analytics produces recommendations — patterns, anomalies, suggested
observations of interest — the posture ratified in the operational
model (F:12.13) applies: AI may recommend, and may act only where
explicitly authorised; recommendation is never autonomous action. This
ADR fixes the architectural boundary only: analytics recommendations
are observational outputs carrying no authority, triggering nothing by
themselves. The operational governance of AI authorisation gates,
lifecycle actions and the higher bar for destructive operations is
**CAND-0145's** and is not defined here.

**The operational boundary.** Knowledge-health metrics — vitality
score, decay candidates, relationship density, connectivity, archive
candidates, knowledge growth (F:12.12) — are operational governance
metrics about the knowledge lifecycle, owned by CAND-0145. Discovery
analytics produces discovery-layer observational records about
discovery-layer behaviour. The two disciplines may read some of the
same underlying ratified surfaces (usage, traversal, activation) but
are different capabilities with different products: analytics never
produces a vitality score, a decay candidate or an archival
recommendation, and CAND-0145's metric definitions are consumed, not
redefined, by this ADR.

**What Governance Participation is not:**

```text
not An Instrument           exercises none of Visibility, Promotion,
                            Challenge or Delegation (ADR-0124)
not An Authority Class      holds none of the six authority classes
                            (ADR-0124)
not Visibility Policy       visibility mechanics are CAND-0139's;
                            analytics consumes, never defines
                            (ADR-0124/0126)
not Acceptance              never determines acceptance, trust or
                            authority (ADR-0124/0117)
not Operational Governance  AI authorisation gates, lifecycle actions and
                            knowledge-health metrics are CAND-0145's
                            (F:12.12–12.13)
```

### Determination 10 — Open-Question Dispositions, Successor Routing Record and Boundary Preservation Record

Every disposition carries an explicit class and owner. None is
silently resolved. **F9-FC5 is claimed, owned and resolved by this
ADR** — the unowned status carried since ADR-0126 is removed.

```text
F9-FC5   Claimed, Owned  Determinations 1–9 — Discovery Analytics ratified
         and Resolved    as the read-only observation capability over the
         (Discovery      discovery layer; the four F9-FC5 disciplines
         Analytics)      ratified as analytic disciplines within it; the
                         unowned status recorded at ADR-0126, ADR-0127 and
                         ADR-0128 is removed by this record. No successor
                         may reopen the analytics identity, source,
                         visibility or governance boundaries without
                         amending this record or the owning ADRs.

F9-OQ1   Resolved (inherited) — ADR-0126 Determination 2 (goal registry);
         unchanged.
F9-OQ2   Resolved (inherited) — ADR-0128 (ranking composition); unchanged.
F9-OQ3   Resolved (inherited) — ADR-0127 Determination 5 (activation
         weighting); unchanged.
F9-OQ4   Resolved (inherited) — ADR-0126 Determination 3 (provenance
         classes); unchanged; the provenance classes are also this ADR's
         source anchor.
F9-OQ5   Resolved (inherited) — ADR-0127 Determination 6 (snapshot
         visibility); unchanged; snapshot usage analytics honours the four
         Visibility Classes (Determination 4).

F9-FC1   Deferred        Goal framework convergence — unchanged
                         (ADR-0126); no successor may assume it.
F9-FC2   Completed       ADR-0128 (recommendation engines) — unchanged.
F9-FC3   Deferred        Cross-lattice discovery. The analytics-relevant
                         remainder — cross-lattice analytics participation
                         and preservation of cross-lattice observation
                         records — is routed by the Wave 8 Commissioning
                         Plan to CAND-0135 (Node and Mesh Membership) and
                         CAND-0144 (Preservation, Snapshot, Backup and
                         Recovery). Core cross-lattice discovery semantics
                         remain with the exchange foundations as recorded
                         by ADR-0128; this routing attaches only the
                         analytics dimension and no discovery boundary is
                         moved.
F9-FC4   Deferred        Distributed discovery execution. The analytics-
                         relevant remainder — distributed analytics
                         execution — is routed to CAND-0134 (Distributed
                         Fabric Foundations). This ADR assumes a single
                         logical Lattice for analytics semantics.
F9-FC6   Deferred        Discovery provider architecture — unchanged
                         (ADR-0126); analytics defines no provider semantics.
F9-FC7   Deferred        Discovery and personas/scenas interaction —
                         unchanged (ADR-0126/0128); persona signals remain
                         bounded provenance surfaces.
F9-FC8   Deferred        Persistent cognitive workspaces — unchanged;
                         snapshot-bound analytics observation
                         (Determination 4) provides a consumption seam
                         without ratifying workspace semantics.

DA-FC1   Deferred        Analytics-informed configuration feedback
         (new)           (Determination 5) — whether analytics-derived
                         observations may ever inform governance-bounded
                         ranking or context configuration. Owner: ECOS-F-
                         01 register reconciliation under the ECOS-F
                         Architecture Authority; venue assigned at the
                         next register reconciliation. Any consuming ADR
                         must claim DA-FC1 explicitly, and any ranking-
                         surface consequence requires an explicit ADR-0126
                         amendment (the F-4 path). The feedback
                         prohibition (Determination 5) stands without
                         exception until then.
```

**Successor consumption contracts.**

```text
CAND-0144 (Operational Durability)
    Consumes subscription and notification volume analytics
    (Determination 6) as observational records — the consumed-by-
    reference handoff. CAND-0144 owns subscription volume governance
    (rates, quotas, load controls) under the O-3 authority flag, and
    preservation, backup and recovery mechanics; the fail-closed
    visibility discipline (V-A…V-4, Determination 9) bounds every
    operational posture: no operational mechanism may expose what
    visibility denies. Analytics imposes no operational control.

CAND-0145 (Operational Governance and Knowledge Health)
    Boundary record (Determination 9): knowledge-health metrics —
    vitality score, decay candidates, archival recommendation — and
    AI-assisted lifecycle authorisation gates are operational
    governance, authored by CAND-0145 under F:12.12–12.13. Discovery
    analytics produces discovery-layer observational records only;
    where both read the same ratified surfaces, the records remain
    distinct and neither redefines the other.

Future Analytics Consumers (ECOS-F-03 downstream)
    Any future consumer of analytics observation records consumes them
    through the ratified visibility model, fail-closed. No consumer may
    convert an observation record or aggregate into a governance input,
    a ranking input, a knowledge artefact or a collection. Consumers
    claiming new analytics disciplines inherit Determinations 1, 2, 8
    and 9 unchanged.
```

**Boundary preservation record** — ratified invariants consumed
unchanged:

```text
ADR-0115    Stewardship boundaries are the seam map; analytics holds no
            canonical-definition, stewardship or acceptance authority.
ADR-0116    Analytics records are not Assertions and never participate
            in knowledge; observation never mutates knowledge.
ADR-0117    Fact Status and behaviour profiles are never altered by
            observation; confidence classes are recorded provenance only.
ADR-0118    Traversal analytics observes traversal over relationships
            without owning, mutating or re-weighting them; linkage is
            service-mediated.
ADR-0119    Registry Owns Meaning; analytics never interprets predicate
            meaning; observation is not interpretation.
ADR-0120    Storage represents, never defines; no analytics storage,
            telemetry or aggregation technology is selected herein.
ADR-0121    Perspective preferences remain filters and provenance;
            analytics observes their recorded application, never
            performs interpretation.
ADR-0122    Analytics never produces Engrams and never alters Engram
            Acceptance State; the reconstructability pattern is
            consumed for lineage analytics.
ADR-0123    Analytics is not Understanding execution; it never
            interprets and never consumes interpretation internals
            beyond ratified provenance surfaces.
ADR-0124    Governance = Authority Fabric, unchanged; analytics consumes
            constraints and visibility, never acquiring authority; visibility
            authority remains ADR-0124 / CAND-0139; analytics records fail
            closed.
ADR-0125    Collection = Scope And Purpose, unchanged; Membership ≠
            Ownership and Collection ≠ Authority unchanged; aggregate
            observation records are never collections and never
            populate collections.
ADR-0126    Discovery = Candidate Knowledge Construction, unchanged: the
            canonical pipeline, eight goal types, five provenance classes,
            nine read-only input surfaces and Ranking Position = Ordering
            Fact consumed unchanged; analytics occupies no pipeline position.
ADR-0127    Discovery Context = Accumulated Discovery State, unchanged: the
            six-class family, immutable-state discipline, four-mode decay
            taxonomy, weighting boundary, snapshot Visibility Classes and
            Full/Partial/Unavailable lineage classes consumed unchanged;
            analytics never mutates context or reconstructs lineage.
ADR-0128    Ranking = Ordering Discipline Over Candidate Sets,
            unchanged, with the six negations, the nine surfaces and
            the no-tenth-surface rule. Subscription = Registered
            Discovery Interest, unchanged, with the four-state
            lifecycle and the notification contract (delivery-time
            visibility evaluation, content-free denial records,
            lineage-derived notification state) consumed unchanged;
            analytics never feeds back into ranking and never governs
            subscription volume.
```

## Non-Goals

This ADR does not redefine:

```text
Discovery Requests, Results, Goals, the canonical pipeline, provenance
    classes or materialisation (ADR-0126)
Discovery Context, context structures, weighting, decay, snapshots,
    windows or lineage (ADR-0127)
Ranking, strategies, composition, subscription or the notification
    contract (ADR-0128)
Governance authority, instruments or visibility policy (ADR-0124;
    policy mechanics remain CAND-0139's)
Knowledge, meaning or vocabulary (ADR-0115/0116/0119)
Understanding, interpretation or Engrams (ADR-0121/0122/0123)
Collections, membership or collection governance (ADR-0125)
```

This ADR does not define:

```text
Knowledge-health metrics, vitality scoring, decay candidates or
    archival recommendation (operational governance — CAND-0145; the
    F:12.12–12.13 boundary is recorded, not redrawn)
AI authorisation gates or operational lifecycle governance (CAND-0145)
Subscription volume governance — rates, quotas, load controls
    (CAND-0144; O-3 authority flag consumed by reference)
Delivery mechanics, channels, transports or durability guarantees
    (CAND-0144)
Persistence, retention or recovery mechanics (CAND-0143/CAND-0144)
Visibility policy mechanics (CAND-0139)
Placement, hydration, caching or replication policy (the former Group
    DF CAND-0136 concern — renumbering/recommissioning required at
    register reconciliation; no boundary edit made or implied)
Mesh re-evaluation or contradiction semantics (CAND-0137)
A tenth ranking input surface (prohibited without an explicit ADR-0126
    amendment — the F-4 path)
```

This ADR selects no technologies: no analytics engines, databases,
time-series stores, stream processors, machine-learning models,
visualisation tools or dashboards are named, chosen or excluded — all
analytics mechanics are implementation concerns behind ratified boundaries.

## Consequences

### Benefits

```text
B-1  F9-FC5 closes: a ratified, bounded capability with explicit homes for
     the four F9-FC5 disciplines — removing the unowned label any successor
     could fill with a governance instrument, artefact or ranking surface.
B-2  The observational-only discipline is enforceable by construction:
     ratified sources only, a record class defined by negation, and the
     Determination 5 and Determination 8 prohibitions closing every path
     by which observation could become behaviour.
B-3  Telemetry is provenance-complete by construction — explainability and
     auditability derive from records that already exist, with no new
     sensing obligations on the pipeline.
B-4  Aggregates honour source visibility, fail closed, and are structurally
     incapable of becoming knowledge, governance signals or ranking inputs.
B-5  Successor handoffs are explicit: CAND-0144 receives the volume-
     analytics consumption contract (O-3 acknowledged again), CAND-0145's
     operational boundary is recorded rather than contested, and future
     analytics consumers inherit fixed disciplines.
B-6  The register divergence is resolved at authoring grade: the Group DF
     title is superseded by the commissioning-plan title, with the
     reconciliation recorded for the next register action.
```

### Trade-offs

```text
T-1  Analytics is confined to ratified provenance and record surfaces:
     observations are only as rich as the corpus already records.
     Richer analytics requires richer ratified recording — an amendment
     path, not an analytics-side expansion.
T-2  The feedback prohibition (Determination 5) forecloses convenient
     optimisations — analytics-informed strategy tuning, popularity-
     informed defaults — until DA-FC1 is claimed and any amendment path
     is exercised.
T-3  Fail-closed aggregation (V-A…V-4) narrows aggregates under divergent
     visibility: heatmap and traversal products are deliberately lossier
     than raw observation would allow, purchasing safety with fidelity.
T-4  Analytics records are governed artefacts with their own visibility
     obligations — observational capability carries permanent record-
     governance cost, not a free-riding side channel.
```

### Costs

```text
C-1  One new capability and two new record classes (Analytics
     Observation Record, Aggregate Observation Record) enter the
     discovery layer's representation surface.
C-2  Observation, telemetry and aggregation impose persistent record-
     keeping and visibility-evaluation obligations on the discovery layer
     ahead of CAND-0144's durability provisions.
C-3  The register carries a reconciliation debt: the prior Group DF
     CAND-0136 entry (Placement Policy Framework) requires renumbering/
     recommissioning at the next register reconciliation, and
     CAND-0135's and CAND-0137's recorded dependencies on that entry
     must be re-pointed by the same act.
```

## Risks

```text
R-1  Tenth-surface pressure: analytics products (heat, activation density)
     are exactly the shapes ranking strategies want; Determination 5's
     prohibition and the F-4 amendment path are the containment; silent
     surface growth through "derived convenience" is the failure mode.
R-2  Re-identification through composition: aggregates composed from
     individually permitted observations can disclose unpermitted facts;
     V-C and the fail-closed narrowing (V-B, V-D) are the defences, and
     consumer education is an operational obligation.
R-3  Boundary confusion with CAND-0145: both disciplines read usage-shaped
     surfaces; consumers may conflate discovery analytics records with
     knowledge-health metrics. The Determination 9 boundary record is the
     defence; register and documentation discipline must maintain it.
R-4  Analytics sprawl: a ratified observational capability invites
     unbounded proliferation of observation records; the source-
     anchoring rule (Determination 2) and the two-class record surface
     are the containment.
R-5  Observational load: telemetry and aggregation over high-volume
     discovery behaviour could create evaluation and storage pressure;
     the architecture ratifies the disciplines, not their cost
     envelopes — operational sizing belongs to CAND-0144 without
     weakening the fail-closed disciplines.
R-6  Authority drift via recommendation: AI-assisted recommendations could
     accrete de facto authority through operational habit; the recommend-only
     boundary (Determination 9) and CAND-0145's authorisation gates are the
     structural defences; drift review is a governance obligation.
```

## Alternatives Rejected

### AR-1 — Analytics As Governance Instrument (OC-1)

Gives observation an authority channel the Authority Fabric never
ratified: heat would inform promotion, traversal frequency would inform
challenge, activation density would inform visibility. Governance
determines authority, trustworthiness, visibility and acceptance
through four named instruments (ADR-0124); observation is none of them,
and behavioural frequency would masquerade as epistemic weight — the
leak ADR-0126 Determination 7 was written to prevent, one layer up.

### AR-2 — Analytics As Knowledge (OC-2)

Makes aggregates canonical: a heatmap as an Assertion-like artefact
participating in knowledge. Violates ADR-0116, would subject
observations to knowledge governance they cannot satisfy, and would
let a derived record about discovery behaviour acquire the authority
of a statement about the world.

### AR-3 — Analytics As Ranking Input Surface (OC-3)

Directly violates the no-tenth-surface rule (ADR-0128) and the
observational-only discipline: analytics-derived popularity or heat
would make observation a behavioural force, closing the loop
observation → ranking → behaviour → observation the ranking doctrine
was structured to prevent. Any surface consequence requires an explicit
ADR-0126 amendment (F-4), claimed via DA-FC1 at the earliest.

### AR-4 — Inline Observational Coupling (OC-4)

Embeds analytics into execution paths with sampling, gating or shaping
side effects. Violates ADR-0126's canonical pipeline and destroys the
observer/observed separation the model depends on: an analytics
capability that alters discovery behaviour is a discovery behaviour,
and would need to re-enter the pipeline and goal doctrines as such —
which this ADR does not do.

### AR-5 — Unbounded Analytics (OC-5)

Removes the source boundary for analytic fidelity — observing artefact
content, interpretation internals and governance deliberation. Violates
fail-closed visibility (ADR-0124), re-opens boundaries the ratified
corpus fixed, and would make analytics the most privileged reader in
the fabric while holding the least authority — an inversion of the
stewardship seam map no ADR may ratify.

## Follow-On Considerations

```text
F-1  Quality review is the immediate follow-on; readiness determination
     is excluded from this commission.

F-2  CAND-0144 (Operational Durability) receives the Determination 6
     volume-analytics consumption contract and must acknowledge the O-3
     subscription volume governance obligation explicitly in its
     commissioning direction, as its authority flag requires.

F-3  CAND-0145 (Operational Governance and Knowledge Health) authors
     the knowledge-health and operational-governance side; the
     Determination 9 boundary record is the coordination surface —
     neither ADR may redefine the other's products.

F-4  A tenth ranking input surface derived from analytics — or any
     analytics-informed ranking or context configuration — requires an
     explicit ADR-0126 amendment (the F-4 path) and explicit claiming
     of DA-FC1; no successor may assume either.

F-5  Register reconciliation: the ECOS-F-01 Group DF entry for
     CAND-0136 (Placement Policy Framework) requires renumbering/
     recommissioning at the next register reconciliation; the
     placement, hydration, caching and replication material remains
     unowned by any ratified ADR and returns to the register for fresh
     commissioning. CAND-0135's and CAND-0137's recorded dependencies
     on the old entry re-point at the same act; the discovery-layer
     claim of F9-FC5 recorded here is unaffected.

F-6  Cross-lattice and distributed analytics remain deferred: the
     analytics-relevant remainders of F9-FC3 and F9-FC4 are routed to
     CAND-0135/CAND-0144 and CAND-0134 respectively (Determination 10);
     this ADR assumes a single logical Lattice for analytics semantics.

F-7  Future analytics consumers (ECOS-F-03 downstream) inherit
     Determinations 1, 2, 8 and 9 unchanged; new analytic disciplines
     are claimed by consuming ADRs, never invented by implementation.
```

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 D-9 (Controlled ADR Reconciliation Pass), executing ACA-08 condition AC-08-4. Addendum-only: the body of this ADR above is preserved unaltered as historical record.*

### ACA-09 D-9 Clarification — Re-Evaluation Observation Surfaces Cross-Reference (ADR-C19, Low)

The analytics source list "What may contribute analytics observations" (body L404–430) predates the re-evaluation observation surfaces. This annotation cross-references two additional observation sources, each governed by its own authority and consumed by analytics observationally:

- **ADR-0132 Determination 11 — Analytics Boundary** (`docs/adr/ADR-0132-mesh-re-evaluation-and-contradiction-model.md`, L1077–1103), including its shared-surface rule (L1099–1103: "where both read the same underlying ratified surfaces, neither redefines the other").

- **IA-09 §8 Re-Evaluation Sessions** (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-09-registry-federation-and-mesh-resolution-contract.md`, L523–567), whose session-state records — auditability, repeatability, cycle prevention and impact tracking (§8.2, with example structure §8.3) — constitute observation surfaces for re-evaluation behaviour.

Analytics remains observational-only: these are additional observation sources governed by ADR-0132 and IA-09 respectively; analytics defines, creates or substitutes for neither. No change to the observational-only discipline of this ADR's Determinations is made.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-09 D-9; Review basis ACA-08 execution record (cited conflict IDs, O2); Mutation type: addendum only, zero body-text changes.
