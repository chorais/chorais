DF-A
Distributed Fabric Foundations

Status: Ratified
 Date: 2026-11-12
 Category: Knowledge Fabric Architecture — Distributed Fabric Foundations
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0124 (Governance Stewardship Model); ADR-0126 (Discovery Model); ADR-0129 (Distributed Discovery Model); ADR-0130 (Federated Discovery Exchange Model); ADR-0133 (Visibility Model); ADR-0134 (Federation Trust and Governance Alignment Model); ADR-0135 (Bridge Lattice Pattern); ADR-0136 (Knowledge Lifecycle and Storage Tiering); ADR-0138 (Operational Governance and Knowledge Health); ADR-0140 (Canonical Lattice Object Schema); ADR-0141 (Governance Framework Implementation Form)
 Blocks: None (DF-B (Node and Mesh Membership Model) and DF-C (Placement Policy Framework) are successor consumers bounded by Determination 11 and neither is commissioned herein; the second implementation-feasibility assessment and the Canonical Contract Register consume this record as downstream consumers)
 Source Candidate: .fugue/work/adr-candidates/DF-A-distributed-fabric-foundations.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-12)
 Numbering: Promoted as ADR-0142; DF-A is the working label recorded by the register's Recommissioned Concern entry (formerly CAND-0134; no content transfer — see Numbering Note)
