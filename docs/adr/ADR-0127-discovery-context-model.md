
ADR-0127
Discovery Context Model

Status: Ratified
 Date: 2026-11-11
 Category: Knowledge Fabric Architecture — Discovery and Retrieval Model
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model); ADR-0123 (Understanding Model); ADR-0124 (Governance Stewardship Model); ADR-0125 (Collection Model); ADR-0126 (Discovery Model)
 Blocks: None (authorises CAND-0132, CAND-0137, CAND-0139, CAND-0143, CAND-0144 and future discovery-layer ADRs)
 Source Candidate: .fugue/work/adr-candidates/CAND-0131-discovery-context-model.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-11)
 Numbering: Promoted as ADR-0127 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0127 Authority Disposition (ECOS-F Architecture Authority, 2026-11-11) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0127; authority findings A-01…A-12 satisfied with no ratification-blocking, promotion-impacting or dependency-impacting findings; F9-OQ3 (Activation Weighting) recorded Resolved herein — weighting ratified as a Context Property exercised as Discovery Behaviour, never governance policy, ranking or acceptance, with the Addendum A weighted-decay models reconciled into a single four-mode taxonomy (No Decay, Weighted Decay, Windowed Context, Explicit Pruning), Maximum Chain Length absorbed as a Windowed Context specialisation and no mode discarded or silently renamed; F9-OQ5 (Snapshot Visibility) recorded Resolved herein — four snapshot Visibility Classes ratified (Private, Shared, Collection, Mesh reserved) under the governing principle that a snapshot shares the journey, not the knowledge, with fail-closed resumption under the resumer's own visibility; the ADR-0126 Determination 8 context-structure deferral recorded Discharged — the six structures (Session, Activation State, Activation Chain, Discovery Tree, Snapshot, Activation Window) ratified under the eight context representation responsibilities; Addendum A ratified with reconciliation; F9-OQ1 and F9-OQ4 remain Resolved (ADR-0126); F9-OQ2 remains Routed (CAND-0132); F9-FC1, F9-FC3, F9-FC4, F9-FC6, F9-FC7 and F9-FC8 remain Deferred with named venues or conditions; F9-FC2 remains Partially Resolved; F9-FC5 recorded Deferred without an owner until explicitly claimed; Observation O-2 reconciled — the authoritative source for CAND-0131 is discovery-model.md §10–16 and Addendum A per ECOS-F-01; no separate source file exists or is required; Observation O-3 reconciled — the CAND-0132 register title "Discovery Ranking Strategy Model" confirmed authoritative, with the subscription delivery and notification consumption contract attached as a co-equal authoring outcome of its forthcoming commission; O-4 recorded; numbering policy reaffirmed (CAND-0131 → ADR-0127 accepted and intentional)
    - `.fugue/work/adr-candidates/CAND-0131-discovery-context-model-quality-review.md` (quality assessment: 49/50 PASS; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical, Major or Minor findings; no outstanding remediation; Observations O-1…O-4 recorded — O-1 commission-label divergence reconciled during authoring, O-2 absent named source, O-3 CAND-0132 title divergence inherited, O-4 F9-FC5 unowned preserved)
    - `.fugue/work/adr-candidates/CAND-0131-discovery-context-model-readiness-determination.md` (readiness determination: Category C — Ready For Ratification; all determination questions D-01…D-12 satisfied; disposition recommendation Recommend Ratification; promotion target ADR-0127 confirmed as the next free corpus identifier; successor guidance recorded for CAND-0132, CAND-0139 and future discovery-layer ADRs; O-2, O-3 and O-4 authority implications recorded)
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; stewardship boundaries are the seam map for all subsequent ADRs)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge; One Assertion, Many Interpretations; interpretation never mutates knowledge; context activates assertions as references, never mutates them)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status belongs to knowledge; confidence classes are knowledge-side disciplines context consumes as activation signals, never alters)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent artefacts; context activates relationships as references; linkage is service-mediated and never embedded)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; context never interprets predicate meaning)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — storage represents, never defines; no storage technology is selected herein; materialised context is non-authoritative representation)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; perspective preferences carried in context remain filters and provenance, never interpretation)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; Engram Acceptance State distinct from Fact Status; Engram Priority is a ranking surface; context references Engrams, never produces them; Full/Partial/Unavailable reconstructability classes pattern consumed for context reconstructability)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — Understanding Event as canonical execution construct; Understanding Event execution is not Governance; Understanding Input contract (Discovery Tree, Current Activation State, Candidate Set, Perspectives, Lens Chain, Reasoning Goal, Understanding Strategy) is the ratified handoff context feeds; context is not Understanding execution)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — Governance = Authority Fabric; four governing instruments (Visibility, Promotion, Challenge, Delegation); Visibility = who may see what, an independent axis; context consumes governance constraints and never acquires governance authority; physical pruning is a governance-gated operational concern)
    - `docs/adr/ADR-0125-collection-model.md` (ratified — Collection = Scope And Purpose; Membership ≠ Ownership; Collection ≠ Authority; collections are optional accelerators, never mandatory boundaries; collection visibility is a pre-understanding filter operating before Discovery and Traversal)
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; canonical pipeline Governance Filter → Collection Filter → Discovery Execution → Candidate Set → Understanding Input with monotonic narrowing and fail-closed denial; multi-collection visibility enforcement semantics — scope intersects, visibility unions, denial fails closed; five ratified provenance classes; nine ranking input surfaces as read-only metadata; Determination 8 defers Discovery Context Structures to CAND-0131 — Session, Activation State, Activation Chain, Discovery Tree, Snapshot, Activation Window — under eight context representation responsibilities (identity, scope, constraints, collection context, visibility context, governance context, lineage, metadata); Determination 9 CAND-0131 contract — Activation States immutable; context accumulates; discovery is path-sensitive; F9-OQ3 (activation weighting) and F9-OQ5 (snapshot visibility) routed here; physical pruning governance-gated (F:9.13); Addendum A recorded as Candidate Model requiring reconciliation at CAND-0131 authoring)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0131 entry — sources `discovery-model.md` §10–16, Addendum A (F:9.8, F:9.9, F:9.11–9.14); scope: Pathfinder primary; Lattice, Synthesis, Governance Framework consumers; no separate `discovery-context-model.md` exists in the extraction corpus)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (Discovery family assignment)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (CAND-0131 blocked by CAND-0130; consumers CAND-0132 and downstream)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (Wave 7 — sessions/activation/snapshots split from CAND-0130 to CAND-0131; ranking strategies split to CAND-0132)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/discovery-model.md` (F:9 primary source for context, read in full — §10 Discovery Sessions (Discovery is not stateless; a session represents the evolving context of Discovery over time; contextual knowledge journey rather than an isolated query); §11 Activation States (the fundamental unit of Discovery Context; captures current context; candidate structure Id/Parent State/Discovery Request/Activated Assertions/Activated Relationships/Activated Engrams/Activated Collections/Candidate Set/Context/Ranking Strategy/Metadata); §12 Activation State Chains (states form chains; context accumulates through the chain; each state may inherit context from previous states; F:9.4 — each Discovery Step may utilise prior Discovery Context when constructing subsequent candidate sets); §13 Discovery Trees (chains may branch; multiple exploratory pathways from shared context; branching preserves contextual continuity); §14 Context Accumulation Rules (Rule 1 additive — new states inherit preceding context; Rule 2 relevance-raising — activated artefacts increase relevance of nearby artefacts; Rule 3 path-sensitive — Spain→Madrid is not equivalent to Madrid executed independently; Rule 4 branchable — any state may parent multiple future states; Rule 5 materialisable — context may be materialised); §15 Decay And Pruning (candidate models No Decay, Weighted Decay, Windowed Context, Explicit Pruning; decay and pruning manage context growth while preserving discovery continuity) with the Addendum continuation §15 Decay, Pruning And Activation Windows (preferred approach preserves Discovery History while controlling participating Context; Activation Window determines which states participate in active Discovery; window movement alters activation behaviour, never history; Logical Pruning adjusts active context without removing history and is fully reversible; Physical Pruning removes persisted state — storage management, retention policies, resource constraints, operational requirements — and should be exceptional; reconstruction where physical pruning occurred requires Snapshot Recovery, Discovery Replay, Chain Reconstruction or Materialised Discovery Results if available); §16 Snapshots (preserve Discovery Context for future reuse; candidate structure Id/Source State/Snapshot Timestamp/Activation Context/Candidate Set/Discovery Path/Metadata; snapshots preserve Discovery State independently of active sessions); §17 Discovery Traversal (F:9.5 — iterative Discovery, not filtering against static result sets); §19 Discovery Provenance (F:9.10 — explainability for outcomes); §20 Discovery Storage (Transient Discovery → Materialised Discovery → Lattice Storage; user namespaces as temporary working spaces); §21/F:9.7 Understanding consumes Discovery outputs; Findings F:9.4, F:9.8 (Discovery Trees provide branching exploratory pathways while preserving contextual continuity), F:9.9 (Materialised Discovery States, Sessions and Snapshots may persist independently from active Discovery operations), F:9.11 (Activation Windows provide contextual control without requiring deletion), F:9.12 (Logical Pruning modifies active context while preserving history), F:9.13 (Physical Pruning is an operational concern for storage management and retention control), F:9.14 (Snapshots preserve Discovery State independently from active context and may act as origins for future branches); Addendum A — Activation Chain Semantics (Candidate Model: states immutable; inheritance rules — child states inherit parent context, may introduce new activated artefacts, previously activated artefacts remain addressable while active; branching semantics with branch independence; chain merge semantics — merge creates a new state, existing states unchanged, merged context equals Union Of Activated Context, duplicate artefacts collapse to a single reference, provenance must preserve Source Branches/Merge Timestamp/Merge Origin, merge does not alter historical chains; snapshot semantics — snapshots immutable, may originate new branches, may be materialised; materialisation targets User Namespace/Discovery Store/Collection/Persistent Lattice Storage; decay modes No Decay/Maximum Chain Length/Windowed Context/Explicit Pruning with history-preservation preference; Discovery History Preservation — Preserve History, Prune Activation, Retain Lineage, Avoid Deletion); Open Questions F9-OQ3 (Activation Weighting — the precise weighting model across Activation States, Relationships, Collections and Engrams remains undefined) and F9-OQ5 (Snapshot Visibility — rules for Private/Shared/Collection/Mesh snapshots remain undefined) routed herein; Future Concerns F9-FC1–FC8)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/collection-model.md` (F:8 — §9/F:8.6 visibility as pre-understanding filter constraining traversal; §10 hierarchies; collections participate in context as organisational scope, never as owners)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/governance-model.md` (F:7 — §3/F:7.1 Governance determines authority, trustworthiness, visibility and acceptance, never creates artefacts; §6/F:7.3 Ownership/Stewardship/Visibility independent axes)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2 — stewardship split; behaviour models as context-consumable metadata surfaces)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-ontology.md` (ontology summary — context placement in the artefact taxonomy and stewardship roles)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/engram-model.md` (F:5 — Engram boundary consumed; Full/Partial/Unavailable reconstructability pattern)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/understanding-model.md` (F:6 — Understanding Input consumption; understanding consumes discovery outputs)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (single logical Lattice assumption; distributed context deferred)
    - ECOS-F ADR Authoring Commission — CAND-0131 Discovery Context Model (architect direction, 2026-11-11) — authorising commission; directs the ten required outcomes, the mandatory routed concerns (F9-OQ3, F9-OQ5, the ADR-0126 context-structure deferral and responsibility ownership, and Addendum A chain semantics/weighted-decay reconciliation/aggregation discipline), immutable constraints from ADR-0122/0123/0124/0125/0126, explicit non-goals and AC-01…AC-10; the reviewed ECOS-F extraction package (ECOS-F-01…05) fulfils the analysis-package role for this commission; note — the commission names `discovery-context-model.md` as a primary source, which does not exist in the extraction corpus; the context material is fully contained in `discovery-model.md` §10–16 and Addendum A per ECOS-F-01 (recorded for register reconciliation)
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0131 is promoted as
ADR-0127, accepting the continuing candidate/corpus offset. The optional-
track candidate CAND-0116 (Declaration, Storage and Execution Independence
— not yet drafted) retains no reserved corpus identifier and shall receive
the next available corpus identifier at the time of its ratification.


## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-11 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion
Status: AUTHORISED as ADR-0127; Effective Date: 2026-11-11). Promoted from
`.fugue/work/adr-candidates/CAND-0131-discovery-context-model.md` per the
promotion authorisation. The quality review recorded no Critical, Major
or Minor findings; the readiness determination recorded Category C with
all D-01…D-12 satisfied; Observation O-1 was reconciled during authoring
and Observations O-2 and O-3 were reconciled by this authority act; no
promotion-time editorial applications of architectural substance were
outstanding.

This ADR refines ADR-0126 and consumes ADR-0115, ADR-0116, ADR-0117,
ADR-0118, ADR-0119, ADR-0120, ADR-0121, ADR-0122, ADR-0123, ADR-0124 and
ADR-0125. It must not redefine assertion canonicality, Fact Status and
behaviour-profile discipline, relationship ownership and independence,
vocabulary meaning, the storage contract, the Perspective and Lens model,
Engram identity, the Understanding Event model, the Authority Fabric, or
Collection identity as Scope And Purpose with Membership ≠ Ownership and
Collection ≠ Authority. Successor ADRs (CAND-0132, CAND-0137, CAND-0139,
CAND-0143, CAND-0144 and future discovery-layer ADRs) refine this ADR's
discovery-context model and must not redefine Discovery Context =
Accumulated Discovery State as a composite construct, the six-class
family (Session, Activation State, Activation Chain, Discovery Tree,
Snapshot, Activation Window), the immutable-state discipline, the five
composition rules with merge discipline, the four-mode decay taxonomy
(No Decay, Weighted Decay, Windowed Context, Explicit Pruning), the
weighting ownership boundary (context property exercised as discovery
behaviour, never governance policy, ranking or acceptance), the snapshot
Visibility Classes (Private, Shared, Collection, Mesh reserved) with the
principle that a snapshot shares the journey, not the knowledge, the
lineage obligations with Full/Partial/Unavailable reconstructability, or
the exhaustive context-source set without an explicit amendment to this
record. F9-OQ3 (Activation Weighting) and F9-OQ5 (Snapshot Visibility)
are resolved herein; the ADR-0126 context-structure deferral is
discharged herein; Addendum A is ratified with reconciliation; F9-OQ2 is
routed to CAND-0132; F9-FC1, F9-FC3, F9-FC4, F9-FC6, F9-FC7 and F9-FC8
remain deferred; F9-FC2 remains partially resolved; F9-FC5 is deferred
without an owner until explicitly claimed by a consuming ADR. No
successor may assume their resolution. The CAND-0132 title divergence
has been reconciled by this authority act — the ECOS-F-01 register title
"Discovery Ranking Strategy Model" is confirmed authoritative, and the
subscription delivery and notification consumption contract attaches to
CAND-0132 as a co-equal authoring outcome; the two contracts are
architecturally independent and no semantic conflict arises.

