DF-C
Placement Policy Framework

Status: Ratified
 Date: 2026-11-13
 Category: Knowledge Fabric Architecture — Placement Policy Framework
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0122 (Engram Model); ADR-0123 (Understanding Model); ADR-0124 (Governance Stewardship Model); ADR-0126 (Discovery Model); ADR-0129 (Distributed Discovery Model); ADR-0130 (Federated Discovery Exchange Model); ADR-0132 (Mesh Re-Evaluation and Contradiction Model); ADR-0133 (Visibility Model); ADR-0134 (Federation Trust and Governance Alignment Model); ADR-0135 (Bridge Lattice Pattern); ADR-0136 (Knowledge Lifecycle and Storage Tiering); ADR-0137 (Preservation, Snapshot, Backup and Recovery); ADR-0138 (Operational Governance and Knowledge Health); ADR-0140 (Canonical Lattice Object Schema); ADR-0141 (Governance Framework Implementation Form); ADR-0142 (Distributed Fabric Foundations); ADR-0143 (Node And Mesh Membership Model)
 Blocks: None (the second implementation-feasibility assessment and the Register Reconciliation Act the Architecture Completion Phase owes consume this record as downstream consumers; no successor candidate is commissioned herein)
 Source Candidate: .fugue/work/adr-candidates/DF-C-placement-policy-framework.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-13)
 Numbering: Promoted as ADR-0144; DF-C is the working label recorded by the register's Recommissioned Concern entry (formerly registered as CAND-0136; no content transfer — see Numbering Note)
**Provenance:**
  Origin: authority-act (ECOS-F — ECOS-ecosystem-expansion)
  Source Refs:
    - ECOS-F Architecture Authority Commission Act — Stage 6 Commission, DF-C Placement Policy Framework (ECOS-F Architecture Authority, 2026-11-13) — the authorising commission for this authoring under the Post-ADR-0138 Architecture Completion Phase following Stage 1 (ADR-0139), Stage 2 (ADR-0140), Stage 3 (ADR-0141), Stage 4 (ADR-0142) and Stage 5 (ADR-0143); commissions the placement policy framework with working label DF-C and expected promotion ADR-0144; directs commission questions CQ-01…CQ-11 (placement responsibilities; placement inputs; locality doctrine; re-evaluation placement resolving F10-OQ3 with special scrutiny; knowledge locality optimisation resolving F10-OQ4; policy framework representation resolving F10-OQ5; understanding locality resolving F10-OQ6; traversal budgeting resolving F9-FC10; placement and composition; implementation neutrality; successors and routing with explicit treatment of F10-FC2, F10-FC3 and F10-FC4); authority boundaries AB-01…AB-06 (no redefinition of ADR-0124/ADR-0140/ADR-0141/ADR-0142/ADR-0143 or any ratified authority; no governance/trust/membership/contract/knowledge authority created; no membership standing, identity issuance, lifecycle semantics, discovery semantics or trust semantics authored — already ratified; no databases/queues/schedulers/protocols/networks/cloud providers/programming languages/deployment technologies selected; Placement ≠ Authority, Placement ≠ Trust, Placement ≠ Membership, Placement ≠ Visibility, Placement ≠ Governance preserved without exception; no new venues, ownership reassignment or silent concern closure without explicit authority); the special authoring scrutiny set Placement As Authority, Placement As Trust, Placement As Membership, Placement As Governance, Locality As Visibility, Policy As Authority, Traversal As Governance; and the anti-pattern set including Contract Authority Duplication, Silent Concern Closure and Premature Closure Of F10-FC2/FC3/FC4; serial commissioning — one ADR flow at a time; Register Reconciliation and Implementation Readiness Assessment expressly not commissioned
    - ECOS-F Architecture Authority Directive — Post-ADR-0138 Architecture Completion Phase (2026-11-12) — places the distributed fabric track in the priority architecture set; ADR-0142 deliberately established identity, advertisement and foundation before membership, and ADR-0143 deliberately established standing, participation, availability and lifecycle before placement, preserving the layering this record consumes
    - Register Reconciliation Act 2026-01 (ECOS-F Architecture Authority) — reconciliation act; serial single-candidate commissioning; DF-C recorded as a Recommissioned Concern — formerly registered as CAND-0136 under the Group DF title, that candidate number now identifying the Discovery-family CAND-0136 Discovery Analytics Model, with no content transfer implied; attached F10-OQ items returned to Unassigned status with no automatic ownership transfer; ownership of F10-OQ3, F10-OQ4, F10-OQ5 and F10-OQ6 subsequently routed to DF-C by ADR-0142 Determination 9; the hydration/caching/replication/placement merge recommendation (ECOS-F-02 §2.1) travels with this candidate
    - `docs/adr/ADR-0142-distributed-fabric-foundations.md` (ratified — Stage 4; the primary consumed record and the foundation this record composes onto: D-1 the One Logical Knowledge Fabric / Many Physical Nodes model; D-2 the responsibility model — R-1 global addressability regardless of placement, R-4 the coordination-decision doctrine "Coordination decisions (hydration, replication, placement, recovery) are policy concerns owned by DF-C executed under ADR-0124 governance; the fabric provides reachability and addressability, never the decision", R-8 graceful degradation with the degrade-or-suspend discipline, R-9 logical continuity; the closed five-capability set (Knowledge Stewardship, Synaptic, Discovery, Understanding, Mesh Re-Evaluation); D-3 the boundary doctrine "Fabric routes. Fabric does not decide."; D-4 the identity model with Location as operational locator that "NEVER define[s] ownership, authority, trust, visibility, governance jurisdiction or knowledge meaning"; D-8 the contract doctrine — FF-A identity constructs and FF-B Capability Advertisement Record, with locality and cache material recorded as operational material and "placement policy is DF-C's and no locality record class is created here"; D-9 the routing ledger routing F10-OQ3 (re-evaluation placement), F10-OQ4 (knowledge locality optimisation), F10-OQ5 (policy framework representation), F10-OQ6 (understanding locality) and confirming F9-FC10's terminating route to the placement-policy ADR; D-10 implementation neutrality with the invariant/mechanics split; D-11 DF-C bounded as successor consumer — consumes the addressability invariant, the location doctrine and the anti-partition invariant, authors hydration, caching, replication and placement policy, "may not create semantic partitions or artificial ownership boundaries"; AD-04 the ratified layering; AD-05 DF-C as successor consumer only, neither commissioned nor implied by ADR-0142)
    - `docs/adr/ADR-0143-node-and-mesh-membership-model.md` (ratified — Stage 5; the primary consumed record: D-2 the mesh-owned responsibility principle — "replication, hydration, recovery, caching and re-evaluation responsibilities are fabric-managed and may move between nodes through the lifecycle; nodes perform responsibilities on behalf of the mesh. This record ratifies the belonging and the movement principle; the assignment and reassignment policy — which node carries which responsibility, when and why — is placement policy and remains DF-C's"; the participation and availability model supplying the second half of ADR-0129's partition-driving conjunction; planned-withdrawal transfer targets and sequencing recorded as operational and DF-C-consumed; D-5 sleep doctrine with Sleeping reducing replication and pausing re-evaluation — "reduction and resumption policies are DF-C's and operational"; the pause-is-not-cancel discipline; AB-05 "Membership never assigns, locates, hydrates, caches or replicates"; D-11 the placement boundary enumerating every placement-flavoured touchpoint as DF-C's and constraining DF-C — "may not redefine membership standing, the state set, the discovery model or the admission trigger without formal amendment"; the discovery model as a closed four-mode set with "discovery confers nothing" and operational mode selection)
    - `docs/adr/ADR-0129-distributed-discovery-model.md` (ratified — Discovery Partition = Node-Local Execution Scope Of One Logical Discovery Concern; partition identity = (Discovery Operation, Contributing Node Capability Participation); partitions are dynamic, following capability advertisement AND availability; D-4 one logical candidate set with monotonic narrowing; D-8 failure semantics degrade-or-suspend — "provenance-complete subset completion or suspension, never silent visibility widening or filter weakening"; absence is safe — unavailability is recorded as unavailability, never laundered into denial or grant; D-10 F9-FC10 routed — "Cross-node traversal budgeting — hop, cost and termination policy for traversal crossing node boundaries remains undefined; ADR-0126's scope semantics remain the architectural bound and are unchanged. Owner: the placement-policy ADR of the distributed fabric cluster (register CAND-0136), whose operational policy framework is the natural home for budget policy")
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; the canonical pipeline; monotonic narrowing; fail-closed; scopes are organisational and never mandatory boundaries — the architectural bound F9-FC10's resolution must preserve unchanged)
    - `docs/adr/ADR-0132-mesh-re-evaluation-and-contradiction-model.md` (ratified — the re-evaluation architectural floor: "Re-evaluation is mesh-local in authority and decision; contradiction knowledge crosses boundaries only as knowledge, through ratified exchange semantics"; where deployment distributes re-evaluation work across contributing nodes it does so through ADR-0129 partitioning — no parallel distributed-execution model (D-12); "The deployment model itself is Deferred unowned (F10-OQ3)"; the closed trigger set (Import, Node Reconnection, Explicit Submission, Governance Initiation, Understanding Events) and closed negative trigger set; the five-outcome taxonomy; re-evaluation ≠ Governance/Discovery/Understanding/Analytics/Ranking; MC-FC2 — re-evaluation trigger and review-scheduling policy internals deferred with recorded owner: operational governance policy under ADR-0124 instruments, mechanics with the operational track (CAND-0144 durability and workload envelope; CAND-0145 operational governance where AI-assisted); this ADR ratifies the trigger set and pass set only)
    - `docs/adr/ADR-0136-knowledge-lifecycle-and-storage-tiering.md` (ratified — the three-grade record classification (contract-grade / retained-operational / ephemeral-derived) with governance records defaulting to contract grade and no governance record ever ephemeral; the D-4 policy-state discipline — state changes recorded as new recorded acts, never silent replacement; storage never decides, never promotes, never expires governance records; D-10 the integrity floor — valid optimisations are "cache management, hydration reduction, replication rebalancing, compression, compaction and tier migration — all valid, all operational, all doctrine-neutral"; the invalid set — removing provenance, contradictions, relationships or governance history — "prohibited without exception"; "an optimisation that changes an evaluation outcome, a governance state or a participation right is not an optimisation"; discovery state (hydration state, traversal/session state) classified ephemeral/derived-regenerable)
    - `docs/adr/ADR-0138-operational-governance-and-knowledge-health.md` (ratified — health as derived observation over ratified record surfaces, decision support never decisions, Not A Governance Outcome; the four operation classes (Knowledge, Preservation, Fabric, Destructive) with exactly-one classification by most consequential effect — placement actions classify as Fabric operations; the metrics prohibited-use set — health observations never a ranking, visibility, trust, discovery, governance-decision, lifecycle-signal or acceptance-act input; the rehydration posture as a health signal derived from recorded lifecycle surfaces)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — governance as the Authority Fabric; six authority classes exercised through four governing instruments; authority role-based with identity-based attribution; the admissibility/acceptance split; one logical governance surface, many physical locations; "Governance determines what may occur. Services determine how it occurs.")
    - `docs/adr/ADR-0141-governance-framework-implementation-form.md` (ratified — governance implementation form; Governance Acts = Recorded Exercises Of Ratified Authority; Records carry state. Records never confer authority; the S-2 governance distribution posture consumed read-only — fabric identity, membership and placement doctrine determine how one logical governance surface distributes)
    - `docs/adr/ADR-0133-visibility-model.md` (ratified — visibility as the governed determination of what may be seen; evaluated at every access under current governance state; requester-relative; never cached past an event; fail-closed; not trust, not an authority, not a permission mechanism)
    - `docs/adr/ADR-0137-preservation-snapshot-backup-and-recovery.md` (ratified — recorded state = authoritative state; the never-recomputes doctrine; recovery restores recorded state and never re-evaluates it — consumed unchanged wherever recovery placement is governed here)
    - `docs/adr/ADR-0130-federated-discovery-exchange-model.md` (ratified — XB-1…XB-6 boundary composition rules consumed unchanged; per-fabric trust with No Trust Transfer, No Acceptance Transfer, No Authority Federation; exchange modes unratified — F11-OQ2 preserved unchanged)
    - `docs/adr/ADR-0134-federation-trust-and-governance-alignment-model.md` (ratified — trust as a governed, per-fabric posture of capability confidence between fabrics, recorded in agreement-anchored Trust Posture Records; Not Transitive; evaluation at use under the current record state, event-bound, never cached past an event, per-fabric, fail-closed; Not Derived From Observation Alone — observations are never trust evidence of their own motion; the closed trust-event and evidence classes)
    - `docs/adr/ADR-0135-bridge-lattice-pattern.md` (ratified — the bridge as a deployment pattern over the ratified exchange doctrine, an instance of the one ratified fabric concept, never a new fabric class; bridge estates carry Fabric Ids; membership never implies exchange rights (F:11.23); the bridge is Not A Topology Construct)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; the engram as the understood-knowledge record class)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — Understanding Event = Execution Construct; discovery never produces engrams; the Understanding semantics consumed unchanged wherever understanding locality is governed here)
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — the seven stewardship services with the Governance Framework owning Trust, RBAC, Classification, Retention Policies, Exchange Policies, Federation Policies and Governance Decisions; placement is not among the governance-owned concerns; "Governance determines what may occur. Services determine how it occurs.")
    - `docs/adr/ADR-0140-canonical-lattice-object-schema.md` (ratified — Stage 2; the sole contract authority; the contract-grade discipline; Inventory Closed By Derivation; post-ratification register obligations)
    - `docs/adr/ADR-0139-relationship-storage-representation-and-aggregates.md` (ratified — Stage 1 of the Architecture Completion Phase; Determination 10's successor-contract pattern; the aggregate-stewardship discipline of authoring form without redefining ratified semantics)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (F:10 — the source shared understanding for this record's registered scope: §F:10.5 and the placement-neutrality material; §9/F:10.11 Replication Sets — min/preferred/max replica counts per artefact class, below-threshold scheduling of additional replication, "Replication Sets are internal fabric constructs… not public Knowledge Fabric artefacts"; §10/F:10.12 Fabric Locality — global visibility and global replication separate, addressability regardless of location, local caches, "Replication policies optimise availability and performance without defining ownership or authority"; §12/F:10.14 Service Placement — services distribute independently from artefact placement, Understanding preferentially executes close to relevant Knowledge Artefacts where practical, Discovery may be distributed with multiple simultaneous instances, Synaptic distributed with no central requirement, Mesh Re-Evaluation high-priority, placement optimises performance/latency/availability/scale "without altering Knowledge Fabric semantics"; §13/F:10.15 Hydration — the Empty Node Principle (participation requires accessibility, not possession), hydration sources, hydration as responsibility-driven optimisation never defining authority/ownership/knowledge boundaries, hydration ≠ replication (usefulness vs survivability), hydration ≠ caching (intentional vs emergent), cache promotion may influence but "caching does not determine replication. Placement policies remain authoritative", the bootstrap sequence join → advertisement → hydration → replication assignment → operational; §14/F:10.16 Placement Policies — policy-driven evidence-informed placement, placement must not alter meaning/authority/visibility/relationships/understanding, the seven policy categories (Resource, Locality, Capability, Usage, Resilience, Governance, Cost), the placement actions (Hydrate, Cache Promotion/Eviction, Replication, Replication Reduction, Migration, Recovery Placement, Service Co-Location), placement neutrality forbidding artificial fabric hierarchy and exclusive ownership boundaries, service placement and knowledge placement related but independent, dynamic rebalancing, static placement as implementation choice; §16/F:10.18 Decision-Making Rules — the decision hierarchy Governance ↓ Policies ↓ Evidence ↓ Operational Decision ("Policies are authoritative. Evidence informs policy execution"), the decision categories (Hydration/Replication/Cache/Placement/Recovery), the policy override priority order Governance ↓ Resilience ↓ Capability ↓ Locality ↓ Usage ↓ Cost ("Knowledge integrity, governance and survivability take precedence over optimisation"), the Fabric Optimisation Principle "Operational optimisation is encouraged. Semantic optimisation is prohibited" with the valid/invalid optimisation lists)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (register state — the DF-C row: Recommissioned Concern per Register Reconciliation Act 2026-01 Determinations 2–3, formerly CAND-0136 under the Group DF title with that number now identifying the Discovery-family CAND-0136 Discovery Analytics Model, no content transfer implied; F10-OQ4 and F10-OQ5 returned to Unassigned and subsequently routed to DF-C by ADR-0142 D-9; Source `distributed-fabric-model.md` §F:10.5, §9, §13, §14, §16; the Decision Summary digest — hydration, caching and replication as independent but cooperating concerns each independent of knowledge authority; hydration intentional acquisition improving usefulness, caching emergent acquisition improving performance creating neither ownership nor authority, replication availability/recovery improving survivability through internal Replication Sets with min/preferred/max counts per artefact class; knowledge placement policy-driven and evidence-informed through declarative Placement Policies in seven categories evaluated against mesh evidence; policies authoritative, evidence informs execution; placement neutral — no artificial ownership boundaries or semantic partitions; operational optimisation encouraged, semantic optimisation prohibited; continuous rebalancing of knowledge and service placement; Confidence: settled model, priority ordering Provisional (candidate), policy representation Open (F10-OQ5); Implementation Impact — three distinct acquisition mechanisms with distinct triggers, internal replication-set manager, declarative policy framework with telemetry/evidence pipeline, invariant checks rejecting semantic-partition placement, continuous placement-evaluation loop in the mesh control plane)
    - ECOS-F Lattice Implementation Feasibility Report (post-ADR-0138, 2026-11-12) — implementation-readiness assessment; grades the Distributed Fabric layer (DF-A/B/C) as the ratified-doctrine gap blocking multi-node and multi-estate builds in ratified terms; names the declarative policy framework, the continuous placement-evaluation loop and the acquisition-machinery seams as DF-C implementation impact; risk R-3 — the reserved seams are cheap to reserve now and costly to retrofit
  Disposition Authority: (external — recorded at disposition)