**Provenance:**
  Origin: authority-act (ECOS-F — ECOS-ecosystem-expansion)
  Source Refs:
    - ECOS-F Architecture Authority Commission Act — Stage 4 Commission, DF-A Distributed Fabric Foundations (ECOS-F Architecture Authority, 2026-11-12) — the authorising commission for this authoring under the Post-ADR-0138 Architecture Completion Phase following Stage 1 (ADR-0139), Stage 2 (ADR-0140) and Stage 3 (ADR-0141); commissions the distributed-fabric foundations with working label DF-A and expected promotion ADR-0142; directs commission questions CQ-01…CQ-11 (distributed fabric identity, fabric responsibility model, fabric architectural boundaries, fabric identity and location model, fabric and governance composition, fabric and trust composition, fabric and bridge composition, fabric and contract architecture, future distributed architecture routing, implementation neutrality, successor and dependency analysis); authority boundaries AB-01…AB-06 (no redefinition of ADR-0124/ADR-0134/ADR-0140/ADR-0141 or any ratified authority; no governance/trust/contract/knowledge authority created; no membership doctrine, placement policy, identity-provider models, transport protocols or network architectures authored; no databases/queues/networks/protocols/cloud providers/programming languages/deployment technologies selected; Fabric ≠ Governance, Fabric ≠ Trust, Fabric ≠ Visibility, Fabric ≠ Knowledge preserved without exception; no closing open questions, reassigning ownership or creating new authorities without explicit justification); and the anti-pattern set Fabric As Governance, Fabric As Trust, Fabric As Visibility, Fabric As Storage, Fabric As Runtime, Fabric As Network Selection, Contract Authority Duplication, Membership Prematurely Closed, Placement Prematurely Closed, Silent Concern Closure; serial commissioning — DF-B and DF-C are not commissioned by implication
    - ECOS-F Architecture Authority Directive — Post-ADR-0138 Architecture Completion Phase (2026-11-12) — places the distributed fabric foundations in the priority architecture set: the ratified corpus contains knowledge, governance, trust, visibility, lifecycle, relationship, canonical contract and governance-form architecture but no ratified distributed-fabric architecture, while multiple ratified records refer to fabric, mesh, federation, cross-fabric trust, distribution and physical locations without defining the distributed substrate, its identity, responsibilities, boundaries, invariants or interaction model
    - Register Reconciliation Act 2026-01 (ECOS-F Architecture Authority) — reconciliation act; serial single-candidate commissioning; the register state this candidate composes against is post-reconciliation; DF-A recorded as a Recommissioned Concern — formerly registered as CAND-0134 under the Group DF title, that candidate number now identifying the ratified ADR-0129 Distributed Discovery Model, with no content transfer implied; F10-OQ ownership returned Unassigned with no automatic transfer
    - `docs/adr/ADR-0139-relationship-storage-representation-and-aggregates.md` (ratified — Stage 1 of the Architecture Completion Phase; Determination 10's successor-contract pattern; the aggregate-stewardship discipline of authoring form without redefining ratified semantics)
    - `docs/adr/ADR-0140-canonical-lattice-object-schema.md` (ratified — Stage 2; the sole contract authority consumed by this record: Inventory Closed By Derivation as the governing contract-admission rule (a class receives contract status only where a ratified ADR grants artefact or record status with a derivable structure — no artefact acquires contract status through inference, convention, implementation or shared understanding alone); Determination 3's contract element model allocating identity, field definitions, field types, cardinality, optionality, enumerations, cross references, validation and invariants between architecture, schema and implementation; Determination 4's references-never-embeddings and canonical-records-always-win discipline; Determination 5's four-layer validation model — schema validation grants no governance outcome and contract conformance ≠ authorised; Determination 11's successor discipline — this record is a contract consumer and may not redefine any contract established there)
    - `docs/adr/ADR-0141-governance-framework-implementation-form.md` (ratified — Stage 3; Governance Semantics (ADR-0124) → Governance Implementation Form (ADR-0141) → Canonical Contract Architecture (ADR-0140) → Implementation layering with semantics authoritative over form; Governance Acts = Recorded Exercises Of Ratified Authority; Determination 11/S-2 governance distribution posture — DF-A/DF-B/DF-C consume the posture read-only: fabric identity, membership and placement doctrine determine how one logical governance surface distributes; Records carry state. Records never confer authority; F7-FC2 deployment form and F7-FC3 provider model deferred to the platform phase)
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — the seven stewardship services with the Governance Framework owning Trust, RBAC, Classification, Retention Policies, Exchange Policies, Federation Policies and Governance Decisions; "Governance determines what may occur. Services determine how it occurs."; stewardship boundaries are ownership of conceptual concerns, not implementation technologies; the normative governance/services seam this record's fabric/services boundary composes with)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — governance as the Authority Fabric; six authority classes exercised through four governing instruments; authority role-based, attribution identity-based; the admissibility/acceptance split; one logical governance surface, many physical locations, consumed by Chorais and Lattice alike; escalation architecture; policy-driven provenance and automation; Determination 10's open-question dispositions deferring F7-OQ1…OQ5 and the F7-OQ8 remainder)
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; canonical pipeline; monotonic narrowing; fail-closed; the discovery semantic behaviour the fabric must preserve invariantly under distribution)
    - `docs/adr/ADR-0129-distributed-discovery-model.md` (ratified — Discovery Partition = Node-Local Execution Scope Of One Logical Discovery Concern; partition identity = (Discovery Operation, Contributing Node Capability Participation); partitions follow capability advertisement and availability and are never named by domain, workload or topic; execution occurs where the Discovery capability is advertised with semantics invariant under distribution; single-logical-fabric doctrine preserved; degrade-or-suspend failure semantics — provenance-complete subset completion or suspension, never silent visibility widening or filter weakening; the distributed seam reserved; F9-FC9 (Discovery capability advertisement granularity — whole Minimum Capability Definition or finer partial participations) routed to this record as owner, with ADR-0129 consuming whole-capability participation only; F9-FC10 (cross-node traversal budgeting) routed to the placement-policy ADR of the distributed fabric cluster)
    - `docs/adr/ADR-0130-federated-discovery-exchange-model.md` (ratified — XB-1…XB-6 boundary composition rules consumed unchanged; per-fabric trust with No Trust Transfer, No Acceptance Transfer, No Authority Federation; exchange modes unratified — F11-OQ2 preserved unchanged)
    - `docs/adr/ADR-0133-visibility-model.md` (ratified — visibility as the governed determination of what may be seen; evaluated at every access under current governance state; visibility ≠ admissibility ≠ acceptance; not trust, not an authority, not a permission mechanism)
    - `docs/adr/ADR-0134-federation-trust-and-governance-alignment-model.md` (ratified — trust as a governed, per-fabric posture recorded in agreement-anchored Trust Posture Records; Not Transitive; evaluation at use under the current record state, event-bound, never cached past an event, per-fabric, fail-closed; the five-level directed trust taxonomy; Alignment Records and alignment levels 0–3; the five-event Trust Event taxonomy; successor contracts ratified for DF-A/DF-B/DF-C — fabric-identity lineage and placement neutrality; monitoring item O-3: DF-A fabric-identity lineage)
    - `docs/adr/ADR-0135-bridge-lattice-pattern.md` (ratified — the Bridge Lattice Pattern as a deployment pattern over the ratified exchange doctrine; a bridge is an instance of the one ratified fabric concept, never a new fabric class, with fabric identity remaining DF-A's; eight negations including Not A New Fabric Class and Not A Topology Construct; bridge records name their estates and inherit fabric-identity refinement through lineage, never through retroactive rewrite; no bridge semantic depends on a DF-A decision; bridge membership as Reassessed-event evidence is DF-B's concern and membership never implies exchange rights; DF-A/DF-B/DF-C consumed read-only)
    - `docs/adr/ADR-0136-knowledge-lifecycle-and-storage-tiering.md` (ratified — Determination 3's three-grade record classification (contract-grade / retained-operational / ephemeral-derived) with governance records defaulting to contract grade and no governance record ever ephemeral; storage never decides, never promotes, never expires governance records; Determination 12's successor contracts and boundary-preservation record)
    - `docs/adr/ADR-0137-preservation-snapshot-backup-and-recovery.md` (ratified — recorded state = authoritative state; the never-recomputes doctrine; Snapshot ≠ Authoritative State; recovery restores recorded state and never re-evaluates it)
    - `docs/adr/ADR-0138-operational-governance-and-knowledge-health.md` (ratified — health as derived observation over ratified record surfaces, decision support never decisions, Not A Governance Outcome; the four operation classes (Knowledge, Preservation, Fabric, Destructive) with exactly-one classification by most consequential effect; destructive operations governance-bound without exception; metrics never governance-decision, acceptance, ranking, visibility, trust or lifecycle inputs)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (register state — the DF-A row: Recommissioned Concern per Register Reconciliation Act 2026-01 Determinations 2–3, formerly CAND-0134 under the Group DF title with no content transfer implied; F10-OQ6 returned to Unassigned; Source `distributed-fabric-model.md` §1–6, §8, §10–12 (F:10.1–10.5, F:10.10, F:10.12–10.14, F:10.20, F:10.26–10.27, F:10.30–10.31); the Decision Summary digest — one logical Knowledge Fabric over many physical nodes, Lattice as a peer fabric running standalone and integrating with Chorais via agreed fabric contracts with defined degradation behaviour, nodes advertising capabilities not roles, the five first-class Minimum Capability Definitions, the authorship/ownership/stewardship/authority independence, globally authoritative mesh objects, artefact independence, topology-agnosticism, service-placement independence; DF-B (Node and Mesh Membership Model) and DF-C (Placement Policy Framework) as alignment-level companions tracked independently; awaiting candidate number assignment)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (clustering record; the Distributed Fabric cluster holding DF-A/DF-B/DF-C)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (dependency graph; the fabric candidate positioned as the foundation supplier of the distributed track and a consumer of the ratified corpus)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (sequencing notes; Architecture Completion Phase ordering — Stage 4 follows Stage 3)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - ECOS-F Lattice Implementation Feasibility Report (post-ADR-0138, 2026-11-12) — implementation-readiness assessment; records that the distributed seam is reserved, not missing (ADR-0129's single-node degenerate case is exactly the ADR-0126 model; ADR-0130's Exchange Directive defaults to No Directive; ADR-0134's no-record = None fail-closed posture makes cross-fabric trust a no-op with no other fabric); grades the entire Distributed Fabric layer (DF-A/B/C) as the ratified-doctrine gap blocking multi-node and multi-estate builds in ratified terms; names ADR-0129's capability advertisement as DF-A-dependent and F9-FC9 as DF-A-owned; grades DF-A Essential — the named prerequisite of ADR-0129/0134/0135; records R-3 (distributed seam retrofit cost — the seams are cheap to reserve now and costly to retrofit)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (F:10 — the source shared understanding for this record's registered scope: §2 the Distributed Fabric Principle Logical Unity / Physical Distribution as the fundamental model; §3/F:10.1 system boundaries — Lattice as a peer fabric within the Chorais ecosystem, not a Chorais subsystem, operating independently and deployable standalone while remaining consumable through agreed fabric contracts; §4/F:10.2 the capability model — nodes advertise capabilities rather than roles, specialised nodes expose different combinations of Fabric Services and Artefact Stewardship; §5 the five Minimum Capability Definitions (Knowledge Stewardship, Synaptic, Discovery, Understanding, Mesh Re-Evaluation) with Understanding requiring access to AI providers; §6/F:10.3–F:10.4 the authoritative knowledge model — knowledge artefacts as globally authoritative fabric objects, nodes may author but never exclusively own, the fabric assumes stewardship once an artefact enters the mesh, the Mesh Authority Principle and Artefact Independence Principle; §8/F:10.10 topology-agnosticism with semantic behaviour never altered by topology selection; §10/F:10.12 fabric locality — global addressability regardless of replication strategy, replication optimising availability and performance without defining ownership or authority; §11/F:10.13 graceful degradation — knowledge unavailability producing recoverable execution states rather than unrecoverable runtime failure; §12/F:10.14 service placement independent of artefact stewardship provided fabric contracts and authoritative knowledge semantics remain preserved; findings F10.20 (placement must not introduce artificial ownership boundaries or semantic partitions), F10.26 (topology change is an expected operational condition), F10.27 (logical continuity through node join, failure, recovery and retirement), F10.30 (knowledge placement is dynamic while knowledge authority remains stable), F10.31 (operational optimisation must not create artificial semantic partitions or ownership boundaries); the Open Questions register F10-OQ1…OQ8 and the Future Concerns register F10-FC1…FC11. Unratified corpus, consumed by reference and never ratified or redefined herein except where this record ratifies a specific finding by citation)
    - `.fugue/work/adr-candidates/DF-A-distributed-fabric-foundations-quality-review.md` (quality review, Enhanced Distributed-Architecture Scrutiny Mode: 56/60 — Strong ADR; DR-01 PASS; 0 Critical findings, 0 Major findings, 3 Minor findings (MN-1 FF-B contract-grade attribution precision; MN-2 governance-act wording in the FF-B Provenance section; MN-3 mesh-admission trigger cross-reference); all four mandatory deep reviews passed — D-2 responsibility model, D-4 identity and location model, D-8 contract architecture, D-9 routing discipline — with the routing tally 1 resolved + 6 routed + 17 deferred reconciling exactly; all fourteen anti-patterns absent; the adversarial determinations recorded — no hidden membership or placement doctrine, no contract authority created, no concern silently closed, routing never became closure; recommendation Proceed To Readiness Determination)
    - `.fugue/work/adr-candidates/DF-A-distributed-fabric-foundations-readiness-determination.md` (readiness determination: RD-01 through RD-11 all READY / REVIEW ACCEPTABLE / SUCCESSOR SET ACCEPTABLE / READY FOR DISPOSITION; all twelve readiness anti-patterns absent; all ten mandatory verification questions answered affirmatively — F9-FC9 correctly resolved, ADR-0134 O-3 and ADR-0135 lineage genuinely discharged, FF-B derivable and necessary, D-4 load-bearing, D-9 closed only what it was authorised to close, no membership or placement doctrine introduced, no architectural inconsistency on promotion; MN-1/MN-2/MN-3 accepted as genuinely minor and non-blocking with a promotion note permitting their incorporation at promotion; promotion risk LOW; recommendation Proceed To Authority Disposition)
    - ECOS-F Architecture Authority Disposition Act — DF-A Distributed Fabric Foundations (ECOS-F Architecture Authority, 2026-11-12) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0142; authority findings accepted — AF-01 the record establishes Distributed Fabric Foundations and nothing more, with no membership doctrine, no placement doctrine and no topology doctrine created; AF-02 Fabric Id, Node Id, Mesh and Location accepted as the ratified identity model with the Fabric Id as the identity referent consumed by ADR-0134, ADR-0135 and ADR-0130 and ADR-0134 O-3 discharged; AF-03 the boundary doctrine "Fabric routes. Fabric does not decide." accepted as the governing interpretation of the fabric layer — distribution changes where execution occurs and does not change who decides — governing future interpretation of DF-B and DF-C unless amended; AF-04 R-1 through R-9 and N-1 through N-7 accepted as the ratified responsibility model with the Authoritative Knowledge Model, Mesh Authority Principle and Artefact Independence Principle as fabric invariants and authorship, ownership, stewardship and authority remaining independent concerns; AF-05 the closed five-capability set accepted with amendment required for expansion; AF-06 F9-FC9 accepted RESOLVED under its ADR-0129 ownership grant with whole-MCD advertisement granularity ratified and partial capability advertisement not ratified; AF-07 FF-A and FF-B accepted under the ADR-0140 doctrine with ADR-0140 remaining the sole contract authority and FF-B derivable, necessary and not invented; AF-08 the routing ledger accepted with the verified tally 1 Resolved / 6 Routed / 17 Deferred, no silent closure, no ownership reassignment, no venue creation; AF-09 One Logical Knowledge Fabric over Many Physical Nodes accepted with Lattice a peer fabric and Logical Unity / Physical Distribution the governing principle; AD-04 records the ratified distributed architecture layering Knowledge Semantics (ADR-0115–0123) → Governance Semantics (ADR-0124) → Governance Form (ADR-0141) → Distributed Fabric Foundations (this record) → Canonical Contract Architecture (ADR-0140) → Implementation, the fabric remaining substrate and semantics authoritative; AD-05 records DF-B and DF-C as successor consumers only, neither commissioned, authorised or implied; AD-06 preserves the listed open concerns unchanged except F9-FC9 accepted as resolved, creating no new owner, venue or authority; AD-07 records the next Register Reconciliation Act's obligations — ADR-0142 promotion recording, DF-A lineage, formerly-CAND-0134 lineage, F9-FC9 resolution, DF-B and DF-C routing recording, FF-A and FF-B register entries; AD-08 accepts the implementation-feasibility finding that this record was an essential prerequisite of ADR-0129, ADR-0134 and ADR-0135 and records the distributed seam as possessing a ratified foundation architecture; finding dispositions — MN-1, MN-2 and MN-3 ACCEPTED as non-blocking with no architectural consequence
  Disposition Authority: external — ACCEPTED / RATIFIED / PROMOTED as ADR-0142, recorded 2026-11-12

The listed references constitute the evidence basis.

Numbering Note (authority-recorded): DF-A is the working label recorded
by the register's Recommissioned Concern entry for the Distributed
Fabric Foundations scope, formerly registered as CAND-0134 under the
Group DF title — a number the register now maps to the ratified ADR-0129
Distributed Discovery Model, with no content transfer between the two
concerns and none implied. It is ratified and promoted here as ADR-0142,
the next free corpus identifier. The reconciliation items owed at the
next Register Reconciliation Act are enumerated at Follow-Ons F-1, F-2
and F-6 and at Disposition Act determination AD-07.

# ADR-0142 — Distributed Fabric Foundations

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-12 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED;
Promotion Status: AUTHORISED as ADR-0142; Effective Date: 2026-11-12).
Promoted from
`.fugue/work/adr-candidates/DF-A-distributed-fabric-foundations.md`
per the promotion authorisation. Drafted 2026-11-12 under the ECOS-F
Stage 4 Commission (DF-A — Distributed Fabric Foundations), the
authorising authority act for this authoring under the Post-ADR-0138
Architecture Completion Phase and the serial commissioning process
established by Register Reconciliation Act 2026-01. The enhanced
distributed-architecture quality review recorded 56/60 (Strong ADR),
DR-01 PASS, no Critical findings, no Major findings and three Minor
findings (MN-1 FF-B contract-grade attribution precision; MN-2
governance-act wording in the FF-B Provenance section; MN-3
mesh-admission trigger cross-reference), passed all four mandatory
deep reviews (D-2 responsibility model, D-4 identity and location
model, D-8 contract architecture, D-9 routing discipline) and verified
that no hidden membership or placement doctrine exists, no contract
authority was created, no concern was silently closed and routing
never became closure. The readiness determination recorded RD-01
through RD-11 READY / REVIEW ACCEPTABLE / SUCCESSOR SET ACCEPTABLE /
READY FOR DISPOSITION with all twelve readiness anti-patterns absent,
all ten mandatory verification questions answered affirmatively and
promotion risk LOW. By the disposition act: AD-04 records the ratified
distributed architecture layering Knowledge Semantics
(ADR-0115–0123) → Governance Semantics (ADR-0124) → Governance Form
(ADR-0141) → Distributed Fabric Foundations (this record) → Canonical
Contract Architecture (ADR-0140) → Implementation, with the fabric
remaining substrate and semantics remaining authoritative; AD-05
bounds DF-B and DF-C as successor consumers only — neither
commissioned, authorised nor implied; AD-06 preserves the listed open
concerns unchanged except F9-FC9, accepted as resolved, creating no
new owner, venue or authority; AD-07 records the next Register
Reconciliation Act's obligations (ADR-0142 promotion recording, DF-A
lineage, formerly-CAND-0134 lineage, F9-FC9 resolution, DF-B and DF-C
routing recording, FF-A and FF-B register entries); AD-08 accepts the
implementation-feasibility finding that this record was an essential
prerequisite of ADR-0129, ADR-0134 and ADR-0135, and records the
distributed seam as possessing a ratified foundation architecture. The
three Minor findings were accepted as non-blocking at disposition, and
the corrections they identify (MN-1 the FF-B contract-grade
attribution restated on ADR-0136's load-bearing-history criterion;
MN-2 the FF-B Provenance wording expressed without governance-act
character; MN-3 the mesh-admission trigger cross-referenced to DF-B)
were applied during promotion as wording-precision corrections with no
architectural, semantic or ownership change.