## Context

The foundation, interpretation, understanding, governance, organisation
and discovery layers are ratified:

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
ADR-0126   Discovery Model                    — how artefacts are discovered
```

ADR-0126 ratified Discovery as Candidate Knowledge Construction with a
canonical pipeline, resolved visibility semantics, bounded ranking and
reference-based results. It deliberately deferred one concern:

```text
Discovery Context Structures
    → CAND-0131 (this ADR)
```

Discovery now has requests, results, ordering, visibility consumption
and collection participation — but no ratified model describing:

```text
Why A Discovery Request Exists
What Conditions Shape It
What Context Is Applied
How Context Evolves
How Context Participates In Discovery
```

The source record (F:9) establishes the material: Discovery is not
stateless (§10); context accumulates through Activation State Chains
(§12, F:9.4); discovery is path-sensitive (§14 Rule 3); chains grow and
require decay and pruning discipline (§15, F:9.11–F:9.13); snapshots
preserve context for reuse (§16, F:9.14); and Addendum A supplies a
Candidate Model for chain semantics flagged for reconciliation at this
authoring. The material exists; the ratification is missing. This ADR
closes that gap.

## Problem Statement

Seven requirements, each traceable to a commission outcome, a ratified
routing or a source finding:

```text
P-1  Discovery Context has no ratified identity — ADR-0126 deferred
     all six context structures to this ADR (Determination 8), leaving
     the context layer without an architectural definition
     (commission Outcome 1).

P-2  F9-OQ3 (Activation Weighting) is open — the precise weighting
     model applied to Activation States, Relationships, Collections
     and Engrams during Discovery remains undefined (F:9-OQ3; routed
     to CAND-0131 by ADR-0126 Determination 9) (commission Outcome 2
     and 5).

P-3  Context sources are unbounded — what may contribute context,
     and what may not, is not ratified (commission Outcome 3).

P-4  Context composition lacks discipline — accumulation, inheritance,
     merge and conflict handling exist as source rules and Addendum A
     candidate semantics without ratified composition ordering or
     conflict behaviour (F:9 §14; Addendum A) (commission Outcome 4).

P-5  The Addendum A candidate model is unreconciled — §15 and
     Addendum A carry two different decay taxonomies (No Decay /
     Weighted Decay / Windowed Context / Explicit Pruning versus
     No Decay / Maximum Chain Length / Windowed Context / Explicit
     Pruning) and ADR-0126 requires weighted-decay reconciliation at
     this authoring (commission Outcome 5).

P-6  F9-OQ5 (Snapshot Visibility) is open — visibility rules for
     Private, Shared, Collection and Mesh snapshots remain undefined
     (F:9-OQ5; routed to CAND-0131 by ADR-0126 Determination 9), and
     context lineage and replay expectations are unratified
     (commission Outcome 6).

P-7  Discovery consumers have no context contracts — CAND-0132,
     CAND-0137, CAND-0139, CAND-0143 and CAND-0144 cannot author
     against unratified context semantics (commission Outcome 9).
```

Without this ADR, the discovery layer's central behavioural claim —
progressive construction of contextual candidate knowledge states
(F:9.1) — rests on an unratified notion of context, and the
Understanding Input contract's context-side inputs have no ratified
producer.

## Decision Drivers

```text
DD-1  Discovery is not stateless (F:9 §10) — sessions and context
      are structural, not optional
DD-2  Context accumulates and discovery is path-sensitive (F:9.4,
      §14 Rule 3) — context semantics must preserve path history
DD-3  States are immutable and history is preserved by preference
      (Addendum A; §15 — Preserve History, Prune Activation, Retain
      Lineage, Avoid Deletion)
DD-4  The ADR-0126 pipeline is canonical and non-reorderable —
      context participates within stage 3 and must never reorder,
      widen or rescue (ADR-0126 Determination 4; commission
      constraint)
DD-5  Visibility is consumed, never owned — context participates
      only within the visible space; snapshot sharing must not
      become a visibility leak (ADR-0124 instrument; ADR-0126
      Determination 6)
DD-6  Weighting must not conflate with ranking — ranking strategy
      mechanics are CAND-0132's; context weighting shapes
      participation, not ordering (ADR-0126 Determination 7
      boundaries)
DD-7  Context is not Understanding execution — the Understanding
      Input contract is a handoff, not a context behaviour
      (ADR-0123; commission constraint)
DD-8  Context must remain storage-neutral and implementation-free
      (ADR-0120; F9-FC6 provider architecture deferred)
```

## Options Considered

### OC-1 — Stateless Discovery With Per-Request Parameters

Treat context as a request-time parameter bundle; every request stands
alone; no sessions, states or chains.

### OC-2 — Context As A Single Monolithic Artefact

Define one composite context artefact per user (a "context record")
holding all activation state, session history and lineage in one
structure.

### OC-3 — Context As A Result Cache

Treat context as a cached projection of prior results reused to seed
subsequent queries.

### OC-4 — Context As An Understanding Or Interpretation Construct

Position context as part of the understanding layer — context frames
interpretation and is authored during Understanding Events.

### OC-5 — Context As A Governance Artefact

Position context under governance stewardship — sessions and chains
governed as first-class governance artefacts with acceptance states.

### OC-6 — A Composite Construct Family With Immutable States, Additive Accumulation, Windowed Activation Control And Provenance-Complete Lineage (Selected)

Ratify Discovery Context as a family of six first-class context
artefact classes (Session, Activation State, Activation Chain,
Discovery Tree, Snapshot, Activation Window) forming one architectural
concern — Accumulated Discovery State — with immutable activation
states, additive relevance-raising accumulation, a ratified decay-mode
taxonomy, an activation-window control construct, snapshot visibility
classes consuming the ADR-0124 instrument, and lineage-complete
provenance — all within the ADR-0126 pipeline, storage-neutral.

## Decision

### Determination 1 — Context Identity

**Discovery Context is the accumulated, path-sensitive discovery state
within which discovery operations execute** (F:9 §10–14).

Discovery Context is ratified as a **Composite Construct** — a family
of six first-class context artefact classes that together form one
architectural concern. Context is:

```text
Discovery Context   =   Accumulated Discovery State

not Capability      capability is Discovery itself
                    (ADR-0126); context is what
                    discovery operates over
not Governance      context consumes governance
                    constraints; it holds no
                    authority (ADR-0124)
not Understanding   context prepares Understanding
                    inputs; it is not Understanding
                    execution (ADR-0123)
not Interpretation  context carries perspective
                    preferences as filters and
                    provenance, never interpretation
                    (ADR-0121)
not Storage         context is representation-
                    neutral; materialised context is
                    non-authoritative (ADR-0120)
not A Result Type   discovery results remain
                    discovery outputs (ADR-0126);
                    context never appears as a
                    result type
```

**Purpose** — Discovery Context exists to:

```text
Provide Continuity          discovery operations join an
                            existing journey rather than
                            starting from nothing