The listed references constitute the evidence basis.

Numbering Note: DF-C is the working label recorded by the register's
Recommissioned Concern entry for the Placement Policy Framework scope,
formerly registered as CAND-0136 under the Group DF title — a number
the register now maps to the Discovery-family CAND-0136 Discovery
Analytics Model, with no content transfer between the two concerns and
none implied here. (Unlike the DF-B case, no ratified record holds the
displaced number; the Discovery Analytics Model remains an
uncommissioned Discovery-family candidate.) This record is promoted
as ADR-0144, the next free corpus identifier, with the register
assignment to be recorded at the Register Reconciliation Act the
Architecture Completion Phase owes.

# DF-C — Placement Policy Framework

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-13 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED;
Promotion Status: AUTHORISED as ADR-0144; Effective Date: 2026-11-13).
Promoted from
`.fugue/work/adr-candidates/DF-C-placement-policy-framework.md`
per the promotion authorisation, with the quality review's four minor
findings (MN-1 health-observation enumeration; MN-2 seven-category
completeness argument; MN-3 precedence-tail rationale; MN-4
budget-ownership route citation) incorporated at promotion by applying
each finding's recorded improvement path — editorial, non-architectural
changes touching no determination's substance, per the ADR-0138 F-1
editorial precedent. Authored 2026-11-13 under the ECOS-F Stage 6
Commission (DF-C — Placement Policy Framework), the authorising
authority act for this authoring under the Post-ADR-0138 Architecture
Completion Phase and the serial commissioning process established by
Register Reconciliation Act 2026-01. The commission follows Stage 5's
ratification of ADR-0143 Node And Mesh Membership Model, which
established membership standing, participation, availability, the
lifecycle state set, discovery semantics and mesh admission, and
deliberately deferred the assignment and reassignment policy, the
transfer-target and sequencing policy, and the replication-reduction
and resumption policies to this record — exactly as Stage 4's
ADR-0142 had deferred hydration, caching, replication and placement
policy coordination before it. The enhanced placement-architecture
quality review recorded 56/60 (Strong ADR), DR-01 PASS, no Critical
findings, no Major findings, all four mandatory deep reviews passed
(D-2 placement inputs, D-4 re-evaluation placement, D-6 policy
framework representation, D-8 traversal budgeting) and all five routed
concerns (F10-OQ3, F10-OQ4, F10-OQ5, F10-OQ6, F9-FC10) found genuinely
resolved under existing ownership; the readiness determination found
RD-01…RD-11 satisfied with Promotion Risk LOW and recommended Proceed
To Authority Disposition.

**Numbering lineage.** DF-C is a working label, not a candidate number.
The Placement Policy Framework concern was formerly registered as
CAND-0136 under the Group DF title; Register Reconciliation Act 2026-01
(Determinations 1–3) displaced that entry when CAND-0136 was re-titled
to the Discovery-layer Discovery Analytics Model, which remains an
uncommissioned Discovery-family candidate. No content was transferred
between the two concerns and none is implied here. This record was
authored against promotion as ADR-0144, the next free corpus
identifier, and is promoted as such, with the register assignment to
be recorded at the Register Reconciliation Act the Architecture
Completion Phase owes (see the Numbering Note).

**Source-grade note.** The registered source for this scope is F:10
§F:10.5, §9, §13, §14 and §16 (`distributed-fabric-model.md` F:10.5,
F:10.11–F:10.12, F:10.15–F:10.21, F:10.28–F:10.32), which is
unratified shared understanding. This record consumes F:10 by reference
and ratifies specific findings by citation only, at the grade each
determination states. Where a finding is ratified here, the
ratification rests on this record's own decision and the commissioned
evidence chain — never on the shared-understanding document's
authority. Where a finding is not ratified, it stands where F:10 and
the reconciliation act leave it.

**Boundary posture.** This record consumes ADR-0115 through ADR-0143
unchanged; it answers commission questions CQ-01…CQ-11 within authority
boundaries AB-01…AB-06; it authors no membership standing, identity
issuance, lifecycle semantics, discovery semantics or trust semantics,
all of which are ratified (AB-03); it selects no database, queue,
scheduler, network, protocol, cloud provider, programming language or
deployment technology (AB-04); it creates no governance, trust,
membership, contract or knowledge authority (AB-02); and the boundaries
Placement ≠ Authority, Placement ≠ Trust, Placement ≠ Membership,
Placement ≠ Visibility and Placement ≠ Governance are preserved
structurally throughout (AB-05).

## Context

The ratified corpus now spans twenty-nine records, ADR-0115 through
ADR-0143. Stage 4 ratified the distributed fabric foundations and
Stage 5 ratified the node and mesh membership model. Between them, the
corpus now holds every prerequisite placement depends on: fabric and
node identity, the capability advertisement substrate, membership
standing, participation, availability, the lifecycle state set,
discovery semantics, the mesh-admission trigger and the mesh-owned
responsibility principle.

Both foundation records deliberately deferred placement. ADR-0142
ratified that "Coordination decisions (hydration, replication,
placement, recovery) are policy concerns owned by DF-C executed under
ADR-0124 governance; the fabric provides reachability and
addressability, never the decision" (R-4), named placement policy as
DF-C's (N-2), pre-recorded that no locality record class is created at
the foundation layer (D-8), and routed four open questions plus one
terminating route to this record (D-9):

```text
Routed to DF-C by ADR-0142 D-9 (verbatim labels)

  F10-OQ3  Re-evaluation placement (deployment model for the
           Mesh Re-Evaluation capability) — justification:
           service placement and its policy is placement-policy
           scope (F:10 §12/§14 are DF-C-adjacent; the capability
           itself is ratified at ADR-0142, its optimal deployment
           is a placement question)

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
```

ADR-0143 then ratified the membership doctrine placement composes
with — and explicitly bounded its own deferrals as placement
territory: the assignment and reassignment policy for mesh-owned
responsibilities (D-2), the planned-withdrawal transfer targets and
sequencing policy (operational and DF-C-consumed), and the
replication-reduction and resumption policies that sleep modifies
(D-5). Its Determination 11 binds this record as successor consumer:
DF-C consumes the mesh-owned responsibility principle, the
participation and availability model and the node-loss redistribution
posture, and "may not redefine membership standing, the state set, the
discovery model or the admission trigger without formal amendment."