**Numbering lineage.** DF-A is a working label, not a candidate number.
The Distributed Fabric Foundations concern was formerly registered as
CAND-0134 under the Group DF title; Register Reconciliation Act
2026-01 (Determinations 2–3) displaced that entry when CAND-0134 was
re-titled to the Discovery-layer Distributed Discovery Model, which is
now ratified as ADR-0129. No content was transferred between the two
concerns and none is implied here. This record is ratified and
promoted as ADR-0142, the next free corpus identifier, with the
register assignment to be recorded at the Register Reconciliation Act
the Architecture Completion Phase owes (see the Numbering Note).

**Source-grade note.** The registered source for this scope is F:10
(`distributed-fabric-model.md`), which is unratified shared
understanding. This record consumes F:10 by reference and ratifies
specific findings by citation only, at the grade each determination
states. Where a finding is ratified here, the ratification rests on
this record's own decision and the commissioned evidence chain — never
on the shared-understanding document's authority. Where a finding is
not ratified, it stands where F:10 and the reconciliation act leave it.

**Boundary posture.** This candidate consumes ADR-0115 through ADR-0141
unchanged; it answers commission questions CQ-01…CQ-11 within authority
boundaries AB-01…AB-06; it authors no membership doctrine, no placement
policy and no topology selection (AB-03); it selects no database, queue,
network, protocol, cloud provider, programming language, deployment
technology or identity provider (AB-04); it creates no governance,
trust, contract or knowledge authority (AB-02); and the corpus
boundaries Fabric ≠ Governance, Fabric ≠ Trust, Fabric ≠ Visibility and
Fabric ≠ Knowledge are preserved structurally throughout (AB-05).

## Context

The ratified corpus now spans twenty-seven records, ADR-0115 through
ADR-0141. It contains ratified knowledge architecture (ADR-0115–0123),
collection and discovery architecture (ADR-0125–0132), governance
semantics (ADR-0124), visibility (ADR-0133), federation trust and
alignment (ADR-0134), the bridge pattern (ADR-0135), lifecycle and
preservation doctrine (ADR-0136, ADR-0137), operational governance and
health (ADR-0138), relationship aggregates (ADR-0139), the canonical
object contract architecture (ADR-0140) and the governance framework
implementation form (ADR-0141).

Distributed language is already present throughout that corpus, and it
is load-bearing:

- ADR-0129 ratifies Discovery Partitions as node-local execution scopes
  of one logical Discovery concern, with partitions following
  capability advertisement and availability — but capability
  advertisement itself has no ratified structure or granularity.
- ADR-0129 further preserves the single-logical-fabric doctrine, yet
  the fabric that doctrine names has no ratified identity.
- ADR-0134 ratifies Trust Posture Records as agreement-anchored,
  per-fabric records, evaluated per-fabric and fail-closed — but what a
  fabric *is*, identity-wise, was explicitly left to DF-A as a ratified
  successor contract (ADR-0134 monitoring item O-3).
- ADR-0135 ratifies the bridge as an instance of the one ratified
  fabric concept with fabric identity remaining DF-A's — bridge records
  name their estates and inherit fabric-identity refinement through
  lineage.
- ADR-0133 evaluates visibility at access under current governance
  state across a governed estate; ADR-0138 classifies Fabric
  operations; ADR-0136 persists governance records across the estate;
  ADR-0137 recovers recorded state. Each composes over a distributed
  substrate none of them defines.

The implementation-feasibility assessment records the consequence: the
distributed seam is reserved, not missing — the single-node degenerate
case is exactly the ratified model — but multi-node and multi-estate
builds are blocked in ratified terms. The entire Distributed Fabric
layer (DF-A/B/C) is the identified ratified-doctrine gap, and DF-A is
graded Essential: the named prerequisite of ADR-0129, ADR-0134 and
ADR-0135. The assessment further warns (risk R-3) that the reserved
seams are cheap to reserve now and costly to retrofit.

What the corpus does not contain is a ratified architecture for the
distributed substrate itself: its identity, its responsibilities, its
boundaries, its invariants and its interaction model. DF-A addresses
that gap. It deliberately does not address membership (DF-B) or
placement (DF-C): the commission establishes foundations first, routing
second, policy third.

## Problem Statement

Multiple ratified records depend on a distributed substrate that no
ratified record defines:

1. **Fabric identity is referenced but undefined.** ADR-0134's Trust
   Posture Records are per-fabric and agreement-anchored; ADR-0135's
   bridge records name their fabric estates; both records defer the
   fabric-identity semantics to DF-A by ratified successor contract.
   Until DF-A ratifies what a Fabric Id denotes, the per-fabric
   disciplines of the trust and bridge records have no ratified
   identity referent.

2. **Capability advertisement is consumed but unratified.** ADR-0129's
   Discovery Partitions follow capability advertisement and
   availability, and F9-FC9 (advertisement granularity: whole Minimum
   Capability Definition or finer partial participations) was routed to
   this record as owner. Without a ratified capability model, the
   partition doctrine's driving input is unratified.

3. **The authoritative-knowledge posture under distribution is stated
   only in shared understanding.** F:10 records the Mesh Authority
   Principle and the Artefact Independence Principle — nodes author but
   never exclusively own; the fabric assumes stewardship on admission;
   artefacts remain independently addressable — but no ratified record
   carries these as fabric invariants, and an implementer could
   otherwise invent a distributed ownership model that contradicts the
   ratified stewardship doctrine.

4. **Topology and degradation discipline is unratified.** F:10 records
   topology-agnosticism with semantic invariance and graceful
   degradation under partial failure; ADR-0129 ratifies degrade-or-
   suspend for discovery. The general fabric-level discipline — that
   topology selection and change never alter semantic behaviour, and
   that degradation produces recoverable states rather than semantic
   weakening — has no ratified home.

5. **The ecosystem position is unratified.** F:10 records Lattice as a
   peer fabric within the Chorais ecosystem — standalone-capable,
   consumable through agreed fabric contracts — but no ratified record
   fixes that position, leaving integration architecture to invention.

Left unresolved, each implementer of a multi-node deployment must
invent fabric identity, capability advertisement semantics, distributed
stewardship posture and degradation behaviour — precisely the seams the
feasibility assessment flags as costly to retrofit (R-3), and precisely
the seams where invention would most plausibly leak authority (a fabric
that "decides" is a governance authority; a fabric that "owns" is a
knowledge authority; a fabric that "trusts" is a trust authority).

## Decision Drivers