Raise Relevance             activated artefacts increase
                            the relevance of nearby
                            artefacts (F:9 §14 Rule 2)
Preserve Path Sensitivity   Spain → Madrid is not Madrid
                            alone (F:9 §14 Rule 3)
Prepare Understanding       context structures are the
Inputs                      context-side inputs of the
                            ratified Understanding Input
                            contract (ADR-0123)
Enable Reuse                snapshots and materialisations
                            preserve context beyond the
                            session lifetime (F:9.9)
```

**Principle:**

```text
Discovery   finds
Context     remembers
Understanding   interprets
```

**Identity.** The six context artefact classes ratified herein, as
deferred by ADR-0126 Determination 8:

```text
Session             the evolving contextual knowledge journey
Activation State    the fundamental unit of discovery context
Activation Chain    the ordered lineage of states
Discovery Tree      branching exploratory pathways from shared context
Snapshot            preserved, immutable discovery state
Activation Window   the contextual control over which states participate
```

**Stewardship.** Context is stewarded within the Discovery layer
(Pathfinder). It owns context behaviour — accumulation, composition,
decay, windows, snapshots, lineage. It does not own what it consumes:

```text
Knowledge           ADR-0116
Relationships       ADR-0118
Meaning             ADR-0119
Storage contract    ADR-0120
Interpretation      ADR-0121
Engrams             ADR-0122
Understanding       ADR-0123
Governance          ADR-0124
Collections         ADR-0125
Discovery           ADR-0126
```

**Lifecycle position.** Context lives inside the canonical pipeline's
third stage and feeds its fifth:

```text
Governance Filter → Collection Filter → [Discovery Execution
with Context] → Candidate Set → Understanding Input
```

Context never appears before the governance filter, never reorders the
pipeline and never survives into a result type.

### Determination 2 — Context Participation

Context participates in every stage of a discovery operation without
redefining any of them:

```text
In Requests             a request may declare session and state
                        continuation — the request remains the
                        intent artefact (ADR-0126 Determination 2);
                        context shapes execution, never intent.
                        Requester classes (User, Persona, Scena,
                        Understanding Process, External System) are
                        unchanged; a request without context
                        declaration starts a new session root

In Execution            the Activation State, Chain and Window define
                        the contextual space discovery operates
                        within: prior activated artefacts raise
                        relevance (§14 Rule 2), prior context
                        participates in candidate construction
                        (F:9.4), and the path taken is part of the
                        result's meaning (§14 Rule 3). Context
                        participation occurs wholly inside pipeline
                        stage 3 (Discovery Execution)

In Results              candidate sets reflect contextual activation;
                        where context contributed to a match, the
                        ratified Match Basis provenance class
                        (ADR-0126 Determination 3) records the
                        context-derived basis. The five provenance
                        classes are consumed unchanged — context
                        lineage is a property of context structures
                        (Determination 6), never a sixth result
                        provenance class

In Visibility           context participates only within the visible
                        space. The chain, window and traversal paths
                        operate under the same enforcement semantics
                        as every discovery operation — scope
                        intersects, visibility unions, denial fails
                        closed (ADR-0126 Determination 6). Context
                        never widens visibility, never rescues a
                        governance-denied artefact and never transits
                        a visibility boundary through traversal

In Collection           context consumes collection structure exactly
Participation           as discovery does — collection scoping,
                        membership references, hierarchy aggregation
                        and governance-profile configuration
                        (ADR-0126 Determination 5). Activated
                        Collections are a ratified context source
                        (Determination 3); collections accelerate
                        and scope context, never own it
```

**F9-OQ3 participation face.** The participation mechanics ratified
here — inheritance, accumulation, windowing, provenance recording —
are one half of F9-OQ3's resolution; the weighting model itself is
ratified at Determination 5. The commission's label ("Context
Participation") is reconciled: participation and weighting are both
resolved herein.

### Determination 3 — Context Sources

Context sources are ratified exhaustively. What may contribute:

```text
Activated Assertions    knowledge activated into a state (§11);
                        referenced, never mutated (ADR-0116)

Activated Relationships meaning-structure activated into a state;
                        referenced, never redefined (ADR-0118)

Activated Engrams       understanding artefacts activated into a
                        state; Engram Priority remains a ranking
                        surface, never a context authority
                        (ADR-0122)

Activated Collections   organisational scope activated into a state
                        within the collection's governance-profile
                        configuration (ADR-0125 Determination 5)

Prior Discovery Results prior candidate sets — the primary material
                        of accumulation (F:9.4); consumed as
                        references per ADR-0126

Governance Constraints  as boundaries, never content — the visibility
                        and policy constraints that bound the space
                        context may occupy (ADR-0124). Constraints
                        bound context; they are not themselves
                        accumulated context

Request Inputs          requester-declared context — perspective
                        preferences (as filters and provenance),
                        ranking strategy references, materialisation
                        policy, and requester metadata carried
                        forward through the chain
```

**External context.** Requester-supplied external context (free-text
frame, declared focus, external references) may contribute only as
request inputs recorded in context lineage — it is never auto-activated,
never bypasses the pipeline and never contributes authority or
visibility. External context participates as declared input, not as
activated state, unless a discovery operation legitimately activates
it through the pipeline.

What may NOT contribute context:

```text
Acceptance State Changes     acceptance is Governance's (ADR-0124);
                             context never advances or substitutes
                             acceptance for any artefact
Interpretation Outputs       interpretation is ADR-0121's; context
                             carries perspective filters, not
                             interpretive conclusions
Understanding Events         understanding is execution (ADR-0123);
                             a context state is not an Understanding
                             Event and never records one
Understanding Outputs        Engrams may be activated as references;
                             understanding products are never context
                             sources — they are discovery targets
Ranking Strategies           ranking consumes context-derived signals;
                             it does not contribute context
                             (ADR-0126 Determination 7)
Personas And Scenas          persona/scena interaction is deferred
                             (F9-FC7)
Cross-Lattice Material       single logical Lattice assumed
                             (F9-FC3); no cross-lattice context
Mesh Re-Evaluation Outputs   contradiction findings and re-evaluation
                             verdicts are CAND-0137's; context never
                             accumulates them
```

**Rationale.** The permitted set is exactly the artefact set discovery
may reference (ADR-0126) plus declared request inputs. The excluded
set preserves every ratified ownership boundary: nothing may enter
context that would let context acquire authority, interpretation,
understanding or acceptance semantics it does not own.

### Determination 4 — Context Composition

Composition is the mechanism by which context accumulates. Five
ratified composition rules, from the source (F:9 §14) with the
Addendum A merge discipline:

```text
Rule 1 — Additive       new states inherit preceding context;
                        inheritance never removes
Rule 2 — Relevance-     activated artefacts increase relevance of
        Raising         nearby artefacts
Rule 3 — Path-          context composition is path-dependent:
        Sensitive       the chain Spain → Madrid composes
                        differently than Madrid alone
Rule 4 — Branchable     any state may parent multiple future states;
                        branches inherit parent context and evolve
                        independently (Addendum A Branch
                        Independence)
Rule 5 — Materialisable context may be materialised (F:9 §14;
                        targets per Determination 7)
```

**Chain merge composition** (Addendum A Merge Rules, ratified):

```text
A merge creates a new Activation State; existing states remain
unchanged

Merged context equals the Union Of Activated Context from the
participating states

Duplicate artefacts collapse to a single reference