Three deferred dependencies now terminate here:

- ADR-0132's re-evaluation deployment model. The architectural floor
  is ratified — re-evaluation is mesh-local in authority and decision,
  distributes only through ADR-0129 partitioning and ADR-0130 exchange
  boundaries, no parallel distributed-execution model — but the
  deployment model itself was recorded "Deferred unowned (F10-OQ3)"
  and is routed here.
- ADR-0129's F9-FC10 route. Cross-node traversal budgeting — hop, cost
  and termination policy for traversal crossing node boundaries — was
  deferred with "ADR-0126's scope semantics remain the architectural
  bound and are unchanged" and the operational policy framework named
  as the natural home. That home is this record.
- ADR-0142's coordination-decision doctrine (R-4). The fabric-side
  commitments are ratified; the policy side that actually decides
  hydration, replication, placement and recovery coordination does not
  yet exist in ratified terms.

The implementation-feasibility assessment grades the placement seam as
the remaining part of the distributed-doctrine gap: the declarative
policy framework with its telemetry and evidence pipeline, the three
distinct acquisition mechanisms, the internal replication-set manager
and the continuous placement-evaluation loop are named implementation
impacts awaiting ratified semantics. Risk R-3 applies: the seams are
cheap to reserve now and costly to retrofit.

With this record, the distributed-fabric doctrine sequence of the
Architecture Completion Phase — DF-A foundations, DF-B membership,
DF-C placement — reaches its third and final commissioned stage. The
Register Reconciliation Act and the second implementation-feasibility
assessment remain deferred and are not commissioned by the Stage 6
act; this record authors placement only.

## Problem Statement

Multiple ratified records and routed concerns depend on placement
semantics no ratified record defines:

1. **The assignment policy is consumed but unratified.** ADR-0143
   ratified that responsibilities belong to the mesh and move between
   nodes — and explicitly withheld the policy of which node carries
   which responsibility, when and why, naming it DF-C's. ADR-0142's
   R-4 named the same coordination-decision space as this record's.
   Until the policy exists, the movement principle ratified at
   ADR-0143 has no ratified way to decide where a responsibility
   actually executes.

2. **Five routed concerns terminate here unresolved.** F10-OQ3
   (re-evaluation placement), F10-OQ4 (knowledge locality
   optimisation), F10-OQ5 (policy framework representation) and
   F10-OQ6 (understanding locality) were routed by ADR-0142 D-9;
   F9-FC10 (cross-node traversal budgeting) was routed by ADR-0129
   D-10 with the route terminating at DF-C. None is resolved by any
   ratified record. Each is precisely the kind of seam where
   unowned invention leaks doctrine.

3. **The acquisition trio is unratified as doctrine.** Hydration,
   caching and replication are named across the corpus — ADR-0136's
   integrity floor regulates them as optimisations, ADR-0143's sleep
   doctrine modifies them, ADR-0138's health posture observes them —
   but no ratified record defines their distinct purposes, their
   transition conditions, or their relationship to one another (that
   caching influences but never determines replication, that hydration
   is usefulness while replication is survivability).

4. **The re-evaluation deployment model is deferred here.** ADR-0132
   ratified the trigger set, the outcome taxonomy and the
   architectural floor, and recorded the deployment model as deferred
   unowned. The Mesh Re-Evaluation capability is ratified as one of
   the five fabric capabilities; where and how its work executes
   across nodes is not.

5. **Traversal budgeting has no home doctrine.** ADR-0129 routed
   F9-FC10 here, recording that hop, cost and termination policy for
   cross-node traversal remains undefined, bounded only by ADR-0126's
   unchanged scope semantics. Without a ratified budget doctrine,
   implementations will invent traversal limits — and the
   highest-risk invention is a budget that silently truncates
   candidate sets and presents incomplete results as complete.

6. **Policy representation is open (F10-OQ5).** Every foundation
   record consumes "placement policy" as a phrase — R-4, the
   advertisement lifecycle, the sleep reduction and resumption
   policies, the transfer sequencing — but nothing ratifies what a
   placement policy *is*: what it consumes, what it produces, how it
   relates to governance and to evidence, and how its own state
   changes are recorded.

7. **Understanding locality is deferred here.** Understanding's
   semantics are ratified (ADR-0122/ADR-0123); the placement
   trade-offs among knowledge movement, service movement and engram
   generation are not. F:10 describes the posture; no ratified record
   holds it.

Left unresolved, each implementer of a multi-node deployment must
invent the assignment policy, the acquisition transitions, the
re-evaluation deployment, the traversal budgets and the policy
framework itself — precisely the seams where invention most plausibly
leaks the boundaries the commission protects: placement that decides
governance questions is a governance authority; locality that sorts
knowledge into ownership domains is a semantic partition; a placement
policy that consumes trust or visibility becomes a trust or visibility
proxy; a budget that silently truncates discovery violates the
fail-closed discipline; a policy engine that outranks governance
inverts the ratified decision hierarchy.

## Decision Drivers

```text
DD-1    Routed concerns terminate here — F10-OQ3, F10-OQ4, F10-OQ5
        and F10-OQ6 by ADR-0142 D-9; F9-FC10 by ADR-0129 D-10 with
        the route terminating at DF-C. This record is the recorded
        venue; the resolutions discharge routes already granted, no
        new ownership is created

DD-2    The foundation is complete — ADR-0142 ratified the
        addressability invariant, the location doctrine and the
        anti-partition invariant; ADR-0143 ratified membership
        standing, participation, availability and the mesh-owned
        responsibility principle. Prior to ADR-0143, DF-C would have
        needed to invent availability, participation and membership;
        that condition no longer exists

DD-3    Placement is policy, never a fabric decision — "Fabric routes.
        Fabric does not decide." (ADR-0142 D-3); R-4 makes
        coordination decisions policy concerns owned by DF-C and
        executed under ADR-0124 governance; the fabric provides
        reachability and addressability, never the decision

DD-4    Responsibilities are mesh-owned and move — ADR-0143 D-2
        ratifies the belonging and the movement principle; nodes
        perform responsibilities on behalf of the mesh; the
        assignment and reassignment policy is explicitly this
        record's

DD-5    Evidence-informed, governance-restricted — F:10.16's decision
        hierarchy (Governance ↓ Policies ↓ Evidence ↓ Operational
        Decision) describes placement as policy-driven and
        evidence-informed; ADR-0124's instruments bound the policy
        space; "Governance determines what may occur. Services
        determine how it occurs."

DD-6    Optimisation integrity — ADR-0136's D-10 integrity floor is
        structural: placement may govern only the doctrine-neutral
        optimisations and never anything that changes an evaluation
        outcome, a governance state or a participation right; F:10's
        Fabric Optimisation Principle — operational optimisation
        encouraged, semantic optimisation prohibited — composes with
        that floor

DD-7    Authority boundaries — Placement ≠ Authority, Placement ≠
        Trust, Placement ≠ Membership, Placement ≠ Visibility,
        Placement ≠ Governance preserved without exception (AB-05);
        placement creates no governance, trust, membership, contract
        or knowledge authority (AB-02)

DD-8    Contract discipline — ADR-0140 is the sole contract authority;
        ADR-0142 D-8 pre-recorded that no locality record class is
        created at the foundation layer; any record classification
        here follows ADR-0136's grades and Inventory Closed By
        Derivation (CQ-09)

DD-9    Implementation neutrality — protocol, transport, platform,
        runtime, scheduler and deployment-technology neutrality while
        remaining architecturally meaningful (CQ-10); the
        invariant/mechanics split ratified at ADR-0142 D-10 is
        consumed and extended to placement mechanics

DD-10   Routing without closure — five resolutions under existing
        ownership, zero new routes, F10-FC2, F10-FC3 and F10-FC4
        explicitly preserved deferred by name; no silent closure, no
        venue creation, no ownership reassignment (AB-06)
```

## Options Considered

Five architectural postures for what "Placement Policy Framework"
should ratify were considered.

```text
Option A — Policy-Governed Placement With A Closed Policy Framework

  Ratify placement as policy-governed, evidence-informed operational
  doctrine: a closed seven-category policy model with a ratified
  decision hierarchy (governance restricts, policies decide, evidence
  informs, operations execute) and a ratified policy precedence order;
  ratify the three acquisition concerns (hydration, caching,
  replication) as distinct purposes with policy-owned transition
  conditions; ratify the re-evaluation deployment model and the
  understanding-locality doctrine at behaviour grade; ratify traversal
  budgets as placement-policy constructs under the degrade-or-suspend
  discipline; classify all placement policy records as
  retained-operational under ADR-0136's grades, granting no new
  contract class; preserve F10-FC2, F10-FC3 and F10-FC4 deferred by
  name.

  Satisfies: DD-1…DD-10. Discharges every routed concern (F10-OQ3,
  F10-OQ4, F10-OQ5, F10-OQ6, F9-FC10) and every deferred dependency
  (the assignment policy, the transfer sequencing, the sleep reduction
  and resumption policies) without authoring deferred doctrine or
  pre-empting preserved concerns. Smallest ratification surface
  consistent with the commission.

Option B — Doctrine-Fixed Placement

  Ratify placement as fixed doctrine: a single ratified assignment
  architecture (for example, one mandated locality rule or one
  mandated replication geometry) that all deployments implement.

  Rejected as the commissioned posture: it selects implementation
  (AB-04) and freezes operational evolution into architecture. F:10's
  placement model is explicitly policy-driven and evidence-informed —
  deployments differ in resources, scale and constraints, and static
  placement is an implementation choice, never doctrine. A fixed
  placement doctrine would also make the ratified layering brittle:
  every future operational insight would require a corpus amendment
  rather than a policy change.

Option C — Contract-Grade Placement Policy Records

  Grant a new contract class (an FF-D Placement Policy Record) so
  placement policies carry contract-grade persistence and enter the
  Canonical Contract Register.

  Rejected: no ratified dependency is load-bearing on placement-policy
  persistence as contract. FF-B and FF-C each earned contract grade
  through partition or evidence referents that fail without them
  (ADR-0129's advertisement conjunction, the ADR-0134/ADR-0135
  evidence contracts); placement has no equivalent — no ratified
  doctrine cites a placement policy as a load-bearing referent.
  ADR-0142 D-8 pre-recorded that locality and cache material is
  operational and that no locality record class is created at the
  foundation layer; placement policies classify as retained-operational
  under ADR-0136's grades with the policy-state discipline (D-4)
  governing their changes. Granting FF-D would duplicate contract
  authority without a derivation (DD-8) and create a standing
  reconciliation burden no ratified record requires.

Option D — Governance-Executed Placement

  Ratify placement decisions as governance acts: hydration, replication
  and migration exercised through ADR-0124's instruments and recorded
  through ADR-0141's Governance Act structures.

  Rejected as the commissioned posture: it creates a new governance
  surface (AB-02) and inverts the ratified split — "Governance
  determines what may occur. Services determine how it occurs."
  Placement is operational doctrine: placement actions classify as
  Fabric operations under ADR-0138's operation classes, not governance
  outcomes. Governance composes over placement where governance-
  relevant (destructive operations remain governance-bound without
  exception; governance constrains the policy space) but the placement
  machinery itself never exercises an authority instrument. ADR-0141's
  S-2 posture already records that placement doctrine determines how
  the one governance surface distributes — a composition this record
  consumes, not a governance role placement acquires.

Option E — Autonomous Mesh Placement Now

  Resolve F10-FC4 within this record: ratify autonomous, self-directed
  placement evaluation (the mesh continuously re-placing itself without
  operational policy direction) as the placement posture.

  Rejected: F10-FC4 (autonomous mesh placement) is a preserved concern
  with unchanged ownership; resolving it here would be premature
  closure (AB-06) — exactly the anti-pattern the commission names. The
  continuous rebalancing posture this record ratifies (D-5, D-7) is
  policy-executed rebalancing under the ratified framework; autonomous
  placement — placement evaluation that supersedes policy direction —
  is a different concern that composes with, and would require formal
  authority to amend, this framework.
```

Option A is selected.

## Decision

Eleven determinations are ratified, numbered D-1 through D-11 at 1:1
with commission questions CQ-01 through CQ-11.

### Determination 1 — Placement Responsibilities