```text
DD-1    Logical Unity / Physical Distribution — the fundamental model
        recorded by F:10 §2: one logical Knowledge Fabric presented
        over many physical nodes; users, personas, scenas and services
        interact with one fabric regardless of physical placement,
        replication strategy, node ownership or storage location

DD-2    Capabilities, not roles — F:10 §4/F:10.2: nodes advertise
        capabilities rather than roles; specialised nodes expose
        different combinations of Fabric Services and Artefact
        Stewardship; five first-class Minimum Capability Definitions
        exist and capabilities determine participation

DD-3    Peer-fabric position — F:10 §3/F:10.1: Lattice is a peer fabric
        in the Chorais ecosystem, not a Chorais subsystem; it runs
        standalone and integrates through agreed fabric contracts with
        defined degradation behaviour

DD-4    Successor contracts are waiting — ADR-0129 (F9-FC9 owner: this
        record), ADR-0134 (fabric-identity lineage, monitoring O-3) and
        ADR-0135 (fabric identity remains DF-A's; inheritance through
        lineage) all name this record as the venue that authors the
        missing substrate semantics

DD-5    Serial commissioning — the commission establishes foundations
        only: no membership doctrine (DF-B), no placement policy
        (DF-C), no topology selection; DF-B and DF-C are not
        commissioned by implication

DD-6    Authority boundaries — the fabric creates no governance, trust,
        contract or knowledge authority; Fabric ≠ Governance, Fabric ≠
        Trust, Fabric ≠ Visibility, Fabric ≠ Knowledge preserved
        without exception (AB-02, AB-05)

DD-7    Contract discipline — ADR-0140 is the sole contract authority;
        any record class ratified here is granted by this record under
        the Inventory Closed By Derivation rule and is consumed by
        ADR-0140's contract architecture, never competing with it
        (CQ-08)

DD-8    Implementation neutrality — transport, network, vendor,
        protocol and platform neutrality while remaining
        architecturally meaningful (CQ-10); topology-agnosticism with
        semantic invariance (F:10.10, F:10.26)

DD-9    Global addressability — artefacts are globally addressable
        regardless of placement or replication strategy (F:10.12,
        F:10.20); placement is dynamic while authority is stable
        (F:10.30); optimisation must not create semantic partitions
        (F:10.31)

DD-10   Routing without closure — the commission may route distributed
        concerns to DF-B, DF-C or later venues but may not silently
        close them (CQ-09, AB-06)
```

## Options Considered

Four architectural postures for what "Distributed Fabric Foundations"
should ratify were considered.

```text
Option A — Minimal Foundational Identity Substrate

  Ratify the fabric's identity, responsibility model, architectural
  boundaries, identity-and-location constructs, composition doctrine
  with governance/trust/bridge/contract architecture, the capability
  advertisement structure, and the fabric-level invariants (global
  addressability, semantic invariance under topology change, graceful
  degradation). Defer membership mechanics to DF-B and placement policy
  to DF-C.

  Satisfies: DD-1…DD-10. Resolves every ratified successor dependency
  (ADR-0129 F9-FC9; ADR-0134 O-3; ADR-0135 lineage) without authoring
  deferred doctrine. Smallest ratification surface consistent with the
  commission.

Option B — Full Distributed Architecture

  Ratify fabric identity together with membership, leases, node
  lifecycle and placement policy in one record — the entire F:10
  corpus at once.

  Rejected as the commissioned posture: it collapses DF-B and DF-C into
  DF-A against the commission's explicit serial direction (DD-5), and
  it concentrates ratification risk in a single act. The F:10 corpus
  itself separates foundations (§1–6, §8, §10–12) from membership (§7,
  §15) and placement (§9, §13, §14, §16); the register rows for
  DF-A/B/C preserve that separation.

Option C — Thin Transport Fabric

  Ratify the fabric as a pure message-transport and routing layer with
  no identity surface, no capability structure and no record classes —
  all semantics (including identity and advertisement) left to
  consumers.

  Rejected: it leaves every ratified successor dependency unresolved.
  ADR-0134's per-fabric records and ADR-0135's estate-naming require a
  ratified identity referent; ADR-0129's partitions require a ratified
  advertisement structure. A transport-only fabric would force the
  trust, bridge and discovery records to invent identity semantics
  independently — the competing-source-of-truth outcome the contract
  doctrine prohibits.

Option D — Fabric As Platform Specification

  Ratify the fabric as a deployment and runtime specification: node
  classes, deployment topologies, network architecture and operational
  characteristics.

  Rejected: it violates AB-04 (no deployment technologies, no network
  architectures) and ratifies implementation posture as doctrine. F:10
  itself keeps topology selection operational (F:10.10) and specialised
  node classes deferred (F10-FC5).
```

Option A is selected.

## Decision

Eleven determinations are ratified, numbered D-1 through D-11 at 1:1
with commission questions CQ-01 through CQ-11.

### Determination 1 — Distributed Fabric Identity (CQ-01)

```text
D-1    The Distributed Fabric is:

         One Logical Knowledge Fabric
         presented over
         Many Physical Nodes

       Logical Unity / Physical Distribution is the fundamental model
       of the Lattice Fabric (F:10 §2, ratified by citation).

       Identity
         The fabric is a single logical identity-bearing substrate:
         one Knowledge Fabric whose artefacts, services and semantics
         are coherent regardless of how many physical nodes carry
         them. The fabric's identity is distinct from the identity of
         any node, location or deployment topology that realises it.

       Purpose
         The fabric exists to present ratified knowledge semantics
         (ADR-0115…ADR-0123) as one coherent, globally addressable
         estate across physical distribution — without becoming an
         authority over what those semantics mean.

       Boundaries
         The fabric is the substrate and the addressing discipline of
         the knowledge estate. It is not the semantics of the estate,
         not the authority over the estate, and not the trust or
         visibility regime of the estate.

       Responsibilities
         D-2 (ratified below).

       Non-Responsibilities
         Membership doctrine, placement policy, topology selection,
         governance execution, trust determination, visibility
         determination, knowledge-semantics authorship, storage-engine
         and transport selection.

       Ecosystem position (F:10.1, ratified by citation)
         Lattice is a peer fabric within the Chorais ecosystem.
         Lattice is not a subsystem of Chorais. Lattice may operate
         independently of Chorais and may be deployed as a standalone
         capability while remaining consumable by Chorais through
         agreed fabric contracts, with defined degradation behaviour:
         knowledge unavailability yields recoverable execution states
         (suspension of dependent assemblies and stages; restartable
         execution), never unrecoverable runtime failure and never
         silent semantic weakening.

       Verified negations
         Fabric ≠ Governance  the fabric exercises no authority class
                              and holds no governance instrument (AB-05)
         Fabric ≠ Trust       the fabric determines no trust posture
                              and holds no Trust Posture Record
         Fabric ≠ Knowledge   the fabric owns no knowledge semantics;
                              nodes author, the fabric stewards, the
                              corpus decides (D-2)
```

Grade: **Settled** (CQ-01 answered; identity, purpose, boundaries,
responsibilities and non-responsibilities explicit; F:10 §2 and F:10.1
ratified by citation).

### Determination 2 — Fabric Responsibility Model (CQ-02)

```text
D-2    The fabric's ratified responsibility set:

       R-1  Logical addressing and global artefact addressability —
            every ratified knowledge artefact (Assertion, Relationship,
            Engram, Collection) is addressable by its ratified identity
            regardless of physical placement, replication strategy or
            storage location (F:10.12, F:10.20). The fabric guarantees
            that addressability; the rendezvous and routing mechanics
            that realise it are implementation, unratified here.

       R-2  Capability advertisement substrate — the fabric carries the
            capability advertisement structure by which nodes declare
            what they provide (D-8, FF-B). Capabilities determine
            participation; roles do not (F:10.2, ratified by citation).

       R-3  Distribution substrate for ratified services — the ratified
            semantic services (Discovery per ADR-0126–0129, Synaptic
            relationship stewardship, Understanding per ADR-0122/0123,
            Mesh Re-Evaluation per ADR-0132) execute across nodes with
            semantics invariant under distribution. The fabric is the
            substrate of that distribution, never a participant that
            alters the semantics.

       R-4  Coordination substrate — the fabric provides the substrate
            over which mesh coordination occurs. Coordination decisions
            (hydration, replication, placement, recovery) are policy
            concerns owned by DF-C executed under ADR-0124 governance;
            the fabric provides reachability and addressability, never
            the decision.

       R-5  Transport independence — the fabric's model is independent
            of any transport, network or protocol (CQ-10, D-10). No
            transport is selected, named or required.

       R-6  Federation support — the fabric is the substrate over which
            the ratified cross-fabric doctrine operates: ADR-0130's
            exchange boundary (XB-1…XB-6), ADR-0134's per-fabric trust
            evaluation, ADR-0135's bridge legs. The fabric supports
            federation; it does not perform federation semantics.

       R-7  Topology awareness as agnosticism — the fabric is
            topology-agnostic (F:10.10). Peer-to-peer, hub-and-spoke,
            federated, delegated, edge-and-core and hybrid deployments
            are all supported as operational selections; topology
            selection and change are operational concerns that must
            never alter the semantic behaviour of the Knowledge Fabric
            (F:10.10, F:10.26, ratified by citation).

       R-8  Graceful degradation discipline — under partial failure the
            fabric degrades gracefully: knowledge unavailability
            produces recoverable execution states rather than
            unrecoverable runtime failure (F:10.13, ratified by
            citation), composing with ADR-0129's ratified
            degrade-or-suspend discovery semantics. Degradation never
            silently weakens a ratified gate, filter, visibility
            determination or trust evaluation.

       R-9  Logical continuity — the fabric preserves logical
            continuity through node join, failure, recovery and
            retirement events while remaining one logical Knowledge
            Fabric (F:10.27, ratified by citation). Continuity is a
            fabric invariant; the mechanics of join and retirement are
            DF-B's.

       The fabric's ratified non-responsibilities:

       N-1  Membership doctrine — how nodes join, hold leases, leave,
            fail and recover is DF-B's (Node and Mesh Membership
            Model). This record authors no membership semantics
            (AB-03).

       N-2  Placement policy — hydration, caching, replication scope
            and placement decisions are DF-C's (Placement Policy
            Framework). This record authors no placement semantics
            (AB-03).

       N-3  Governance execution — governance executes over the fabric
            (D-5); the fabric never executes governance.

       N-4  Trust determination — trust is evaluated at use under the
            current record state per ADR-0134; the fabric never
            determines trust.

       N-5  Visibility determination — visibility is evaluated at
            access under current governance state per ADR-0133; the
            fabric never widens, filters or defines visibility.

       N-6  Knowledge semantics — what an artefact means, its status,
            its confidence and its acceptance are ratified corpus
            doctrine; the fabric never alters them.

       N-7  Storage, transport and topology selection — implementation
            and operational concerns, never doctrine (AB-04).

       The Authoritative Knowledge Model (F:10 §6, F:10.3–F:10.4,
       ratified by citation as fabric invariants):

       The Mesh Authority Principle — knowledge artefacts are globally
       authoritative fabric objects; nodes may create artefacts; nodes
       do not exclusively own artefacts; once an artefact enters the
       mesh, the fabric assumes responsibility for its stewardship and
       evaluation. The mesh-admission trigger is membership doctrine
       (DF-B): this record ratifies the invariant that applies from
       admission onward, not the admission event itself.

       The Artefact Independence Principle — Assertions, Relationships,
       Engrams and Collections remain independently addressable
       artefacts; relationships and engrams are never embedded within
       assertions; knowledge remains decomposed into independently
       manageable artefacts.

       Authorship, ownership, stewardship and authority remain
       independent concerns (F:10 §6): authorship is the act of
       creation; ownership is never exclusive at node level; stewardship
       passes to the fabric on admission; authority is governed per
       ADR-0124. These invariants bound the fabric's relationship to
       knowledge without transferring any knowledge-semantics authority
       from the ratified corpus.

       The five Minimum Capability Definitions (F:10 §5, ratified by
       citation as the closed capability set):

         Knowledge Stewardship  assertion, relationship, engram and
                                collection stewardship; maintains
                                authoritative Knowledge Fabric artefacts
         Synaptic               relationship creation, maintenance,
                                traversal and evaluation
         Discovery              discovery requests, sessions, activation
                                chains, discovery trees, materialised
                                discovery
         Understanding          perspective interpretation, lens
                                application, reasoning-goal execution,
                                understanding strategies, engram
                                creation (requires access to AI
                                providers — a capability requirement
                                recorded without selecting any provider,
                                AB-04)
         Mesh Re-Evaluation     knowledge reconciliation, confidence
                                reassessment, relationship
                                re-evaluation, governance escalation,
                                engram review suggestion

       The set is closed: a sixth capability requires formal amendment
       of this record. Each capability's service content is anchored to
       the ratified corpus (Knowledge Stewardship to ADR-0115/0116/0118/
       0122/0125; Synaptic to the relationship doctrine; Discovery to
       ADR-0126–0129; Understanding to ADR-0122/0123; Mesh Re-Evaluation
       to ADR-0132) — the capability definitions name what a node
       provides, never redefine how the corpus semantics behave.
```