Merge provenance must preserve Source Branches, Merge Timestamp
and Merge Origin

Merge never alters historical chains — lineage remains preserved
```

**Conflict handling.** Three conflict disciplines, each resolved by an
existing ratified mechanism — no new semantics:

```text
Artefact conflicts      duplicates collapse to a single reference
                        (Addendum A Merge Rule 3); references, not
                        copies, so there is nothing to reconcile

Constraint conflicts    the strictest applicable governance
                        constraint wins — context composition is
                        subject to monotonic narrowing (ADR-0126
                        Determination 4); composition may only
                        narrow the candidate space, never widen,
                        rescue or bypass

Relevance conflicts     competing relevance signals resolve through
                        the ranking stage, not composition —
                        composition produces the candidate space;
                        ranking orders within it (ADR-0126
                        Determination 7)
```

**Composition ordering.** Context composition occurs entirely within
pipeline stage 3 (Discovery Execution), downstream of the governance
and collection filters, upstream of ranking and the Understanding Input
handoff. The ratified composition order within the stage:

```text
1. Inherit      the operating state inherits its chain context
                (additive)
2. Accumulate   the operation's activated artefacts and prior
                candidate sets accumulate
3. Merge        branch merges union activated context into a new
                state
4. Bound        the Activation Window and decay mode determine which
                chain context participates (Determination 5)
5. Construct    the composed context participates in candidate
                construction, within the visible space
```

Composition never reorders the ADR-0126 pipeline: the governance
filter has already applied before any context composes, and no
compositional act may widen what the filters narrowed.

### Determination 5 — Context Chains, Decay And Weighting (F9-OQ3 Resolved; Addendum A Dispositioned)

**Chain semantics.** Activation Chains are ratified as first-class,
identified, lineage-preserving structures. The Addendum A candidate
model is dispositioned as follows:

```text
State immutability      RATIFIED — once created, an Activation State
                        is never modified; subsequent operations
                        create new states (Addendum A principle;
                        F:9 §15 — history preservation)

Inheritance Rules       RATIFIED — child states inherit parent
                        context; child states may introduce new
                        activated artefacts; previously activated
                        artefacts remain addressable while active
                        within the chain

Branching Semantics     RATIFIED — any state may become a branch
                        point; branches inherit parent context and
                        evolve independently; branch changes never
                        impact sibling branches (F:9.8)

Chain Merge Semantics   RATIFIED — per Determination 4's five merge
                        rules

Snapshot Semantics      RATIFIED — any state may be snapshotted;
                        snapshots are immutable; snapshots may
                        originate new branches; snapshots may be
                        materialised (F:9.14)

Materialisation         RATIFIED — candidate targets: User
Targets                 Namespace, Discovery Store, Collection,
                        Persistent Lattice Storage (F:9 §20);
                        storage neutrality preserved (ADR-0120)

Logical Pruning         RATIFIED — logical pruning adjusts active
                        context without removing history; fully
                        reversible (F:9.12)

Physical Pruning        RATIFIED — physical pruning removes
                        persisted state for storage management,
                        retention and operational reasons; it is
                        exceptional, governance-gated (ADR-0126
                        Determination 9) and an operational concern
                        (F:9.13); mechanics → CAND-0143/CAND-0144

History Preservation    RATIFIED — Preserve History, Prune
Posture                 Activation, Retain Lineage, Avoid Deletion,
                        whenever operational constraints permit
```

**Weighted-decay reconciliation.** The source carries two decay
taxonomies: §15 (No Decay, Weighted Decay, Windowed Context, Explicit
Pruning) and Addendum A (No Decay, Maximum Chain Length, Windowed
Context, Explicit Pruning). They are reconciled into **one canonical
decay-mode taxonomy**:

```text
Mode 1 — No Decay            all ancestor states contribute to
                             activation

Mode 2 — Weighted Decay      contribution diminishes with chain
                             distance or age; parameters are
                             context configuration

Mode 3 — Windowed Context    a bounded window defines the
                             contributing set. This mode absorbs
                             both source window notions: Last-N
                             States (§15) and Maximum Chain Length
                             (Addendum A) are the same mechanism
                             class — a hard bound on the
                             contributing set

Mode 4 — Explicit Pruning    named states are marked inactive for
                             future activation calculations;
                             reversible; lineage preserved
```

The reconciliation is explicit: **Maximum Chain Length is a Windowed
Context specialisation, not a fourth mechanism**; Weighted Decay is
retained as a distinct influence-attenuation mode alongside the hard
bounds. No source mode is discarded; none is silently renamed.

**The Activation Window** (F:9.11) is ratified as the contextual
control construct that realises Modes 3 and 4: it determines which
chain states participate in active discovery; it may move forward,
backward, reset to root or resume from snapshot; **window movement
alters activation behaviour and never alters discovery history**.

**F9-OQ3 resolution — what weighting IS.** The open question asks for
the precise weighting model applied to Activation States,
Relationships, Collections and Engrams. Resolved at responsibility
grade:

```text
Weighting is a Context Property of the chain or session,
exercised as Discovery Behaviour.

not Governance Policy   weighting parameters are never governance
                        instruments; governance bounds the space,
                        never the influence (ADR-0124)
not Ranking             ranking weights ordering within a candidate
                        set (ADR-0126 Determination 7; CAND-0132);
                        context weighting shapes which activated
                        context participates in candidate
                        construction. The two weightings are
                        distinct concerns operating at different
                        pipeline positions
not Acceptance          weighting never alters acceptance, Fact
                        Status, authority or visibility
```

The weighting model:

```text
Weighting applies to    Activation States (chain distance/age),
                        and to the artefact classes activated
                        within them — Assertions, Relationships,
                        Engrams, Collections (F9-OQ3's enumerated
                        classes)

Weighting parameters    session- or request-scoped context
                        configuration: the decay mode (above) and,
                        for Weighted Decay, the attenuation
                        parameters

Weighting is referenced per request/session and recorded in context
lineage (Determination 6) — weighting configuration is provenance,
not hidden state

Weighting influences    candidate construction relevance only. It
                        never touches: visibility (ADR-0124/0126),
                        ranking position (ADR-0126 Determination 7),
                        acceptance (ADR-0124), Engram Acceptance
                        State (ADR-0122), or result provenance
                        classes (ADR-0126)

Field-level weighting mechanics (specific attenuation functions,
per-class weighting curves) are implementation-form concerns,
deferred per F9-FC6 — the taxonomy and ownership are the
architectural ratification
```

**Aggregation discipline.** Context aggregation is additive-only
(Rule 1) with duplicate collapse on merge; there is no context-level
arithmetic aggregation of artefact content — aggregation operates on
references and relevance signals, never on knowledge, meaning or
understanding content (ADR-0116/0118/0122 canonicality preserved).

### Determination 6 — Context Lineage, Traceability And Snapshot Visibility (F9-OQ5 Resolved)

**Lineage requirements.** Every context structure carries lineage as a
representation responsibility (per the eight ADR-0126 context
responsibilities). Ratified lineage obligations:

```text
Chain Lineage       parent references form a complete, acyclic
                    lineage; every state identifies its parent,
                    request and sources
Merge Lineage       merges record Source Branches, Merge Timestamp
                    and Merge Origin (Addendum A Merge Rule 4)
Window Lineage      window movements are recorded events — start
                    state, end state, movement type, timestamp;
                    reversible by replaying movements