```text
D-1    What placement policy governs, and the relationship between
       responsibilities, placement and execution location.

       The Placement Policy Framework is the ratified doctrine that
       governs:

         a. Responsibility placement — which node carries which
            mesh-owned responsibility, when and why: the assignment
            and reassignment policy ADR-0143 D-2 withheld. The
            mesh-owned responsibility principle is consumed
            unchanged: replication, hydration, recovery, caching and
            re-evaluation responsibilities belong to the mesh and
            move between nodes through the lifecycle; nodes perform
            responsibilities on behalf of the mesh. Placement policy
            decides the carrying; it does not change the belonging.

         b. Knowledge-material placement — where knowledge material
            resides: the hydration, caching, replication, migration,
            recovery-placement and cache-eviction decisions, their
            transition conditions and their reduction/resumption
            policies (the policies ADR-0143 D-5 recorded as DF-C's
            and operational).

         c. Service placement — where the ratified fabric
            capabilities execute: the deployment of the five-capability
            set (Knowledge Stewardship, Synaptic, Discovery,
            Understanding, Mesh Re-Evaluation) across participating
            nodes, distributed independently of artefact placement
            (F:10.14, ratified by citation at behaviour grade).

         d. Locality evaluation — the policy dimensions (D-3) under
            which placement decisions are evaluated.

         e. Traversal budgeting — the policy constructs constraining
            cross-node traversal cost (D-8).

       The relationship is fixed in three clauses:

         1. Responsibilities belong to the mesh; placement policy
            assigns their execution. A responsibility's owner is
            never a node; a responsibility's carrier is always a
            node, chosen by placement policy under the framework
            this record ratifies.

         2. Execution location is operational. Location (ADR-0142
            D-4) remains an operational locator that never defines
            ownership, authority, trust, visibility, governance
            jurisdiction or knowledge meaning. Placement evaluates
            location; placement never redefines it. The
            addressability invariant (ADR-0142 R-1) is consumed:
            every artefact remains globally addressable regardless
            of where placement puts it.

         3. Placement decides nothing the fabric was forbidden to
            decide. The boundary doctrine — "Fabric routes. Fabric
            does not decide." — is preserved: the fabric provides
            reachability and addressability (R-4); placement policy
            makes the coordination decisions, executed under
            ADR-0124 governance; and placement policy never makes a
            governance decision (D-9).

       What placement does not govern: membership standing, the
       lifecycle state set, discovery semantics, the mesh-admission
       trigger, identity issuance, trust semantics, governance
       authority, knowledge semantics, visibility semantics — all
       ratified elsewhere and consumed unchanged (AB-03).
```

Grade: **Settled** (CQ-01 answered; the assignment policy ADR-0143
deferred is ratified; the R-4 coordination-decision doctrine now has
its policy side; the belonging/movement principle is consumed without
redefinition; the non-governing list is explicit).

### Determination 2 — Placement Inputs

```text
D-2    Which inputs placement may consume, and which it must never
       consume.

       Placement policies are evidence-informed (F:10.16, ratified by
       citation at behaviour grade): they evaluate ratified record
       surfaces and operational observations. The allowed inputs:

         a. Capability Advertisement (FF-B, ADR-0142) — what a node
            can contribute; consumed unchanged at whole-MCD
            granularity.

         b. Membership standing, participation and availability
            (FF-C, ADR-0143) — which nodes are members, participating
            or unavailable; the state set, the admission trigger and
            the discovery model are consumed read-only. The
            node-loss redistribution posture (ADR-0143 D-2/D-3) is
            consumed as the trigger context for reassignment
            policy.

         c. Location (ADR-0142 D-4) — the operational locator, with
            its prohibitions intact: location never carries
            ownership, authority, trust, visibility, governance
            jurisdiction or knowledge meaning.

         d. Knowledge state — hydration state, replication state,
            tier state and the recorded lifecycle surfaces, as
            classified under ADR-0136's grades (discovery-session
            state is ephemeral/derived-regenerable and may inform
            placement evaluation without contract weight).

         e. Health observations (ADR-0138) — derived observations
            over ratified record surfaces, consumed strictly as
            decision support. The prohibited-use set is consumed in
            full force — summarised here rather than quoted: health
            observations are never a ranking, visibility, trust,
            discovery, governance-decision, lifecycle-signal or
            acceptance-act input (ADR-0138's ratified enumeration).
            This record records the composition explicitly: placement
            decisions are operational decisions, so evidence-informed
            placement composes with the prohibited-use set — health
            evidence informs placement execution and never becomes a
            governance outcome, a trust input or a visibility input
            by that consumption.

         f. Policy state — the existing ratified placement policies
            themselves (D-6), including their precedence order.

         g. Governance constraints — the boundaries governance has
            already expressed (retention, classification, exchange
            policy, destructive-operation bounds), consumed as
            constraints placement inherits, never re-derived,
            re-interpreted or re-evaluated by placement.

       The prohibited inputs — placement must never consume:

         x. Trust posture. Placement ≠ Trust (AB-05). No placement
            decision may be evaluated against trust posture, and
            trust posture must never become placement policy. The
            per-fabric trust doctrine (ADR-0134) is a between-fabrics
            posture evaluated at use; no intra-fabric node-level
            trust relation exists for placement to consume
            (ADR-0143 D-7's scope distinction, consumed).

         y. Visibility determinations. Placement ≠ Visibility
            (AB-05). Visibility is evaluated at every access,
            requester-relative, never cached past an event
            (ADR-0133); placement never consumes a visibility
            determination as an optimisation input and never gates
            placement on visibility. Where governance constrains an
            artefact class, the constraint arrives through (g) above
            — composition, not consumption.

         z. Authority, role or governance state as decision input.
            Placement never consumes who holds authority as a
            placement signal; governance state reaches placement
            only as the constraints of (g).

       Evaluation discipline: evidence informs policy execution; it
       never directly decides (D-6). A placement decision is a
       recorded act (D-6), citable to the policy that produced it and
       the evidence that informed it.
```

Grade: **Settled** (CQ-02 answered; the allowed-input list is bounded
by ratified record surfaces; the prohibited-input list preserves
Placement ≠ Trust, Placement ≠ Visibility and Placement ≠ Authority
structurally; the ADR-0138 prohibited-use composition is explicit).

### Determination 3 — Locality Doctrine

```text
D-3    The locality dimensions and their doctrinal classification.

       Four locality dimensions are ratified as placement-policy
       dimensions — inputs to placement evaluation (D-2), never
       independent doctrine:

         a. Physical locality — where material resides in physical
            terms. Classified: operational posture. Placement
            policies may evaluate it; no physical-locality rule is
            architecture; no deployment shape is mandated.

         b. Network locality — reachability, latency and topology
            position. Classified: operational posture. Topology
            remains operational per ADR-0142 D-10; the bridge is Not
            A Topology Construct (ADR-0135); network locality
            informs policy evaluation and never becomes fabric
            structure.

         c. Knowledge locality — where knowledge material resides
            relative to use. Classified: the placement dimension
            governing the acquisition and movement decisions (D-5)
            and the understanding-locality trade-offs (D-7). The
            binding constraint is ratified: knowledge locality is
            never visibility, never ownership and never a semantic
            partition. The Fabric Optimisation Principle is ratified
            by citation at behaviour grade: "Operational optimisation
            is encouraged. Semantic optimisation is prohibited" —
            hydration, caching, replication, migration and locality
            tuning are valid; artificial knowledge boundaries,
            mandatory ownership domains, semantic partitioning and
            topology-driven knowledge segregation are invalid. This
            composes with, and never weakens, ADR-0136's integrity
            floor and ADR-0142 D-11's anti-partition invariant.

         d. Service locality — where capability execution resides
            relative to knowledge material. Classified: the
            service-placement dimension (D-7). Services distribute
            independently from artefact placement (F:10.14, ratified
            by citation at behaviour grade); co-location is a policy
            optimisation, never a dependency and never a semantics.

       The architectural content of this determination is the
       classification itself: locality evaluation is architectural
       doctrine (these four dimensions are the ratified evaluation
       surface, and the prohibition above is doctrine); locality
       measurement is operational (how any deployment measures
       distance, latency or affinity is implementation, AB-04).
```

Grade: **Settled** (CQ-03 answered; all four dimensions classified;
knowledge locality bounded against visibility, ownership and
partitioning; the operational-optimisation/semantic-optimisation
principle ratified by citation at behaviour grade on this record's own
authority).

### Determination 4 — Re-Evaluation Placement

```text
D-4    F10-OQ3 — RESOLVED. The deployment model for the Mesh
       Re-Evaluation capability, at behaviour grade.

       The architectural floor is consumed unchanged (ADR-0132):
       re-evaluation is mesh-local in authority and decision;
       contradiction knowledge crosses boundaries only as knowledge,
       through ratified exchange semantics; where the deployment model
       distributes re-evaluation work across contributing nodes, it
       does so through ADR-0129 partitioning and ADR-0130 exchange
       boundaries — no parallel distributed-execution model. This
       determination resolves only the deployment model; it redefines
       nothing in the floor.

       The ratified deployment model:

         a. Re-evaluation is a mesh-owned responsibility (ADR-0143
            D-2). Its carrier — which node or nodes execute
            re-evaluation work — is decided by placement policy
            under this framework (D-1a).

         b. Deployment distributes through the ratified discovery
            partitioning: where re-evaluation work is distributed,
            each partition is a node-local execution scope of one
            logical re-evaluation concern under the ADR-0129
            doctrine, following capability advertisement AND
            availability (both halves now ratified — FF-B and
            FF-C), with semantics invariant under distribution.

         c. Re-evaluation placement is a high-priority placement
            signal (F:10.14, ratified by citation at behaviour
            grade): placement policies treat re-evaluation execution
            as a priority class when evaluating service placement.
            Priority here is a placement-evaluation signal — a
            preference ordering among placement options — never a
            governance priority and never a semantic property.

         d. Sleep composition: Sleeping pauses re-evaluation
            (ADR-0143 D-5); the resumption policy is placement
            policy under this framework and is operational
            (per ADR-0143's explicit deferral). Pause-is-not-cancel
            is consumed: paused re-evaluation is deferred work that
            resumes under unchanged trigger doctrine; deferred
            triggers fire on wake under the ratified trigger set —
            the trigger set is not extended, no gate is weakened,
            and recovery never re-evaluates (ADR-0137, consumed
            unchanged: recovery placement restores recorded state;
            it never initiates re-evaluation).

         e. Boundary against MC-FC2: the trigger and review-
            scheduling policy internals — thresholds, depth, ordering
            and automation of review passes — remain deferred with
            their recorded owner (the operational track; ADR-0132
            MC-FC2). This determination authors the execution-
            placement model only: where re-evaluation work runs and
            how it moves. It authors no trigger, no schedule, no
            threshold and no review-pass ordering.

       Counterfactual discipline: if placement could extend or
       suppress triggers, a sleeping mesh could quietly cancel
       obligations and a deployed placement engine would acquire
       re-evaluation authority — both prohibited by the floor. The
       deployment model is therefore bounded to carriage and priority,
       never to causation.
```

Grade: **Settled** (CQ-04 answered under special commission scrutiny;
F10-OQ3 resolved under the ownership ADR-0142 routed; the floor,
trigger set, outcome taxonomy and MC-FC2 owner consumed unchanged; the
pause-is-not-cancel composition made explicit).

### Determination 5 — Knowledge Locality Optimisation

