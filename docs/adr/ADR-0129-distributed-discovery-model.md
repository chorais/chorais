
ADR-0129
Distributed Discovery Model

Status: Ratified
 Date: 2026-11-12
 Category: Knowledge Fabric Architecture — Discovery and Retrieval Model
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model); ADR-0123 (Understanding Model); ADR-0124 (Governance Stewardship Model); ADR-0125 (Collection Model); ADR-0126 (Discovery Model); ADR-0127 (Discovery Context Model); ADR-0128 (Discovery Ranking Strategy Model)
 Blocks: None (authorises CAND-0135, CAND-0137, CAND-0143, CAND-0144, the forthcoming Distributed Fabric Foundations ADR and future discovery-layer ADRs)
 Source Candidate: .fugue/work/adr-candidates/CAND-0134-distributed-discovery-model.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-12)
 Numbering: Promoted as ADR-0129 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0129 Authority Disposition (ECOS-F Architecture Authority, 2026-11-12) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0129; authority findings A-01…A-12 satisfied with no ratification-blocking, promotion-impacting or dependency-impacting findings; F9-FC4 (Distributed Discovery Execution) ratified as claimed and resolved herein; distributed discovery ratified as partitioning of one logical Discovery concern into execution scopes — Discovery Partition = Node-Local Execution Scope Of One Logical Discovery Concern, partition identity = (Discovery Operation, Contributing Node Capability Participation), dynamic partitions following capability advertisement and availability, never named by domain, workload or topic; execution occurs where the Discovery capability is advertised with semantics invariant under distribution; traversal is iterative discovery whose iterations may cross node boundaries while linkage remains service-mediated and never embedded; Candidate Knowledge Construction executes across nodes with One Logical Candidate Set under monotonic narrowing and monotonic widening prohibition; visibility is enforced at every contributing node, requester-relative, consumed from the ADR-0124 Visibility instrument and never delegated, distributed away or node-defined; ranking executes post-construction over the complete logical candidate set with doctrine invariant and ordering facts placement-independent; Discovery Context remains Accumulated Discovery State with session-local identity, immutable states, cross-node materialisation and recovery only — context is not a distribution mechanism and the Mesh snapshot Visibility Class remains reserved; failure semantics are degrade-or-suspend — provenance-complete subset completion with the read-the-provenance obligation, or suspension — never silent visibility widening or filter weakening; recovery obligations are handed to CAND-0143 (O-1…O-3) and CAND-0144 (O-4…O-6) at contract grade; successor contracts ratified for CAND-0135 (cross-lattice deferred, single-logical-fabric doctrine preserved), CAND-0137, CAND-0143, CAND-0144 and the forthcoming Distributed Fabric Foundations ADR (explicit dependent — divergence from F:10 source material at that ratification forces re-examination at disposition); open-question dispositions ratified as recorded (F9-FC4 Resolved herein; F9-OQ1…OQ5 remain Resolved in ADR-0126/0127/0128; F9-FC1, F9-FC2, F9-FC6, F9-FC7, F9-FC8 remain Deferred unchanged; F9-FC3 Deferred routed to CAND-0135; F9-FC5 Deferred unowned until explicitly claimed; new concerns F9-FC9 routed to the Distributed Fabric Foundations ADR and F9-FC10 routed to the placement-policy ADR of the distributed fabric cluster); no silent resolution, no boundary leakage
    - `.fugue/work/adr-candidates/CAND-0134-distributed-discovery-model-quality-review.md` (quality assessment: 49/50 PASS; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical or Major findings; one Minor finding F-1 — Determination 7 stale exchange locator — remediated during authoring with the remediation record appended to the sidecar; no outstanding remediation; Observations O-1…O-3 recorded; effective recommendation READY)
    - `.fugue/work/adr-candidates/CAND-0134-distributed-discovery-model-readiness-determination.md` (readiness determination: Path A — quality only, no DECOR Assessment Present; readiness findings RD-01…RD-08 all PASS; READINESS STATUS: READY; candidate advanced to Authority Disposition; promotion target ADR-0129 confirmed; Observations O-1 and O-2 discharged by Register Reconciliation Act 2026-01, O-3 carried to the CAND-0143 commission as a consumption obligation)
    - ECOS-F Register Reconciliation Act 2026-01 (ECOS-F Architecture Authority) — register reconciliation act; Wave 8 commissioning identities declared authoritative (CAND-0134 = Distributed Discovery Model); former Group DF entries displaced to DF-A/DF-B/DF-C as uncommissioned concerns; F10-OQ ownership returned Unassigned; dependency graph reconciled (ADR-0126 → CAND-0134/0135/0136; CAND-0134 → CAND-0137/0143/0144); CAND-0134 recorded in the Discovery architecture track with READY status; wave authoring retired in favour of serial single-candidate commissioning
    - ECOS-F Wave 8 ADR Authoring Commissioning Plan (2026-11-11) — authorising commission; re-titles CAND-0134 as the Distributed Discovery Model, a Discovery-layer candidate claiming F9-FC4; directs the ten required outcomes (Discovery Partitioning; Execution Boundaries; Federated Traversal; Distributed Candidate Construction; Distributed Visibility Enforcement; Distributed Ranking Participation; Distributed Context Participation; Failure Boundaries; Recovery Participation; Successor Contracts and Open Question Disposition), the immutable constraints (ADR-0126 discovery identity and pipeline unchanged; the single-logical-fabric doctrine preserved with cross-lattice semantics routed to CAND-0135 / F9-FC3; ADR-0127 context doctrine unchanged; ADR-0128 ranking doctrine unchanged; ADR-0124 governance authority never acquired, delegated or distributed away; ADR-0125 collections participate, never own; F:10 consumed as source material only), the register divergence note and explicit non-goals
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; stewardship boundaries are the seam map consumed by all subsequent ADRs; registry and stewardship disciplines are never re-stewarded at nodes under distribution)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge; One Assertion, Many Interpretations; interpretation never mutates knowledge; distributed discovery consumes knowledge as references and never copies, mutates or re-canonicalises artefacts across nodes)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status belongs to knowledge; confidence classes are knowledge-side disciplines consumed as read-only ranking inputs; distribution never alters Fact Status semantics at any contributing node)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent artefacts; Synaptic strength is a relationship-side metadata surface; linkage is service-mediated and never embedded; federated traversal follows service-mediated references across nodes, never embedded or copied linkage)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; discovery goal and ranking-strategy definitions remain registry-stewarded at registry authority, never re-stewarded at nodes)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — storage represents, never defines; no storage, addressing, transport or coordination technology is selected herein)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; perspective preferences remain filters and provenance at every contributing node)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; Engram Acceptance State distinct from Fact Status; discovery never produces Engrams, distributed or otherwise)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — Understanding Event as canonical execution construct; the Understanding Input handoff is unchanged under distribution — discovery guarantees Relevant Candidate Knowledge, understanding guarantees interpretation)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — Governance = Authority Fabric; four governing instruments (Visibility, Promotion, Challenge, Delegation); Visibility = who may see what, an independent axis; distributed visibility enforcement consumes the Visibility instrument at every contributing node and never acquires, delegates or distributes governance authority away from governance)
    - `docs/adr/ADR-0125-collection-model.md` (ratified — Collection = Scope And Purpose; Membership ≠ Ownership; Collection ≠ Authority; collections participate in distributed discovery as optional accelerators and organisational scope and never own partitions, contributions or visibility)
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; canonical pipeline Governance Filter → Collection Filter → Discovery Execution → Candidate Set → Understanding Input with monotonic narrowing and fail-closed denial; five provenance classes (Match Basis, Scope Basis, Traversal Path, Filter Trail, Ranking Selection); nine ranking input surfaces as read-only metadata; Ranking Position = Ordering Fact; ratified under a single logical Lattice assumption — this ADR extends discovery across nodes within the one logical fabric without contradicting the single-logical-fabric doctrine; F9-FC4 was recorded Deferred to Distributed Fabric discussions and is claimed and resolved herein)
    - `docs/adr/ADR-0127-discovery-context-model.md` (ratified — Discovery Context = Accumulated Discovery State; six-class context family (Session, Activation State, Activation Chain, Discovery Tree, Snapshot, Activation Window); immutable activation states; context weighting = Context Property exercised as Discovery Behaviour; four snapshot Visibility Classes (Private, Shared, Collection, Mesh reserved) with fail-closed resumption under the resumer's own visibility; Full/Partial/Unavailable lineage reconstructability; context remains session-local in identity herein and is not a distribution mechanism)
    - `docs/adr/ADR-0128-discovery-ranking-strategy-model.md` (ratified — Ranking = Ordering Discipline Over Candidate Sets; Ranking Strategy = Referenced Ordering Configuration with registry stewardship and per-request reference; six negations; post-candidate pipeline position; nine read-only input surfaces with the no-tenth-surface rule; three composition modes (Weighted, Hybrid, Composed) with mandatory tie-breaking and declared precedence; Subscription = Registered Discovery Interest with the four-state lifecycle and delivery-time fail-closed visibility with content-free denial records; ranking doctrine is invariant under distribution herein; cross-lattice ranking and federated delivery remain deferred to F9-FC3)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (post-reconciliation CAND-0134 entry — Discovery track, READY, titled Distributed Discovery Model per the Wave 8 Commissioning Plan and Register Reconciliation Act 2026-01; former Group DF concern displaced to DF-A — Distributed Fabric Foundations — as an uncommissioned Recommissioned Concern; F10-OQ ownership returned Unassigned)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (Discovery cluster membership reconciled: ADR-0126/0127/0128 plus CAND-0134/0135/0136/0137; Distributed Fabric cluster holds DF-A/DF-B/DF-C pending recommissioning)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (reconciled dependency graph — ADR-0126 → CAND-0134/0135/0136; CAND-0134 → CAND-0137, CAND-0143, CAND-0144; CAND-0135 → CAND-0137; CAND-0136 → future analytics consumers; the historical Group DF chain 0134→0135→0136→0137 recorded as superseded)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (serial commissioning recorded — wave authoring retired; CAND-0137 confirmed next commission)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/discovery-model.md` (F:9 primary source — §17 Discovery Traversal and F:9.5 (traversal is iterative Discovery rather than filtering against a fixed result set; each traversal operation may introduce new artefacts); §18/F:9.6 (collections are optional Discovery accelerators rather than mandatory entry points); §19 (provenance explains why artefacts appeared within candidate sets); §20 Discovery Storage (Transient Discovery → Materialised Discovery → Lattice Storage); §21/F:9.7 (understanding consumes Discovery outputs); §9 Materialisation; Future Concerns Register F9-FC4 verbatim)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (F:10 source material — NOT ratified corpus, consumed by reference and never ratified or redefined herein: §2 Logical Unity / Physical Distribution; §3 System Boundaries (F:10.1); §4 Lattice Capability Model (F:10.2 — nodes advertise capabilities rather than roles); §5 Minimum Capability Definitions (Discovery among five first-class definitions); §8 Mesh Topology (F:10.10 — topology-agnostic, semantic invariance, optimisation must not reduce Fabric Capability or impose arbitrary restrictions upon Discovery); §10 Fabric Locality (F:10.12 — global addressability, cache list incl. Discovery Sessions, Activation Chains, Snapshots); §11 Failure And Resilience (F:10.13 — partial failure tolerated, suspend/restart preferred over permanent failure); §12 Service Placement (F:10.14 — Discovery services distributable, multiple instances, deployment independence); §13–16 hydration, placement policies, placement neutrality (F:10.20); the foundational distributed doctrine awaits ratification by the forthcoming Distributed Fabric Foundations ADR — explicit dependency recorded in Determinations 2 and 10)
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0134 is promoted as
ADR-0129, accepting the continuing candidate/corpus offset. The register
placeholders DF-A, DF-B and DF-C (Distributed Fabric Foundations; Node
and Mesh Membership Model; Placement Policy Framework) carry no reserved
corpus identifiers and shall receive the next available corpus
identifiers at the time of their recommissioning and ratification.

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-12 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion
Status: AUTHORISED as ADR-0129; Effective Date: 2026-11-12). Promoted from
`.fugue/work/adr-candidates/CAND-0134-distributed-discovery-model.md`
per the promotion authorisation. The quality review recorded no Critical
or Major findings and one Minor finding (F-1, Determination 7 stale
exchange locator) remediated during authoring before review close; the
readiness determination recorded readiness findings RD-01…RD-08 all PASS
with READINESS STATUS READY; the F-1 remediation was verified sufficient
by this authority act; the authoring-time register divergence was
reconciled by Register Reconciliation Act 2026-01 before readiness —
the Wave 8 commissioning title "Distributed Discovery Model" is
authoritative, the former Group DF entry was displaced to DF-A
(Distributed Fabric Foundations) as an uncommissioned concern, and no
promotion-time editorial applications of architectural substance were
outstanding.

This ADR refines ADR-0126, ADR-0127 and ADR-0128 at their
distributed-execution boundaries and consumes ADR-0115 through
ADR-0125. It must not redefine Discovery = Candidate
Knowledge Construction, the canonical pipeline, monotonic narrowing,
fail-closed denial, the five provenance classes, the nine ranking input
surfaces, Ranking Position = Ordering Fact, Discovery Context =
Accumulated Discovery State, the immutable-state discipline, the
snapshot Visibility Classes, the ranking six negations and composition
modes, Subscription = Registered Discovery Interest, or the Authority
Fabric. Successor ADRs (CAND-0135, CAND-0137, CAND-0143, CAND-0144, the
forthcoming Distributed Fabric Foundations ADR and future
discovery-layer ADRs) refine this ADR's distributed-execution model and
must not redefine the following ratified doctrine without an explicit
amendment to this record: the single logical Discovery concern
partitions into execution scopes, never into many discoveries —
Discovery Partition = Node-Local Execution Scope Of One Logical
Discovery Concern with partition identity = (Discovery Operation,
Contributing Node Capability Participation), dynamic partitions
following capability advertisement and availability, and no partition
nameable by domain, workload or topic; discovery executes where the
Discovery capability is advertised with semantics invariant under
distribution; traversal is iterative discovery whose iterations may
cross node boundaries while linkage remains service-mediated and never
embedded; Candidate Knowledge Construction executes across nodes with
One Logical Candidate Set — node contributions are execution
intermediates, never result fragments owned by nodes; visibility is
enforced at every node contributing to a candidate set — requester-
relative, consumed from the ADR-0124 Visibility instrument, never
delegated, distributed away or node-defined; ranking executes
post-construction over the complete logical candidate set with ranking
doctrine invariant under distribution and ordering facts placement-
independent; Discovery Context remains Accumulated Discovery State with
session-local identity — states and snapshots materialise and recover
across nodes, context is not a distribution mechanism, and the Mesh
snapshot Visibility Class remains reserved; failure is degrade-or-
suspend — provenance-complete subset completion with the read-the-
provenance obligation, or suspension — never silent visibility widening
or filter weakening; and recovery obligations are consumed unchanged
from the storage hierarchy and handed to CAND-0143 (obligations O-1…O-3)
and CAND-0144 (obligations O-4…O-6) at contract grade. Cross-lattice and
cross-fabric semantics remain deferred to CAND-0135 (F9-FC3); the
single-logical-fabric doctrine is preserved and nothing herein extends
any discovery semantic across a fabric boundary. F9-FC4 (Distributed
Discovery Execution) is resolved herein. F9-OQ1 and F9-OQ4 remain
resolved in ADR-0126; F9-OQ2 remains resolved in ADR-0128; F9-OQ3 and
F9-OQ5 remain resolved in ADR-0127. F9-FC1, F9-FC2, F9-FC6, F9-FC7 and
F9-FC8 remain deferred unchanged; F9-FC3 remains deferred and routed to
CAND-0135; F9-FC5 remains deferred without an owner until explicitly
claimed by a consuming ADR; F9-FC9 (capability advertisement
granularity) is routed to the Distributed Fabric Foundations ADR and
F9-FC10 (cross-node traversal budgeting) is routed to the placement-
policy ADR of the distributed fabric cluster. No successor may assume
their resolution. F:10 remains source material consumed by reference
and never ratified or redefined herein; its ratification belongs to the
forthcoming Distributed Fabric Foundations ADR, on which this ADR is an
explicit dependent.

## Context

The discovery corpus is ratified through the ranking layer:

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
```

ADR-0126 ratified Discovery as Candidate Knowledge Construction with
the canonical pipeline Governance Filter → Collection Filter →
Discovery Execution → Candidate Set → Understanding Input — canonical,
non-reorderable, monotonic-narrowing, fail-closed — with five provenance
classes, nine read-only ranking input surfaces, Ranking Position =
Ordering Fact, and the multi-collection visibility semantics (scope
intersects, visibility unions, denial fails closed). ADR-0127 ratified
Discovery Context as Accumulated Discovery State with immutable
activation states, snapshot Visibility Classes and fail-closed
resumption. ADR-0128 ratified ranking as an ordering discipline over
complete candidate sets, with subscriptions as registered discovery
interest under delivery-time fail-closed visibility.

ADR-0126 was ratified under an explicit assumption: a single logical
Lattice. F9-FC4 — discovery execution across Nodes, Meshes and
Providers — was deferred to Distributed Fabric discussions. The source
material for those discussions, `distributed-fabric-model.md` (F:10),
describes the foundational distributed posture: one logical Knowledge
Fabric over many physical nodes (Logical Unity / Physical Distribution);
capability advertisement with Discovery one of five Minimum Capability
Definitions; topology-agnosticism with semantic invariance;
distributable, deployment-independent Discovery services; placement
neutrality; graceful degradation with suspend/resume preferred over
permanent failure. F:10 is **not ratified corpus** — it is consumed here
as source material, cited by reference, with an explicit dependency on
the forthcoming Distributed Fabric Foundations ADR that will ratify it.

The architecture possesses a ratified discovery model that assumes one
logical fabric, and a source-material description of a physically
distributed fabric — but no ratified answer to how the ratified
discovery semantics execute across nodes without semantic change. This
ADR closes that gap.

## Problem Statement

Six concerns remain architecturally undefined:

```text
1. Discovery partitioning — how the single logical Discovery concern
   partitions across nodes; what a Discovery Partition is and is not;
   what carries partition identity; how partitions avoid becoming
   ownership, visibility or semantic boundaries.
2. Execution boundaries — what discovery work executes where; how
   capability participation gates execution; how service deployment
   independence holds without a privileged coordinator; how
   distribution preserves the ratified semantics invariantly,
   including the single-node case.
3. Federated traversal — how §17 iterative traversal proceeds across
   nodes under one discovery operation; how each step may introduce
   new artefacts from other nodes; how this remains traversal rather
   than filtering against a fixed, node-local result set.
4. Distributed candidate construction and visibility enforcement —
   how construction executes across nodes with monotonic narrowing
   preserved and the candidate set one logical artefact; how
   visibility is enforced at every contributing node, failing closed,
   with governance authority consumed and never delegated.
5. Ranking and context participation — how ranking executes after
   construction without fragmenting the ADR-0128 doctrine; how the
   nine input surfaces remain read-only across nodes; how Discovery
   Context remains Accumulated Discovery State with session-local
   identity while states and snapshots materialise and recover across
   nodes.
6. Failure, recovery and successor contracts — how partial node
   availability degrades discovery without widening visibility or
   weakening filters; when suspension replaces both silent
   degradation and permanent failure; what recovery obligations pass
   to CAND-0143 and CAND-0144; how F9-FC4 and every inherited and new
   question is dispositioned with explicit ownership.
```

Without these, distributed execution has no ratified model: nodes
cannot know what discovery work is theirs, candidate sets could
silently fragment or widen, ranking could become placement-dependent,
and the CAND-0137, CAND-0135, CAND-0143 and CAND-0144 successors would
have no distributed-execution foundation to author against.

## Decision Drivers

```text
DD-1   F9-FC4 is claimed here from its recorded deferral and must be
       resolved without redefining discovery behaviour (ADR-0126) —
       distribution extends discovery, never redefines it.
DD-2   One logical Knowledge Fabric over many physical nodes (F:10,
       source material): the single-logical-fabric doctrine is
       preserved; all cross-lattice semantics route to CAND-0135.
DD-3   Nodes advertise capabilities, not roles; Discovery is one of
       the five Minimum Capability Definitions (F:10, source
       material); participation follows capability, and mesh
       composition determines complete behaviour.
DD-4   Topology-agnosticism with semantic invariance: topology
       selection is operational and must never alter discovery
       semantics (F:10.10, source material).
DD-5   Governance = Authority Fabric (ADR-0124): governance authority
       is never acquired, delegated or distributed away; nodes
       enforce visibility and never define it.
DD-6   Placement neutrality (F:10.20, source material): partitions and
       placement must never create semantic partitions; collections
       participate, never own discovery (ADR-0125).
DD-7   Discovery Context = Accumulated Discovery State (ADR-0127):
       immutable states, session-local identity, snapshot Visibility
       Classes unchanged; context is not a distribution mechanism.
DD-8   Ranking doctrine invariant (ADR-0126/0128): post-candidate
       position, nine read-only surfaces, no tenth surface, three
       composition modes, Ranking Position = Ordering Fact;
       cross-lattice ranking deferred to CAND-0135 (F9-FC3).
DD-9   Fail-closed and monotonic under all conditions: degraded
       completion never widens visibility or weakens filters;
       suspend/resume preferred over permanent failure (F:10.13,
       source material).
DD-10  Implementation neutrality: no distributed databases, consensus
       protocols, RPC frameworks, indexes, routing overlays or ML
       models are selected; F:10 is consumed as source material with
       an explicit dependency on the forthcoming Distributed Fabric
       Foundations ADR — never ratified or redefined herein.
```

## Options Considered

### OC-1 — Discovery Remains Single-Node (Centralised Coordinator)

All discovery execution concentrates on one privileged node acting as a
fabric-wide coordinator. Rejected: it contradicts the F:10 posture that
Discovery services distribute throughout the mesh with multiple
simultaneous instances, deployment independent of artefact stewardship
(source material); it creates an availability and scale bottleneck
where the fabric is designed to degrade gracefully; and it converts
ADR-0126's single-logical-Lattice assumption into a single-physical-node
requirement.

### OC-2 — Discovery Partitioned As Data Shards

Discovery partitions defined as static data ranges — each node owns a
shard of the knowledge space and discovers only within it, with shard
results merged. Rejected: shard ownership is an ownership boundary,
exactly what the fabric prohibits (nodes steward, never exclusively
own; placement must not create semantic partitions — F:10.20, source
material); shard-merge fragments the candidate set into multiple logical
artefacts and makes visibility dependent on shard boundaries rather
than on the ADR-0124 instrument.

### OC-3 — Per-Node Result Sets With Requester Merge

Each contributing node returns an independent result set; the requester
merges them. Rejected: it moves union, narrowing and visibility
disciplines out of the ratified pipeline into unowned territory; the
candidate set ceases to be one logical artefact; provenance fragments
across unmerged partial results; and ranking over client-merged sets
violates the ratified post-candidate position.

### OC-4 — Global Discovery Index (Mesh-Wide Precomputed Candidate Space)

A mesh-wide discovery index maintained as a shared precomputed structure
that queries resolve against. Rejected: a precomputed global candidate
space is a de facto semantic hub — it concentrates stewardship-like
authority discovery was designed to lack, freezes candidate space ahead
of fail-closed per-request evaluation, and embeds an implementation
construct into the architecture, violating the commission's
implementation-neutrality constraint.

### OC-5 — Visibility Enforcement Delegated To Node Policy

Each node applies its own local visibility policy to the artefacts it
serves, with governance policy as a default. Rejected: it directly
violates ADR-0124 — governance authority is never delegated, and
Visibility is an instrument of the Authority Fabric, not a node-side
concern. Node-local variance would make the same requester's visibility
depend on which node served the artefact.

### OC-6 — Capability-Participation Partitioning With One Logical Candidate Set (Selected)

Discovery partitions are execution scopes keyed to capability
participation: a node contributes discovery execution exactly to the
extent it advertises the Discovery capability and executes the canonical
pipeline against the artefacts it stewards or can access. The candidate
set remains one logical artefact — the union of requester-visible node
contributions under monotonic narrowing. Visibility is enforced at every
contributing node under the ADR-0124 instrument, failing closed, with
governance authority never delegated. Traversal proceeds across nodes
under one discovery operation; ranking executes after construction with
placement-independent ordering facts; context remains session-local in
identity while states and snapshots materialise and recover across
nodes; failure degrades by provenance-complete subset completion or
suspends — never widens. No technology is selected.

## Decision

### Determination 1 — Discovery Partitioning

**The single logical Discovery concern partitions into execution
scopes, not into many discoveries.** Distribution does not multiply
Discovery into per-node discovery models; it partitions one concern's
execution across the nodes that participate in it.

```text
Discovery Partition  =  Node-Local Execution Scope Of One Logical
                         Discovery Concern
partition identity   =  (Discovery Operation, Contributing Node
                         Capability Participation)
```

A Discovery Partition exists only within a discovery operation: it is
the portion of that operation's execution which one node performs under
the ratified pipeline against the knowledge it stewards or can access.
Partition identity is the pairing of the operation — the Discovery
Request and its session context (ADR-0126, ADR-0127) — with the
contributing node's capability participation: a partition has no
identity independent of the operation it serves; it is an execution
fact, not a fabric object.

Partitions are dynamic. They follow capability advertisement and
availability, not static assignment: as nodes join, suspend or leave,
the set of partitions serving an operation changes, and no partition is
nameable by domain, workload or topic.

**What a Discovery Partition is not:**

```text
not a data shard          partitioning is execution scope, not
                          data partitioning; artefact distribution
                          belongs to placement, hydration, caching
                          and replication (F:10 §13–16, source)
not an ownership domain   knowledge is globally authoritative;
                          nodes steward, never exclusively own
                          (F:10.3, source); no ownership conferred
not a visibility boundary visibility is requester-relative and
                          defined by the ADR-0124 instrument; a
                          partition neither bounds nor extends it
not a collection          collections participate as accelerators
                          and never own discovery, partitions or
                          results (ADR-0125)
not a semantic partition  no domain, topic or workload may name a
                          partition; placement neutrality applies
                          with full force (F:10.20, source)
not a pipeline stage      partitions exist within Discovery
                          Execution, the third pipeline stage;
                          the pipeline itself is unchanged (ADR-0126)
```

**Consumed, not redefined.** Discovery = Candidate Knowledge
Construction (ADR-0126) is unchanged: partitioning occurs inside
Discovery Execution and changes no stage, no ordering and no denial
discipline. Node contributions are execution intermediates, never
result fragments owned by nodes (Determination 4).

### Determination 2 — Execution Boundaries

**Discovery executes where the Discovery capability is advertised, and
semantics do not move with it.**

```text
Discovery Capability  =  One Of The Five Minimum Capability Definitions
                          (F:10 §5 — source material)
participation         =  Capability Advertisement, Not Role Assignment
invariance            =  Distribution Must Not Alter Ratified Discovery
                          Semantics
```

Discovery is one of the five first-class Minimum Capability Definitions
— Knowledge Stewardship, Synaptic, Discovery, Understanding, Mesh
Re-Evaluation (F:10 §5, source material) — providing Discovery Requests,
Discovery Sessions, Activation Chains, Discovery Trees and Materialised
Discovery. A node contributes discovery execution exactly to the extent
it advertises the Discovery capability; a node that does not advertise
it contributes none. Nodes advertise capabilities, not roles (F:10.2,
source material), and mesh composition determines the complete lattice
behaviour: a mesh without Discovery-capable nodes performs no discovery;
a mesh with many, across all of them.

Service deployment independence holds without privilege. Discovery
services may be distributed throughout the mesh and multiple Discovery
instances may operate simultaneously (F:10.14, source material); Fabric
Services may deploy independently of artefact stewardship provided
fabric contracts and authoritative knowledge semantics remain preserved.
No coordinator is required and no node is privileged: the degenerate
single-node case — a standalone node hosting Knowledge Stewardship,
Synaptic, Discovery and Understanding — is exactly the ADR-0126 model,
and the distributed model must reduce to, never deviate from, the
ratified single-fabric semantics.

**Semantic invariance.** Distribution must not alter ratified discovery
semantics: the canonical pipeline and its non-reorderable order,
monotonic narrowing, fail-closed denial, the five provenance classes,
the goal registry, the nine read-only ranking input surfaces, Ranking
Position = Ordering Fact, the context structures and the Understanding
Input handoff hold identically at every contributing node. Topology
selection is operational and must never alter discovery semantics
(F:10.10, source material). An operation whose execution is distributed
is semantically indistinguishable from the same operation executed on
one node, apart from provenance content recording participation
(Determination 3).

**What execution boundaries are not:**

```text
not a new discovery identity   Discovery remains a capability and
                               construct set per ADR-0126; distribution
                               creates no new construct class
not a role system              capabilities, never roles (F:10.2,
                               source); no "discovery node" role exists
not a coordination protocol    no orchestrator, consensus mechanism,
                               message bus or RPC framework is
                               ratified; how nodes interact is
                               implementation, behind the contracts
not a ratification of F:10     F:10 is source material, not ratified
                               corpus; the forthcoming Distributed
                               Fabric Foundations ADR owns its
                               ratification (see Determination 10)
```

**Dependency.** This ADR depends on the forthcoming Distributed Fabric
Foundations ADR for the ratification of logical unity / physical
distribution, capability advertisement and service deployment
independence; divergence from the F:10 source material at that
ratification forces re-examination at disposition.

### Determination 3 — Federated Traversal

**Traversal is iterative discovery, and under distribution its
iterations may cross node boundaries.**

```text
Federated Traversal  =  Iterative Discovery (F:9.5) Executed Across
                         Contributing Nodes Within One Discovery Operation
each step            =  May Introduce New Artefacts From Any Contributing
                         Node
```

§17 and F:9.5 (F:9) ratify that traversal is a Discovery operation and
is not merely filtering: each traversal operation may introduce new
Assertions, Relationships, Engrams and Collections that were not present
in previous candidate sets. A traversal step that leaves the artefacts
of the originating node is the same operation continuing, not a filter
against a fixed, node-local result set.
Traversal crossing a node boundary changes execution placement, not
operation identity: the Discovery Tree, the Activation Chain and the
session remain the single state structure of the operation (ADR-0127),
one operation accumulating context across all of its steps, wherever
executed. Relationship linkage is service-mediated and never embedded
(ADR-0118): traversal follows references to globally addressable
artefacts (F:10.12, source material) and never copies relationships or
artefacts into transit.

**Provenance.** Node participation and boundary crossings are recorded
as content within the ratified provenance classes — the Traversal Path
records the route the operation took; the Filter Trail and Scope Basis
record where and against what each filter and scope evaluation executed
(ADR-0126). No sixth provenance class is created: extending provenance
content is a refinement; extending the class set would be an ADR-0126
amendment.

**What federated traversal is not:**

```text
not filtering against a    each step may introduce new artefacts
fixed result set           from any contributing node; the result
                           set is never fixed in advance (F:9.5)
not a copy operation       traversal never moves or duplicates
                           artefacts; candidate sets are reference-
                           based and canonical artefacts are never
                           copied or mutated (ADR-0116, ADR-0120)
not a visibility widener   every step remains subject to the full
                           pipeline; visibility is enforced at every
                           contributing node (Determination 5); a
                           hop never outruns enforcement
not a new provenance class node participation lives inside the
                           ratified classes as content
not cross-fabric traversal traversal crosses nodes within the one
                           logical fabric only; cross-lattice and
                           cross-fabric traversal is F9-FC3, deferred
                           to CAND-0135 (Federated Discovery Exchange)
```

**Consumed, not redefined.** The traversal doctrine (F:9.5 via
ADR-0126/0127) is unchanged; this determination extends its execution
across nodes and nothing else.

### Determination 4 — Distributed Candidate Construction

**Candidate Knowledge Construction executes across nodes; the candidate
set remains one logical artefact.**

```text
Candidate Set        =  One Logical Artefact (ADR-0126, unchanged)
construction         =  Canonical Pipeline Executed At Every Contributing
                         Node
result               =  Union Of Requester-Visible Node Contributions
                         Under Monotonic Narrowing
```

Each contributing node executes the canonical pipeline locally —
Governance Filter → Collection Filter → Discovery Execution — in
canonical, non-reorderable order, with monotonic narrowing and fail-
closed denial (ADR-0126). A node's contribution is the portion of the
candidate set it can construct from requester-visible artefacts under
those filters; the logical candidate set of the operation is the union
of requester-visible contributions across contributing nodes.

The multi-collection visibility semantics extend unchanged: scope
intersects, visibility unions, denial fails closed (ADR-0126). Unions
operate over requester-visible artefacts wherever they reside — the
union discipline is requester-relative, not node-relative. Monotonic
narrowing is preserved globally: no stage, node or contribution may
widen what another stage or node denied; no node may resurrect an
artefact that any node's enforcement denied.

**One logical artefact.** The candidate set is returned, consumed by
Understanding (ADR-0123) and provenance-recorded as one result. Node
contributions are execution intermediates: they have no independent
result identity, they are never surfaced as separate result sets, and
no node owns a "sub-candidate set". Construction provenance — which
nodes contributed, against which scopes, through which paths — is
recorded within the ratified provenance classes (Determination 3).

**What distributed construction is not:**

```text
not per-node result sets    no node returns an independent result;
                            requester-side or client-side merging is
                            not ratified (OC-3 rejected)
not a widening union        unions operate only over requester-visible
                            contributions; no contribution can widen
                            what any enforcement denied
not a copy of artefacts     contributions are references to canonical
                            artefacts; nothing is duplicated into the
                            candidate set (ADR-0116, ADR-0120)
not collection-owned        collections participate as accelerators and
                            organisational scope and never own
                            contributions or the candidate set (ADR-0125)
not ordered by construction construction narrows; it never orders —
                            ordering is ranking's, after construction
                            (ADR-0128)
```

**Consumed, not redefined.** The pipeline, narrowing and denial
disciplines (ADR-0126) are unchanged; this determination states how
they hold across many executors.

### Determination 5 — Distributed Visibility Enforcement

**Visibility is enforced at every node contributing to a candidate set;
authority is consumed, never delegated.**

```text
Visibility           =  Who May See What (ADR-0124 — an independent
                         axis of the Authority Fabric, unchanged)
enforcement          =  Executed At Every Node Contributing To A
                         Candidate Set, At The Point Of Artefact Access
denial               =  Fail-Closed At The Evaluating Node, Final,
                         Propagating As Content-Free Denial Records
authority            =  Governance (ADR-0124 / CAND-0139) — Consumed,
                         Never Redefined, Never Delegated To Nodes
```

Visibility = who may see what is an instrument of the Authority Fabric
(ADR-0124); CAND-0139 authors its policy mechanics. Under distribution,
enforcement is local at the point of artefact access: every node
contributing artefacts to a candidate set evaluates the requester's
visibility against those artefacts under the same governing instrument,
and fails closed. No node may override, soften or reinterpret another
node's enforcement outcome; no node may accept a remote node's grant as
sufficient to expose what its own evaluation denies; and no node may
narrow beyond authority — an artefact the requester is entitled to see
is not made invisible by its placement.

Enforcement is requester-relative and invariant across nodes: the same
requester and artefact yield the same visibility outcome wherever
evaluated, because the governing instrument is governance's, not the
node's.

**What distributed visibility enforcement is not:**

```text
not a policy owner          nodes enforce; governance defines (ADR-0124);
                            no node mints, stores or evolves visibility
                            policy as its own concern
not per-node variance       the same requester/artefact pair yields the
                            same outcome wherever evaluated; local
                            overrides are prohibited
not denial laundering       denial produces content-free denial records;
                            unavailability is recorded as unavailability —
                            never disguised as denial (to widen by
                            omission) or as grant (to conceal absence)
not a cached grant          enforcement evaluates at contribution time
                            against current governance state; subscription
                            delivery-time evaluation remains ADR-0128's,
                            unchanged
not delegated authority     governance authority is never acquired,
                            delegated or distributed away (ADR-0124);
                            enforcement is consumption of the instrument,
                            not possession of it
```

**Consumed, not redefined.** The Visibility instrument (ADR-0124), its
policy mechanics (CAND-0139) and the fail-closed denial discipline
(ADR-0126) are unchanged; this determination distributes their
enforcement points and nothing else.

### Determination 6 — Distributed Ranking Participation

**Ranking executes after construction, over the complete logical
candidate set, with doctrine invariant and ordering facts placement-
independent.**

```text
Ranking              =  Ordering Discipline Over Candidate Sets
                         (ADR-0128, unchanged)
position             =  After Candidate Construction, Before
                         Understanding Input — Over The Complete Logical
                         Candidate Set
ordering facts       =  Placement-Independent: The Same Candidate Set
                         And Referenced Strategy Yield The Same Ordering
                         Regardless Of Contributing Nodes Or Evaluation
                         Placement
```

Ranking occurs after candidate construction per ADR-0126 and ADR-0128:
it orders discovery outputs and never filters, narrows or performs
discovery. Under distribution, the ranking evaluation is exercised over
the complete logical candidate set at the ratified pipeline position —
wherever the evaluation executes, within service-placement neutrality
(F:10.14, source material). Distribution must not fragment ranking
doctrine.

**Ordering facts are placement-independent.** Ranking Position =
Ordering Fact (ADR-0126) is a reproducibility discipline: the same
candidate set ordered under the same referenced strategy must produce
the same ordering regardless of which nodes contributed to the set or
where the evaluation executed. Per-node partial rankings merged into a
final order are not ratified: they would make ordering facts depend on
execution placement, fragment tie-breaking determinism and declared
precedence, and fragment Ranking Selection provenance into node-local
records that do not reconstruct the ordering.

**Surfaces and modes are global.** The nine read-only input surfaces
remain read-only across nodes: no node may contribute a new input
surface, and the no-tenth-surface rule (ADR-0128) is restated globally —
context-derived signals participate only through ratified provenance and
result-metadata mechanisms, wherever recorded. The three composition
modes, mandatory tie-breaking, declared precedence and requester-
configuration override boundaries are invariant under distribution.
Subscription = Registered Discovery Interest (ADR-0128) is unchanged;
delivery-time fail-closed visibility evaluation with content-free denial
records holds at whatever node delivers.

**Cross-lattice ranking remains deferred.** Everything herein operates
within the one logical fabric. Cross-lattice discovery, federated
ranking and federated delivery remain F9-FC3, deferred to CAND-0135
(Federated Discovery Exchange); no successor may assume they were
resolved here.

**What distributed ranking participation is not:**

```text
not fragmented doctrine     one ordering discipline, one composition
                            model, one tie-breaking regime — executed
                            wherever placed, never divided by node
not placement-dependent     ordering facts are placement-independent;
                            per-node partial ranking merges are not
                            ratified
not a tenth surface         the nine read-only input surfaces and the
                            no-tenth-surface rule hold across all nodes
                            (ADR-0128; a tenth surface requires an
                            explicit ADR-0126 amendment)
not a widening stage        ranking orders; it never introduces,
                            filters or re-scopes candidates (ADR-0126/0128)
not cross-lattice           federated ranking and delivery are F9-FC3,
                            deferred to CAND-0135
```

**Consumed, not redefined.** The ranking model, composition modes,
input surfaces, subscription model and notification contract
(ADR-0128) are unchanged; this determination fixes their distributed
execution posture.

### Determination 7 — Distributed Context Participation

**Discovery Context remains Accumulated Discovery State with session-
local identity; states and snapshots materialise and recover across
nodes as addressable references.**

```text
Discovery Context    =  Accumulated Discovery State (ADR-0127, unchanged)
context identity     =  Session-Local; States And Snapshots May Be
                         Materialised And Recovered Across Nodes As
                         Addressable References
discipline           =  Immutable States; Context Is Not A Distribution
                         Mechanism
```

Context remains session-local in identity: a session, its activation
chain, its discovery tree and its windows are one logical context
belonging to one discovery operation's identity, regardless of which
nodes execute its steps. Distribution does not shard the context, does
not replicate it into independent copies, and does not assign context
ownership to nodes. The six-class context family (Session, Activation
State, Activation Chain, Discovery Tree, Snapshot, Activation Window),
the immutable-state discipline and the five composition rules with merge
discipline (ADR-0127) are unchanged.

States and snapshots may be materialised and recovered across nodes,
per the ratified materialisation doctrine (F:9.9 via ADR-0127): a node
may materialise a state or snapshot, and another node may recover it to
resume or branch an operation. Recovery creates a resumption under the
resumer's own visibility, failing closed (ADR-0127), with the four
snapshot Visibility Classes and lineage reconstructability classes
unchanged.

**Immutable-state discipline preserved.** Activation states are
immutable (ADR-0127). Materialisation and recovery create addressable
materialisations, never mutable copies: relocating, recovering or re-
materialising context never mutates a state, never rewrites an
activation chain, and never merges historical chains in place. The
F:10.12 cache posture (source material — nodes may cache Discovery
Sessions, Activation Chains and Snapshots) is a locality concern:
caches create neither ownership nor authority; a cached materialisation
is an addressable representation, not a second context.

**Context is not a distribution mechanism.** Context carries references
and accumulated discovery state; it is never a channel for moving
knowledge between nodes outside ratified discovery semantics. A
snapshot shares the journey, not the knowledge (ADR-0127): distributing
context materialisation must not become an artefact-transfer,
replication or exchange pathway — those belong to placement (the
distributed fabric cluster) and exchange (CAND-0135, F9-FC3), never to
context.

**What distributed context participation is not:**

```text
not a sharded context       context identity is session-local; no node
                            owns a context fragment
not a knowledge channel     materialised context moves references and
                            state, never knowledge artefacts; it is not
                            a replication or exchange mechanism
not a mutation path         states are immutable; recovery and
                            relocation never mutate, rewrite or merge
                            in place (ADR-0127)
not a snapshot-visibility   the four Visibility Classes and fail-closed
override                    resumption under the resumer's own
                            visibility are unchanged (ADR-0127)
not an Understanding        context is not Understanding execution
construct                   (ADR-0123); the Understanding Input
                            handoff is unchanged
```

**Consumed, not redefined.** The context model, weighting boundary
(context weighting = Context Property exercised as Discovery Behaviour,
never governance policy, ranking or acceptance), immutability
discipline and snapshot semantics (ADR-0127) are unchanged; this
determination fixes their cross-node materialisation and recovery
posture.

### Determination 8 — Failure Boundaries

**Discovery degrades by provenance-complete subset completion or
suspends — it never silently widens visibility or weakens filters.**

```text
Subset Completion    =  Discovery Completing Over Available
                         Contributing Nodes
safe because         =  Never Widens Visibility; Never Weakens
                         Filters; Provenance-Complete
required unavailab.  =  Suspension And Resumption Preferred Over
                         Permanent Failure (F:10.13, source material)
```

The distributed fabric tolerates partial failure and degrades
gracefully (F:10.13, source material). Partial node availability is a
normal condition: nodes suspend, disconnect, fail and recover without
fabric reconstruction. Discovery may complete over an available subset
of contributing nodes: the result is the union of requester-visible
contributions from the nodes that participated; the unavailable nodes'
potential contributions are absent — and absence is safe: no absent node
was ever a source of visibility. Two disciplines make subset completion
safe:

```text
1. Visibility discipline   completion never widens visibility: absence
                           of a node cannot make any artefact visible
                           that the governing instrument denies, and
                           unavailability is recorded as unavailability
                           — never laundered into denial or grant.
2. Filter discipline       degraded completion never weakens filters:
                           every executed stage still runs fail-closed in
                           canonical order; a stage that cannot honour
                           its guarantees — for example where knowledge
                           required for a filter evaluation is
                           unavailable — suspends rather than passing
                           artefacts through unfiltered.
```

**Fail-closed denial propagation.** Denial at any contributing node
propagates as content-free denial records within the operation's
provenance; per-artefact denial excludes that artefact and does not by
itself abort the operation (ADR-0126). Denial records travel with the
result and are never silently dropped.

**Subset completions are provenance-complete.** Which nodes
contributed, which did not, and what was denied where is recorded as
content within the ratified provenance classes (Traversal Path, Filter
Trail, Scope Basis).

**Suspend/resume over permanent failure.** Where required knowledge or
capability is unavailable such that discovery cannot complete within
its guarantees — the filter discipline above, or an operation whose
session context cannot be honoured — the discovery operation suspends
with the ratified context semantics (materialised states and snapshots,
ADR-0127) and resumes when availability returns. This mirrors the
F:10.13 Chorais-integration posture (source material): replay and
restartability are preferred over permanent execution failure;
permanent failure is exceptional, never the default.

**What failure boundaries are not:**

```text
not silent degradation     degraded completions are provenance-complete;
                           presenting a subset result as complete is
                           prohibited
not visibility-widening    failure never widens visibility; unavailability
                           is never denial laundering or grant concealment
not filter-weakening       no stage may run unfiltered to preserve
                           availability; the fail-closed discipline
                           outranks completion
not a permanent-failure    suspension and resumption are the preferred
default                    posture; permanent failure is exceptional
                           (F:10.13, source material)
not a recovery contract    the recovery obligations are handed to
                           CAND-0143 and CAND-0144 (Determination 9);
                           this determination fixes the architectural
                           boundaries only
```

**Consumed, not redefined.** The fail-closed denial discipline
(ADR-0126), the immutable context materialisation semantics (ADR-0127)
and the graceful-degradation posture (F:10.13, source material) are
consumed unchanged.

### Determination 9 — Recovery Participation

**The storage hierarchy is consumed unchanged and its recovery
obligations are handed to CAND-0143 and CAND-0144 at contract grade.**

```text
Transient Discovery  →  Materialised Discovery  →  Lattice Storage
                         (F:9 §20, unchanged)
handed to CAND-0143  =  Recovery Of Interrupted Distributed Discovery;
                         Tier Classification Of Distributed Discovery
                         Artefacts
handed to CAND-0144  =  Durability Of Provenance And Denial Records;
                         Suspend/Resume And Replay Mechanics
grade                =  Contract-Grade Obligations; No Technology
                         Selected
```

§20's storage hierarchy — Transient Discovery → Materialised Discovery
→ Lattice Storage — is consumed unchanged and extended only by the
distribution dimension. Transient discovery is in-flight execution
state, including the per-node contributions of an operation. Materialised
discovery remains a Knowledge Fabric concern rather than a client
concern (F:9 §20): it may be materialised at any contributing node and
recovered from another, per Determination 7. Lattice storage remains
the authoritative persistence tier; user namespaces remain temporary
working spaces (F:9 §20).

**Obligations handed to CAND-0143 (Persistence and Recovery):**

```text
O-1  classify distributed discovery artefacts within the tiered
     durability model — in-flight execution state, materialised
     states, snapshots and materialised results, and the provenance
     and denial records — with durability expectations per class,
     without redefining any artefact's semantics;
O-2  recover an interrupted distributed discovery operation: resume
     from materialised activation states, snapshots or materialised
     results per the ADR-0127 lineage classes (Full/Partial/
     Unavailable), honouring the suspend/resume posture of
     Determination 8;
O-3  keep per-node contribution records recoverable sufficient to
     reconstruct which nodes contributed to a completed operation —
     the audit-completeness floor for provenance-complete subset
     completion.
```

**Obligations handed to CAND-0144 (Operational Durability):**

```text
O-4  durability of provenance and content-free denial records
     sufficient for the audit obligations carried by the ratified
     provenance classes — a lost denial record is an audit failure,
     not an optimisation;
O-5  the operational mechanics of suspension, resumption and replay
     of suspended discovery operations, including detection of the
     availability recovery that triggers resumption;
O-6  no delivery, transport, storage-engine, consensus or replication
     technology is selected herein; all mechanics sit behind the
     ratified contracts and refine, never redefine, discovery
     semantics.
```

**Contract grade.** The hand-off states obligations and acceptance
surfaces only. CAND-0143 and CAND-0144 refine within these boundaries
and may not redefine discovery semantics (Determination 10).

### Determination 10 — Successor Contracts, Open-Question Dispositions And Boundary Preservation Record

**Successor consumption contracts.** Four successors and one pending
foundation consume this ADR:

```text
CAND-0137 (Mesh Re-Evaluation and Contradiction)
    Mesh re-evaluation may originate Discovery Requests through the
    ratified pipeline (ADR-0126, unchanged), executed across
    contributing nodes under this ADR's partitioning and execution
    boundaries. Re-evaluated and contradictory knowledge participates
    in discovery exactly as ratified: contradiction relationships are
    traversable as relationships (ADR-0118); outcomes never widen
    visibility, bypass enforcement or alter ranking doctrine;
    re-evaluation events are not novelty or popularity events
    (ADR-0128, unchanged).

CAND-0135 (Federated Discovery Exchange — F9-FC3)
    Cross-lattice discovery, cross-lattice traversal, federated
    ranking and federated delivery remain deferred here. This ADR
    ratifies intra-fabric distributed execution and preserves the
    single-logical-fabric doctrine: nothing herein extends any
    discovery semantic across a fabric boundary. CAND-0135 consumes
    this ADR's partition, construction, visibility and context models
    as its intra-fabric foundation and authors the cross-fabric layer
    above them.

CAND-0143 (Persistence and Recovery)
    Consumes the Determination 9 obligations O-1…O-3 as its discovery-
    side recovery contract: tier classification, interrupted-operation
    recovery, and contribution-record recoverability. Refines, never
    redefines, discovery semantics.

CAND-0144 (Operational Durability)
    Consumes the Determination 9 obligations O-4…O-6 as its
    discovery-side durability contract: provenance and denial-record
    durability, suspend/resume and replay mechanics. Refines, never
    redefines, discovery semantics.

Distributed Fabric Foundations ADR (forthcoming)
    Ratifies the foundational distributed doctrine this ADR consumes
    as source material (the recommissioned Group DF register scope).
    This ADR is an explicit dependent: divergence from the F:10 source
    material at that ratification forces re-examination at disposition.
```

**Open-question and concern dispositions.** Every routed, inherited and
new concern carries an explicit class and owner. None is silently
resolved.

```text
F9-FC4   Resolved      Determinations 1–9 — distributed discovery
         (claimed      execution across Nodes, Meshes and Providers,
         herein)       claimed from its recorded deferral and resolved
                       herein: execution-scope partitions (D-1);
                       capability participation with semantic invariance
                       (D-2); cross-node traversal (D-3); one logical
                       candidate set under monotonic narrowing (D-4);
                       enforcement at every contributing node (D-5);
                       placement-independent ranking (D-6); session-
                       local context with cross-node materialisation
                       (D-7); degrade-or-suspend failure (D-8); recovery
                       hand-off (D-9). Reopening requires amending
                       ADR-0126/0127/0128 or this record.

F9-OQ1   Resolved      ADR-0126 (goal registry) — unchanged; goals are
         (inherited)   Registry Artefacts; stewardship is not node-local.
F9-OQ2   Resolved      ADR-0128 (ranking composition) — unchanged;
         (inherited)   composition holds over complete logical
                       candidate sets.
F9-OQ3   Resolved      ADR-0127 (activation weighting) — unchanged;
         (inherited)   weighting remains Context Property exercised as
                       Discovery Behaviour wherever construction runs.
F9-OQ4   Resolved      ADR-0126 (explainability) — unchanged; node
         (inherited)   participation is provenance content, not a new
                       class.
F9-OQ5   Resolved      ADR-0127 (snapshot visibility) — unchanged; the
         (inherited)   Visibility Classes and fail-closed resumption
                       hold at any recovering node.
F9-FC1   Deferred      Goal framework convergence — unchanged
                       (ADR-0126); no successor may assume it.
F9-FC2   Resolved      ADR-0128 (recommendation engines) — unchanged;
         (inherited)   recommendation remains ordering-influence-only
                       behaviour.
F9-FC3   Deferred      Cross-lattice discovery, federated ranking and
                       federated delivery — routed to CAND-0135
                       (Federated Discovery Exchange); the single-
                       logical-fabric assumption is preserved and
                       nothing herein resolves across fabric boundaries.
F9-FC5   Deferred      Discovery analytics — unowned until claimed by a
         (unowned)     consuming ADR; distributed execution generates
                       no analytics semantics herein; subset-completion
                       provenance is not an analytics surface.
F9-FC6   Deferred      Discovery provider architecture — the distributed
                       execution boundary is fixed herein; provider
                       internals remain implementation-form and
                       deferred.
F9-FC7   Deferred      Discovery and personas/scenas — unchanged;
                       persona signals remain bounded per ADR-0128.
F9-FC8   Deferred      Persistent cognitive workspaces — unchanged;
                       snapshot-bound resumption provides a consumption
                       seam without workspace semantics.
F9-FC9   Deferred      Discovery capability advertisement granularity —
         (new)         whether a node advertises the Discovery capability
                       at the whole Minimum Capability Definition or at
                       finer partial participations (traversal-only,
                       materialisation-only) remains undefined. Owner:
                       the forthcoming Distributed Fabric Foundations ADR
                       (capability model); this ADR consumes whole-
                       capability participation only and ratifies no
                       partial-participation semantics.
F9-FC10  Deferred      Cross-node traversal budgeting — hop, cost and
         (new)         termination policy for traversal crossing node
                       boundaries remains undefined; ADR-0126's scope
                       semantics remain the architectural bound and are
                       unchanged. Owner: the placement-policy ADR of the
                       distributed fabric cluster (register CAND-0136),
                       whose operational policy framework is the natural
                       home for budget policy.
```

**Boundary preservation record** — ratified invariants consumed
unchanged:

```text
ADR-0115    Stewardship boundaries are the seam map; registry disciplines
            steward definitions at registry authority, never at nodes.
ADR-0116    Distributed discovery consumes knowledge as references;
            canonicality preserved; nothing is copied, mutated or re-
            canonicalised across nodes.
ADR-0117    Fact Status and confidence classes are read-only discovery
            inputs; distribution never alters knowledge-side disciplines.
ADR-0118    Linkage is service-mediated and never embedded; traversal
            follows references across nodes, never copied relationships.
ADR-0119    Registry Owns Meaning; goals and strategies remain registry-
            stewarded; discovery never interprets predicate meaning.
ADR-0120    Storage represents, never defines; no storage, addressing,
            transport or coordination technology is selected herein.
ADR-0121    Perspective preferences remain filters and provenance at
            every contributing node.
ADR-0122    Discovery never produces Engrams; Engram = What Is
            Understood, unchanged.
ADR-0123    Understanding Event = Execution Construct, unchanged; the
            Understanding Input handoff is unchanged; discovery
            guarantees Relevant Candidate Knowledge, understanding
            guarantees interpretation.
ADR-0124    Governance = Authority Fabric, unchanged. Governance
            authority is never acquired, delegated or distributed away;
            visibility is enforced everywhere and defined nowhere node-
            side.
ADR-0125    Collection = Scope And Purpose; Membership ≠ Ownership;
            Collection ≠ Authority; collections participate in
            distributed discovery as accelerators and never own
            partitions, contributions or results.
ADR-0126    Discovery = Candidate Knowledge Construction, unchanged. The
            canonical pipeline, monotonic narrowing, fail-closed denial,
            the five provenance classes, the nine read-only input
            surfaces and Ranking Position = Ordering Fact are consumed
            unchanged; this ADR extends execution across nodes within
            the one logical fabric and redefines nothing.
ADR-0127    Discovery Context = Accumulated Discovery State, unchanged.
            Immutable activation states, the six-class family, the
            weighting boundary, the four snapshot Visibility Classes and
            fail-closed resumption are consumed unchanged; context is
            not a distribution mechanism.
ADR-0128    Ranking = Ordering Discipline Over Candidate Sets, unchanged.
            The six negations, the post-candidate position, the no-
            tenth-surface rule, the three composition modes, Subscription
            = Registered Discovery Interest and delivery-time fail-closed
            visibility are consumed unchanged; ordering facts are
            placement-independent.
F:10        Source material only — logical unity / physical distribution,
            capability participation, topology-agnosticism, service
            deployment independence, placement neutrality and graceful
            degradation are consumed by reference and never ratified or
            redefined herein; ratification belongs to the forthcoming
            Distributed Fabric Foundations ADR.
```

## Non-Goals

This ADR does not redefine:

```text
Discovery Requests, Results, Goals, the canonical pipeline, provenance
    classes or the multi-collection visibility semantics (ADR-0126)
Discovery Context, context weighting, activation states, snapshots,
    windows or lineage (ADR-0127)
Ranking doctrine, composition modes, input surfaces, subscriptions or
    the notification contract (ADR-0128)
Governance authority, instruments or visibility policy (ADR-0124;
    policy mechanics remain CAND-0139's)
Collections, membership or collection governance (ADR-0125)
Knowledge, meaning, vocabulary, interpretation or Engrams
    (ADR-0115–0123)
```

This ADR does not define:

```text
The foundational distributed doctrine — logical unity / physical
    distribution, capability advertisement, topology, leases,
    membership, node lifecycle, hydration, caching, replication or
    placement policy (F:10; the forthcoming Distributed Fabric
    Foundations ADR and the distributed fabric cluster; consumed as
    source material only)
Cross-lattice discovery, cross-lattice traversal, federated ranking or
    federated delivery (F9-FC3; CAND-0135 — Federated Discovery
    Exchange)
Node discovery mechanisms, membership models, leases or mesh sleep
    semantics (the distributed fabric cluster's membership ADR)
Contradiction semantics or mesh re-evaluation behaviour (CAND-0137)
Visibility policy mechanics (CAND-0139)
Persistence tiers, recovery mechanics, durability mechanics or
    operational suspend/resume tooling (CAND-0143, CAND-0144 — this
    ADR hands contracts, not mechanisms)
Consensus protocols, RPC frameworks, distributed databases, indexes,
    routing overlays, service meshes or ML models (implementation;
    excluded by the commission's non-goals)
Discovery analytics or telemetry semantics (F9-FC5, unowned)
```

## Consequences

### Benefits

```text
B-1  F9-FC4 closes at architectural grade: discovery execution across
     Nodes, Meshes and Providers has a ratified model that extends,
     never redefines, the ratified discovery semantics.
B-2  Partitions are execution scopes, not ownership, visibility or
     semantic boundaries — placement neutrality and the single-
     logical-fabric doctrine are structurally protected, not merely
     asserted.
B-3  The candidate set survives distribution as one logical artefact
     with monotonic narrowing and fail-closed denial intact;
     requester-relative visibility remains invariant across nodes.
B-4  Ranking remains placement-independent and doctrine-invariant: the
     same candidate set and strategy yield the same ordering regardless
     of execution placement — Ordering Fact extended, not weakened.
B-5  Failure has explicit boundaries: subset completion is safe by
     construction (never widens, never weakens, always provenance-
     complete) and suspension is the preferred degradation, mirroring
     the Chorais integration posture.
B-6  Successors receive explicit contracts: CAND-0137, CAND-0135,
     CAND-0143 and CAND-0144 consume defined surfaces, and both new
     deferred concerns (F9-FC9, F9-FC10) have named owners — no
     unowned questions leave this record.
```

### Trade-offs

```text
T-1  Ordering facts must be placement-independent, which forbids
     per-node partial ranking merges — a class of execution
     optimisation is deliberately unavailable architecturally.
T-2  Provenance completeness across nodes grows record volume: node
     participation, boundary crossings and subset-completion records
     all live inside the ratified provenance classes; explainability is
     purchased with record size, again.
T-3  Subset completion means results may silently omit available-
     elsewhere knowledge when nodes are down; the architecture answers
     with mandatory provenance completeness, not result guarantees —
     consumers must read provenance to distinguish incompleteness from
     absence.
T-4  Suspension is preferred over best-effort completion when
     guarantees cannot be honoured: discovery may suspend where a
     weaker system would return partial, unfiltered results.
     Availability is traded for correctness at the visibility boundary.
T-5  This ADR depends on a foundation not yet ratified: the
     Distributed Fabric Foundations ADR owns the ratification of the
     doctrine consumed as source material, and divergence at that
     ratification forces re-examination here.
```

### Costs

```text
C-1  Distributed execution introduces partition identity,
     contribution records and subset-completion semantics to the
     discovery layer's representation surface — new responsibility-
     grade structures ahead of CAND-0143/0144 persistence.
C-2  Provenance and denial records become cross-node audit surfaces,
     imposing record-keeping and recoverability obligations on every
     contributing node (handed to CAND-0143/0144 at contract grade).
C-3  Register reconciliation work: the Group DF entry for CAND-0134
     requires renumbering/recommissioning, and the distributed fabric
     cluster's dependency statements re-read under the Wave 8
     recommissioning.
```

## Risks

```text
R-1  Partition drift: implementation pressure may push partitions
     toward stable, domain-shaped scopes — the exact semantic-
     partition failure F:10.20 prohibits. The negation lists in
     Determination 1 are the defence; placement-neutral reviews are
     the operational control.
R-2  Enforcement divergence: if node implementations evaluate
     visibility against stale or locally cached policy state,
     requester-relative invariance breaks. Evaluation against current
     governance state at contribution time is required; enforcement
     consistency is CAND-0144's to carry operationally, without
     redefining it.
R-3  Reproducibility pressure: large candidate sets may invite
     partial-ranking optimisations that quietly make ordering
     placement-dependent. The placement-independence discipline
     (Determination 6) is the boundary; violations are ADR-0128
     amendments, never implementation choices.
R-4  Suspension accumulation: operations suspended on unavailable
     knowledge could accumulate if resumption triggers are unreliable.
     Resumption mechanics are CAND-0144's O-5 obligation; unbounded
     suspension accumulation is the failure mode to watch.
R-5  Provenance weight: cross-node provenance records in three
     ratified classes could grow past usefulness; content discipline
     lives inside the classes, and no sixth class may be created
     without an ADR-0126 amendment.
R-6  Foundation dependency: this ADR consumes unratified F:10
     doctrine by reference. If the Distributed Fabric Foundations ADR
     ratifies materially different foundations, Determinations 1, 2
     and 8 require re-examination at disposition — the dependency is
     explicit so the exposure is visible, not hidden.
```

## Alternatives Rejected

### AR-1 — Discovery Remains Single-Node (OC-1)

A centralised discovery coordinator contradicts the F:10 deployment
posture (source material) that Discovery services distribute and
multiply, converts the single-logical-Lattice assumption into a single-
physical-node requirement, and concentrates an availability bottleneck
where the fabric is designed to degrade gracefully. The standalone node
remains a supported degenerate case — a capability composition, never a
privileged coordinator.

### AR-2 — Discovery Partitioned As Data Shards (OC-2)

Data-shard partitions are ownership boundaries: they would make nodes
exclusive owners of knowledge ranges, violating the authoritative
knowledge model and placement neutrality (F:10.20, source material),
and would make discovery semantics dependent on data boundaries instead
of on capability and the visibility instrument. Shard-merge fragments
the candidate set and the provenance record.

### AR-3 — Per-Node Result Sets With Requester Merge (OC-3)

Requester-side merging relocates union, narrowing and visibility
disciplines out of the ratified pipeline into unowned execution. The
candidate set would fragment into multiple logical artefacts, provenance
would not reconstruct the construction, and ranking would execute over
client-merged sets in violation of the ratified post-candidate position.
Construction is the pipeline's; the candidate set is one.

### AR-4 — Global Discovery Index (OC-4)

A mesh-wide precomputed candidate space is a semantic hub: it
concentrates stewardship-like authority discovery never had, freezes
candidate space ahead of fail-closed per-request evaluation, and embeds
an implementation construct into the architecture. Precomputation may
exist as an implementation optimisation behind the contracts; it may not
define discovery semantics.

### AR-5 — Visibility Enforcement Delegated To Node Policy (OC-5)

Node-local visibility policy directly violates ADR-0124: governance
authority is never delegated, and Visibility is an instrument of the
Authority Fabric. Node variance would make the same requester's
visibility placement-dependent — the precise inversion of the
requester-relative invariance this ADR ratifies. Nodes enforce;
governance defines; CAND-0139 authors the policy mechanics.

## Follow-On Considerations

```text
F-1  Quality review is the immediate follow-on; readiness
     determination and disposition are excluded from this commission
     and remain with the recorded authority.
F-2  Register reconciliation: the ECOS-F-01 Group DF entry for
     CAND-0134 ("Distributed Fabric Foundations") requires
     renumbering/recommissioning at the next register reconciliation;
     the Wave 8 commissioning title ("Distributed Discovery Model") is
     authoritative for this authoring (recorded in provenance and
     Status).
F-3  The forthcoming Distributed Fabric Foundations ADR is an
     explicit dependency: it ratifies the foundational doctrine this
     ADR consumes as source material, and material divergence forces
     re-examination of Determinations 1, 2 and 8 at disposition.
F-4  CAND-0137, CAND-0135, CAND-0143 and CAND-0144 consume the
     Determination 10 contracts; CAND-0139's visibility policy
     mechanics complete the policy side consumed by Determination 5.
F-5  F9-FC9 (capability advertisement granularity) is owned by the
     Distributed Fabric Foundations ADR and F9-FC10 (cross-node
     traversal budgeting) by the placement-policy ADR of the
     distributed fabric cluster — no question leaves this record
     unowned.
F-6  A sixth provenance class (e.g. a dedicated node-participation
     class) requires an explicit ADR-0126 amendment; node
     participation is provenance content herein and no successor may
     assume a new class.
F-7  Cross-lattice discovery, federated ranking and federated delivery
     remain deferred (F9-FC3); this ADR assumes and preserves the
     single logical fabric for all discovery semantics.

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02 Authority Determination), closing ACA-08 condition AC-08-2. Addendum-only: the body of this ADR above is preserved unaltered as historical record.*

### ACA-10 Scoping Annotation — Resolution Failure Doctrine Boundary (ADR-C11 / AR-02 closed; ACA-08 AC-08-2 closed)

This ADR's Determination 5 — Distributed Visibility Enforcement (body L586–644) — and its degrade-or-suspend failure semantics (Determination 8) retain full authority unchanged.

ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02 Authority Determination) establishes the Lattice Resolution Failure Doctrine and resolves the prior finding AR-02 / ADR-C11 recorded by the ACA-08 review: Discovery, Visibility and Governance are protection disciplines and fail closed (ACA-10 D-1, D-2, D-3); Resolution — reference resolution, address resolution, locator resolution, knowledge resolution and knowledge materialisation — is an availability discipline and may degrade according to policy (ACA-10 D-4), as expressed by PSU-006.16–.18 and PSU-007.15. The boundary (ACA-10 D-6): fail-closed governs Authority, Visibility, Discovery Scope, Governance, Access Control and Authorisation; graceful degradation governs Resolution, Retrieval, Location, Materialisation and Availability. The two postures are complementary planes, not contradictory doctrines.

Composition discipline: under ACA-10 D-5, any degraded resolution outcome returned by an availability-plane mechanism must remain explicitly identifiable as Partial / Fallback / Incomplete / Unresolved / Stale. Resolution degradation never widens visibility, weakens a filter, resurrects an artefact denied at any contributing node, converts unavailability into access, or constitutes discovery success — consistent with this ADR's prohibitions on silent visibility widening and filter weakening and with "Unavailable ≠ Denied" (ADR-0133 Determination 9; ADR-0130).

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-10 (D-4, D-5, D-6, D-7); Review basis ACA-08 execution record §3 (ADR-C11; prior finding AR-02; cited locators Determination 5 L586–644 re-verified), ACA-09 execution record §10 (AC-08-2 not discharged); Mutation type: addendum only, zero body-text changes.
```