Snapshot Lineage    snapshots record Source State, Snapshot
                    Timestamp, Activation Window at capture, and
                    Discovery Path
Weighting Lineage   decay mode and weighting parameters are recorded
                    per state/session (Determination 5)
Replay              a chain plus its requests and recorded
                    parameters enables Discovery Replay (Addendum
                    A reconstruction list): Logical Pruning is
                    reversible without reconstruction; restoration
                    after Physical Pruning requires Snapshot
                    Recovery, Discovery Replay, Chain
                    Reconstruction or Materialised Discovery
                    Results if such artefacts remain available
                    (F:9 §15)
```

**Reconstructability classes.** Echoing the ratified ADR-0122 pattern
(consumed, not redefined), context reconstructability is classified:

```text
Full         the complete chain, requests and parameters (or
             equivalent snapshots) remain available — the context
             journey is fully reconstructable
Partial      materialised results or snapshots survive without the
             complete chain — the context journey is partially
             reconstructable
Unavailable  physical pruning removed the state and no recovery
             artefacts remain — the context journey is not
             reconstructable
```

**Auditability.** Context lineage is audit-grade: every compositional
act (accumulation, merge, window movement, pruning) is a recorded,
attributable event; snapshot sharing records its provenance; physical
pruning records its governance authorisation.

**F9-OQ5 resolution — snapshot visibility.** The four snapshot
visibility classes from the source are ratified as a **Visibility
Class** responsibility on every snapshot:

```text
Private      available to the owning requester only
Shared       available to named parties per governance; consumption
             occurs under the resumer's own visibility context
Collection   resumable within a collection's scope, subject to the
             collection's governance-profile configuration
             (ADR-0125 Determination 5) and the Visibility
             instrument
Mesh         mesh-level snapshot availability — the class is
             reserved; its mechanics are deferred to the exchange
             foundations (F9-FC3). No mesh snapshot semantics are
             ratified herein
```

The governing principle: **a snapshot shares the journey, not the
knowledge.** Snapshot sharing exposes the activation path, window and
context — resuming a shared or collection snapshot runs discovery
under the resumer's own visibility context, evaluated fail-closed
against the ADR-0124 Visibility instrument exactly as any discovery
operation. A resumer sees only what their own visibility permits;
context never leaks knowledge across a visibility boundary, and
snapshot visibility never widens the Visibility instrument's reach.

Snapshot visibility is enforcement consumption of ADR-0124 and
CAND-0139 policy mechanics — the classes are ratified here; the
policy mechanics (who may share, approval requirements, audit tiers)
remain with CAND-0139 and governance.

### Determination 7 — Context Structure

Six responsibility-grade structures, storage-neutral, each carrying
the eight ADR-0126 context representation responsibilities (identity,
scope, constraints, collection context, visibility context, governance
context, lineage, metadata). The structures and their distinguishing
responsibilities:

```text
Discovery Session
    Identity, Root Request, States, Branches, Snapshots,
    Materialisations, Decay Configuration, Metadata
    (F:9 §10 candidate structure)

Activation State
    Identity, Parent State, Discovery Request reference,
    Activated Assertions, Activated Relationships, Activated
    Engrams, Activated Collections, Candidate Set reference,
    Context, Ranking Strategy reference, Weighting Configuration,
    Metadata
    (F:9 §11 candidate structure; immutable per Determination 5)

Activation Chain
    Identity, Ordered State Lineage, Window State, Decay Mode,
    Merge Records, Metadata
    (F:9 §12; Addendum A)

Discovery Tree
    Identity, Root State, Branches, Snapshots, Materialisations,
    Metadata
    (F:9 §13 candidate structure)

Snapshot
    Identity, Source State, Activation Window, Discovery Path,
    Candidate Set, Context, Visibility Class, Snapshot Timestamp,
    Metadata
    (F:9 §16 candidate structure; Visibility Class per
    Determination 6; immutable)

Activation Window
    Identity, Chain reference, Start State, End State, Movement
    History, Metadata
    (F:9 §15 continuation; movement alters activation, never
    history)
```

All activated-artefact references are references, never copies
(ADR-0126 result discipline; ADR-0116/0118/0122 canonicality
preserved). No storage technology is selected; materialised context
persists within the fabric storage hierarchy under ADR-0120 neutrality
— persistence mechanics belong to CAND-0143.

### Determination 8 — Lifecycle And Evolution

```text
Creation        a Session is created at a root request; an Activation
                State is created per discovery operation; chains,
                trees and windows form from states

Composition     accumulation per Determination 4's rules; merges
                per the five merge rules; both create new states
                and never mutate existing ones

Revision        none — context structures are not revised. States
                are immutable (Addendum A); evolution is the
                creation of new states, window movement, or new
                snapshots. This is the decisive difference between
                context evolution and artefact revision

Supersession    window movement and new states supersede the active
                context; superseded context remains in the chain,
                addressable, branchable, snapshotable, replayable
                (F:9 §15 continuation)

Archival        snapshots and materialisations preserve state
                beyond the session lifetime (F:9.9); archival is a
                discovery-layer concern within the fabric storage
                hierarchy

Retirement      physical pruning — governance-gated, exceptional,
                operational (F:9.13). Retirement may remove states,
                chains, snapshots or materialised results per
                governance or operational policy; the preserve-
                history posture governs its use
```

**Historical integrity.** Window movement never alters history;
merges never alter historical chains; logical pruning is reversible
without reconstruction; snapshots are immutable and window-
independent (F:9 §15 continuation).

**Replay expectations.** Determination 6's reconstructability classes
define what replay may expect. Discovery Replay re-executes from
lineage; it is discovery behaviour, never Understanding execution
(ADR-0123) and never Engram reconstruction (ADR-0122's evolution and
reconstruction semantics remain untouched).

**Boundary preservation in evolution.** Context evolution never
creates Engrams, never executes Understanding, never advances
acceptance and never reorders the pipeline. The Understanding Input
handoff (ADR-0123) consumes context structures as inputs; the handoff
does not transfer ownership.

### Determination 9 — Successor Consumption Contracts

```text
CAND-0132 (Subscription / Ranking Successor)
    Ranking strategy mechanics (F9-OQ2) remain ADR-0126-bounded.
    Context-derived signals (activation relevance, window state)
    are recorded in context lineage and result provenance and may
    be consumed by ranking strategies as read-only metadata per
    ADR-0126's nine input surfaces — no new ranking surface is
    ratified herein, and context weighting is never ranking
    weighting (Determination 5 boundary). Subscription interest
    registration may bind to context structures (session or
    snapshot continuation) through ratified discovery semantics;
    subscription delivery and notification mechanics are the
    CAND-0132 successor's; context is not a delivery mechanism.

CAND-0137 (Mesh Re-Evaluation and Contradiction)
    Mesh re-evaluation may originate context-carrying Discovery
    Requests through the ratified pipeline. Context never
    accumulates contradiction findings or re-evaluation verdicts
    (Determination 3 exclusion). The Mesh snapshot Visibility
    Class is reserved (Determination 6) with mechanics deferred to
    the exchange foundations (F9-FC3).

CAND-0139 (Visibility Model)
    Authors visibility policy mechanics for the ADR-0124
    instrument. The four snapshot Visibility Classes ratified
    herein are enforcement-side classes; CAND-0139 authors the
    policy mechanics (sharing authorisation, approval, audit
    tiers) they consume, without redefining either side.