```text
D-5    F10-OQ4 — RESOLVED. The acquisition trio, their distinct
       purposes and their transition conditions, at behaviour grade.

       Three acquisition concerns are ratified as distinct purposes
       that cooperate without conflating (F:10.15/F:10.16, ratified by
       citation at behaviour grade):

         a. Hydration — intentional acquisition improving usefulness.
            Responsibility-driven: placement policies hydrate
            artefacts toward the responsibilities and capabilities a
            node carries. The Empty Node Principle is ratified by
            citation at behaviour grade: participation requires
            accessibility, not possession — an empty node may be a
            full member (ADR-0143: a member may hold no knowledge
            material and withdraw all capabilities while retaining
            standing) and hydrate through discovery, subscriptions,
            collections, perspectives, snapshots, replication
            assignments and allocation policies. Hydration is an
            optimisation: it never defines authority, ownership or
            knowledge boundaries, and a dehydrated artefact loses no
            ratified property.

         b. Caching — emergent acquisition improving performance.
            Local caches of hot material arise through use; caching
            creates neither ownership nor authority, never alters
            visibility, and its material is operational (ADR-0142
            D-8). Cache promotion may influence replication
            evaluation; caching does not determine replication —
            placement policies remain authoritative (F:10.15,
            ratified by citation at behaviour grade).

         c. Replication — availability and recovery acquisition
            improving survivability. Scoped per artefact class
            (F:10.11, ratified by citation at behaviour grade):
            assertions replicate broadly; relationships and engrams
            per mesh placement policy; collections per their
            governance constraints. Managed through internal
            Replication Sets — min/preferred/max replica counts per
            artefact class. Replication Sets are internal fabric
            constructs, not public Knowledge Fabric artefacts, and
            carry no contract grade. Threshold values are policy,
            not doctrine.

       The transition conditions — when to hydrate, when to promote
       or evict cache, when to replicate, when to reduce replication,
       when to migrate, when to place recovery material — are
       placement policy under this framework (D-1b, D-2): policy-
       owned, evidence-informed, recorded per D-6.

       The distinctions are load-bearing and ratified:

         - Hydration ≠ replication: usefulness versus survivability
           (F:10.15, ratified by citation).
         - Hydration ≠ caching: intentional versus emergent
           acquisition (F:10.15, ratified by citation).
         - Caching never determines replication (influence, never
           determination).
         - Replication reduction on sleep, and resumption on wake,
           are placement policies (per ADR-0143 D-5's deferral)
           executed under the pause-is-not-cancel discipline.

       The integrity floor is consumed verbatim (ADR-0136 D-10):
       placement governs only the valid optimisations — cache
       management, hydration reduction, replication rebalancing,
       compression, compaction and tier migration, all operational,
       all doctrine-neutral. The invalid set — removing provenance,
       contradictions, relationships or governance history — is
       prohibited without exception. "An optimisation that changes an
       evaluation outcome, a governance state or a participation
       right is not an optimisation." No placement policy may be
       authored — and no placement policy may be read — as permitting
       the invalid set.

       The bootstrap composition is ratified at behaviour grade: join
       → advertisement → hydration → replication assignment →
       operational (F:10.15), composing with ADR-0143's lifecycle —
       the placement legs of the sequence are policy execution; the
       membership legs are ADR-0143's, unchanged.
```

Grade: **Settled** (CQ-05 answered; F10-OQ4 resolved under the
ownership ADR-0142 routed; the three purposes, the four distinctions,
the transition conditions and the threshold-as-policy posture
ratified; the ADR-0136 floor consumed verbatim with the
no-permitting-read clause explicit).

### Determination 6 — Policy Framework Representation

```text
D-6    F10-OQ5 — RESOLVED. What a placement policy is, what it
       consumes, what it produces and how it is governed, at
       behaviour grade.

       A placement policy is a recorded, declarative policy construct
       that governs placement decisions within the space governance
       opens.

       The decision hierarchy is ratified by citation at behaviour
       grade (F:10.16):

         Governance
             ↓
         Policies
             ↓
         Evidence
             ↓
         Operational Decision

       "Policies are authoritative. Evidence informs policy
       execution." Ratified content: within the space governance
       opens, placement policies are the deciding doctrine;
       evidence informs policy execution and never directly decides;
       operational decisions execute policies and are recorded acts.
       Governance outranks everything: no policy, no evidence and no
       operational decision may override a governance constraint
       (D-2g).

       The policy override priority order is ratified by citation at
       behaviour grade as the placement-policy precedence doctrine
       (F:10.16 — a candidate ordering ratified here on this record's
       own authority and the commissioned evidence chain):

         Governance
             ↓
         Resilience
             ↓
         Capability
             ↓
         Locality
             ↓
         Usage
             ↓
         Cost

       "Knowledge integrity, governance and survivability take
       precedence over optimisation." Ratified content: where
       placement policy categories conflict, the higher category
       governs the resolution; governance always outranks all;
       resilience (survivability) outranks every optimisation
       motive. This encodes the same posture ADR-0142 R-8 and
       ADR-0136's floor already require: degradation may suspend
       optimisation, never weaken ratified gates.

       The tail's internal ordering (Locality > Usage > Cost) is
       ratified on this record's own authority with recorded
       rationale: Locality precedes Usage because acquisition
       decisions bound what usage can measure — usage evidence is
       meaningful only over material whose locality has already been
       decided; Usage precedes Cost because behavioural value
       outranks expense in the integrity-over-optimisation pattern
       this order encodes — a cost saving that suppresses measured
       usefulness is the weaker posture, never the reverse.

       The seven policy categories are ratified as the closed
       placement-policy category set (F:10.16, ratified by citation
       at behaviour grade):

         Resource, Locality, Capability, Usage, Resilience,
         Governance, Cost

       The set is closed: adding a category requires formal amendment
       of this record. Governance is a category of constraint
       inheritance (D-2g), not a grant of governance authority to
       placement.

       The completeness of the seven-category set is argued directly
       on this record's authority. Each category traces to a bounded
       placement-input family (D-2) and governs one motive:

         Resource   → knowledge state (D-2d) → the sufficiency
                      motive: what material must exist for the
                      fabric to meet its responsibilities
         Locality   → location and knowledge locality (D-2c, D-3)
                      → the performance motive: use-relative
                      proximity reduces movement and traversal
         Capability → capability advertisement and membership,
                      participation and availability (D-2a, D-2b)
                      → the feasibility motive: what work a node
                      can carry at all
         Usage      → health and usage observations (D-2e) → the
                      usefulness motive (per D-5): evidence of
                      actual use
         Resilience → replication and survivability posture over
                      knowledge state (D-2d, D-5) → the
                      survivability motive (per D-5) under
                      degradation (ADR-0142 R-8)
         Governance → governance constraints and policy state
                      (D-2g, D-2f) → constraint inheritance — the
                      category through which governance binds every
                      other, not an optimisation motive
         Cost       → cost accounting, including traversal budgets
                      (D-8) → the expense motive, subordinate to
                      every motive above

       The three optimisation purposes D-5 distinguishes (usefulness,
       performance, survivability) each map to at least one category;
       the execution-feasibility precondition (Capability), the
       constraint-inheritance posture (Governance) and the expense
       accounting (Cost) are covered; and no allowed input family
       (a)–(g) falls outside a category's reach. The set spans the
       constraint posture and the optimisation purposes with no
       remainder.

       The placement actions are ratified as the governed decision
       categories (F:10.16, ratified by citation at behaviour grade):
       Hydrate, Cache Promotion/Eviction, Replication, Replication
       Reduction, Migration, Recovery Placement, Service Co-Location —
       each classified a Fabric operation under ADR-0138's operation
       classes, each a recorded operational act.

       What a policy consumes: the allowed inputs of D-2, and nothing
       else. What a policy produces: placement decisions — recorded
       acts under existing operational record doctrine, citable to
       the policy and the evidence. Policy state discipline (ADR-0136
       D-4, consumed verbatim): policy creation, modification and
       retirement are recorded as new recorded acts, never silent
       replacement; the historical policy state remains citable.

       Record classification: placement policies, replication-set
       state, budget definitions and locality material are
       retained-operational records under ADR-0136's grades. No new
       contract class is granted (D-9's register posture; the
       derivation analysis is recorded there). ADR-0141's doctrine is
       consumed unchanged: records never confer authority — a
       placement policy is not an instrument of governance authority,
       and a policy engine is not an authority holder.

       Special verification (commission-directed): Policy
       representation ≠ Governance authority. The policy framework
       decides how execution occurs within governance's space; it
       never determines what may occur. No placement policy may
       create, modify or interpret a governance constraint — it
       inherits them (D-2g). ADR-0124's instruments remain the only
       route through which what-may-occur changes.
```

Grade: **Settled** (CQ-06 answered; F10-OQ5 resolved under the
ownership ADR-0142 routed; the hierarchy, the precedence order, the
closed category set and the action set ratified at behaviour grade
with the citation basis explicit; the policy-≠-authority boundary
structural).

### Determination 7 — Understanding Locality

```text
D-7    F10-OQ6 — RESOLVED. Knowledge movement, service movement and
       engram generation, and their locality trade-offs, at behaviour
       grade.

       Knowledge movement and service movement are related but
       independent (F:10.14, ratified by citation at behaviour
       grade):

         - Knowledge movement (hydration, caching, replication,
           migration — D-5) moves material; it never moves or
           alters semantics. Understanding's semantics are ratified
           (ADR-0122/ADR-0123) and untouched: what is understood,
           and what an engram is, never vary with where material
           resides.

         - Service movement (capability deployment — D-1c) moves
           execution. Services distribute independently from
           artefact placement; neither implies the other; neither
           constitutes the other.

         - Co-location — executing a capability near relevant
           material — is a policy optimisation evaluated by
           placement policies under the locality dimensions (D-3).
           It is never a dependency: semantics are invariant under
           distribution, and a deployment that cannot co-locate is
           doctrine-complete, merely slower.

       The Understanding-locality posture is ratified by citation at
       behaviour grade (F:10.14): Understanding Events preferentially
       execute close to relevant Knowledge Artefacts where practical.
       "Where practical" is a placement evaluation — a preference
       resolved by policy against the competing categories (D-6's
       precedence order) — never a semantic condition and never a
       correctness requirement. An Understanding Event that executes
       far from its material is valid; its locality is a performance
       property, never an epistemic one.

       Engram generation: the Engram is What Is Understood
       (ADR-0122); the Understanding Event is the execution construct
       (ADR-0123); discovery never produces engrams — all consumed
       unchanged. The locality of engram generation is placement
       doctrine: where the executing Understanding capability runs
       (service placement, D-1c) determines where engram creation
       occurs, and the resulting engram initially resides where its
       creating execution placed it — thereafter subject to the
       ordinary acquisition and movement policies (D-5) like any
       artefact of its class. Placement never alters what an engram
       is, never alters the Understanding semantics that create it,
       and never makes locality a condition of understanding.

       Dynamic rebalancing is ratified at behaviour grade (F:10.14):
       placement policies continuously re-evaluate knowledge and
       service placement as evidence changes; static placement is an
       implementation choice, never doctrine. Rebalancing is policy
       execution under this framework — it never circumvents the
       precedence order, the integrity floor or the composition
       boundaries (D-9).
```

Grade: **Settled** (CQ-07 answered; F10-OQ6 resolved under the
ownership ADR-0142 routed; the independence of knowledge and service
movement, the preferential-execution posture and the engram-locality
doctrine ratified; Understanding semantics consumed unchanged).

### Determination 8 — Traversal Budgeting

```text
D-8    F9-FC10 — RESOLVED. Cross-node traversal budgeting, under the
       route ADR-0129 established and ADR-0142/ADR-0143 preserved,
       at behaviour grade.

       A traversal budget is a placement-policy construct that
       constrains the execution cost of discovery traversal crossing
       node boundaries: hop count, cost accounting and termination
       policy — exactly the space ADR-0129 D-10 named. Budgets belong
       to the placement policy framework (D-6): they are policy
       values, per-deployment, evidence-informed, subject to the
       precedence order. This placement is also the recorded
       rationale of the route itself: ADR-0129 D-10 routed F9-FC10
       to "the placement-policy ADR of the distributed fabric
       cluster (register CAND-0136), whose operational policy
       framework is the natural home for budget policy" — the budget
       is a policy value, and the policy framework (D-6) is where
       policy values live.

       The architectural bound is consumed unchanged: ADR-0126's
       scope semantics remain the architectural bound and are
       unchanged (per ADR-0129's route record). A budget constrains
       how far execution reaches; it never constrains what discovery
       is, never alters the pipeline, never narrows the candidate
       set semantically, and never substitutes for a scope.

       Budget exhaustion behaves under the degrade-or-suspend
       discipline (ADR-0129 D-8, consumed verbatim in effect):
       exhaustion yields provenance-complete subset completion or
       suspension — never silent truncation presented as complete
       results, never silent visibility widening, never filter
       weakening. A budget-limited result set is marked and
       citable as budget-limited; absence is safe (ADR-0129): an
       unreachable node was never a source of visibility, and a
       budget that stops traversal leaves the result exactly as
       provenance-complete as the work performed.

       What budgets are not:

         - Not correctness: a budget never defines truth, never
           re-ranks, never alters provenance or contradiction
           semantics.
         - Not visibility: a budget is not a filter on what may be
           seen — visibility is evaluated at every access,
           requester-relative (ADR-0133); budgets gate execution
           cost, and their interaction with results is governed by
           the degrade-or-suspend discipline above, not by
           visibility semantics.
         - Not governance: a budget is not a governance decision
           and never exercises an authority instrument (D-9);
           Traversal As Governance is a named anti-pattern and is
           structurally excluded.
         - Not trust: budgets never encode or consume trust posture.

       Composition: budget policy consumes the partition doctrine as
       context — partitions follow capability advertisement AND
       availability (both ratified) — so a budget may be evaluated
       against the reachable partition surface; it may never be
       used to weaken that surface's semantics. Under degradation,
       budgets may be tightened (cost discipline) but never
       repurposed as filters; R-8's discipline — degrade-or-suspend,
       never weaken ratified gates — governs.

       No contract class: budget definitions are retained-operational
       policy records (D-6); no ratified dependency is load-bearing
       on budget persistence as contract.
```