**F9-FC9 disposition (advertisement granularity).** Capability
advertisement is at the granularity of the whole Minimum Capability
Definition: a node advertises capabilities as complete units — a node
either advertises the Discovery capability or does not. Finer partial
participations (traversal-only, materialisation-only) are **not
ratified**: advertisement at sub-capability granularity would fragment
the capability set, complicate ADR-0129's partition identity (which
consumes whole-capability participation only), and re-open partition
semantics this record must not disturb. This **resolves F9-FC9**, whose
ownership ADR-0129 routed to this record. A node may advertise any
subset of the five capabilities; a node may not advertise a fraction of
one. Finer service-level deployment granularity remains an operational
concern (and placement policy remains DF-C's) but is never expressed
through capability advertisement.

Grade: **Settled** (CQ-02 answered; responsibilities, non-
responsibilities, capability set and advertisement granularity
explicit; F9-FC9 resolved as owner).

### Determination 3 — Fabric Architectural Boundaries (CQ-03)

```text
D-3    The ratified boundary doctrine:

       Fabric routes. Fabric does not decide.

       The fabric's architectural position relative to each ratified
       layer:

       vs Governance (ADR-0124, ADR-0141)
         Governance executes over the fabric. The fabric is the
         substrate over which the one logical governance surface
         distributes and over which governance acts are recorded and
         exercised. The fabric holds no authority class, exercises no
         governance instrument, and never creates a governance outcome.
         A governance act transported, routed or replicated by the
         fabric is still solely the act of the ratified governance
         doctrine that produced it.

       vs Schema (ADR-0140)
         The fabric consumes the canonical contract architecture. It
         creates no contract structure beyond the classes it ratifies
         under D-8, and it never redefines a contract established by
         ADR-0140 or by any ratified record.

       vs Knowledge (ADR-0115…ADR-0123)
         The fabric stewards and addresses knowledge artefacts; it does
         not author their semantics. Status, confidence, provenance,
         acceptance and meaning remain corpus doctrine. The fabric's
         stewardship assumption on mesh admission (D-2) is an
         operational-stewardship posture, never a semantic authority.

       vs Trust (ADR-0134)
         Trust is a governed per-fabric posture evaluated at use. The
         fabric provides the interactions that trust evaluates; it
         never evaluates trust itself, holds no Trust Posture Record,
         and never gates capability on trust of its own motion.

       vs Visibility (ADR-0133)
         Visibility is evaluated at access, requester-relative, under
         current governance state. The fabric transports and addresses;
         it never widens, narrows, filters or defines visibility. A
         distributed deployment changes no visibility behaviour
         (ADR-0129 consumed unchanged).

       vs Operations (ADR-0138)
         Fabric operations are classified under ADR-0138's operation
         classes like any other operation (Fabric class, exactly-one
         classification by most consequential effect; destructive
         operations governance-bound without exception). Health is a
         derived observation over ratified record surfaces — the fabric
         is a source surface for observation, never a decision-maker
         (Not A Governance Outcome, consumed unchanged).

       Boundary composition rule
         Where a ratified discipline evaluates at a point (visibility
         at access, trust at use, governance at acceptance), the fabric
         ensures the evaluation point is reachable under distribution;
         it never substitutes for, relocates authority from, or weakens
         the evaluation. Distribution changes where executions happen;
         it never changes who decides.
```

Grade: **Settled** (CQ-03 answered; separation from governance, schema,
knowledge, trust, visibility and operations explicit; "Fabric routes.
Fabric does not decide." ratified as boundary doctrine).

### Determination 4 — Fabric Identity And Location Model (CQ-04)

```text
D-4    The ratified identity and location constructs:

       Fabric Id
         A stable identity construct denoting one logical Knowledge
         Fabric. Every fabric instance carries a Fabric Id — the
         primary estate fabric and every bridge estate alike (a bridge
         is an instance of the one fabric concept per ADR-0135, never a
         new fabric class). The Fabric Id is the identity referent
         consumed by:
           - ADR-0134 Trust Posture Records (per-fabric, agreement-
             anchored) and Alignment Records — this discharges
             ADR-0134's ratified successor contract and monitoring
             item O-3 (fabric-identity lineage)
           - ADR-0135 bridge records naming their estates — bridge
             records inherit fabric-identity refinement through
             lineage, never through retroactive rewrite
           - ADR-0130 exchange directives and boundary composition
           - the fabric-level records ratified here (D-8)
         The Fabric Id's issuance and registration mechanism is NOT
         ratified here: whether a fabric registry or registry-anchored
         issuance exists is F10-OQ1 / F10-FC8 territory (RegistryHub
         ownership), which remains deferred. This record fixes what the
         identity denotes; it does not fix how identities are issued.

       Node Id
         A stable identity construct denoting one participating node.
         The Node Id is the identity referent carried in Capability
         Advertisement Records (D-8, FF-B) and used in fabric-level
         addressing. Node identity as advertisement identity is
         ratified here; node lifecycle, leases, membership states and
         participation mechanics are DF-B's. Nothing in this record
         authorises membership doctrine (AB-03).

       Mesh
         The mesh is the operational coordination context within which
         nodes participate and responsibilities are exercised. This
         record fixes only the boundary: mesh semantics never fragment
         fabric identity or semantic coherence — there is one logical
         Knowledge Fabric regardless of how many meshes or mesh
         contexts a deployment defines. Membership, mesh state and
         participation semantics are DF-B's.

       Location
         A location is an operational locator: where a node resides or
         where an artefact instance is stored. Locations have NO
         semantic standing: they never define ownership, authority,
         trust, visibility, governance jurisdiction or knowledge
         meaning. Placement and locality policy are DF-C's (AB-03).
         The addressability invariant (D-2 R-1) holds regardless of
         location: artefacts are addressable by identity, not by
         where they are.

       Verified constraints
         No membership doctrine is authored (DF-B's; AB-03)
         No placement doctrine is authored (DF-C's; AB-03)
         No topology selection is ratified (operational; AB-04)
         No fabric registry artefact is created (F10-OQ1/F10-FC8
           deferred)
         No identity-provider model is created (AB-03)
```

Grade: **Settled** (CQ-04 answered; Fabric Id, Node Id, Mesh and
Location positioned with explicit non-doctrine guarantees; ADR-0134 O-3
discharged).

### Determination 5 — Fabric And Governance Composition (CQ-05)

```text
D-5    Governance executes over the fabric. The fabric does not execute
       governance.

       Composition with ADR-0124 (governance semantics):
         The one logical governance surface, many physical locations
         (ADR-0124 F:7-D1 elevated) distributes across the fabric. The
         fabric is the substrate of that distribution: it makes
         governance surface points reachable at every location where
         the Governance capability (or its consumed surfaces) is
         present. Governance authority remains role-based with
         identity-based attribution; the fabric carries attribution
         records; it never confers authority.

       Composition with ADR-0141 (governance implementation form):
         ADR-0141's S-2 governance distribution posture is consumed
         read-only: fabric identity, membership and placement doctrine
         determine how one logical governance surface distributes —
         this record authors the fabric-identity side of that
         determination and defers membership (DF-B) and placement
         (DF-C). Governance acts remain Recorded Exercises Of Ratified
         Authority (AD-05); a governance act executed at any node is
         recorded through the ADR-0141 form structures; the fabric's
         role is substrate and continuity, never authorship of the act.
         Records carry state. Records never confer authority (ADR-0141
         AF-04) — a fabric-carried record confers nothing.

       Verified negations
         The fabric exercises no authority class (AB-02, AB-05)
         The fabric is never an escalation destination, reviewer,
         approver or delegated authority
         Fabric operations touching governance records are classified
           under ADR-0138 and remain governance-bound where destructive
       F10-OQ8 (distributed governance integration — the precise
         interaction between governance and knowledge placement,
         replication, hydration and re-evaluation) remains Open,
         unchanged; this record creates no interaction pathway that
         would close it. Any future routing of F10-OQ8 requires its own
         authority act.
```

Grade: **Settled** (CQ-05 answered; composition defined in both
directions; governance authority untouched).

### Determination 6 — Fabric And Trust Composition (CQ-06)

```text
D-6    Trust evaluates fabric interactions. The fabric does not
       determine trust.

       Composition with ADR-0134:
         ADR-0134 ratifies trust as a governed, per-fabric posture —
         agreement-anchored Trust Posture Records, evaluated at use
         under the current record state, event-bound, never cached past
         an event, per-fabric, fail-closed, Not Transitive. The fabric
         composes with that doctrine at exactly two points:

       T-1  Identity lineage (discharging ADR-0134 O-3)
            Trust Posture Records and Alignment Records name fabrics
            through the Fabric Id construct (D-4). This record
            ratifies what that identity denotes: one logical fabric
            instance, stable across topology change, node churn and
            placement movement. A trust posture bound to a Fabric Id
            does not change because the fabric's topology changed —
            trust posture changes only through ratified trust events.

       T-2  Evaluation substrate
            The four ratified evaluation points (exchange admission,
            response detail, federation behaviour, import weighting)
            evaluate interactions that traverse the fabric. The fabric
            ensures those interaction points are reachable and
            identifiable under distribution; it never evaluates trust,
            never gates capability on trust of its own motion, and
            never widens any gate.

       Verified negations
         The fabric holds no Trust Posture Record and no Alignment
           Record
         The fabric never determines, suggests or derives a trust level
         Fabric-level failure or degradation never relaxes a trust
           gate (ADR-0134 consumed unchanged; degrade-or-suspend per
           D-2 R-8)
         Trust remains Not Transitive, Not Transferable, Not Derived
           From Observation Alone — the fabric's observations are
           never trust evidence of their own motion (ADR-0131's
           analytics discipline composes: observations may inform,
           never determine)
       F11-OQ2 (exchange agreement artefact venue) remains Open and
         jointly owned (ADR-0133/ADR-0134), unchanged. This record
         touches neither the agreement-venue surface nor its boundary
         rules.
```

Grade: **Settled** (CQ-06 answered; composition defined; ADR-0134 O-3
discharged; no trust authority created).

### Determination 7 — Fabric And Bridge Composition (CQ-07)

```text
D-7    Fabric ≠ Bridge.

       Composition with ADR-0135:
         The bridge is a deployment pattern over the ratified exchange
         doctrine — an autonomous governance estate established by
         agreement for knowledge exchange, and an instance of the one
         ratified fabric concept, never a new fabric class (ADR-0135
         Not A New Fabric Class).

       B-1  Identity (per ADR-0135's contract)
            Bridge estates carry Fabric Ids under the one fabric
            concept (D-4). This record's fabric-identity semantics
            apply to bridge estates through lineage: bridge records
            name their estates, and refinement of fabric identity here
            is inherited by bridge records through lineage — never
            through retroactive rewrite (ADR-0135 consumed verbatim).

       B-2  Boundary distinction
            The fabric is the substrate and identity discipline of the
            knowledge estate; the bridge is a purpose-scoped fabric
            instance established by agreement for exchange. The
            fabric-level responsibilities (D-2) apply within every
            fabric instance, including bridge estates; the bridge's
            exchange purpose, lifecycle, ownership postures and per-leg
            gates remain ADR-0135 doctrine, unchanged.

       B-3  Non-composition guarantees (consumed unchanged)
            No bridge-level trust posture, no bridge-level alignment
            posture, no bridge-level aggregation; a bridge crossing is
            two exchange events, each applying XB-1…XB-6 verbatim; the
            bridge is Not A Topology Construct — topology remains
            operational (D-2 R-7).

       B-4  Membership interface
            Bridge-estate membership (its nodes and operational
            participants) is DF-B's concern; membership changes are
            candidate Reassessed-event evidence for the affected legs
            per the ADR-0134 Determination 12 contract, and membership
            never implies exchange rights (ADR-0135 consumed
            verbatim). This record authors no bridge membership
            semantics (AB-03).

       B-5  Placement neutrality
            Placement is bridge-neutral (ADR-0135 consumed read-only):
            this record authors no placement semantics for bridge
            estates; placement policy remains DF-C's.
```

Grade: **Settled** (CQ-07 answered; fabric/bridge/agreement boundaries
explicit; ADR-0135's read-only contract honoured).

### Determination 8 — Fabric And Contract Architecture (CQ-08)

```text
D-8    The fabric consumes contracts. The fabric does not create
       contracts beyond the classes it ratifies here under the
       ADR-0140 doctrine.

       ADR-0140 remains the sole contract authority. This record is a
       contract consumer (ADR-0140 Determination 11/S-1) and grants new
       contract status only under Inventory Closed By Derivation: a
       class receives contract status where this record — a ratified
       record once promoted — grants artefact or record status with a
       derivable structure. Two contract families are ratified:

       FF-A  Fabric Identity (no stored record class)
             The Fabric Id and Node Id are ratified as referencing
             identity constructs (D-4): they are consumed as
             identifier fields by existing ratified records (ADR-0134
             Trust Posture and Alignment Records; ADR-0135 bridge
             records; ADR-0130 exchange records) and by FF-B. FF-A
             grants structure and semantics to the identifiers; it
             creates no new stored record class. Identity issuance
             mechanics remain unratified (F10-OQ1/F10-FC8 deferred).

       FF-B  Capability Advertisement (one new record class)
             The Capability Advertisement Record — the fabric-level
             record by which a node declares the capabilities it
             provides (D-2, R-2). Granted contract-grade status under
             ADR-0136's three-grade classification because the record
             of what the fabric depended on for participation and
             partition routing is load-bearing history for ratified
             partition semantics (ADR-0129's partition dependency);
             ADR-0136's governance-default rule is not the operative
             basis for this class — FF-B is a fabric participation
             record, not a governance record.

             Responsibility table (structure at architecture grade;
             field types and schema-level detail flow to the Canonical
             Contract Register per ADR-0140's post-ratification
             obligation):

               Identity
                 Advertisement Id — the record's own identity
                 (references never embeddings; ADR-0140 D-4)
               Referenced identities
                 Fabric Id — the fabric instance the advertisement
                 belongs to (FF-A)
                 Node Id — the advertising node (FF-A)
               Advertised Capabilities
                 The closed five-capability set (D-2), advertised at
                 whole-Minimum-Capability-Definition granularity only
                 (F9-FC9 resolution); a subset of the closed set;
                 never empty without being a withdrawal event
               Advertisement State
                 The advertisement's current state — Active or
                 Withdrawn — with state changes recorded as new
                 recorded acts, never silent replacement (ADR-0136
                 D-4 policy-state discipline consumed)
               Provenance
                 When the advertisement was recorded and by what
                 authority — provenance fields per the ratified
                 provenance doctrine; the advertisement is a recorded
                 act, and where advertisement is automated under
                 recorded policy, ADR-0124's automation-provenance
                 discipline applies to the provenance fields (the act
                 is a fabric participation declaration, not an
                 exercise of governance authority)
               Metadata
                 Operational metadata only

             Boundary note: the advertisement's lifecycle mechanics
             (when it is created during join, renewed during operate,
             withdrawn during retirement) are DF-B's membership
             doctrine. FF-B ratifies the record structure and the
             granularity rule; DF-B authors the lifecycle. FF-B
             creates no membership semantics (AB-03).

       No other new contract classes are created:
         - Degradation and continuity events (D-2 R-8, R-9) are
           recorded through the ratified operational record doctrine
           (ADR-0136 grades; ADR-0138 operation classes) — no new
           fabric record class is created for them
         - Locality and cache material (F:10 §10) is operational
           material; placement policy is DF-C's and no locality record
           class is created here
         - No fabric registry artefact is created (F10-OQ1 deferred)
         - No topology or node-class record is created (topology is
           operational; node classes are F10-FC5, deferred)

       Validation layering (ADR-0140 D-5 consumed): schema validation
       of FF-A/FF-B structures grants no governance outcome and contract
       conformance ≠ authorised; semantic validation remains corpus
       doctrine; governance validation remains ADR-0124/0141 doctrine;
       runtime validation remains implementation.
```

Grade: **Settled** (CQ-08 answered; exactly one new record class with a
derivable structure; no contract-authority duplication).

### Determination 9 — Future Distributed Architecture Routing (CQ-09)

```text
D-9    Routing dispositions for the distributed-concern registers.

       Routing authority: the Stage 4 Commission (CQ-09) authorises
       this record to route distributed concerns and prohibits silent
       closure. The Register Reconciliation Act 2026-01 (Determination
       4) returned the F10-OQ items formerly attached to the DF rows to
       Unassigned status with no automatic ownership transfer; the
       routes below are therefore explicit routing acts with recorded
       justification, and each takes full effect at the commissioned
       venue's own act, which may re-route with justification.

       Resolved by this record
         F9-FC9   Discovery capability advertisement granularity —
                  RESOLVED here (D-2): advertisement is at whole-MCD
                  granularity; partial participations not ratified.
                  Owner per ADR-0129: this record. Disposition recorded
                  for the register.

       Routed to DF-B (Node and Mesh Membership Model)
         F10-OQ2  Mesh discovery mechanism (registry lookup,
                  introducer nodes, federation services, hybrid) —
                  justification: discovery of nodes is membership
                  mechanics (F:10 §7 is DF-B's registered scope);
                  capability advertisement is independent from node
                  discovery (F:10.9) and that independence is preserved
         F10-OQ7  Mesh sleep semantics — justification: sleep is a
                  membership/participation state concern (F:10 §15 is
                  DF-B's registered scope)

       Routed to DF-C (Placement Policy Framework)
         F10-OQ3  Re-evaluation placement (deployment model for the
                  Mesh Re-Evaluation capability) — justification:
                  service placement and its policy is placement-policy
                  scope (F:10 §12/§14 are DF-C-adjacent; the capability
                  itself is ratified here, its optimal deployment is a
                  placement question)
         F10-OQ4  Knowledge locality optimisation (hydration/caching/
                  replication transition conditions) — justification:
                  the three acquisition concerns and their policies are
                  DF-C's registered scope (F:10 §9, §13, §14, §16)
         F10-OQ5  Policy framework representation — justification:
                  placement policies are DF-C's registered scope
         F10-OQ6  Understanding locality (knowledge movement vs service
                  movement vs engram generation trade-offs) —
                  justification: a placement trade-off question;
                  Understanding's semantics are ratified (ADR-0122/
                  0123) and untouched
         F9-FC10  Cross-node traversal budgeting — already routed to
                  the placement-policy ADR by ADR-0129; the route
                  terminates at DF-C. Unchanged.

       Remains deferred (unchanged ownership, no new owner created)
         F10-OQ1  RegistryHub ownership model — deferred; candidate
                  venue F10-FC8 (RegistryHub As Shared Fabric)
                  following F:11/F:12 completion; no venue created here
         F10-OQ8  Distributed governance integration — deferred;
                  governance-distribution interaction modelling
                  requires its own authority act; ADR-0141's S-2
                  posture remains its governance-side anchor
         F7-FC1   Multiple-lattice governance — deferred (ADR-0141
                  AD-06)
         F7-FC4   Cross-mesh governance authority — deferred (ADR-0141
                  AD-06)
         F7-FC5   Governance and discovery interaction — deferred
                  (ADR-0141 AD-06)
         F7-FC6   Governance and personas — deferred (ADR-0141 AD-06)
         F10-FC1  Cross-mesh federation — deferred; addressed in the
                  F:11 knowledge-exchange family (F11-OQ2 posture
                  unchanged)
         F10-FC2  Global placement optimisation — deferred
         F10-FC3  Knowledge distribution networks (KDN) — deferred
         F10-FC4  Autonomous mesh placement — deferred
         F10-FC5  Specialised node classes — deferred (implementation
                  patterns, never fabric requirements)
         F10-FC6  Large-scale fabric operation — deferred to the
                  operational model (F:12 family)
         F10-FC7  Knowledge lifecycle analytics — deferred
         F10-FC8  RegistryHub as shared fabric — deferred
         F10-FC9  Distributed understanding meshes — deferred
         F10-FC10 Distributed knowledge stewardship — deferred
         F10-FC11 Multi-lattice fabrics — deferred; addressed in the
                  F:11 knowledge-exchange family

       No open question is closed by this record. No ownership is
       transferred except the F9-FC9 resolution this record was
       already granted by ADR-0129. No new open question is created.
```

Grade: **Settled** (CQ-09 answered; one resolution under existing
ownership, six explicit routes with justification, seventeen preserved
deferrals; nothing silently closed).

### Determination 10 — Implementation Neutrality (CQ-10)

```text
D-10   The distributed fabric is ratified as architecture, not as
       deployment.

       Neutrality set
         Transport neutral    no transport is selected, named or
                              required (R-5); the fabric model is
                              expressible over any transport
         Network neutral      no network architecture is ratified
                              (AB-04); peer-to-peer, hub-and-spoke,
                              federated, delegated, edge-and-core and
                              hybrid deployments are all valid
                              operational selections (F:10.10)
         Vendor neutral       no cloud provider, queue, database or
                              vendor capability is selected (AB-04)
         Protocol neutral     no protocol is selected or mandated
                              (AB-04); agreed fabric contracts (D-1)
                              are architectural boundaries, not wire
                              specifications
         Platform neutral     no deployment technology, runtime or
                              programming language is selected (AB-04)

       Where the neutrality holds and where it ends
         The ratified invariants (global addressability, semantic
         invariance under topology change, graceful degradation,
         logical continuity, capability-participation discipline) are
         architectural: they bind any implementation. The mechanics
         that realise them (rendezvous, routing, replication
         transport, failure detection, lease machinery) are
         implementation: unratified here, and owned operationally or
         by DF-B/DF-C at their grade.

       Topology discipline (F:10.10, F:10.26)
         Topology selection and change are expected operational
         conditions. They must never alter the semantic behaviour of
         the Knowledge Fabric: no topology change may alter knowledge
         semantics, discovery semantics, understanding semantics,
         governance semantics, visibility behaviour or trust
         evaluation. A deployment that requires semantic change to
         change topology is outside the ratified model.

       Chorais integration (D-1)
         Lattice integrates with Chorais through agreed fabric
         contracts — an architectural posture (peer fabric, standalone
         capability, contract-mediated consumption, defined degradation
         behaviour), not a transport or protocol selection. The
         degradation discipline is ratified at behaviour grade:
         knowledge unavailability suspends dependent execution with
         recoverable states (restartable, replay preferred over
         permanent failure); it never weakens ratified gates.

       Verified negations
         No node classes ratified (F10-FC5 deferred)
         No topology ratified as doctrine
         No identity provider, transport or protocol named
         No runtime model ratified
```

Grade: **Settled** (CQ-10 answered; neutrality explicit with the
invariant/mechanics split; no technology selection).

### Determination 11 — Successor And Dependency Analysis (CQ-11)

```text
D-11   Successors, dependencies, consumers and obligations.

       Successor consumers (bound, not commissioned)
         DF-B   Node and Mesh Membership Model — consumes the fabric
                identity model (D-4), the capability advertisement
                record (D-8 FF-B) and the continuity invariant (D-2
                R-9); authors membership, leases, node lifecycle and
                the advertisement lifecycle. DF-B may not redefine
                fabric identity, the capability set or the
                advertisement granularity without formal amendment.
         DF-C   Placement Policy Framework — consumes the
                addressability invariant (D-2 R-1), the location
                doctrine (D-4) and the anti-partition invariant
                (F:10.20/F:10.31 consumed); authors hydration, caching,
                replication and placement policy. DF-C may not create
                semantic partitions or artificial ownership boundaries.
         Second implementation-feasibility assessment — consumer:
                assesses distributed implementation readiness against
                the ratified fabric foundations, membership (DF-B) and
                placement (DF-C) together.
         Canonical Contract Register — the FF-A identity constructs and
                the FF-B Capability Advertisement Record enter the
                register per ADR-0140's post-ratification obligation
                (CC-1); the register remains derived and
                non-authoritative.

       Dependencies (what this record consumes)
         The ratified corpus ADR-0115…ADR-0141, unchanged (AB-01)
         The F:10 shared understanding, by reference, with ratification
           by citation only where a determination states it
         The register sources ECOS-F-01…ECOS-F-05

       Outstanding obligations created for the register
         DF-A corpus-identifier assignment (working label DF-A;
           expected promotion ADR-0142)
         Formerly-CAND-0134 lineage recording (the number now
           identifies ratified ADR-0129; no content transfer)
         F9-FC9 resolution recording (resolved here, D-2)
         F10-OQ2/OQ7 routing to DF-B and F10-OQ3/OQ4/OQ5/OQ6 routing
           to DF-C recording, per D-9
         FF-A/FF-B entry in the Canonical Contract Register

       No implicit successor is created. DF-B and DF-C are not
       commissioned by this record. No downstream record may redefine
       fabric identity, capability advertisement, the boundary doctrine
       or the routing dispositions without formal amendment.
```

Grade: **Settled** (CQ-11 answered; successors bound as consumers;
obligations enumerated; no hidden dependencies).

## Consequences

**Benefits.**

- The distributed seam the feasibility assessment flagged as blocking
  multi-node and multi-estate builds now has a ratified foundation:
  fabric identity, responsibility model, boundary doctrine,
  identity-and-location constructs, capability advertisement structure
  and the fabric-level invariants.
- The three ratified successor dependencies are discharged: ADR-0129's
  F9-FC9 (advertisement granularity resolved as whole-MCD), ADR-0134's
  fabric-identity lineage (monitoring O-3), and ADR-0135's identity
  contract (lineage inheritance, never retroactive rewrite).
- The authoritative-knowledge posture under distribution — the Mesh
  Authority Principle and Artefact Independence Principle — is ratified
  as fabric invariants, foreclosing implementer invention of
  distributed ownership models that would contradict the ratified
  stewardship doctrine.
- The capability model is ratified with a closed five-capability set
  and a single advertisement granularity rule, giving ADR-0129's
  partition doctrine a stable driving input.
- Future DF work has a stable foundation: DF-B and DF-C can be
  commissioned against ratified identity, advertisement and invariant
  structures without reinterpretation.

**Costs and trade-offs.**

- Whole-MCD advertisement granularity is deliberately coarse: partial
  participation (e.g. traversal-only discovery nodes) is not expressible
  through advertisement. This preserves ADR-0129's partition semantics
  and the closed capability set, at the cost of deployment flexibility
  that finer granularity would offer. Revisiting requires formal
  amendment of this record and re-examination of ADR-0129's partition
  identity.
- The identity model ratifies what Fabric Id and Node Id denote but
  not how they are issued or registered: identity issuance remains
  deferred (F10-OQ1/F10-FC8). Distributed deployments must establish
  identity provisioning operationally until a registry venue is
  commissioned.
- Splitting the F:10 corpus across DF-A (foundations), DF-B (membership)
  and DF-C (placement) distributes previously-unified shared
  understanding across three future records; until DF-B and DF-C are
  ratified, the distributed layer remains incomplete (membership and
  placement stay blocked in ratified terms) and cross-reference
  discipline between the three records becomes a standing obligation.
- Two new contract families (FF-A, FF-B) enter the Canonical Contract
  Register, with the maintenance and reconciliation obligations that
  entail.

## Risks

```text
R-1  Fragmentation risk — DF-B and DF-C could authorise semantics
     that quietly conflict with the fabric invariants (e.g. placement
     policy that partitions semantics, membership mechanics that bind
     authority to nodes).
     Mitigation: the invariants are ratified here (D-2, D-4); DF-B and
     DF-C are bounded as consumers (D-11) and may not redefine fabric
     identity, the capability set or the invariants without formal
     amendment; the review posture for those candidates should test
     Fabric As Governance / Fabric As Membership leakage explicitly.

R-2  Coarse-granularity regret — whole-MCD advertisement may prove too
     coarse for specialised fleets, tempting partial-participation
     invention at implementation level.
     Mitigation: partial participation is explicitly not ratified
     (D-2); implementations expressing finer deployment granularity
     must do so operationally (deployment posture), never through
     advertisement semantics; the trade-off is recorded in
     Consequences and revisable only by amendment.

R-3  Deferred identity issuance — with no ratified issuance mechanism,
     fabric and node identity provisioning is operational, creating a
     window for implementation-specific identity practices that a
     future registry venue would need to reconcile.
     Mitigation: the deferral is explicit (D-4, F10-OQ1 posture) and
     the semantic contract (what the identifiers denote) is fixed, so
     issuance mechanisms can be ratified later without redefinition of
     meaning.

R-4  Distributed governance integration gap — F10-OQ8 remains deferred,
     so the precise interaction of governance with placement,
     replication, hydration and re-evaluation is unmodelled while the
     fabric substrate advances.
     Mitigation: the boundary doctrine (D-3, D-5) caps the risk — the
     fabric cannot acquire governance authority by default; F10-OQ8's
     future venue requires its own authority act.

R-5  Cross-boundary degradation semantics — the Chorais-integration
     degradation behaviour spans the fabric boundary (knowledge
     unavailability suspending assemblies/stages is Chorais execution
     behaviour driven by Lattice knowledge availability).
     Mitigation: the discipline is ratified at behaviour grade with
     recoverable-state requirements and no silent gate weakening
     (D-1, D-2 R-8); contract-level detail is deferred to the agreed
     fabric contracts, which remain architectural boundaries rather
     than wire specifications (D-10).
```

## Alternatives Rejected

```text
AR-1  Full distributed architecture in DF-A (Option B) — rejected
      against the commission's serial direction: membership and
      placement are separately commissioned concerns (DF-B, DF-C);
      collapsing them here would concentrate ratification risk,
      duplicate the F:10 separation, and leave no foundation-first
      review gate for the highest-risk distributed semantics.

AR-2  Thin transport fabric (Option C) — rejected: leaves ADR-0129's
      advertisement dependency, ADR-0134's identity lineage and
      ADR-0135's estate-naming unresolved, forcing identity semantics
      to be invented per consumer — the competing-source-of-truth
      outcome the contract doctrine prohibits.

AR-3  Fabric as platform specification (Option D) — rejected: violates
      AB-04; ratifies deployment posture as doctrine; contradicts
      F:10.10's topology-agnosticism and F10-FC5's deferral of node
      classes.

AR-4  Partial-participation advertisement granularity — rejected as
      the F9-FC9 resolution: fragments the closed capability set,
      complicates ADR-0129's ratified partition identity (which consumes
      whole-capability participation), and re-opens partition semantics
      outside this record's authority.

AR-5  A fabric registry record class — rejected: identity issuance and
      registration is F10-OQ1/F10-FC8 territory (RegistryHub ownership);
      creating a registry artefact here would pre-empt an unowned venue
      and risk contract-authority duplication with the RegistryHub
      family.

AR-6  Mesh as a distinct fabric class — rejected: the corpus has one
      fabric concept (ADR-0135 Not A New Fabric Class); the mesh is the
      operational coordination context (D-4), and treating meshes as
      separate fabrics would fragment the single-logical-fabric
      doctrine ADR-0129 preserves and multiply per-fabric trust
      surfaces without authority.

AR-7  Ratifying topology classes (peer-to-peer, hub-and-spoke, etc.) as
      doctrine — rejected: topology selection is operational (F:10.10,
      D-10); ratifying topologies would freeze deployment posture as
      architecture and violate implementation neutrality.

AR-8  Ratifying degradation as a new fabric record family — rejected:
      degradation and continuity events record through the ratified
      operational record doctrine (ADR-0136/ADR-0138); a dedicated
      family would duplicate record classification and add no
      architectural capability.
```

## Follow-On Considerations

```text
F-1  F9-FC9 resolution recording — the register shall record F9-FC9 as
     Resolved by this record (D-2): advertisement at whole-MCD
     granularity; partial participations not ratified; ADR-0129's
     whole-capability consumption ratified as the consistent posture.

F-2  Register Reconciliation Act items owed: recording of the DF-A
     working label and its promotion as ADR-0142 (expected);
     recording of the formerly-CAND-0134 lineage (the number now
     identifies ratified ADR-0129; no content transfer implied);
     recording of the D-9 routing dispositions (F10-OQ2/OQ7 → DF-B;
     F10-OQ3/OQ4/OQ5/OQ6 → DF-C; F9-FC10 terminating at DF-C per
     ADR-0129's earlier route; F10-OQ1/F10-OQ8 and F7-FC1/FC4/FC5/FC6
     and F10-FC1…FC11 preserved deferred); recording of FF-A/FF-B in
     the Canonical Contract Register.

F-3  DF-B (Node and Mesh Membership Model) — successor consumer: joins
     this record's identity model (D-4), capability advertisement
     record (D-8 FF-B) and continuity invariant (D-2 R-9) with the
     routed concerns F10-OQ2 and F10-OQ7. DF-B is NOT commissioned by
     this record; commissioning requires its own authority act.

F-4  DF-C (Placement Policy Framework) — successor consumer: joins the
     addressability invariant (D-2 R-1), the location doctrine (D-4)
     and the anti-partition invariant with the routed concerns
     F10-OQ3/OQ4/OQ5/OQ6 and the terminating route F9-FC10. DF-C is
     NOT commissioned by this record.

F-5  Standing open items — F10-OQ1, F10-OQ8, F7-FC1, F7-FC4, F7-FC5,
     F7-FC6, F10-FC1 through F10-FC11 (as dispositioned in D-9),
     F11-OQ2, F12-OQ1, F12-OQ4, DA-FC1, CAND-0144-NQ1, F6-OQ1, F4-OQ4,
     F4-FC4, F5-FC8 and the F7-OQ1 precedence remainder stand exactly
     where their owning records leave them (S-7 pattern). This record
     creates no new open question and closes none of the above except
     F9-FC9 under the ownership ADR-0129 granted.

F-6  Canonical Contract Register — FF-A (identity constructs) and FF-B
     (Capability Advertisement Record) enter the register per
     ADR-0140's post-ratification obligation; contracts derive
     mechanically from this record's responsibility structures; the
     register remains derived and non-authoritative beyond its source
     records.

F-7  Agreed fabric contracts — the Chorais-integration posture (D-1)
     names agreed fabric contracts as the integration boundary; their
     detailed articulation (what a contract must state, how degradation
     behaviour is specified across the boundary) is deferred to the
     platform/integration phase and is not authored here. This record
     creates no contract-artefact class for them (AB-04).

F-8  Second implementation-feasibility assessment — consumer (D-11):
     assesses distributed readiness against this record together with
     DF-B and DF-C outcomes before any distributed implementation
     programme is commissioned.
```

## Anti-Pattern Evaluation

The commissioned anti-pattern set, evaluated explicitly:

```text
Fabric As Governance            NOT PRESENT — the fabric exercises no
                                authority class and no instrument (D-3,
                                D-5); governance executes over the
                                fabric, never by it

Fabric As Trust                 NOT PRESENT — the fabric holds no
                                Trust Posture Record, determines no
                                posture, and never gates capability on
                                trust (D-6); ADR-0134 consumed unchanged

Fabric As Visibility            NOT PRESENT — the fabric never widens,
                                narrows, filters or defines visibility;
                                ADR-0133 evaluation-at-access consumed
                                unchanged (D-3)

Fabric As Storage               NOT PRESENT — storage engines and
                                storage strategy are unratified (AB-04);
                                the fabric guarantees addressability, not
                                storage design (D-2 R-1); placement is
                                DF-C's

Fabric As Runtime               NOT PRESENT — no runtime model, node
                                classes or deployment topology ratified
                                (D-10); F10-FC5 remains deferred

Fabric As Network Selection     NOT PRESENT — transport, network and
                                protocol neutrality preserved without
                                exception (D-10, AB-04)

Contract Authority Duplication  NOT PRESENT — ADR-0140 remains the sole
                                contract authority; exactly one new
                                record class (FF-B) is granted under
                                Inventory Closed By Derivation; FF-A
                                grants identifier semantics only (D-8)

Membership Prematurely Closed   NOT PRESENT — no membership doctrine is
                                authored (AB-03); F10-OQ2/F10-OQ7 route
                                to DF-B; node lifecycle, leases and
                                advertisement lifecycle are explicitly
                                DF-B's (D-4, D-8)

Placement Prematurely Closed    NOT PRESENT — no placement doctrine is
                                authored (AB-03); F10-OQ3…OQ6 route to
                                DF-C; locality and acquisition policy
                                are explicitly DF-C's (D-2 N-2, D-4)

Silent Concern Closure          NOT PRESENT — one resolution (F9-FC9)
                                under ownership ADR-0129 granted; six
                                explicit routes with justification;
                                seventeen deferrals preserved; no open
                                question closed beyond that grant
                                (D-9, F-5)
```

Special review emphasis (commission-directed): Fabric As Governance and
Fabric As Trust are addressed structurally by D-3/D-5/D-6; Fabric As
Knowledge by the authoritative-knowledge invariants (D-2 — stewardship
passes to the fabric while semantics and authority remain corpus
doctrine); Fabric As Runtime and Fabric As Network by D-10's
invariant/mechanics split; Fabric As Membership by D-4's explicit
non-doctrine guarantees and D-9's routing.