CAND-0143 (Persistence and Recovery)
    Materialised context (sessions, states, snapshots) persists
    within the fabric storage hierarchy under ADR-0120 neutrality.
    Recovery of materialised context — including restoration after
    Physical Pruning via Snapshot Recovery, Discovery Replay or
    Chain Reconstruction — is a CAND-0143 concern. The context
    lineage and reconstructability classes ratified herein are the
    persistence contract surface.

CAND-0144 (Operational Durability)
    Operational delivery and retention mechanics behind the
    governance-gated Physical Pruning discipline; the preserve-
    history / prune-activation / retain-lineage / avoid-deletion
    posture (Determination 5) is the standing operational
    expectation.
```

### Determination 10 — Open-Question Dispositions, Successor Routing Record and Boundary Preservation Record

Every routed concern and every source question touching context
carries an explicit class and owner. None is silently resolved.

```text
F9-OQ3   Resolved    Determinations 2 and 5 — participation
        (activation  mechanics (D2) and the weighting model (D5):
        weighting)   weighting is a context property exercised as
                     discovery behaviour; four-mode decay taxonomy;
                     applies to states and the four activated
                     artefact classes; never governance policy,
                     ranking or acceptance. The commission label
                     "Context Participation" is reconciled — both
                     the participation and weighting readings are
                     resolved herein

F9-OQ5   Resolved    Determination 6 — four snapshot Visibility
        (snapshot    Classes ratified; enforcement consumption of
        visibility)  ADR-0124 + CAND-0139 mechanics; a snapshot
                     shares the journey, not the knowledge; Mesh
                     class reserved with mechanics deferred
                     (F9-FC3). The commission label "Context
                     Lineage" is reconciled — the lineage
                     obligations are ratified herein as context
                     responsibilities (Determination 6), and the
                     source-defined snapshot visibility question
                     is resolved as defined

ADR-0126  Discharged  Determinations 1 and 7 — the six context
Context                structures and their responsibility
Structure              ownership ratified under the eight ADR-0126
Deferral               context representation responsibilities

Addendum A  Ratified  Determination 5 — state immutability,
(Candidate    With     inheritance, branching, merge, snapshot,
Model)        Recon-   materialisation, logical/physical pruning and
              ciliation history-preservation posture ratified; the two
                       decay taxonomies reconciled into one four-mode
                       taxonomy; Maximum Chain Length absorbed as a
                       Windowed Context specialisation

F9-OQ1    Resolved    ADR-0126 Determination 2 — unchanged
F9-OQ2    Routed      CAND-0132 — unchanged
F9-OQ4    Resolved    ADR-0126 Determination 3 — unchanged
F9-FC1    Deferred    goal-framework convergence — unchanged
F9-FC2    Partially   unchanged (boundary ADR-0126; engines CAND-0132)
          resolved
F9-FC3    Deferred    cross-lattice discovery → Wave 9 exchange
                      foundations; Mesh snapshot mechanics follow it
F9-FC4    Deferred    distributed execution → Wave 8 — unchanged
F9-FC5    Deferred    discovery analytics — unchanged; remains
                      without an owner until explicitly claimed
F9-FC6    Deferred    provider architecture → operations wave;
                      field-level weighting mechanics follow it
F9-FC7    Deferred    personas/scenas interaction with sessions,
                      trees — unchanged
F9-FC8    Deferred    persistent cognitive workspaces — unchanged
F8-OQ2    Resolved    ADR-0126 Determination 5 — unchanged
F8-FC2    Partially   ADR-0126 Determination 7 — unchanged
          resolved
Commission Register   Recorded — the commission names
source                `discovery-context-model.md` as a primary
reconcili-            source; no such file exists in the
ation                 extraction corpus; the context material is
                      fully contained in `discovery-model.md`
                      §10–16 and Addendum A per ECOS-F-01. A
                      register-level matter; no architectural
                      impact
```

**Boundary preservation record** — ratified invariants consumed
unchanged:

```text
ADR-0116    Context activates Assertions as references; knowledge
            canonicality preserved; aggregation operates on
            references, never content.
ADR-0117    Confidence classes are context-consumable signals;
            Fact Status is never altered by weighting or pruning.
ADR-0118    Relationships are activated as references; linkage
            remains service-mediated; context never embeds linkage.
ADR-0119    Predicate meaning is Registry-owned; context never
            interprets meaning.
ADR-0120    Materialised context is non-authoritative
            representation; no storage technology is selected.
ADR-0121    Perspective preferences in context are filters and
            provenance, never interpretation.
ADR-0122    Engrams are activated as references; context never
            produces Engrams; Engram evolution and reconstruction
            semantics untouched; the Full/Partial/Unavailable
            pattern is consumed, not redefined.
ADR-0123    Context prepares the Understanding Input; context is
            not Understanding execution; the handoff transfers
            inputs, not ownership.
ADR-0124    Governance = Authority Fabric, unchanged. Context
            consumes constraints and never acquires authority;
            physical pruning is governance-gated.
ADR-0125    Collection = Scope And Purpose, unchanged. Activated
            Collections are context sources within governance-
            profile bounds; collections never own context.
ADR-0126    Discovery = Candidate Knowledge Construction,
            unchanged. The pipeline is non-reorderable — context
            participates wholly within stage 3; the five result
            provenance classes are consumed, never extended;
            results remain discovery outputs — context is not a
            result type; the nine ranking surfaces are consumed
            read-only, never extended by context weighting.
```

## Non-Goals

This ADR does not redefine:

```text
Discovery Requests          ADR-0126
Discovery Results           ADR-0126
Discovery Ordering          ADR-0126 (the pipeline is canonical)
Collection Semantics        ADR-0125
Governance Authority        ADR-0124
Understanding Semantics     ADR-0123
Interpretation Semantics    ADR-0121
Knowledge Canonicality      ADR-0116
```

This ADR does not define:

```text
Visibility Policy Mechanics      CAND-0139 (snapshot policy
                                 mechanics follow the ADR-0124
                                 instrument)
Subscription Delivery And        CAND-0132 successor
Notification Mechanisms
Mesh Re-Evaluation Behaviour     CAND-0137
Persistence Technologies And     CAND-0143
Recovery Mechanics
Operational Retention Policies   CAND-0144
Discovery Provider Architecture  F9-FC6 — deferred
Field-Level Weighting Functions  F9-FC6 — implementation form
Databases, Indexes, Runtime      implementation remains out of
Context Engines, Machine-        scope
Learning Models
```

## Consequences

### Benefits

```text
The discovery layer's central claim (F:9.1 — progressive
construction of contextual candidate knowledge states) now rests
on ratified semantics rather than deferred intent

The Understanding Input contract (ADR-0123) gains a ratified
producer for its context-side inputs — Discovery Tree and Current
Activation State

Addendum A's candidate semantics are promoted to ratified doctrine
with an explicit reconciliation, eliminating the two-taxonomy
ambiguity

F9-OQ3 and F9-OQ5 — the discovery layer's last two open questions —
are resolved; the layer's open-question register now carries only
deferred future concerns with named venues

Snapshot sharing is possible without visibility leakage — a
principled, enforceable rule (shares the journey, not the
knowledge)
```

### Trade-offs

```text
Immutability cost — every operation creates a new state; chains
grow monotonically. Accepted: history preservation is the ratified
posture, and decay modes plus activation windows control
participation growth