Grade: **Settled** (CQ-08 answered; F9-FC10 resolved, terminating the
route ADR-0129 established; ADR-0126's scope bound consumed unchanged;
the degrade-or-suspend behaviour carries the highest-risk invention —
silent truncation — and forecloses it).

### Determination 9 — Composition

```text
D-9    Placement composed with governance, trust, membership, bridge
       architecture and visibility — the ratified negations.

       Placement ≠ Authority. Placement decisions are operational
       acts, never governance outcomes (ADR-0138: Not A Governance
       Outcome, consumed). No placement decision exercises an
       ADR-0124 instrument; no placement record confers authority
       (ADR-0141: records never confer authority); no placement
       policy creates, modifies or interprets a governance
       constraint — it inherits them (D-2g). Governance composes
       over placement: destructive operations remain governance-
       bound without exception; the S-2 distribution posture is
       consumed read-only — placement doctrine determines how the
       one governance surface distributes, and that determination
       acquires no authority by making it.

       Placement ≠ Trust. No placement input may be trust posture
       and no placement decision may become trust policy (D-2x).
       Placement acts and placement state are observations, never
       trust evidence of their own motion (ADR-0134: Not Derived
       From Observation Alone, consumed). Any trust consumption of
       placement-relevant observation follows ADR-0134's closed
       evidence classes under governance-held evaluation — never
       placement's own act.

       Placement ≠ Membership. Membership doctrine is consumed
       read-only: placement never redefines membership standing, the
       state set, the discovery model or the admission trigger
       (ADR-0143 D-11's constraint, consumed verbatim). Membership
       never assigns, locates, hydrates, caches or replicates
       (ADR-0143 AB-05); placement never grants, denies or infers
       membership. The composition is one-directional: membership
       and availability are inputs (D-2b); placement policy is the
       deciding doctrine for what they inform.

       Placement ≠ Exchange Rights. Bridge composition: placement
       across bridge estates composes per ADR-0135 — each bridge
       estate is an instance of the one ratified fabric concept with
       its own Fabric Id; placement policies evaluate each fabric
       independently; per-fabric trust, exchange discipline and the
       XB rules (ADR-0130) are consumed unchanged. No placement
       outcome — co-location, locality, replication proximity,
       budget reach — confers, implies or evidences an exchange
       right. Membership never implies exchange rights (F:11.23);
       placement never does either.

       Placement ≠ Visibility. Placement never gates, widens or
       narrows visibility; cache or replica presence is never a
       visibility grant; absence of local material is never a
       visibility denial (ADR-0129: absence is safe). Visibility is
       evaluated at every access under current governance state,
       requester-relative, never cached past an event (ADR-0133) —
       placement state is never such a cache and never an input to
       the determination (D-2y).

       Placement ≠ Governance. Placement actions classify as Fabric
       operations (ADR-0138), never Knowledge, Preservation or
       Destructive operations by placement's own effect; where a
       placement-adjacent act is most consequentially destructive,
       it is a destructive operation and governance-bound without
       exception — the classification discipline is consumed, not
       relabelled. Placement never makes a governance decision,
       never ranks, never classifies knowledge, never adjudicates
       contradictions (ADR-0132's re-evaluation ≠ Analytics/Ranking
       set, consumed).
```

Grade: **Settled** (CQ-09 answered; all five commissioned negations
ratified structurally with the composing records consumed verbatim;
the one-directional input posture makes the boundaries reviewable).

### Determination 10 — Implementation Neutrality

```text
D-10   Placement remains protocol-neutral, transport-neutral,
       platform-neutral and runtime-neutral while remaining
       architecturally meaningful, via the invariant/mechanics split.

       The invariant/mechanics split (ADR-0142 D-10) is consumed and
       extended to placement:

         Placement invariants — ratified doctrine, invariant across
         deployments:
           - the placement boundary and negations (D-1, D-9)
           - the allowed and prohibited input sets (D-2)
           - the locality classifications and the
             operational/semantic optimisation boundary (D-3)
           - the re-evaluation deployment floor composition (D-4)
           - the acquisition distinctions and the integrity floor
             (D-5)
           - the decision hierarchy, the precedence order and the
             closed category set (D-6)
           - the degrade-or-suspend budget behaviour (D-8)
           - the semantic-invariance requirement: no placement
             decision may alter an evaluation outcome, a governance
             state or a participation right (ADR-0136 D-10)

         Placement mechanics — operational, per-deployment, never
         doctrine:
           - policy engines, their evaluation models and their
             internal representations (the declarative semantics are
             ratified at behaviour grade; no syntax, serialisation
             format or schema is ratified)
           - schedulers, queueing, budget enforcement machinery
           - telemetry and evidence pipelines (what is measured,
             how, at what cadence — the evidence classes are
             bounded by D-2, the collection is operational)
           - the continuous placement-evaluation loop's
             implementation
           - invariant-check implementations rejecting
             semantic-partition placement (named implementation
             impact; the invariant itself is D-3/D-9 doctrine)

       No protocol, transport, platform, runtime, scheduler, queue,
       database, network, cloud provider, programming language or
       deployment technology is selected (AB-04). Placement remains
       architecturally meaningful because the invariants above are
       behaviour-grade doctrine any implementation must realise and
       any review can test.
```

Grade: **Settled** (CQ-10 answered; the invariant/mechanics split
extended coherently; the neutrality bounds explicit; the
architectural-meaning posture mirrors the ratified foundation
pattern).

### Determination 11 — Successors And Routing

```text
D-11   Disposition of routed concerns, preserved concerns, successor
       obligations and register obligations.

       Successor consumers (bound, not commissioned)

         Second implementation-feasibility assessment — consumer:
           assesses distributed implementation readiness against the
           ratified foundations (ADR-0142), membership (ADR-0143)
           and placement (this record) together. Not commissioned;
           requires its own authority act.

         Canonical Contract Register — consumer: no new entries are
           owed by this record (no new contract class is granted —
           D-6's derivation analysis); the FF-A/FF-B/FF-C entries
           already owed stand unchanged.

         The operational track (MC-FC2 owner) — composer: any future
           record ratifying re-evaluation trigger and review-
           scheduling internals must compose with D-4's deployment
           model without redefining it.

       Explicit treatment of the named preserved concerns (CQ-11,
       commission-directed)

         F10-FC2  Global placement optimisation — PRESERVED DEFERRED.
                  Unchanged ownership; no venue created. This record
                  authors the local policy framework such a concern
                  would eventually compose with; it does not
                  pre-empt, partial-resolve or close it.

         F10-FC3  Knowledge distribution networks (KDN) — PRESERVED
                  DEFERRED. Unchanged ownership; no venue created.
                  Replication-set doctrine (D-5) is the internal
                  acquisition mechanism; a KDN would be a distinct
                  concern composing with, not amending, this
                  framework.

         F10-FC4  Autonomous mesh placement — PRESERVED DEFERRED.
                  Unchanged ownership; no venue created. The
                  continuous rebalancing ratified here is policy-
                  executed under this framework; autonomous
                  placement — evaluation superseding policy
                  direction — would require formal amendment
                  (D-6's closed-set discipline) and its own
                  authority act.

       Routing ledger

         Resolved by this record
           F10-OQ3   re-evaluation placement — RESOLVED (D-4):
                     the deployment model ratified at behaviour
                     grade within ADR-0132's floor; owner per
                     ADR-0142 D-9
           F10-OQ4   knowledge locality optimisation — RESOLVED
                     (D-5): the acquisition trio, their distinctions
                     and transition conditions; owner per
                     ADR-0142 D-9
           F10-OQ5   policy framework representation — RESOLVED
                     (D-6): the policy model, hierarchy, precedence
                     order, category set and state discipline;
                     owner per ADR-0142 D-9
           F10-OQ6   understanding locality — RESOLVED (D-7):
                     knowledge/service movement independence, the
                     preferential-execution posture and engram
                     locality; owner per ADR-0142 D-9
           F9-FC10   cross-node traversal budgeting — RESOLVED
                     (D-8): budgets as placement-policy constructs
                     under the degrade-or-suspend discipline;
                     route per ADR-0129 D-10, terminating here

         Routed by this record
           None. No concern is routed onward; no venue is created.

         Remains deferred (unchanged ownership, no new owner created;
         twenty-seven concerns, the DF-B ledger's twenty-eight less
         F9-FC10, resolved here)
           F10-OQ1   RegistryHub ownership model — deferred
                     (F10-FC8 venue territory)
           F10-OQ8   distributed governance integration — deferred
                     (requires its own authority act; ADR-0141's
                     S-2 posture remains its governance-side
                     anchor)
           F7-FC1    multiple-lattice governance — deferred
                     (ADR-0141 AD-06)
           F7-FC4    cross-mesh governance authority — deferred
           F7-FC5    governance and discovery interaction — deferred
           F7-FC6    governance and personas — deferred
           F10-FC1   cross-mesh federation — deferred
           F10-FC2   global placement optimisation — deferred
                     (explicitly dispositioned above)
           F10-FC3   knowledge distribution networks (KDN) —
                     deferred (explicitly dispositioned above)
           F10-FC4   autonomous mesh placement — deferred
                     (explicitly dispositioned above)
           F10-FC5   specialised node classes — deferred
                     (implementation patterns, never fabric
                     requirements; consumed by D-10)
           F10-FC6   large-scale fabric operation — deferred
                     (F:12 family)
           F10-FC7   knowledge lifecycle analytics — deferred
           F10-FC8   RegistryHub as shared fabric — deferred
           F10-FC9   distributed understanding meshes — deferred
           F10-FC10  distributed knowledge stewardship — deferred
                     (stewardship as a mesh capability rather than
                     a node capability would require formal
                     amendment of the capability model and is not
                     authored here)
           F10-FC11  multi-lattice fabrics — deferred (F:11 family)
           F11-OQ2, F12-OQ1, F12-OQ4, DA-FC1, CAND-0144-NQ1, F6-OQ1,
             F4-OQ4, F4-FC4, F5-FC8 and the F7-OQ1 precedence
             remainder — stand exactly where their owning records
             leave them (S-7 pattern)

       Register obligations created for the next Register
       Reconciliation Act
         DF-C corpus-identifier assignment (working label DF-C;
           expected promotion ADR-0144)
         Formerly-CAND-0136 lineage recording (the number now
           identifies the Discovery-family CAND-0136 Discovery
           Analytics Model; no content transfer)
         F10-OQ3, F10-OQ4, F10-OQ5, F10-OQ6 and F9-FC10 resolution
           recording (resolved here)
         No contract-register entries owed (no new record class;
           the FF-A/FF-B/FF-C entries from ADR-0142/ADR-0143 stand)

       No implicit successor is created. No downstream record may
       redefine the policy category set, the precedence order, the
       decision hierarchy, the acquisition distinctions, the budget
       behaviour or the routing dispositions without formal
       amendment.
```