Two weighting notions — context weighting (participation) and
ranking weighting (ordering) coexist by design. The boundary is
explicit but requires consumers to respect it; conflation is the
standing risk (R-1)

Window semantics complexity — activation windows, movement events
and reversibility add behavioural surface to every chain-aware
operation

Reconstructability classes introduce an honest degradation ladder —
Full / Partial / Unavailable — making context loss explicit rather
than silent
```

### Costs

```text
Lineage overhead — every compositional act is a recorded,
attributable event (merge, window movement, weighting
configuration, pruning authorisation)

Provenance discipline — context lineage must be maintained for
audit-grade traceability; this is a standing production obligation

Governance gating of physical pruning adds an approval surface to
retention operations
```

## Risks

```text
R-1  Conflation of context weighting with ranking weighting.
     Mitigation: the Determination 5 boundary (different pipeline
     positions, different concerns); ranking strategies consume
     context-derived signals only as read-only metadata; CAND-0132
     contract records the boundary; follow-on F-1.

R-2  Snapshot sharing as a visibility-leak vector. Mitigation: the
     Determination 6 principle — a snapshot shares the journey,
     not the knowledge; resumption always evaluates under the
     resumer's own visibility context, fail-closed; policy
     mechanics remain with CAND-0139/governance.

R-3  Unbounded chain growth in long sessions. Mitigation: the
     four-mode decay taxonomy and Activation Window control
     participation; the preserve-history posture keeps growth a
     storage concern (CAND-0143/CAND-0144), not a semantic one.

R-4  Physical pruning destroying replayable history. Mitigation:
     governance gating (ADR-0126), the exceptional-use posture
     (F:9.13), reconstructability classes making loss explicit,
     and the CAND-0143 recovery contract.

R-5  Context as hidden state degrading explainability. Mitigation:
     lineage obligations (Determination 6) — weighting
     configuration, merges, window movements and pruning are all
     recorded events; the ADR-0126 provenance classes carry
     result-side explainability unchanged.

R-6  Mesh snapshot class reserved but unimplemented invites
     premature assumptions. Mitigation: the class is explicitly
     reserved with mechanics deferred to F9-FC3's venue; no
     successor may assume mesh snapshot semantics until ratified.
```

## Alternatives Rejected

### AR-1 — Stateless Discovery With Per-Request Parameters (OC-1)

Rejected against the source and the ratified identity: Discovery is
not stateless (F:9 §10) and is the progressive construction of
contextual candidate knowledge states (F:9.1). A stateless model
would falsify the ratified Discovery identity, discard path
sensitivity (F:9 §14 Rule 3) and leave the Understanding Input
contract's context-side inputs with no producer. Also breaks DD-1 and
DD-2.

### AR-2 — Context As A Single Monolithic Artefact (OC-2)

Rejected on structure and lifecycle grounds: the source ratifies six
distinct structures with distinct semantics (immutable states,
branching trees, immutable snapshots, movable windows) — collapsing
them into one artefact would make state immutability and window
movement impossible simultaneously (a mutable window inside an
immutable monolith is a contradiction), and would forfeit the
per-structure responsibility ownership ADR-0126 deferred. Composite
Construct (OC-6) preserves each class's semantics while giving the
family one identity.

### AR-3 — Context As A Result Cache (OC-3)

Rejected against F:9.5: Discovery Traversal is iterative Discovery,
not filtering against static result sets. A cache model reduces
context to prior outputs, losing relevance-raising (Rule 2), path
sensitivity (Rule 3) and inheritance (Addendum A). It would also
invert the provenance direction — cached results cannot explain why
artefacts were activated.

### AR-4 — Context As An Understanding Or Interpretation Construct (OC-4)

Rejected on boundary: Understanding Event execution is not context
behaviour (ADR-0123); interpretation is ADR-0121's. Context prepares
Understanding inputs — it never performs interpretation. Placing
context under the understanding layer would make discovery's
contextual continuity depend on execution semantics discovery does
not own, and would violate the commission constraint that context
must not become Understanding execution.

### AR-5 — Context As A Governance Artefact (OC-5)

Rejected on authority: Governance determines authority, visibility
and acceptance and never creates artefacts (F:7.1; ADR-0124). Making
sessions governed artefacts with acceptance states would grant
context an acceptance surface it must never have (context never
advances acceptance — Determination 3), and would contradict the
preserve-history posture by subjecting chains to acceptance
lifecycles. Governance bounds context (constraints, pruning
authorisation); it does not steward it.

## Follow-On Considerations

```text
F-1  CAND-0132 interplay — ranking strategies may reference
     context-derived signals (activation relevance, window state)
     as read-only metadata; the weighting/ranking boundary
     (Determination 5) must be preserved in CAND-0132 authoring;
     register title divergence per ADR-0126 remains an authority
     matter.

F-2  Mesh snapshot mechanics — the Mesh Visibility Class is
     reserved; its policy mechanics follow the exchange
     foundations (F9-FC3, Wave 9). No successor may assume mesh
     snapshot behaviour.

F-3  Personas and scenas interacting with sessions, trees and
     snapshots (F9-FC7) — deferred; session requester classes are
     ratified; persona-specific context behaviour is future work.

F-4  Persistent cognitive workspaces (F9-FC8) — materialised
     sessions may evolve into personal, shared and collaborative
     discovery spaces; deferred to future exploration.

F-5  Discovery analytics (F9-FC5) — activation analysis and
     traversal analytics would consume context lineage; remains
     unowned until explicitly claimed.

F-6  Provider architecture (F9-FC6) — field-level weighting
     functions and context engine forms are implementation concerns
     deferred to the operations wave; the ratified taxonomy and
     ownership stand regardless of provider form.
```

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 D-9 (Controlled ADR Reconciliation Pass), executing ACA-08 condition AC-08-4. Addendum-only: the body of this ADR above is preserved unaltered as historical record.*

### ACA-09 D-9 Clarification — 'Mesh' Terminology Disambiguation (ADR-C10, Medium)

The word "Mesh" is used in this ADR in a different sense from its use
in IA-09 Registry Federation And Mesh Resolution Contract
(`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-09-registry-federation-and-mesh-resolution-contract.md`).
This clarification disambiguates the two referents; neither usage is
corrected, restricted or amended.

- **"Mesh (estate)"** — the intra-fabric distributed fabric of nodes
  and registries, governed by IA-09 §1.4 (Mesh Authority Principle,
  L113–123) and §2 (Mesh Artefacts, L125–215).
- **"Mesh snapshot"** — the reserved snapshot Visibility Class — a
  **sharing-posture class** for Discovery Context snapshots, as used
  throughout this ADR's context model: the four snapshot Visibility
  Classes (Private, Shared, Collection, Mesh reserved) at body L85,
  and the Mesh class definition at body L806–809 ("mesh-level snapshot
  availability — the class is reserved; its mechanics are deferred to
  the exchange foundations (F9-FC3). No mesh snapshot semantics are
  ratified herein").

This is a same-word-different-referent situation. Both usages remain
correct in their own plane: IA-09's "Mesh" names the distributed
fabric estate; this ADR's "Mesh" names a snapshot sharing posture
toward that estate. This ADR's recorded posture is unchanged — the
Mesh snapshot class remains reserved, with no mesh snapshot semantics
ratified here.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-09 D-9; Review basis
ACA-08 execution record (cited conflict ID ADR-C10; O2/O8); Mutation
type: addendum only.