Grade: **Settled** (CQ-11 answered; the three named preserved
concerns explicitly dispositioned by name with unchanged ownership;
the routing ledger reconciles — five resolutions under existing
ownership, zero new routes, twenty-seven concerns preserved; the
ledger arithmetic is traceable: DF-B's preserved twenty-eight less
F9-FC10, plus the four ADR-0142-routed items resolved here).

## Consequences

**Benefits.**

- The placement seam — the last unratified part of the distributed
  doctrine sequence the feasibility assessment flagged — is ratified:
  the assignment policy, the acquisition trio, the deployment models,
  the locality doctrine, the policy framework and the budget
  behaviour now exist in ratified terms.
- ADR-0142's R-4 and N-2 commitments now have their ratified
  owner-doctrine: the fabric's "never the decision" posture is matched
  by a ratified doctrine that is the decision, executed under
  governance.
- ADR-0143's deferred touchpoints now have a home: the assignment and
  reassignment policy, the planned-withdrawal transfer targets and
  sequencing policy, and the sleep-driven replication-reduction and
  re-evaluation-resumption policies are all placement policy under
  this framework.
- Five routed concerns are resolved under existing ownership —
  F10-OQ3, F10-OQ4, F10-OQ5 and F10-OQ6 (ADR-0142 D-9) and F9-FC10
  (ADR-0129 D-10, terminating) — with zero new routes and zero venue
  creations.
- The highest-risk inventions are foreclosed structurally: placement
  that governs itself into authority (D-9), locality that sorts
  knowledge into ownership domains (D-3), budgets that silently
  truncate discovery (D-8), policy engines that outrank governance
  (D-6).
- With ADR-0142, ADR-0143 and this record, the distributed-fabric
  doctrine sequence is complete in ratified terms: the second
  implementation-feasibility assessment can now be commissioned
  against a complete distributed foundation.
- The optimisation posture is now enforceable in review: the
  operational/semantic boundary, the integrity floor and the
  precedence order give any future implementation review a ratified
  test for whether an optimisation is doctrine-neutral.

**Costs and trade-offs.**

- The policy category set and the precedence order are closed:
  extending either requires formal amendment of this record. This
  preserves reviewability at the cost of flexibility a future
  deployment shape might want (mirroring the closed-set costs of
  ADR-0142's capability set and ADR-0143's lifecycle set).
- The precedence order is ratified from an unratified candidate
  ordering (F:10.16) on this record's own authority: future
  operational experience may argue for a different ordering, and
  changing it requires amendment rather than policy change.
- No contract-grade placement records exist: placement policy state
  is retained-operational; anything that later needs contract weight
  requires a new authority act and a derivation argument this record
  deliberately does not pre-grant.
- MC-FC2 remains with the operational track: re-evaluation trigger
  and scheduling internals stay unratified, so deployments must wait
  for that record (or operate at their own risk under the floor)
  for scheduling doctrine.
- Traversal budgets are per-deployment policy: cross-estate
  traversal-cost interoperability is agreed-fabric-contracts
  territory (ADR-0142 D-1/F-7 pattern) and is not solved here.
- Placement-policy plurality means deployments will place
  differently: two deployments with different policy values
  interoperate through the ratified exchange and trust doctrine, not
  through placement uniformity — a composition cost accepted by the
  design.

## Risks

```text
R-1  Placement-as-authority leakage — placement machinery or future
     records reading placement decisions as authority exercises (a
     policy engine "deciding what may occur", a coordinator speaking
     for governance).
     Mitigation: the negation set (D-9); the decision hierarchy with
     governance always outranking (D-6); records never confer
     authority (D-6, ADR-0141 consumed); the Fabric-operations
     classification (D-9, ADR-0138 consumed).

R-2  Locality becoming visibility or a semantic partition — knowledge
     locality drifting into ownership domains ("the Finance Node"),
     topology-driven segregation, or locality read as a visibility
     condition.
     Mitigation: D-3's classifications and the ratified
     operational/semantic boundary; ADR-0136's floor consumed
     verbatim (D-5); ADR-0142 D-11's anti-partition invariant
     consumed; the invalid-optimisation list prohibits the
     partitioning patterns without exception.

R-3  Policy-as-authority drift — policy engines accumulating
     governance weight through iteration (a policy that effectively
     changes what may occur by changing what is placed).
     Mitigation: D-6's special verification — policies inherit
     constraints, never interpret them; policy-state changes are
     recorded acts (ADR-0136 D-4); the governance category is
     constraint inheritance, never grant; ADR-0124's instruments
     remain the only what-may-occur route.

R-4  Budget exhaustion laundered as completeness — silent truncation
     presented as full results, or budgets repurposed as visibility
     filters under load.
     Mitigation: D-8's degrade-or-suspend behaviour consumed verbatim
     in effect; provenance-complete marking; absence-is-safe consumed;
     budgets-not-filters is doctrine (D-8) and testable at review.

R-5  Acquisition-concern conflation — implementations merging
     hydration, caching and replication until the distinctions
     erode (caches treated as replicas, hydration treated as
     survivability).
     Mitigation: the distinctions are ratified and load-bearing
     (D-5); caching-never-determines-replication is doctrine;
     the three purposes have distinct triggers and distinct review
     surfaces; the implementation impact names three distinct
     mechanisms.

R-6  Re-evaluation placement leaking into trigger or scheduling
     doctrine — placement machinery extending triggers, ordering
     review passes, or resuming paused work as cancellation.
     Mitigation: D-4's boundary — carriage and priority only,
     never causation; the trigger set is not extended (ADR-0132
     consumed); MC-FC2's owner is unchanged; pause-is-not-cancel is
     consumed and the resumption policy is explicitly bounded.

R-7  Optimisation eroding integrity — a placement "optimisation"
     that changes an evaluation outcome, a governance state or a
     participation right.
     Mitigation: ADR-0136's floor consumed verbatim with the
     no-permitting-read clause (D-5); the semantic-invariance
     invariant (D-10) makes the test explicit; R-8's
     degrade-or-suspend posture governs degradation behaviour.

R-8  Evidence feedback loops — placement acting on health or
     telemetry observations that placement itself influenced,
     creating self-reinforcing placement or laundering observations
     into governance inputs.
     Mitigation: ADR-0138's prohibited-use set consumed verbatim
     (D-2e); evidence informs execution, never decides (D-6);
     observations are never trust evidence of their own motion
     (D-9, ADR-0134 consumed); recorded-act discipline keeps
     decisions citable and auditable.
```

## Alternatives Rejected

```text
AR-1  Doctrine-fixed placement (Option B) — rejected: selects
      implementation (AB-04), freezes operational evolution into
      architecture, and contradicts the policy-driven, evidence-
      informed placement model the corpus consumes everywhere.

AR-2  Governance-executed placement (Option D) — rejected: creates a
      new governance surface (AB-02) and inverts "Governance
      determines what may occur. Services determine how it occurs.";
      placement actions are Fabric operations, not governance
      outcomes; governance composes over placement without the
      machinery becoming an instrument.

AR-3  Contract-grade placement policy records / an FF-D class
      (Option C) — rejected: no ratified dependency is load-bearing
      on placement-policy persistence as contract; ADR-0142 D-8
      pre-recorded no locality record class; contract status would
      duplicate contract authority without derivation (DD-8) and
      create reconciliation burden no ratified record requires.

AR-4  A central placement authority node — rejected: a designated
      placement coordinator would hold de facto authority over every
      responsibility carrier, contradicting the no-central-
      requirement distribution posture (F:10.14, ratified by
      citation) and the mesh-owned responsibility principle
      (ADR-0143 D-2); a coordinator is at most an implementation
      choice, never doctrine, and never an authority holder.

AR-5  Cache promotion as replication doctrine — rejected: caching
      does not determine replication (F:10.15, ratified by
      citation); influence is ratified, determination is not; the
      usefulness/survivability distinction collapses if promotion
      rules become replication rules.

AR-6  Visibility-driven replication — rejected: visibility is
      requester-relative and never cached past an event (ADR-0133);
      caching visibility determinations into placement would make
      placement a visibility authority and violate the
      never-cached discipline; collection replication scope
      composes with governance constraints (D-2g), never with
      visibility evaluations.

AR-7  Trust-informed placement — rejected: Placement ≠ Trust (AB-05);
      no intra-fabric node-level trust relation exists to consume
      (ADR-0143 D-7's scope distinction); per-fabric trust is
      between fabrics and evaluated at use (ADR-0134); preferring
      "high-trust" nodes would create a trust proxy and a
      self-reinforcing placement loop (R-8).

AR-8  Mandatory ownership-domain placement — rejected: the Fabric
      Optimisation Principle prohibits semantic optimisation
      (D-3, ratified by citation); exclusive domain placement
      ("the Finance Node owns finance artefacts") is exactly the
      artificial hierarchy F:10's placement neutrality forbids;
      ADR-0126's scopes are organisational, never mandatory
      boundaries.

AR-9  Resolving F10-FC2, F10-FC3 or F10-FC4 within this record —
      rejected: premature closure of preserved concerns with
      unchanged ownership (AB-06); the commission directs their
      explicit preservation; this record authors the framework they
      would eventually compose with, not their content.
```

## Follow-On Considerations

```text
F-1  Resolution recording — the register shall record F10-OQ3,
     F10-OQ4, F10-OQ5, F10-OQ6 and F9-FC10 as Resolved by this
     record under the ownership ADR-0142 D-9 and the ADR-0129 D-10
     route respectively, with the resolution postures stated
     (D-4: deployment model within the floor; D-5: acquisition trio
     and transition conditions; D-6: policy model, hierarchy,
     precedence, closed categories; D-7: movement independence and
     engram locality; D-8: budgets under degrade-or-suspend).

F-2  Register Reconciliation Act items owed: recording of the DF-C
     working label and its promotion as ADR-0144 (expected);
     recording of the formerly-CAND-0136 lineage (the number now
     identifies the Discovery-family CAND-0136 Discovery Analytics
     Model; no content transfer implied); recording of the five
     resolutions. No contract-register entries are owed by this
     record.

F-3  Second implementation-feasibility assessment — consumer (D-11):
     now authorable against a complete distributed foundation
     (ADR-0142 + ADR-0143 + this record). Not commissioned; requires
     its own authority act.

F-4  Register Reconciliation Act itself — deferred and not
     commissioned (Stage 6 act); when commissioned it records this
     record per F-2 without reopening any determination.

F-5  Standing open items — F10-OQ1, F10-OQ8, F7-FC1, F7-FC4, F7-FC5,
     F7-FC6, F10-FC1 through F10-FC11 (as dispositioned in D-11),
     F11-OQ2, F12-OQ1, F12-OQ4, DA-FC1, CAND-0144-NQ1, F6-OQ1,
     F4-OQ4, F4-FC4, F5-FC8 and the F7-OQ1 precedence remainder stand
     exactly where their owning records leave them (S-7 pattern).
     This record creates no new open question and closes none of the
     above except the five resolutions under the ownership granted.

F-6  Canonical Contract Register — no entries owed (D-11); the
     FF-A/FF-B/FF-C entries from ADR-0142 and ADR-0143 stand
     unchanged; the register remains derived and non-authoritative
     beyond its source records.

F-7  MC-FC2 composition — the operational track's future re-evaluation
     trigger and review-scheduling record must compose with D-4's
     deployment model without redefining the floor, the trigger set
     or the outcome taxonomy; scheduling internals never become
     placement doctrine and placement never becomes scheduling
     doctrine.

F-8  Cross-estate placement interoperability — where deployments
     implement different placement policies and budget values (D-6,
     D-8), the interoperability posture is the agreed fabric
     contracts boundary (ADR-0142 D-1/F-7 pattern); no placement-
     interoperability doctrine is authored here.

F-9  F10-FC2, F10-FC3, F10-FC4 composition — any future authority act
     addressing global placement optimisation, knowledge distribution
     networks or autonomous mesh placement composes with this
     framework (its category set, precedence order and invariants)
     and requires formal amendment where it touches the closed sets;
     this record neither commissions nor implies any of them.
```

## Anti-Pattern Evaluation

The commissioned anti-pattern set, evaluated explicitly:

```text
Placement As Authority           NOT PRESENT — placement decisions
                                 are operational acts, never
                                 governance outcomes; no placement
                                 decision exercises an authority
                                 instrument; records never confer
                                 authority; governance always
                                 outranks (D-1, D-6, D-9)

Placement As Trust               NOT PRESENT — trust posture is a
                                 prohibited input (D-2x); placement
                                 acts are observations, never trust
                                 evidence of their own motion; no
                                 intra-fabric trust relation exists
                                 to proxy (D-9, AR-7)

Placement As Membership          NOT PRESENT — membership doctrine is
                                 consumed read-only; membership never
                                 assigns, locates, hydrates, caches
                                 or replicates; placement never
                                 grants, denies or infers membership
                                 (D-9, ADR-0143 AB-05 consumed)

Placement As Governance          NOT PRESENT — placement actions are
                                 Fabric operations; the decision
                                 hierarchy fixes governance above
                                 policy; no policy interprets a
                                 governance constraint; destructive
                                 operations remain governance-bound
                                 without exception (D-6, D-9)

Placement As Visibility          NOT PRESENT — visibility
                                 determinations are prohibited
                                 inputs; placement never gates,
                                 widens or narrows visibility;
                                 replica presence is never a grant
                                 and absence never a denial (D-2y,
                                 D-9)

Locality As Visibility           NOT PRESENT — knowledge locality is
                                 classified a placement dimension
                                 with the explicit prohibition:
                                 never visibility, never ownership,
                                 never a semantic partition; the
                                 operational/semantic boundary is
                                 ratified doctrine (D-3)

Policy As Authority              NOT PRESENT — a placement policy is
                                 a recorded operational construct,
                                 not an instrument of authority; the
                                 governance category is constraint
                                 inheritance; the policy engine is
                                 never an authority holder (D-6)

Traversal As Governance          NOT PRESENT — budgets constrain
                                 execution cost, never correctness,
                                 visibility, trust or governance;
                                 exhaustion follows degrade-or-
                                 suspend, never silent truncation;
                                 budgets are not filters (D-8)

Contract Authority Duplication   NOT PRESENT — ADR-0140 remains the
                                 sole contract authority; no new
                                 record class is granted; placement
                                 policy, replication-set, budget and
                                 locality records classify as
                                 retained-operational under
                                 ADR-0136's grades with a recorded
                                 no-load-bearing-dependency
                                 derivation (D-6, D-8, D-11, AR-3)

Silent Concern Closure           NOT PRESENT — five resolutions under
                                 existing ownership (ADR-0142 D-9;
                                 ADR-0129 D-10 terminating); zero new
                                 routes; F10-FC2, F10-FC3 and F10-FC4
                                 preserved deferred by name with
                                 unchanged ownership; all other
                                 concerns preserved where their
                                 owning records leave them (D-11, F-5)

Premature Closure Of F10-FC2     NOT PRESENT — global placement
                                 optimisation explicitly preserved
                                 deferred by name; this record authors
                                 the framework it would compose with,
                                 pre-empts nothing (D-11, AR-9, F-9)

Premature Closure Of F10-FC3     NOT PRESENT — knowledge distribution
                                 networks explicitly preserved
                                 deferred by name; replication-set
                                 doctrine is the internal mechanism,
                                 not a KDN resolution (D-5, D-11)

Premature Closure Of F10-FC4     NOT PRESENT — autonomous mesh
                                 placement explicitly preserved
                                 deferred by name; continuous
                                 rebalancing here is policy-executed
                                 under the framework, categorically
                                 distinct from autonomous placement
                                 (D-7, D-11)
```

Special review emphasis (commission-directed): Placement As Authority
is addressed structurally by D-9's negation set and D-6's decision
hierarchy; Placement As Trust by D-2's prohibited-input list and
D-9's observation discipline; Placement As Membership by D-9's
read-only consumption posture; Placement As Governance by D-6's
special verification and D-9's operation-class posture; Locality As
Visibility by D-3's classifications and prohibition; Policy As
Authority by D-6's records-never-confer posture; Traversal As
Governance by D-8's not-list and degrade-or-suspend behaviour.

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 D-6/D-7/D-9 (Controlled ADR Reconciliation Pass), executing ACA-08 conditions AC-08-3 and AC-08-4 (conflicts ADR-C15 / ADR-C14 as applicable). Addendum-only: the body of this ADR above is preserved unaltered as historical record.*

### ACA-09 D-7 Enhancement — Placement Doctrine Extension To Registry, Evolution, Maturity And Dissonance Artefacts (ADR-C14)

**Authority and conflict.** ACA-08 conflict ADR-C14 (Medium) recorded
that this record's placement and replication doctrine was scoped to the
knowledge artefact classes and did not address Registry Artefacts,
Evolution Artefacts, Maturity Artefacts or Dissonance Artefacts. ECOS-F
ACA-09 D-7 authorises this record to execute the enhancement work
identified by ADR-C14, incorporating those artefact families into
placement and replication doctrine. This annotation records the
extension as determinations of this annotation — it edits no ratified
determination, grants no record class (ADR-0140 remains the sole
contract authority), makes no ownership change and alters no ratified
behaviour.

**D-5c extension — per-class replication scoping (recorded
determination).** D-5c's per-class scoping (assertions replicate
broadly; relationships and engrams per mesh placement policy;
collections per their governance constraints; Replication Sets internal
fabric constructs carrying no contract grade; threshold values policy,
not doctrine) is extended as follows:

```text
Registry Artefacts       replicate per their governance
                         constraints (the collections
                         pattern of D-5c), within IA-09
                         §2.6's Distribution Principle —
                         hydrated, replicated, cached,
                         relocated and stewarded according
                         to policy — and IA-09 N3's
                         requirement of participation in
                         Placement, Hydration, Replication,
                         Stewardship and Re-Evaluation
                         according to policy

Evolution Artefacts      (Evolution State, Evolution
                         Evidence, Evolution Candidate,
                         Maturity Evidence, Maturity
                         Candidate, Dissonance Evidence,
                         Dissonance Candidate — canonical
                         record classes per ACA-09
                         D-3/D-4/D-5) replicate per mesh
                         placement policy within IA-09
                         §13.4 — replication, hydration and
                         stewardship in the same manner as
                         other Mesh Artefacts — and IA-09 N3
```

This scoping is placement evaluation over already-granted record
classes; it grants no contract class and creates no Replication Set
semantics beyond D-5c's ratified internal constructs. Threshold values
remain policy, not doctrine.

**Evolution State reconstructability posture (recorded determination).**
Consistent with IA-09 §13.3 and N4 (Evolution Artefacts globally
addressable within the Fabric) and IA-09 N3 (participation in Placement,
Hydration, Replication, Stewardship and Re-Evaluation according to
policy):

```text
E-1  Evolution State remains globally addressable
     regardless of where placement puts it (ADR-0142
     R-1 consumed; IA-09 §13.3/N4); placement never
     conditions addressability

E-2  Evolution State's replication scoping carries a
     survivability posture: its reconstructability
     from its recorded Evolution Evidence and inputs
     is treated as resilience-category material under
     D-6's ratified precedence order — resilience
     (survivability) outranks every optimisation
     motive — so replication reduction never proceeds
     past the point the owning evolution doctrine
     (IA-09 §13; Foundations C-R3's canonical flow)
     requires for reconstruction. The detailed
     reconstructability mechanics remain owned by the
     evolution records, not authored here; this
     annotation records the placement-side posture
     only

E-3  placement composes with, and never redefines,
     the evolution semantics: no placement decision
     alters what an Evolution State records,
     re-evaluates a recorded evolution posture or
     re-derives evolution state (the ADR-0137 recovery
     doctrine and the ADR-0136 integrity floor
     consumed unchanged)
```

**D-2d extension — knowledge-state input surface (recorded
determination).** D-2d's knowledge-state input (hydration state,
replication state, tier state and the recorded lifecycle surfaces, as
classified under ADR-0136's grades) is extended to cover the recorded
surfaces of Registry Artefacts and Evolution Artefacts: placement
policies may evaluate the hydration, replication, tier and recorded
lifecycle surfaces of those classes as placement inputs, consumed
read-only, at the structure grade the owning records provide. The
prohibited-input set (D-2x, D-2y, D-2z) is unchanged: no trust posture,
visibility determination or authority state enters placement through
this extension, and the extension grants placement no authority over
Registry or Evolution governance.

**Dormancy × tier × placement interplay (recorded determination).** IA-08
§11.2 ratifies that "Dormancy is a Lifecycle State. Dormancy is not a
Maturity State." (§11.3's examples — High Maturity + Dormant and Low
Maturity + Dormant — are both valid states). The interplay determination:

```text
Dormancy composes with ADR-0136's six-state lifecycle
and five storage tiers without collapsing the
vocabularies: dormancy is an IA-08 lifecycle posture of
an engram; tier placement and the lifecycle state set
are ADR-0136's. The crosswalk between the dormancy
vocabulary and the ADR-0136 lifecycle vocabulary is
recorded under ACA-09 D-8 (ADR-0122 and ADR-0136 —
Dormancy, Hydration, Rehydration and Lifecycle
Crosswalks) and is cross-referenced here, not executed
here; until that crosswalk is ratified, placement
composes the surfaces without deriving one from another.

Placement treatment: a dormant artefact's tier state and
placement remain governed by placement policy under D-5
— the replication-reduction and resumption policies
ADR-0143 D-5 deferred are placement policy and are
operational — and the pause-is-not-cancel discipline is
consumed unchanged. Dormancy never changes membership
standing, ownership, authority, visibility, governance
jurisdiction or addressability (ADR-0143 D-5; ADR-0142
R-1 and D-4 consumed).

Independence discipline: placement never infers maturity
from dormancy (IA-08 §11.2: dormancy is not a maturity
state), never infers dormancy from tier state, and never
derives lifecycle state from dormancy — the three
surfaces remain independent vocabularies consumed at
their own grades; no placement policy may be authored or
read as collapsing them.
```

**Maturity Evidence and Dissonance Evidence replication × ADR-0137
preservation composition (recorded determination).** Maturity Evidence
and Dissonance Evidence are canonical record classes (ACA-09 D-4/D-5,
ownership IA-08 per ACA-07 D-2). Their replication composes with
ADR-0137's preservation doctrine as consumed throughout this record:
recorded state is authoritative state; recovery restores recorded state
and never re-evaluates it. Accordingly, replication of these evidence
classes is availability and survivability acquisition over recorded
state — no replication, recovery-placement or hydration act re-computes,
re-evaluates or re-derives Maturity or Dissonance posture; the recorded
evidence is what replicates and what recovery restores. The ADR-0136
integrity floor (D-5, consumed verbatim) applies without exception:
removing or rewriting recorded evidence history is in the invalid
optimisation set.

**Authorities consumed by reference.** ECOS-F ACA-09 D-7 (the
authorisation re ACA-08 ADR-C14), D-8 (ADR-0122/ADR-0136
Dormancy/Hydration/Rehydration/Lifecycle Crosswalks — cross-referenced,
not executed) and D-3/D-4/D-5 (the record-class grants this extension
composes over); IA-09 §2.6 (Distribution Principle — hydrated,
replicated, cached, relocated, stewarded according to policy), §13
(Evolution Artefacts In The Mesh — §13.3 global addressability, §13.4
stewardship in the same manner as other Mesh Artefacts), N3 (Mesh
Artefact Requirement) and N4 (Evolution Artefact Requirement); IA-08 §11
(Lifecycle Relationship — §11.1 lifecycle independence, §11.2 Dormancy
Principle, §11.3 dormancy × maturity composition examples); ADR-0137
(recorded state = authoritative state; recovery never re-evaluates);
ADR-0136 (three-grade record classification, integrity floor, lifecycle
and tier vocabularies).

**Boundary note.** This annotation creates no contract-register
obligation: no new record class is granted here, and the F-F-class
contracts owed by ADR-0140's F-4 follow-on remain the sole contract
surface for the new classes (the tracking note is recorded in ADR-0140's
annotation under ACA-08 condition AC-08-5). D-11's "no contract-register
entries owed by this record" posture stands unchanged.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-09 D-6/D-7/D-9; Review basis
ACA-08 execution record (ADR-C14/ADR-C15, G-2, O3); Mutation type:
addendum only, zero body-text changes.
