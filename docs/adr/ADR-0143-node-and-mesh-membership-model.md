DF-B
Node And Mesh Membership Model

Status: Ratified
 Date: 2026-11-13
 Category: Knowledge Fabric Architecture — Node And Mesh Membership Model
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0124 (Governance Stewardship Model); ADR-0126 (Discovery Model); ADR-0129 (Distributed Discovery Model); ADR-0130 (Federated Discovery Exchange Model); ADR-0133 (Visibility Model); ADR-0134 (Federation Trust and Governance Alignment Model); ADR-0135 (Bridge Lattice Pattern); ADR-0136 (Knowledge Lifecycle and Storage Tiering); ADR-0137 (Preservation, Snapshot, Backup and Recovery); ADR-0138 (Operational Governance and Knowledge Health); ADR-0140 (Canonical Lattice Object Schema); ADR-0141 (Governance Framework Implementation Form); ADR-0142 (Distributed Fabric Foundations)
 Blocks: None (DF-C (Placement Policy Framework) is a successor consumer bounded by Determination 11 and is not commissioned herein; the second implementation-feasibility assessment and the Canonical Contract Register consume this record as downstream consumers)
 Source Candidate: .fugue/work/adr-candidates/DF-B-node-and-mesh-membership-model.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-13)
 Numbering: Promoted as ADR-0143; DF-B is the working label recorded by the register's Recommissioned Concern entry (formerly registered as CAND-0135; no content transfer — see Numbering Note)
**Provenance:**
  Origin: authority-act (ECOS-F — ECOS-ecosystem-expansion)
  Source Refs:
    - ECOS-F Architecture Authority Commission Act — Stage 5 Commission, DF-B Node And Mesh Membership Model (ECOS-F Architecture Authority, 2026-11-12) — the authorising commission for this authoring under the Post-ADR-0138 Architecture Completion Phase following Stage 1 (ADR-0139), Stage 2 (ADR-0140), Stage 3 (ADR-0141) and Stage 4 (ADR-0142); commissions the node and mesh membership model with working label DF-B and expected promotion ADR-0143; directs commission questions CQ-01…CQ-11 (membership identity; node lifecycle model; mesh membership semantics; mesh discovery model resolving F10-OQ2; sleep and dormancy semantics resolving F10-OQ7; membership and governance composition; membership and trust composition; membership and bridge composition; contract architecture; implementation neutrality; successors and routing); authority boundaries AB-01…AB-06 (no redefinition of ADR-0124/ADR-0134/ADR-0140/ADR-0141/ADR-0142 or any ratified authority; no governance/trust/contract/knowledge authority created; no placement policy, topology policy, identity-provider architecture, network architecture or transport protocol doctrine authored; no databases/queues/networks/protocols/cloud providers/programming languages/deployment technologies selected; Membership ≠ Authority, Membership ≠ Trust, Membership ≠ Visibility, Membership ≠ Placement preserved without exception; no silent concern closure, successor venue creation or ownership reassignment without explicit authority); the special authoring scrutiny set Membership As Authority, Membership As Trust, Membership As Placement, Membership As Capability, Membership As Governance, Participation As Ownership; and the anti-pattern set Membership As Authority, Membership As Trust, Membership As Governance, Membership As Visibility, Membership As Placement, Participation As Ownership, Capability Advertisement Becoming Membership, Topology Becoming Membership, Contract Authority Duplication, Silent Concern Closure; serial commissioning — DF-C is not commissioned by implication
    - ECOS-F Architecture Authority Directive — Post-ADR-0138 Architecture Completion Phase (2026-11-12) — places the distributed fabric track in the priority architecture set; ADR-0142 deliberately established identity, advertisement and foundation before membership, preserving the layering this record consumes
    - Register Reconciliation Act 2026-01 (ECOS-F Architecture Authority) — reconciliation act; serial single-candidate commissioning; DF-B recorded as a Recommissioned Concern — formerly registered as CAND-0135 under the Group DF title, that candidate number now identifying the ratified ADR-0130 Federated Discovery Exchange Model, with no content transfer implied; attached F10-OQ items returned to Unassigned status with no automatic ownership transfer; ownership of F10-OQ2 and F10-OQ7 subsequently routed to DF-B by ADR-0142 Determination 9
    - `docs/adr/ADR-0142-distributed-fabric-foundations.md` (ratified — Stage 4; the primary consumed record and the foundation this record composes onto: D-1 the One Logical Knowledge Fabric / Many Physical Nodes model with the ecosystem position; D-2 the responsibility model — R-2 the capability advertisement substrate, R-8 graceful degradation, R-9 logical continuity whose join/retirement mechanics are explicitly this record's, the closed five-capability set with whole-MCD advertisement granularity (F9-FC9 resolved), the Authoritative Knowledge Model with the Mesh Authority Principle whose admission trigger is explicitly routed to this record (MN-3), and the non-responsibility N-1 naming membership doctrine as DF-B's; D-3 the boundary doctrine Fabric routes. Fabric does not decide.; D-4 the identity model — Fabric Id, Node Id, Mesh and Location with node lifecycle, leases, membership states and participation mechanics explicitly deferred to this record and identity issuance deferred to F10-OQ1/F10-FC8; D-8 FF-A identity constructs and FF-B Capability Advertisement Record with the advertisement lifecycle mechanics explicitly deferred to this record's membership doctrine; D-9 the routing ledger — F10-OQ2 and F10-OQ7 routed to DF-B with recorded justification, F10-OQ3…OQ6 and F9-FC10 routed to DF-C, seventeen concerns preserved deferred; D-10 implementation neutrality with the invariant/mechanics split; D-11 DF-B bounded as successor consumer — consumes the identity model, FF-B and the continuity invariant, may not redefine fabric identity, the capability set or advertisement granularity without formal amendment; AD-04 the ratified layering placing this record's subject beneath Distributed Fabric Foundations; AD-05 DF-B as successor consumer only, neither commissioned nor implied by ADR-0142)
    - `docs/adr/ADR-0129-distributed-discovery-model.md` (ratified — Discovery Partition = Node-Local Execution Scope Of One Logical Discovery Concern; partition identity = (Discovery Operation, Contributing Node Capability Participation); partitions are dynamic, following capability advertisement AND availability — the availability side of that conjunction is the node standing this record ratifies; execution occurs where the Discovery capability is advertised with semantics invariant under distribution; failure semantics degrade-or-suspend — provenance-complete subset completion or suspension, never silent visibility widening or filter weakening; absence is safe — no absent node was ever a source of visibility and unavailability is recorded as unavailability, never laundered into denial or grant; the single-logical-fabric doctrine preserved; F9-FC9 ownership routed to ADR-0142 and resolved there; F9-FC10 routed to the placement-policy ADR)
    - `docs/adr/ADR-0134-federation-trust-and-governance-alignment-model.md` (ratified — trust as a governed, per-fabric posture of capability confidence between fabrics, recorded in agreement-anchored Trust Posture Records; Not Transitive; evaluation at use under the current record state, event-bound, never cached past an event, per-fabric, fail-closed; the five-level directed trust taxonomy; the Trust Event taxonomy (Established, Reassessed, Adjusted, Suspended, Terminated) with the Event Co-Occurrence Discipline; Determination 12's successor contract consumed verbatim — DF-B read-only: membership changes are candidate Reassessed-event evidence (a leaving member's posture is governance business); membership semantics themselves are DF-B's; Not Derived From Observation Alone — observations are never trust evidence of their own motion)
    - `docs/adr/ADR-0135-bridge-lattice-pattern.md` (ratified — the bridge as a deployment pattern over the ratified exchange doctrine, an instance of the one ratified fabric concept, never a new fabric class; bridge estates carry Fabric Ids and inherit fabric-identity refinement through lineage; Determination 12's successor contract consumed verbatim — DF-B read-only: the membership of a bridge estate, its nodes and operational participants, is DF-B's concern; membership changes are candidate Reassessed-event evidence for the affected legs per the ADR-0134 Determination 12 contract; membership never implies exchange rights (F:11.23); the four governed bridge lifecycle stages and the four-leg posture graph with independent records, independent evaluation and independent capability gates per leg; the bridge is Not A Topology Construct)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — governance as the Authority Fabric; six authority classes exercised through four governing instruments; authority role-based with identity-based attribution; the admissibility/acceptance split; one logical governance surface, many physical locations; "Governance determines what may occur. Services determine how it occurs.")
    - `docs/adr/ADR-0141-governance-framework-implementation-form.md` (ratified — governance implementation form; Governance Acts = Recorded Exercises Of Ratified Authority; Records carry state. Records never confer authority; the S-2 governance distribution posture consumed read-only — fabric identity, membership and placement doctrine determine how one logical governance surface distributes; role and permission mechanics belong to the GOV programme (F7-OQ3))
    - `docs/adr/ADR-0133-visibility-model.md` (ratified — visibility as the governed determination of what may be seen; evaluated at every access under current governance state; requester-relative; never cached past an event; fail-closed; not trust, not an authority, not a permission mechanism)
    - `docs/adr/ADR-0130-federated-discovery-exchange-model.md` (ratified — XB-1…XB-6 boundary composition rules consumed unchanged; per-fabric trust with No Trust Transfer, No Acceptance Transfer, No Authority Federation; exchange modes unratified — F11-OQ2 preserved unchanged)
    - `docs/adr/ADR-0136-knowledge-lifecycle-and-storage-tiering.md` (ratified — the three-grade record classification (contract-grade / retained-operational / ephemeral-derived) with governance records defaulting to contract grade and no governance record ever ephemeral; the D-4 policy-state discipline — state changes recorded as new recorded acts, never silent replacement; storage never decides, never promotes, never expires governance records)
    - `docs/adr/ADR-0137-preservation-snapshot-backup-and-recovery.md` (ratified — recorded state = authoritative state; the never-recomputes doctrine; recovery restores recorded state and never re-evaluates it — the doctrine under which sleep and dormancy preserve fabric state)
    - `docs/adr/ADR-0138-operational-governance-and-knowledge-health.md` (ratified — health as derived observation over ratified record surfaces, decision support never decisions, Not A Governance Outcome; the four operation classes (Knowledge, Preservation, Fabric, Destructive) with exactly-one classification by most consequential effect; destructive operations governance-bound without exception)
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — the seven stewardship services with the Governance Framework owning Trust, RBAC, Classification, Retention Policies, Exchange Policies, Federation Policies and Governance Decisions; membership of the fabric is not among the governance-owned concerns; "Governance determines what may occur. Services determine how it occurs.")
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; the canonical pipeline and fail-closed discipline that discovery operations preserve under any membership state)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (F:10 — the source shared understanding for this record's registered scope: §7/F:10.9 — nodes are dynamic members of the Lattice Fabric, may join, leave, disconnect, reconnect, fail and recover without requiring reconstruction of the Knowledge Fabric; partial failure, temporary partitions and changing topology are normal operational conditions; the membership model Join → Advertise Capabilities → Receive Responsibilities → Lease Renewal → Continue Membership; capability advertisement is independent from node discovery; discovery-mechanism examples — lookup services, introducer nodes, federation services, mesh registries; the fabric must not depend exclusively upon broadcast, multicast or cloud-specific discovery mechanisms; lease model — nodes participate through leasing, lease expiration indicates a node may no longer be reachable, lease renewal indicates continuing participation; F:10.9 finding — membership managed through capability advertisement and lease-based participation rather than static configuration; §15/F:10.22–F:10.25 and the node-lifecycle material — nodes are not permanent members; the lifecycle model of bootstrap, join, operate, suspend, disconnect, reconnect, recover and retire; bootstrap validates required dependencies (configuration, storage, AI providers, governance access, registry access, mesh connectivity, identity) before entering the mesh; nodes join as capability providers rather than infrastructure resources; capabilities determine participation and node type does not; planned suspension involves lease withdrawal, responsibility transfer, replication verification and work draining, and should not result in knowledge loss; disconnect is unplanned loss of contact detected through lease expiry, heartbeat failure or capability loss and is expected behaviour; reconnection involves lease restoration, capability validation, hydration review, replication review and knowledge reconciliation, and reconnection does not imply immediate operational status — reconciliation must complete before normal participation resumes; recovery restores capability rather than ownership — knowledge remains a fabric concern; retirement permanently removes a node through lease withdrawal, responsibility transfer, replication verification, identity retirement and capability withdrawal, and must not create knowledge loss; leases allow the mesh to determine reachability, availability and capability presence, with lease states Active/Expired/Renewed and leases as indicators of participation rather than indicators of health; responsibilities are fabric-managed and may move between nodes — responsibilities belong to the mesh and nodes perform them on its behalf; planned shutdown is progressive — transfer responsibilities, verify replication, drain active workloads, withdraw lease, shutdown; Mesh Sleep — the fabric may enter low-activity states supporting developer environments, test deployments, edge deployments and power-constrained environments, with sleep behaviour of reduce activity, reduce replication, pause re-evaluation, retain knowledge, and the principle that sleep preserves fabric state while reducing operational activity; the Topology Change Principle — topology changes must not alter knowledge authority, availability, semantics, discovery semantics or understanding semantics; Unratified corpus, consumed by reference and never ratified or redefined herein except where this record ratifies a specific finding by citation)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (register state — the DF-B row: Recommissioned Concern per Register Reconciliation Act 2026-01 Determinations 2–3, formerly CAND-0135 under the Group DF title with no content transfer implied; F10-OQ2 and F10-OQ7 returned to Unassigned and subsequently routed to DF-B by ADR-0142 D-9; Source `distributed-fabric-model.md` §7, §15 (F:10.9, F:10.22–10.25); the Decision Summary digest — dynamic members joining, leaving, disconnecting, reconnecting, failing and recovering without fabric reconstruction; lease-based participation with leases indicating participation, not health; pluggable node discovery (lookup services, introducer nodes, federation services, mesh registries — preferred mechanism open, F10-OQ2) with no exclusive dependence on broadcast, multicast or cloud-specific mechanisms; capability advertisement independent from node discovery; the eight-state lifecycle; bootstrap dependency validation; planned suspension/retirement with responsibility transfer, replication verification and work draining so no knowledge is lost; recovery restores capability, not ownership; responsibilities belong to the mesh and move dynamically; nodes join as capability providers, not infrastructure resources; progressive planned shutdown; mesh sleep states supporting developer/test/edge/power-constrained environments with exact semantics undefined (F10-OQ7))
    - `docs/adr/ADR-0139-relationship-storage-representation-and-aggregates.md` (ratified — Stage 1 of the Architecture Completion Phase; Determination 10's successor-contract pattern; the aggregate-stewardship discipline of authoring form without redefining ratified semantics)
    - ECOS-F Lattice Implementation Feasibility Report (post-ADR-0138, 2026-11-12) — implementation-readiness assessment; grades the Distributed Fabric layer (DF-A/B/C) as the ratified-doctrine gap blocking multi-node and multi-estate builds in ratified terms; names lease allocation/renewal/withdrawal machinery, the multi-state runtime with pre-join validation and drain/transfer protocols, the mesh-owned reassignable responsibility registry and pausable background work with state retention as DF-B implementation impact; risk R-3 — the reserved seams are cheap to reserve now and costly to retrofit
  Disposition Authority: (external — recorded at disposition)

The listed references constitute the evidence basis.

Numbering Note: DF-B is the working label recorded by the register's
Recommissioned Concern entry for the Node And Mesh Membership Model
scope, formerly registered as CAND-0135 under the Group DF title — a
number the register now maps to the ratified ADR-0130 Federated
Discovery Exchange Model, with no content transfer between the two
concerns and none implied here. This candidate is drafted against
expected promotion as ADR-0143, the next free corpus identifier, with
the register assignment to be recorded at the Register Reconciliation
Act the Architecture Completion Phase owes.

# DF-B — Node And Mesh Membership Model

## Status

**Ratified.** Authored 2026-11-12 under the ECOS-F Stage 5 Commission
(DF-B — Node And Mesh Membership Model), the authorising authority act
for this authoring under the Post-ADR-0138 Architecture Completion
Phase and the serial commissioning process established by Register
Reconciliation Act 2026-01. The commission follows Stage 4's
ratification of ADR-0142 Distributed Fabric Foundations, which
established fabric identity, responsibility, boundary doctrine,
identity-and-location constructs, capability advertisement and the
fabric-level invariants, and deliberately deferred membership doctrine,
node lifecycle, participation states, join mechanics, lease semantics
and retirement semantics to this record. This candidate is drafted for
quality review, readiness determination and authority disposition
toward expected promotion as ADR-0143. [Body status corrected from
"Draft" under ECOS-F ACA-09 D-9 administrative-drift correction
(ACA-08 ADR-C21); header status Ratified unchanged. 2026-11-18.]

**Numbering lineage.** DF-B is a working label, not a candidate number.
The Node And Mesh Membership Model concern was formerly registered as
CAND-0135 under the Group DF title; Register Reconciliation Act
2026-01 (Determinations 1–3) displaced that entry when CAND-0135 was
re-titled to the Discovery-layer Federated Discovery Exchange Model,
which is now ratified as ADR-0130. No content was transferred between
the two concerns and none is implied here. This record is drafted
against expected promotion as ADR-0143, the next free corpus
identifier, with the register assignment to be recorded at the
Register Reconciliation Act the Architecture Completion Phase owes
(see the Numbering Note).

**Source-grade note.** The registered source for this scope is F:10
§7 and §15 (`distributed-fabric-model.md` F:10.9, F:10.22–F:10.25 and
the §15 node-lifecycle and mesh-sleep material), which is unratified
shared understanding. This record consumes F:10 by reference and
ratifies specific findings by citation only, at the grade each
determination states. Where a finding is ratified here, the
ratification rests on this record's own decision and the commissioned
evidence chain — never on the shared-understanding document's
authority. Where a finding is not ratified, it stands where F:10 and
the reconciliation act leave it.

**Boundary posture.** This candidate consumes ADR-0115 through ADR-0142
unchanged; it answers commission questions CQ-01…CQ-11 within authority
boundaries AB-01…AB-06; it authors no placement policy, no topology
policy, no identity-provider architecture, no network architecture and
no transport protocol doctrine (AB-03); it selects no database, queue,
network, protocol, cloud provider, programming language, deployment
technology or identity provider (AB-04); it creates no governance,
trust, contract or knowledge authority (AB-02); and the boundaries
Membership ≠ Authority, Membership ≠ Trust, Membership ≠ Visibility and
Membership ≠ Placement are preserved structurally throughout (AB-05).

## Context

The ratified corpus now spans twenty-eight records, ADR-0115 through
ADR-0142. Stage 4 ratified the distributed fabric foundations: one
logical Knowledge Fabric over many physical nodes, with a ratified
identity model (Fabric Id, Node Id, Mesh, Location), a closed
five-capability set advertised at whole-Minimum-Capability-Definition
granularity through the FF-B Capability Advertisement Record, the
boundary doctrine "Fabric routes. Fabric does not decide.", and the
fabric invariants — global addressability, semantic invariance under
topology change, graceful degradation and logical continuity through
node join, failure, recovery and retirement events.

ADR-0142 ratified that continuity invariant while explicitly deferring
its mechanics: "Continuity is a fabric invariant; the mechanics of join
and retirement are DF-B's." It likewise deferred node lifecycle, leases,
membership states and participation mechanics (D-4), the advertisement
lifecycle (D-8), and it routed two open questions to this record with
recorded justification (D-9):

- F10-OQ2 — the mesh discovery mechanism (registry lookup, introducer
  nodes, federation services, hybrid): discovery of nodes is membership
  mechanics, and capability advertisement is independent from node
  discovery — an independence preserved here.
- F10-OQ7 — mesh sleep semantics: sleep is a membership and
  participation state concern.

Three ratified contracts also hang on membership semantics that do not
yet exist:

- ADR-0129's partitions follow capability advertisement **and
  availability**. Advertisement is ratified (FF-B). Availability — what
  makes a node available, participating, suspended or gone — is not.
  The driving input of the ratified partition doctrine is half
  unratified.
- ADR-0134 Determination 12 and ADR-0135 Determination 12 both consume
  DF-B read-only with the same contract: membership changes are
  candidate Reassessed-event evidence — a leaving member's posture is
  governance business. For that contract to operate, membership changes
  must have a recorded referent; no durable membership record exists.
- ADR-0142's promotion applied the MN-3 correction, recording that the
  mesh-admission trigger — the point at which the fabric's stewardship
  assumption attaches to an artefact under the Mesh Authority
  Principle — is membership doctrine routed to this record.

The implementation-feasibility assessment grades the membership seam as
part of the distributed-doctrine gap blocking multi-node builds: lease
machinery, the multi-state runtime, the mesh-owned responsibility
registry and pausable background work are all named implementation
impacts awaiting ratified semantics. Risk R-3 applies: the seams are
cheap to reserve now and costly to retrofit.

DF-C (Placement Policy Framework) remains uncommissioned. The
commission establishes membership only; placement, hydration, caching,
replication and their policies remain DF-C's, and this record authors
none of them.

## Problem Statement

Multiple ratified records and routed concerns depend on membership
semantics no ratified record defines:

1. **Membership standing is consumed but unratified.** ADR-0129's
   partitions follow capability advertisement and availability; ADR-0134
   and ADR-0135 both consume membership changes as trust-event evidence;
   ADR-0142's continuity invariant assumes nodes join, fail, recover and
   retire. None of these records defines what membership *is* — what it
   means for a node to belong to the fabric, how standing relates to
   identity, participation and authority, or when a node is considered
   participating.

2. **The node lifecycle is unratified.** The corpus names the events —
   join, suspend, disconnect, reconnect, recover, retire — but no
   ratified record defines the state model, the transition disciplines,
   the distinction between planned and unplanned withdrawal, or the
   reconciliation obligation before resumption. Left to invention, each
   implementation would define its own lifecycle, and the availability
   input of ADR-0129's partition doctrine would drift per deployment.

3. **F10-OQ2 (mesh discovery) is routed here unresolved.** F:10 records
   that discovery mechanisms are plural and that the fabric must not
   depend exclusively on broadcast, multicast or cloud-specific
   mechanisms — but no ratified record defines the discovery
   architecture, the relationship between discovery and membership, or
   what discovery does and does not confer.

4. **F10-OQ7 (mesh sleep) is routed here unresolved.** Developer, test,
   edge and power-constrained deployments need ratified low-activity
   semantics. Without them, implementations will invent sleep behaviour
   — and the highest-risk invention is sleep that silently weakens
   ratified gates: paused re-evaluation read as cancelled obligations,
   or reduced availability laundered into semantic change.

5. **The membership-evidence contracts hang.** ADR-0134's Determination
   12 contract (membership changes as candidate Reassessed-event
   evidence) and ADR-0135's (bridge-estate membership changes as
   evidence for the affected legs) require a durable referent for
   membership standing and its changes. Without one, the trust-event
   discipline cannot cite what it consumed.

6. **The advertisement lifecycle is deferred here.** ADR-0142 D-8
   ratifies the Capability Advertisement Record's structure and
   granularity but explicitly defers its lifecycle mechanics — when it
   is created during join, renewed during operate, withdrawn during
   retirement — to this record's membership doctrine.

7. **The mesh-admission trigger is routed here.** The Mesh Authority
   Principle attaches fabric stewardship to artefacts once they enter
   the mesh. ADR-0142 ratified the invariant that applies from admission
   onward and routed the admission event itself to this record.

Left unresolved, each implementer of a multi-node deployment must
invent membership standing, lifecycle semantics, discovery mechanics,
sleep behaviour and the admission trigger — precisely the seams where
invention most plausibly leaks the boundaries the commission protects:
membership that confers authority is a governance authority; membership
read as trust is a trust proxy; membership that assigns placement is
placement policy; participation read as ownership contradicts the
ratified Authoritative Knowledge Model.

## Decision Drivers

```text
DD-1    Dynamic membership — F:10.9: nodes are dynamic members that
        join, leave, disconnect, reconnect, fail and recover without
        requiring reconstruction of the Knowledge Fabric (ratified by
        citation here); partial failure, temporary partitions and
        changing topology are normal operational conditions

DD-2    Lease-based participation, not static configuration — F:10.9/
        F:10.23: membership is managed through capability advertisement
        and lease-based participation rather than static configuration
        (ratified by citation here); leases indicate participation,
        not health

DD-3    Capabilities determine participation — F:10.2, ratified at
        ADR-0142: nodes advertise capabilities rather than roles; node
        type does not determine participation; the closed five-capability
        set and whole-MCD advertisement granularity are already ratified
        and are consumed, never redefined

DD-4    Successor contracts are waiting — ADR-0142 D-9 (F10-OQ2/OQ7
        routed here with justification), ADR-0142 D-4/D-8 (lifecycle,
        lease, advertisement-lifecycle and participation mechanics
        deferred here), ADR-0142 MN-3 (the mesh-admission trigger routed
        here), ADR-0134 D-12 and ADR-0135 D-12 (membership changes as
        candidate Reassessed-event evidence, consumed read-only) all
        name this record as the venue that authors the missing
        membership semantics

DD-5    Serial commissioning — the commission establishes membership
        only: no placement policy (DF-C), no topology policy, no
        identity-provider architecture; DF-C is not commissioned by
        implication

DD-6    Authority boundaries — membership creates no governance, trust,
        contract or knowledge authority; Membership ≠ Authority,
        Membership ≠ Trust, Membership ≠ Visibility, Membership ≠
        Placement preserved without exception (AB-02, AB-05)

DD-7    Contract discipline — ADR-0140 is the sole contract authority;
        any record class ratified here is granted by this record under
        the Inventory Closed By Derivation rule and is consumed by
        ADR-0140's contract architecture, never competing with it
        (CQ-09)

DD-8    Implementation neutrality — protocol, transport, platform and
        runtime neutrality while remaining architecturally meaningful
        (CQ-10); the invariant/mechanics split ratified at ADR-0142
        D-10 is consumed and extended to membership mechanics

DD-9    Continuity without reconstruction — ADR-0142's R-9 logical
        continuity invariant is consumed; the join/retirement mechanics
        that realise it are authored here at behaviour grade without
        redefining the invariant

DD-10   Routing without closure — two resolutions under existing
        ownership, no new routes, all other concerns preserved where
        ADR-0142 D-9 left them; no silent closure, no venue creation,
        no ownership reassignment (AB-06)
```

## Options Considered

Four architectural postures for what "Node And Mesh Membership Model"
should ratify were considered.

```text
Option A — Lease-Based Membership With Recorded Standing

  Ratify membership as recognised standing in the fabric instance,
  recorded in durable membership records, exercised through lease-based
  participation with a closed lifecycle state set; ratify the mesh
  discovery model as a closed discovery-mode set with operational
  selection; ratify sleep and dormancy as planned participation grades
  distinct from failure and retirement; ratify the composition doctrine
  with governance, trust and bridge architecture; grant exactly one new
  record class (the Membership Record) under Inventory Closed By
  Derivation; author the advertisement lifecycle. Defer placement and
  responsibility-assignment policy to DF-C.

  Satisfies: DD-1…DD-10. Discharges every routed concern (F10-OQ2,
  F10-OQ7) and every deferred dependency (lifecycle, lease, admission
  trigger, advertisement lifecycle) without authoring deferred doctrine.
  Smallest ratification surface consistent with the commission.

Option B — Advertisement-Constituted Membership

  Ratify no separate membership structure: a node is a member exactly
  while its Capability Advertisement Record is Active under a live
  lease; membership state is carried as advertisement state.

  Rejected as the commissioned posture: it collapses capability
  declaration into estate standing. The advertisement's ratified state
  set (Active / Withdrawn) cannot carry membership states (planned
  withdrawal, dormancy, unreachable, retiring, retired) without
  redefining FF-B, which this record may not do (AB-01). It makes lease
  expiry silently terminate membership standing — destroying the
  durable referent the ADR-0134/ADR-0135 evidence contracts require and
  contradicting the no-silent-termination discipline. It also binds
  membership to capability content, so a member that withdraws all
  capabilities would cease to be a member — conflating Membership with
  Capability Advertisement against the commission's explicit
  distinction (CQ-03).

Option C — Static Membership Configuration

  Ratify membership as a configured roster: nodes are members by
  administrative configuration; leases and advertisements are
  operational hints without standing.

  Rejected: it contradicts F:10.9/F:10.23's lease-driven membership
  (ratified by citation here) and the dynamic-membership doctrine
  DD-1. A static roster freezes the fabric's participation set as
  configuration, breaking graceful join, leave and recovery, and it
  makes availability an administrative assertion rather than an
  observable participation state — undermining ADR-0129's dynamic
  partition doctrine.

Option D — Governance-Administered Membership

  Ratify membership as a governance concern: joins, state changes and
  retirements are governance acts exercised through ADR-0124's
  instruments and recorded through ADR-0141's form structures.

  Rejected as the commissioned posture: it creates a new governance
  surface (AB-02). Membership is fabric participation doctrine — the
  estate-participation boundary — not a governance instrument; no
  ratified record places membership among governance's owned concerns
  (ADR-0115's seam map does not). Governance composes over membership
  where governance-relevant (destructive operations per ADR-0138;
  bridge-estate membership changes as trust-event evidence) but the
  membership machinery itself is not a governance act: ADR-0142's MN-2
  posture applies — the advertisement is a fabric participation
  declaration, not an exercise of governance authority, and membership
  records inherit that posture.
```

Option A is selected.

## Decision

Eleven determinations are ratified, numbered D-1 through D-11 at 1:1
with commission questions CQ-01 through CQ-11.

### Determination 1 — Membership Identity (CQ-01)

```text
D-1    The ratified membership identity model:

       What it means for a node to belong to the fabric
         A node belongs to the fabric when it holds recognised
         membership standing in that fabric instance: the fabric
         acknowledges the node as a participant of the estate, the
         node's recorded acts are fabric acts recorded in ratified
         fabric surfaces, and the fabric's ratified invariants protect
         the node's contributions. Belonging is a standing, not a
         capability, not an authority and not a trust posture.

       The four-concept model (CQ-01's required distinctions):

         Identity — the Node Id (ADR-0142 D-4, FF-A) is a stable
           identity construct denoting one node. Identity is
           participation-independent: the Node Id denotes the same
           node in every membership state, and identity never changes
           meaning with participation state. Identity issuance
           mechanics remain deferred (F10-OQ1/F10-FC8, unchanged).

         Membership — the fabric's recognised standing of a node as a
           participant of the estate. Membership is recorded standing
           (D-9, FF-C), is stateful through the closed state set
           (D-2), attaches to the fabric instance through the Fabric
           Id, persists across planned withdrawal, dormancy and
           unplanned unreachability, and ends only through recorded
           retirement (D-2). Membership is the estate-participation
           boundary: it determines who is part of the estate at all.

         Participation — the live exercise of advertised capabilities
           within the mesh. Participation is an operational condition
           constituted by the conjunction of: membership standing in a
           participating state, an Active capability advertisement
           (FF-B), a held lease (D-2), and reachability. Participation
           can be interrupted and restored without membership changing
           (D-2, D-5).

         Authority — never conferred by any of the above. Authority
           remains role-based with identity-based attribution per
           ADR-0124; membership grants no authority class, no
           governance role and no decision right (D-6). A member node
           holds the capacity to participate within the ratified
           doctrine; participation capacity is not authority, and
           every governed action a member performs still evaluates
           under the ratified governance doctrine.

       Verified negations
         Membership ≠ Authority   membership standing confers no
                                  authority class, no governance
                                  instrument and no decision right
                                  (AB-05, D-6)
         Membership ≠ Trust       membership state is never a trust
                                  posture or trust input (D-7)
         Membership ≠ Visibility  membership never widens, narrows or
                                  defines visibility (D-3)
         Membership ≠ Placement   membership never assigns, locates or
                                  places (D-11; placement is DF-C's)
         Membership ≠ Capability  membership standing and capability
           Advertisement          advertisement are distinct structures
                                  with distinct concerns (D-3, D-9)
         Membership ≠ Health      membership state is a source surface
                                  for observation per ADR-0138, never a
                                  health decision; leases indicate
                                  participation, not health (F:10.15,
                                  ratified by citation)
```

Grade: **Settled** (CQ-01 answered; identity, membership, participation
and authority distinguished with explicit negations; the four-concept
model is the load-bearing distinction every later determination composes
against).

### Determination 2 — Node Lifecycle Model (CQ-02)

```text
D-2    The ratified node lifecycle model.

       Bootstrap (pre-membership preparation phase)
         A node prepares for participation by validating its required
         dependencies before entering the mesh (F:10.15 bootstrap
         material, ratified by citation at behaviour grade): node-local
         configuration, storage, provider access, governance access,
         registry access, mesh connectivity and identity establishment.
         Bootstrap is not a membership state: the node is not yet a
         member. Bootstrap outcome is Ready To Join or Not Ready; a
         failed bootstrap creates no membership record (fail-closed).
         Which dependencies a deployment requires is operational
         posture; that bootstrap precedes join is doctrine. The
         registry-access dependency composes with the deferred
         F10-OQ1/F10-FC8 registry venue: no registry artefact or venue
         is created or presumed by this record (D-9), and the
         dependency is operationally provisioned until that venue
         exists, in the same posture as identity establishment (D-10).

       The closed membership state set (seven states):

         Joining    the join process is executing: mesh discovery
                    (D-4), identity recognition, capability
                    advertisement (FF-B), lease allocation and mesh
                    validation (F:10.15 join activities, ratified by
                    citation at behaviour grade). The node is not yet a
                    participating member; a failed or abandoned join
                    leaves no membership standing.

         Operating  full participation: membership held, advertisement
                    Active, lease held, capabilities exercised. The
                    node joins the fabric as a capability provider
                    rather than an infrastructure resource (F:10.15,
                    ratified by citation).

         Sleeping   planned reduced-activity participation (D-5):
                    membership retained, knowledge retained,
                    operational activity reduced per the sleep
                    discipline.

         Dormant    planned quiescence (D-5): membership retained,
                    participation withdrawn — lease withdrawn and
                    advertisement Withdrawn (a withdrawal event per
                    FF-B's never-empty rule); the node may wake and
                    re-participate without a new join.

         Unreachable  unplanned loss of contact — disconnect or
                    failure (D-5): membership retained, participation
                    interrupted, detected through lease expiry,
                    heartbeat failure or capability loss (F:10.15,
                    ratified by citation). An expected condition, not
                    an error state.

         Retiring   the recorded retirement process is executing
                    (D-5): responsibility transfer, replication
                    verification, work draining, advertisement
                    withdrawal, lease withdrawal and membership-record
                    retirement per the progressive planned-shutdown
                    discipline.

         Retired    terminal: membership ended by recorded retirement.
                    The node no longer participates. Retirement never
                    creates knowledge loss (F:10.25, ratified by
                    citation); responsibility and replication
                    verification precede completion.

       The set is closed: an eighth state requires formal amendment of
       this record.

       Transition discipline:

         Planned transitions (Operating → Sleeping → Operating;
           Operating ⇄ Dormant; any active state → Retiring → Retired)
           are recorded acts on the membership record (D-9). Planned
           withdrawal is progressive (F:10.15, ratified by citation):
           transfer responsibilities, verify replication, drain active
           work, withdraw the lease, complete the state change — so
           planned suspension and retirement never result in knowledge
           loss (F:10.25, ratified by citation).

         Unplanned transitions (any participating state → Unreachable)
           occur through loss of contact and require no recorded act to
           enter — unreachability is observed, not declared: no
           declaration by the node is required, and the observation of
           loss of contact is itself recorded on the membership record
           as an observed-state entry (the observation is the recorded
           act), preserving ADR-0136 D-4's never-silent-replacement
           discipline. Recovery
           is a transition process, not a state: Reconnect restores
           contact (lease restoration, capability validation, hydration
           and replication review, knowledge reconciliation), and
           reconnection does not imply immediate operational status —
           reconciliation must complete before normal participation
           resumes (F:10.15, ratified by citation). Recovery restores
           capability rather than ownership; knowledge remains a fabric
           concern (F:10.15, ratified by citation).

         Silence is not retirement: lease expiry alone never terminates
           membership (D-3); transition from Unreachable to Retiring
           requires a recorded retirement act under operational policy,
           and where that retirement is destructive its classification
           and governance-binding follow ADR-0138.

       Responsibilities belong to the mesh (F:10.24, ratified by
         citation): replication, hydration, recovery, caching and
         re-evaluation responsibilities are fabric-managed and may move
         between nodes through the lifecycle; nodes perform
         responsibilities on behalf of the mesh. This record ratifies
         the belonging and the movement principle; the assignment and
         reassignment policy — which node carries which responsibility,
         when and why — is placement policy and remains DF-C's (D-11).
         F:10.9's "Receive Responsibilities" stage is realised by that
         DF-C-owned assignment executing under ratified doctrine.

       Lifecycle ≠ membership rights
         Lifecycle state is participation posture, never authority. No
         lifecycle state confers an authority class, a governance role
         or a decision right; every governed action remains governed
         per ADR-0124/0141 regardless of lifecycle state. Lifecycle
         state changes are recorded participation acts on the membership
         record — fabric participation records, not exercises of
         governance authority (D-6, D-9).

       Continuity composition
         ADR-0142's R-9 invariant (logical continuity through node
         join, failure, recovery and retirement while remaining one
         logical Knowledge Fabric) is consumed unchanged; the mechanics
         ratified here — the state set, transition disciplines and
         reconciliation-before-resumption obligation — realise that
         invariant and never redefine it. Nodes join, leave, disconnect,
         reconnect, fail and recover without requiring reconstruction of
         the Knowledge Fabric (F:10.9, ratified by citation).
```

Grade: **Settled** (CQ-02 answered; a closed seven-state lifecycle with
transition disciplines, the planned/unplanned distinction, the
reconciliation obligation, the mesh-owned responsibility principle and
the lifecycle ≠ rights doctrine explicit; F:10.9/F:10.22–F:10.25
ratified by citation at behaviour grade).

### Determination 3 — Mesh Membership Semantics (CQ-03)

```text
D-3    The ratified membership semantics.

       Scope of membership
         Membership standing attaches to the fabric instance through
         the Fabric Id (ADR-0142 D-4): a membership record exists per
         (Fabric Id, Node Id). The mesh is the operational coordination
         context within which participation is exercised (ADR-0142 D-4
         consumed unchanged); membership standing is fabric standing,
         exercised within mesh context. This record assumes the single-
         mesh operational posture the corpus carries (F10-FC1 cross-
         mesh federation deferred, unchanged); the membership model
         precludes nothing but authors no multi-mesh semantics. A node
         may hold membership in more than one fabric instance (for
         example a bridge-leg node); each standing is independent and
         no standing confers anything in another estate (D-8).

       Membership
         A node is a member of a fabric instance when a membership
         record (D-9, FF-C) recognises it in a non-terminal state of
         the closed set (D-2). Membership is the estate-participation
         boundary: it admits the node's recorded acts into the fabric's
         authoritative surfaces and extends the fabric's ratified
         invariants over the node's contributions.

       Non-membership
         A node is not a member when: it has never joined (no
         membership record exists); its join failed or was abandoned
         (no membership record was created — fail-closed); or its
         membership record is Retired (terminal). There is no other
         path out of membership: lease expiry, dormancy, unreachability
         and capability withdrawal never terminate membership standing
         (D-2). Membership ends only through recorded retirement.

       Participating
         A node is considered participating when the conjunction holds:
         membership standing in a participating state (Operating, or
         Sleeping with its retained participation posture per D-5),
         advertisement Active (FF-B), lease held, and reachable. Full
         participation is the Operating state. A Sleeping node
         participates at reduced posture per D-5; a Dormant or
         Unreachable node does not participate while its membership
         standing persists. ADR-0129's partitions follow capability
         advertisement and availability: with this record, both sides
         of that conjunction are ratified — advertisement per FF-B,
         availability per this membership model.

       Membership ≠ Capability Advertisement
         Membership and capability advertisement are distinct
         structures with distinct concerns: membership records standing
         in the estate; the Capability Advertisement Record (FF-B,
         ADR-0142) declares what capabilities the node provides.
         Composing correctly with FF-B: every participating member
         holds an Active advertisement; a member may withdraw all
         capabilities (an advertisement withdrawal event per FF-B's
         never-empty rule) while retaining membership standing — such a
         member is in a non-participating posture (Dormant or Retiring
         per D-2) and remains a member. Capabilities determine what a
         participating member contributes and how ADR-0129's partitions
         form; membership standing determines that the node belongs at
         all. Neither substitutes for the other.

       The lease discipline
         Nodes participate through leasing (F:10.9/F:10.23, ratified by
         citation): lease allocation at join, renewal during
         participation, expiry on loss of contact, withdrawal on planned
         cessation. Leases allow the mesh to determine reachability,
         availability and capability presence (F:10.15, ratified by
         citation); leases are indicators of participation, never of
         health (F:10.15, ratified by citation) and never of authority.
         Lease expiry marks the node Unreachable; it never silently
         terminates membership, never withdraws an advertisement, and
         never alters knowledge semantics. Lease mechanics (intervals,
         protocols, timers) are implementation (D-10); the lease as the
         participation indicator is doctrine.

       Mesh admission (the artefact-admission trigger — discharging the
         ADR-0142 MN-3 route)
         The Mesh Authority Principle (ADR-0142 D-2, ratified there)
         attaches the fabric's stewardship assumption to an artefact
         once it enters the mesh; the admission event itself is
         membership doctrine and is ratified here: an artefact enters
         the mesh when it is recorded into the fabric's authoritative
         knowledge estate by a participating member node under the
         ratified knowledge doctrine (ADR-0115/0116/0118/0122/0125
         consumed unchanged). The membership contribution to that
         definition is the actor condition — admission is effected
         through the recorded act of a participating member; a
         non-member node effects no admission because it holds no
         standing in the estate. Admission is not a governance
         acceptance event: the admissibility/acceptance split (ADR-0124)
         is consumed unchanged — what the artefact may be, and whether
         it is accepted, remain governed per corpus doctrine. From
         admission onward, ADR-0142's ratified invariant applies: the
         fabric assumes responsibility for stewardship and evaluation;
         nodes may author, nodes do not exclusively own.

       Membership and visibility
         Membership determines the contribution set — which nodes'
         contributions exist to be evaluated — and never the visibility
         determination itself. Visibility remains evaluated at every
         access, requester-relative, under current governance state,
         per ADR-0133 consumed unchanged and per ADR-0129's ratified
         per-node enforcement. A node's membership state can change
         which contributions are present; it can never change what any
         evaluated pair may see. Absence is safe (ADR-0129 consumed
         unchanged): no absent node was ever a source of visibility;
         unavailability is recorded as unavailability, never laundered
         into denial or grant. Membership state is never a visibility
         input.
```

Grade: **Settled** (CQ-03 answered; membership, non-membership and
participation defined; Membership ≠ Capability Advertisement explicit
with the FF-B composition; the lease discipline and the mesh-admission
trigger ratified; the visibility boundary preserved; ADR-0142's MN-3
route discharged).

### Determination 4 — Mesh Discovery Model (CQ-04; F10-OQ2 resolved)

```text
D-4    The ratified mesh discovery model. This determination resolves
       F10-OQ2 under the ownership ADR-0142 D-9 routed to this record.

       What mesh discovery is
         Mesh discovery is the membership process by which a node
         locates the fabric's mesh participation context — the fabric
         instance, its coordination surfaces and the participants it
         needs — in order to join (D-2) and, while Operating, to
         maintain contact with the participants its capabilities serve.
         Discovery is a locator process. It finds; it does not admit,
         authorise, trust or place.

       Discovery independence (F:10.9, ratified by citation)
         Capability advertisement is independent from node discovery:
         discovery locates participants; advertisement declares
         capabilities. A node discovers the mesh before it advertises;
         its advertisement is consumed by partition formation
         (ADR-0129) once it participates. Neither process depends on
         the other's mechanics, and neither substitutes for the other.

       The closed discovery-mode set (four modes):

         Registry-Anchored Discovery
           A node locates the mesh through a registry or lookup
           surface that holds mesh locator records. Architectural
           semantics: the registry surface is a locator — it holds
           where the mesh may be found, never who may join, never what
           any participant means and never any authority. The registry
           surface here is architectural (a locator function); the
           RegistryHub ownership question it brushing against remains
           deferred (F10-OQ1/F10-FC8, unchanged) and no registry
           artefact class is created by this record (D-9).

         Introducer-Mediated Discovery
           A joining node is introduced to the mesh by an existing
           participating node acting as introducer. Architectural
           semantics: the introducer is a rendezvous point — a member
           whose participation posture makes it a viable first contact.
           The introducer facilitates; it does not gatekeep: membership
           standing arises only through the ratified join process
           (D-2/D-3), never through an introducer's grant, and an
           introducer confers no authority, no trust and no placement.

         Federation-Carried Discovery
           Contact with a peer fabric estate's participation context is
           located through the ratified cross-fabric doctrine — the
           exchange boundary (ADR-0130 XB-1…XB-6), agreement-anchored
           trust postures (ADR-0134) and bridge estates (ADR-0135).
           Architectural semantics: federation-carried discovery
           locates estates, not members; membership per estate remains
           local to that estate under this same doctrine (D-8), and
           locating an estate confers no exchange rights (ADR-0135
           consumed verbatim).

         Hybrid Discovery
           Any composition of the above modes. A deployment may layer
           modes (for example introducer-mediated first contact with
           registry-anchored refresh); the composition obeys the same
           invariants mode-wise.

       The set is closed: a fifth discovery architecture requires formal
       amendment of this record. The set covers the architectural space
       — infrastructure-anchored location, peer-anchored location,
       estate-anchored location and their composition — and an open set
       would leave discovery semantics to implementer invention.

       Discovery invariants

         No exclusive dependence — the fabric must not depend
           exclusively upon broadcast, multicast or cloud-specific
           discovery mechanisms (F:10.9, ratified by citation). Every
           deployment's discovery posture must include at least one
           ratified mode that does not so depend.

         Discovery confers nothing — locating the mesh, a participant
           or an estate constitutes no membership, no authority, no
           trust and no placement. Membership standing arises only
           through the ratified join process (D-2/D-3).

         Fail-closed discovery — failed or inconclusive discovery
           yields not-joined (or no contact), never a fabricated or
           assumed mesh view; the canonical fail-closed discipline
           (ADR-0126) is consumed unchanged at the discovery boundary.

         Transport neutrality — no discovery transport or protocol is
           selected, named or required (AB-04, D-10); the modes are
           architectural semantics, not wire specifications.

         Single-logical-fabric preservation — discovery never fragments
           fabric identity: what discovery locates is the participation
           context of the one logical fabric (ADR-0142 D-1/D-4
           consumed unchanged).

       Mode selection is operational
         Which mode or composition a deployment selects is an
         operational choice, exactly as topology selection is
         operational under ADR-0142 D-10. The doctrine level ratifies
         the mode set, its per-mode semantics and the invariants; the
         selection is deployment posture. This resolves F10-OQ2: the
         open question asked which mechanism is preferred; the
         architectural answer is that mechanism choice is not a
         doctrine-level selection — the mode set and its invariants are
         ratified, selection is operational, and every ratified mode
         satisfies the corpus's composition requirements.

       F10-OQ2 disposition: RESOLVED by this record (D-4). Owner per
       ADR-0142 D-9: this record. Disposition recorded for the register.
```

Grade: **Settled** (CQ-04 answered; F10-OQ2 resolved under existing
ownership; the discovery-mode set, per-mode semantics, invariants and
the operational-selection posture explicit; no transport or protocol
selected; no registry artefact created).

### Determination 5 — Sleep And Dormancy Semantics (CQ-05; F10-OQ7 resolved)

```text
D-5    The ratified low-activity and terminal-state semantics. This
       determination resolves F10-OQ7 under the ownership ADR-0142 D-9
       routed to this record.

       Sleep (node-level)
         Sleep is a planned reduced-activity participation state (D-2).
         The sleep behaviour set (F:10.15 mesh-sleep material, ratified
         by citation at behaviour grade): reduce activity, reduce
         replication, pause re-evaluation, retain knowledge.

         Sleep disciplines:
           - Membership retained. A sleeping node remains a member; its
             membership record persists in the Sleeping state.
           - Knowledge retained. Sleep preserves fabric state
             (F:10.15, ratified by citation); recorded state is
             authoritative state per ADR-0137, and sleep never deletes,
             recomputes or re-evaluates recorded state.
           - Participation posture. A sleeping node may hold its lease
             and advertisement while reducing background activity, or
             may reduce its participation posture; in either posture it
             is absent from any execution requiring full availability
             unless it is reachable and its advertisement is Active —
             composing with ADR-0129 (partitions follow advertisement
             and availability; absence is safe).
           - Pause is not cancel. Pausing background work (including
             re-evaluation) defers it: the ADR-0132 trigger set is not
             extended by sleep states, no ratified trigger is cancelled
             or weakened, and deferred work executes on wake under the
             unchanged doctrine. Sleep never silently weakens a
             ratified gate, filter, visibility determination or trust
             evaluation (ADR-0142 R-8 consumed unchanged).
           - Planned, not failure. Sleep is a planned state entered
             through a recorded act; it is never an error posture and
             never launders unavailability into semantic change — a
             sleeping node's absence from an execution is
             unavailability, recorded as unavailability (ADR-0129
             consumed unchanged).

       Dormancy
         Dormancy is a planned quiescence state (D-2) at a longer
         horizon than sleep: membership retained; participation
         withdrawn — lease withdrawn and advertisement Withdrawn
         (a withdrawal event per FF-B's never-empty rule; the ratified
         advertisement state set is Active or Withdrawn, consumed
         unchanged); knowledge retained. Wake is re-participation, not
         re-join: lease re-allocation and advertisement re-activation
         under the ratified lifecycle restore the Operating or Sleeping
         state; a new join is never required, because membership
         standing never lapsed. Wake is re-participation under this
         lifecycle; whether it fires the ADR-0132 Node Reconnection
         trigger is determined by ADR-0132's trigger doctrine consumed
         unchanged — this record extends the trigger set in neither
         direction.

       Unreachable
         Unreachable is the unplanned loss-of-contact state (D-2):
         membership retained, participation interrupted, entered by
         observation (lease expiry, heartbeat failure or capability
         loss per F:10.15, ratified by citation) rather than by
         recorded act. Unreachable is an expected condition of a
         distributed fabric (F:10.9/F:10.15, ratified by citation);
         it is not an error state, not a demotion and not a trust
         event. Recovery from Unreachable follows D-2's transition
         discipline: reconnection, reconciliation, then normal
         participation.

       Retired
         Retired is the terminal state (D-2): membership ended through
         the recorded retirement process — responsibility transfer,
         replication verification, work draining, advertisement
         withdrawal, lease withdrawal, membership-record retirement,
         with identity retirement recorded per the retirement
         activities (F:10.15, ratified by citation). Retirement never
         creates knowledge loss (F:10.25, ratified by citation).
         Whether a retired Node Id may be re-issued or re-activated is
         identity-issuance territory (F10-OQ1/F10-FC8, deferred
         unchanged); this record ratifies that retirement ends
         membership and records the identity retirement, and authors
         no re-issuance semantics.

       Relationships (CQ-05's required mapping)

         To participation — Sleeping is reduced participation under
           the posture rules; Dormant and Unreachable are
           non-participating; Operating is full participation; Retired
           is past participation.

         To identity — the Node Id denotes the same node in every
           state (D-1); no state changes identity meaning. Identity
           retirement is recorded at Retired; identity issuance and
           re-issuance mechanics remain deferred (F10-OQ1/F10-FC8).

         To membership — membership standing persists through Sleeping,
           Dormant and Unreachable without interruption and ends only
           at Retired. Only retirement terminates membership; nothing
           else does (D-2, D-3).

       Mesh sleep
         The fabric may enter low-activity states (F:10.15, ratified by
         citation) — the aggregate posture in which the mesh's nodes
         sleep, supporting developer environments, test deployments,
         edge deployments and power-constrained environments. Mesh
         sleep is the same doctrine applied at fabric scale: activity
         reduced, replication reduced, re-evaluation paused, knowledge
         retained, state preserved. The single-node deployment's sleep
         is exactly the ratified posture over ADR-0129's single-node
         degenerate case: the fabric's recorded state persists
         (recorded state = authoritative state, ADR-0137), background
         work pauses and resumes, and no semantic behaviour changes.
         Mesh sleep never alters knowledge semantics, discovery
         semantics, understanding semantics, governance semantics,
         visibility behaviour or trust evaluation (the Topology Change
         Principle's invariance set, F:10.15/§15, consumed unchanged;
         ADR-0142 D-10 consumed unchanged).

       F10-OQ7 disposition: RESOLVED by this record (D-5). The exact
       operational semantics the open question left undefined are
       ratified here at behaviour grade: what sleep and dormancy mean,
       what they preserve, what they pause, what they never do, and
       their relationship to participation, identity and membership.
       Owner per ADR-0142 D-9: this record. Disposition recorded for
       the register. Operational parameters (timers, thresholds,
       deployment-specific sleep postures) remain implementation and
       operational posture (D-10).
```

Grade: **Settled** (CQ-05 answered; sleep, dormant, unreachable and
retired defined with their relationships to participation, identity and
membership; F10-OQ7 resolved under existing ownership; the pause-not-
cancel and no-silent-weakening disciplines explicit).

### Determination 6 — Membership And Governance Composition (CQ-06)

```text
D-6    Membership grants no authority. Membership grants no governance
       role. Authority remains role-based.

       Composition with ADR-0124 (governance semantics):
         Governance is the Authority Fabric (ADR-0124): authority is
         role-based with identity-based attribution, exercised through
         the four governing instruments. Membership is the estate-
         participation boundary, not an authority surface: a member
         node holds participation capacity within the ratified
         doctrine, and every governed action it performs still
         evaluates under the ratified governance doctrine. Membership
         standing is never an authority class, never an escalation
         destination, never a reviewer, approver or delegated authority,
         and never a governance instrument. "Governance determines what
         may occur. Services determine how it occurs" (ADR-0115) —
         membership determines who is present to do either.

       Composition with ADR-0141 (governance implementation form):
         Records carry state. Records never confer authority (ADR-0141
         AF-04) — a membership record confers nothing. Membership
         records are fabric participation records: they record standing
         and its changes; they are not exercises of governance
         authority, and they are recorded through the ratified
         participation-record doctrine (D-9), not through the governance
         form structures. Where a membership change is consumed as
         evidence by a governance process (D-7's trust composition), the
         governance act is the consuming event — never the membership
         change itself.

         ADR-0141's S-2 governance distribution posture is consumed
         read-only: membership doctrine determines how the one logical
         governance surface distributes across participating nodes —
         this record authors the membership side of that determination
         and defers placement (DF-C). Governance authority remains
         role-based; the fabric carries attribution records and never
         confers authority (ADR-0142 D-5 consumed unchanged).

       Verified negations
         Membership exercises no authority class (AB-02, AB-05)
         Membership creates no governance role, instrument, outcome
           or act
         Membership state changes are participation records, not
           governance acts
         No governance-gated membership semantics are created: joins,
           state changes and retirements are participation acts under
           this doctrine; a deployment may layer operational admission
           controls, and where an admission control is governance-
           mandated it exercises the ratified governance instruments —
           never new ones
         Destructive membership operations (retirement with destructive
           effect) are classified under ADR-0138 and remain
           governance-bound without exception (ADR-0138 consumed
           unchanged)
         Bootstrap's governance-access validation (F:10.15, ratified by
           citation at behaviour grade) is an operational prerequisite
           check that the node can reach governance surfaces — never an
           authority grant
         F10-OQ8 (distributed governance integration) remains Open,
           unchanged; this record creates no interaction pathway that
           would close it
```

Grade: **Settled** (CQ-06 answered; composition defined in both
directions; membership capacity distinguished from authority; no
governance surface created).

### Determination 7 — Membership And Trust Composition (CQ-07)

```text
D-7    Membership ≠ Trust. Participation ≠ Trust. Membership state
       cannot become a trust proxy.

       The scope distinction (structural)
         ADR-0134 ratifies trust as a governed, per-fabric posture of
         capability confidence between fabrics — agreement-anchored,
         evaluated at use, event-bound, fail-closed, Not Transitive.
         Trust relations exist between fabric instances. Node
         membership is intra-fabric: a node's standing within its own
         estate is not, and can never be, a trust posture — there is no
         node-level trust relation in the ratified doctrine for
         membership state to proxy. This scope distinction is the
         primary structural guarantee of the boundary.

       Composition with ADR-0134 (the evidence contract)
         ADR-0134 Determination 12 and ADR-0135 Determination 12
         consume this record read-only: membership changes are
         candidate Reassessed-event evidence — a leaving member's
         posture is governance business. This record honours the
         contract exactly:
           - Membership changes are recorded, durable and citable
             (D-9, FF-C) — the evidence contract has a referent.
           - Membership changes are candidate evidence: they are
             consumed by governance-held trust events under ADR-0134's
             event discipline; a membership change is never a posture
             change of its own motion, never an Adjusted event, and
             never a trust outcome. The Event Co-Occurrence Discipline
             governs the trust events, not the membership acts.
           - The direction of consumption is one-way: membership →
             (candidate evidence for) trust events. Trust never gates
             membership of the membership machinery's own motion.

       Verified negations
         Membership state is never a trust input within a fabric —
           no trust posture exists at node level to receive it
         The membership machinery never evaluates trust, never gates
           membership on trust, and never gates capability on trust of
           its own motion (capability gating per ratified doctrine
           only — ADR-0134's exchange-capability gating is governance
           business, not membership mechanics)
         Membership observations are never trust evidence of their own
           motion (ADR-0134's Not Derived From Observation Alone
           consumed unchanged)
         Membership-level degradation never relaxes a trust gate:
           nodes becoming Unreachable, sleeping or dormant never
           widens, suspends or weakens any trust evaluation (ADR-0134
           consumed unchanged; degrade-or-suspend per ADR-0142 R-8)
         Trust never determines membership: no trust posture, level or
           event creates, modifies or terminates membership standing
```

Grade: **Settled** (CQ-07 answered; the intra-fabric scope distinction
and the one-way evidence contract preserve the boundary in both
directions; ADR-0134 and ADR-0135 Determination 12 contracts honoured
verbatim).

### Determination 8 — Membership And Bridge Composition (CQ-08)

```text
D-8    Bridge membership does not imply exchange rights. One membership
       model applies to every fabric instance; no bridge-specific
       membership semantics are created.

       Composition with ADR-0135:
         A bridge estate is an instance of the one ratified fabric
         concept (ADR-0135 Not A New Fabric Class) carrying its own
         Fabric Id (ADR-0142 D-4/D-7 B-1). The membership doctrine
         ratified here — standing, states, lifecycle, discovery, lease
         discipline — applies within every fabric instance, including
         bridge estates: a bridge estate's nodes are members of that
         estate's fabric instance under the same model, per (Fabric Id,
         Node Id). This record authors no bridge-specific membership
         semantics (ADR-0135's DF-B read-only contract honoured
         verbatim).

       Membership never implies exchange rights (ADR-0135 consumed
         verbatim, F:11.23):
         Membership standing in a bridge estate — or in the primary
         estate, or in both — confers no exchange capability. Exchange
         requires the ratified exchange doctrine: the agreement, the
         four-leg posture graph with independent records, independent
         evaluation and independent capability gates per leg, and
         XB-1…XB-6 applied verbatim at each crossing (ADR-0130/0135
         consumed unchanged). Locating an estate through federation-
         carried discovery (D-4) equally confers nothing.

       Membership changes as leg evidence:
         Membership changes within a bridge estate are candidate
         Reassessed-event evidence for the affected legs, per the
         ADR-0134 Determination 12 contract as consumed by ADR-0135's
         Determination 12 (D-7). The bridge's Trust Event discipline,
         Event Co-Occurrence Discipline and per-leg independence are
         consumed unchanged; membership acts remain participation
         records, and the trust events that consume them remain
         governance acts.

       Lifecycle composition:
         The bridge's four governed lifecycle stages (Establishment,
         Activation, Maintenance, Retirement — ADR-0135 consumed
         unchanged) compose with this doctrine: an estate's retirement
         ends the estate's membership records per D-2's retirement
         discipline; establishment and activation precede any
         membership standing within the estate. The bridge is Not A
         Topology Construct (ADR-0135) — membership standing is estate
         relationship, never topology position.

       Verified negations
         No bridge-specific membership record class (D-9)
         No bridge membership semantics beyond the general model
         Membership ≠ exchange capability, at every estate, in both
           directions
         No membership-based aggregation across legs (per-leg
           independence consumed verbatim)
```

Grade: **Settled** (CQ-08 answered; the one-model-per-fabric-instance
posture, the no-exchange-rights guarantee and the leg-evidence contract
explicit; ADR-0135's read-only contract honoured).

### Determination 9 — Contract Architecture (CQ-09)

```text
D-9    Membership consumes contracts. Membership creates contracts
       beyond the class it ratifies here only under the ADR-0140
       doctrine.

       ADR-0140 remains the sole contract authority. This record is a
       contract consumer (ADR-0140 Determination 11) and grants new
       contract status only under Inventory Closed By Derivation: a
       class receives contract status where this record — a ratified
       record once promoted — grants artefact or record status with a
       derivable structure. Exactly one new record class is ratified:

       FF-C  Membership Record (one new record class)
             The fabric-level record by which a node's recognised
             standing in a fabric instance is recorded and its changes
             are carried. One membership record per (Fabric Id,
             Node Id).

             Responsibility table (structure at architecture grade;
             field types and schema-level detail flow to the Canonical
             Contract Register per ADR-0140's post-ratification
             obligation):

               Identity
                 Membership Record Id — the record's own identity
                 (references never embeddings; ADR-0140 D-4)
               Referenced identities
                 Fabric Id — the fabric instance whose standing is
                 recorded (FF-A)
                 Node Id — the member node (FF-A)
               Membership State
                 The node's current state within the closed state set
                 (D-2), with state changes recorded as new recorded
                 acts, never silent replacement (ADR-0136 D-4
                 policy-state discipline consumed)
               Advertisement Reference
                 Reference to the node's current Capability
                 Advertisement Record (FF-B) — a reference, never an
                 embedded copy, recording which advertisement the
                 standing was joined with and subsequently carries
               Provenance
                 When the membership act was recorded and by what
                 authority — provenance fields per the ratified
                 provenance doctrine; where membership recording is
                 automated under recorded policy, ADR-0124's
                 automation-provenance discipline applies to the
                 provenance fields (the act is a fabric participation
                 record, not an exercise of governance authority)
               Metadata
                 Operational metadata only

             Contract-grade justification (ADR-0136's three-grade
             classification, on the load-bearing-history criterion):
             the record of which nodes the fabric recognised as members,
             with what standing and through what changes, is load-
             bearing history for ratified semantics — ADR-0129's
             partitions follow capability advertisement AND availability
             (membership state is the availability side of that
             conjunction); the Mesh Authority Principle's stewardship
             assumption attaches at the admission event this record
             defines (D-3, discharging the ADR-0142 MN-3 route);
             ADR-0134's and ADR-0135's Determination 12 evidence
             contracts require a durable, citable referent for
             membership changes. ADR-0136's governance-default rule is
             not the operative basis for this class — membership
             records are fabric participation records, not governance
             records (D-6).

       The lease is not a contract record class
         The lease is ratified as the participation mechanism and
         indicator at behaviour grade (D-2, D-3). Lease state is
         operational material under ADR-0136's grades — implementations
         may retain lease records as retained-operational or ephemeral-
         derived material, never contract grade: no ratified semantic
         depends on lease history as load-bearing. Availability under
         ADR-0129 is present-state, not history; trust evidence
         contracts consume membership records, not lease logs.

       The advertisement lifecycle (discharging ADR-0142 D-8's deferral)
         The lifecycle mechanics ADR-0142 explicitly deferred to this
         record's membership doctrine are ratified here: the Capability
         Advertisement Record is created during join upon capability
         declaration (D-2 Joining); held and renewed during Operating
         per the lease discipline; transitioned per the sleep and
         dormancy postures (D-5 — held Active with reduced availability
         during Sleeping, Withdrawn during Dormant); withdrawn at
         retirement or upon capability cessation (a withdrawal event
         per FF-B's never-empty rule). State changes are recorded as
         new recorded acts, never silent replacement (ADR-0142 D-8 /
         ADR-0136 D-4 consumed). FF-B's structure, granularity rule and
         state set are consumed unchanged; this record authors the
         lifecycle, never the record class.

       No other new contract classes are created:
         - No discovery-mode record class — discovery modes are
           mechanisms whose semantics are ratified here (D-4); no
           stored class is required, and no registry artefact is
           created (F10-OQ1/F10-FC8 deferred)
         - No sleep-state, dormancy or reachability record class —
           these are states of the membership record (D-2, D-5)
         - No bridge-specific membership class — the general model
           applies per fabric instance (D-8)
         - No lease-record contract class (above)
         - No identity-issuance artefact — identity issuance mechanics
           remain deferred (F10-OQ1/F10-FC8, unchanged)

       Validation layering (ADR-0140 D-5 consumed): schema validation
       of FF-C structures grants no governance outcome and contract
       conformance ≠ authorised; semantic validation remains corpus
       doctrine; governance validation remains ADR-0124/0141 doctrine;
       runtime validation remains implementation.
```

Grade: **Settled** (CQ-09 answered; exactly one new record class with a
derivable structure and a load-bearing-history justification; the lease
excluded from contract grade with reasoning; the advertisement
lifecycle discharged; no contract-authority duplication).

### Determination 10 — Implementation Neutrality (CQ-10)

```text
D-10   Membership is ratified as architecture, not as deployment.

       Neutrality set
         Protocol neutral    no protocol is selected or mandated; the
                             lease discipline, discovery modes and
                             state transitions are architectural
                             semantics, not wire specifications
         Transport neutral   no transport is selected, named or
                             required; discovery modes are usable over
                             any transport
         Platform neutral    no deployment technology, runtime or
                             programming language is selected (AB-04)
         Runtime neutral     no runtime model, node classes or
                             threading/execution posture is ratified;
                             F10-FC5 (specialised node classes) remains
                             deferred as implementation patterns

       Where the neutrality holds and where it ends
         The ratified invariants bind any implementation: the closed
         state set and transition disciplines; standing persistence
         across unplanned interruption; no silent membership
         termination; reconciliation before resumption; progressive
         planned withdrawal with no knowledge loss; the discovery
         mode-set invariants (no exclusive broadcast/multicast/cloud
         dependence; discovery confers nothing; fail-closed discovery);
         the lease as participation indicator; the admission trigger.
         The mechanics that realise them are implementation: lease
         timers and renewal protocols, heartbeat and failure-detector
         technologies, discovery wiring, reconciliation algorithms,
         drain and transfer protocols, identity-establishment tooling.

       Named architectural families, unratified mechanics
         F:10.15's detection families (lease expiry, heartbeat failure,
         capability loss) are ratified as the recognised loss-of-
         contact detection families; which a deployment uses, and how,
         is implementation. F:10.9's discovery-mechanism examples map
         onto the ratified mode set (lookup services and mesh
         registries → Registry-Anchored; introducer nodes →
         Introducer-Mediated; federation services → Federation-
         Carried); the mapping is semantic, and each mode's realisation
         is implementation.

       Bootstrap identity establishment
         Bootstrap establishes identity (F:10.15, ratified by citation
         at behaviour grade); how identity is established, issued and
         registered remains deferred (F10-OQ1/F10-FC8, unchanged) —
         deployments provision identity operationally until a registry
         venue exists, exactly as ADR-0142 D-4/R-3 records. The
         membership doctrine composes with any future issuance venue
         because Node Id semantics are fixed (D-1) while issuance
         remains open.

       Verified negations
         No lease protocol, timer model or renewal semantics ratified
         No failure-detector technology selected
         No discovery transport or protocol selected
         No consensus or coordination technology selected
         No identity provider, runtime or deployment model ratified
```

Grade: **Settled** (CQ-10 answered; neutrality explicit with the
invariant/mechanics split extended to membership; no technology
selection).

### Determination 11 — Successors And Routing (CQ-11)

```text
D-11   Successors, dependencies, consumers, obligations and the
       placement boundary.

       Successor consumers (bound, not commissioned)
         DF-C   Placement Policy Framework — consumes the mesh-owned
                responsibility principle (D-2: responsibilities belong
                to the mesh and move between nodes), the participation
                and availability model (D-2/D-3) and the node-loss
                redistribution posture; authors the assignment and
                reassignment policy — which node carries which
                responsibility, hydration, caching, replication,
                recovery and re-evaluation deployment, and the
                placement policies evaluating them. The routed concerns
                F10-OQ3/OQ4/OQ5/OQ6 and the terminating route F9-FC10
                (per ADR-0129) stand unchanged, terminating at DF-C.
                DF-C may not redefine membership standing, the state
                set, the discovery model or the admission trigger
                without formal amendment.

         Second implementation-feasibility assessment — consumer:
                assesses distributed implementation readiness against
                the ratified foundations (ADR-0142), membership (this
                record) and placement (DF-C) together.

         Canonical Contract Register — the FF-C Membership Record
                enters the register per ADR-0140's post-ratification
                obligation (CC-1), alongside the FF-A/FF-B entries
                already owed from ADR-0142; the register remains
                derived and non-authoritative.

       The placement boundary (no placement doctrine authored)
         This record ratifies the belonging and the movement principle;
         it authors no assignment policy. Every placement-flavoured
         concept this record touches is bounded:
           - Responsibilities move between nodes (D-2) — the policy of
             which node carries which responsibility is DF-C's
           - Planned withdrawal transfers responsibilities (D-2) — the
             transfer protocol's targets and sequencing policy are
             operational and DF-C-consumed
           - Sleeping reduces replication and pauses re-evaluation
             (D-5) — the reduction and resumption policies are DF-C's
             and operational
           - Membership never assigns, locates, hydrates, caches or
             replicates (AB-05); F10-OQ3…OQ6 remain routed to DF-C
             unchanged; no placement policy, locality policy or
             acquisition policy is authored here

       Routing ledger

         Resolved by this record
           F10-OQ2   mesh discovery mechanism — RESOLVED (D-4): the
                     discovery-mode set, per-mode semantics,
                     invariants and operational-selection posture;
                     owner per ADR-0142 D-9
           F10-OQ7   mesh sleep semantics — RESOLVED (D-5): sleep,
                     dormancy, unreachable and retired ratified at
                     behaviour grade with the pause-not-cancel
                     discipline; owner per ADR-0142 D-9

         Routed by this record
           None. No concern is routed onward; no venue is created.

         Remains deferred (unchanged ownership, no new owner created)
           F10-OQ1   RegistryHub ownership model — deferred
                     (F10-FC8 venue territory; identity issuance
                     composes with this deferral per D-1/D-10)
           F10-OQ8   distributed governance integration — deferred
                     (requires its own authority act; ADR-0141's S-2
                     posture remains its governance-side anchor)
           F7-FC1    multiple-lattice governance — deferred (ADR-0141
                     AD-06)
           F7-FC4    cross-mesh governance authority — deferred
           F7-FC5    governance and discovery interaction — deferred
           F7-FC6    governance and personas — deferred
           F10-FC1   cross-mesh federation — deferred (the single-mesh
                     posture D-3 records composes with this deferral)
           F10-FC2   global placement optimisation — deferred
           F10-FC3   knowledge distribution networks (KDN) — deferred
           F10-FC4   autonomous mesh placement — deferred
           F10-FC5   specialised node classes — deferred
                     (implementation patterns, never fabric
                     requirements; consumed by D-10)
           F10-FC6   large-scale fabric operation — deferred (F:12
                     family)
           F10-FC7   knowledge lifecycle analytics — deferred
           F10-FC8   RegistryHub as shared fabric — deferred
           F10-FC9   distributed understanding meshes — deferred
           F10-FC10  distributed knowledge stewardship — deferred
                     (stewardship as a mesh capability rather than a
                     node capability would require formal amendment of
                     the capability model and is not authored here)
           F10-FC11  multi-lattice fabrics — deferred (F:11 family)
           F9-FC10   cross-node traversal budgeting — route terminates
                     at DF-C per ADR-0129; unchanged
           F11-OQ2, F12-OQ1, F12-OQ4, DA-FC1, CAND-0144-NQ1, F6-OQ1,
             F4-OQ4, F4-FC4, F5-FC8 and the F7-OQ1 precedence
             remainder — stand exactly where their owning records
             leave them (S-7 pattern)

       Register obligations created for the next Register Reconciliation
       Act
         DF-B corpus-identifier assignment (working label DF-B;
           expected promotion ADR-0143)
         Formerly-CAND-0135 lineage recording (the number now
           identifies ratified ADR-0130; no content transfer)
         F10-OQ2 and F10-OQ7 resolution recording (resolved here)
         FF-C entry in the Canonical Contract Register
         ADR-0142 MN-3 route discharge recording (the mesh-admission
           trigger defined here, D-3)

       No implicit successor is created. DF-C is not commissioned by
       this record. No downstream record may redefine membership
       standing, the lifecycle state set, the discovery model, the
       admission trigger or the routing dispositions without formal
       amendment.
```

Grade: **Settled** (CQ-11 answered; successors bound as consumers; the
placement boundary explicit; the routing ledger reconciles — two
resolutions under existing ownership, zero new routes, all other
concerns preserved; obligations enumerated).

## Consequences

**Benefits.**

- The membership seam the feasibility assessment flagged as part of the
  distributed gap is ratified: membership standing, the lifecycle state
  set, lease-based participation, the discovery model, the low-activity
  semantics and the admission trigger now exist in ratified terms.
- ADR-0129's partition doctrine now has both halves of its driving
  input ratified: advertisement (FF-B, ADR-0142) and availability (the
  membership model, this record). Partition formation no longer rests
  on an unratified availability concept.
- The ADR-0134 and ADR-0135 Determination 12 evidence contracts have
  their referent: membership changes are recorded, durable and citable
  through FF-C, so trust Reassessed events can cite what they consumed.
- F10-OQ2 and F10-OQ7 are resolved under the ownership ADR-0142 routed:
  discovery is a closed mode set with operational selection, and
  sleep/dormancy are ratified with the pause-not-cancel discipline —
  foreclosing the highest-risk inventions (discovery that gates, sleep
  that weakens).
- ADR-0142's deferred mechanics are discharged coherently: the
  advertisement lifecycle, the join/retirement mechanics and the
  mesh-admission trigger now compose with the foundation record without
  redefining it.
- DF-C can be commissioned against a ratified membership and
  availability model, with the placement boundary explicit.

**Costs and trade-offs.**

- The lifecycle state set and the discovery-mode set are closed:
  extending either requires formal amendment of this record. This
  preserves reviewability at the cost of flexibility a future
  deployment shape might want.
- Discovery-mode plurality means deployments select modes: two
  deployments choosing different modes interoperate only through
  supported shared modes — a cross-estate interop concern that belongs
  to the agreed fabric contracts posture (ADR-0142 D-1/F-7) and is not
  solved here.
- Identity issuance remains deferred (F10-OQ1/F10-FC8): bootstrap
  identity establishment stays operational, and retirement records
  identity retirement without ratifying re-issuance semantics. A future
  registry venue must reconcile operational identity practices.
- One new contract family (FF-C) enters the Canonical Contract
  Register, with the maintenance and reconciliation obligations that
  entail, and the membership record adds a standing per-node record
  surface that deployments must maintain.
- The lease is behaviour-grade doctrine only: implementations choose
  lease mechanics, so lease-related operational behaviour (expiry
  timings, renewal cadence) will vary across deployments while the
  semantics they realise stay invariant.

## Risks

```text
R-1  Membership-as-authority leakage — implementations or future
     records reading membership standing as an authority grant (an
     introducer becoming a gatekeeper, a member "speaking for" the
     fabric).
     Mitigation: the four-concept model and verified negations (D-1);
     the introducer-is-a-rendezvous-point discipline (D-4); the
     governance composition (D-6); discovery confers nothing (D-4);
     records never confer authority (D-6, D-9).

R-2  Membership-as-trust proxy — membership state or participation
     history being consumed as trust evidence through indirect paths.
     Mitigation: the intra-fabric scope distinction (D-7) — no
     node-level trust relation exists to proxy; the one-way evidence
     contract (D-7); Not Derived From Observation Alone consumed
     unchanged; ADR-0134's closed evidence classes govern what
     Reassessed events may consume.

R-3  State-model drift between membership records and advertisement
     records — two state families (membership state, advertisement
     state) diverging in implementation until the composition breaks.
     Mitigation: the advertisement lifecycle is ratified as one
     doctrine with the membership lifecycle (D-9); the composition
     rules are explicit (D-3, D-5); FF-B's state set is consumed
     unchanged.

R-4  Sleep weakening ratified gates — paused re-evaluation or reduced
     replication being read as cancelled obligations or semantic
     change, especially in edge deployments.
     Mitigation: pause-is-not-cancel (D-5); the trigger set is not
     extended and no gate is weakened; deferred work executes on wake
     under unchanged doctrine; mesh sleep never alters any semantic
     behaviour (D-5); unavailability is recorded as unavailability.

R-5  Silent membership termination — lease expiry or timeout logic
     quietly ending membership standing, destroying the evidence
     referent and contradicting the continuity doctrine.
     Mitigation: silence is not retirement (D-2, D-3); only recorded
     retirement ends membership; timeout-driven transitions remain
     operational policy with destructive outcomes governance-bound per
     ADR-0138.

R-6  Placement doctrine authored accidentally — responsibility-
     assignment or redistribution detail creeping into membership
     doctrine and pre-empting DF-C.
     Mitigation: the placement boundary is explicit (D-11); the
     belonging/movement principle is ratified while the assignment
     policy is DF-C's; every placement-flavoured touchpoint is
     individually bounded in D-11.

R-7  Discovery-mode fragmentation — deployments selecting incompatible
     modes, or a mode implementation acquiring de facto authority (a
     registry surface deciding who may join).
     Mitigation: modes are locators that confer nothing (D-4);
     membership arises only through the ratified join process (D-2/D-3);
     mode selection is operational over a closed set; cross-estate
     interop is agreed-fabric-contracts territory (recorded in
     Consequences).
```

## Alternatives Rejected

```text
AR-1  Advertisement-constituted membership (Option B) — rejected:
      collapses capability declaration into estate standing, cannot
      carry the membership state set without redefining FF-B (AB-01),
      makes lease expiry silently terminate standing, and conflates
      Membership with Capability Advertisement against the commission's
      explicit distinction.

AR-2  Static membership configuration (Option C) — rejected: contradicts
      lease-driven membership (F:10.9/F:10.23, ratified by citation),
      freezes the participation set as configuration, and makes
      availability an administrative assertion rather than observable
      participation state, undermining ADR-0129's dynamic partition
      doctrine.

AR-3  Governance-administered membership (Option D) — rejected: creates
      a new governance surface (AB-02); membership is fabric
      participation doctrine, absent from the governance-owned seam map
      (ADR-0115); governance composes over membership where relevant
      without the membership machinery becoming a governance instrument.

AR-4  Lease expiry as membership termination — rejected: silent
      termination destroys the durable evidence referent the
      ADR-0134/ADR-0135 contracts require, converts transient network
      failure into standing loss, and contradicts the continuity
      doctrine. Lease expiry marks Unreachable (D-2/D-3); retirement is
      a recorded act.

AR-5  Membership state carried on the advertisement record — rejected:
      FF-B's ratified state set (Active/Withdrawn) cannot carry the
      membership states without redefinition; the state families are
      distinct concerns (estate standing vs capability declaration);
      ADR-0142 D-8's lifecycle deferral presumes distinct membership
      mechanics composing with — not inside — the advertisement record.

AR-6  Broadcast/multicast-anchored discovery as a required mechanism —
      rejected: F:10.9's exclusive-dependence prohibition (ratified by
      citation) forbids exclusive reliance; no broadcast or multicast
      mechanism is ratified as a mode, and no mode may be the sole
      supported mechanism (D-4 invariants).

AR-7  A lease-record contract class — rejected: lease state is
      operational material under ADR-0136's grades; no ratified
      semantic depends on lease history as load-bearing (availability
      is present-state; trust evidence consumes membership records);
      contract status would grant lease logs a weight no ratified
      doctrine uses.

AR-8  Per-mesh membership classes (membership scoped to the mesh
      coordination context rather than the fabric instance) — rejected:
      the mesh is the operational coordination context, not a
      membership scope (ADR-0142 D-4); per-mesh standing would fragment
      the estate-participation boundary the corpus's single-logical-
      fabric doctrine requires and would multiply standing surfaces
      without authority. Membership attaches per (Fabric Id, Node Id);
      F10-FC1 (cross-mesh federation) remains deferred unchanged.

AR-9  Identity re-issue/re-activation doctrine — rejected here: identity
      issuance mechanics are deferred (F10-OQ1/F10-FC8); this record
      ratifies that retirement ends membership and records identity
      retirement, and authors no re-issuance semantics that would
      pre-empt the deferred registry venue.
```

## Follow-On Considerations

```text
F-1  F10-OQ2 and F10-OQ7 resolution recording — the register shall
     record both as Resolved by this record (D-4, D-5) under the
     ownership ADR-0142 D-9 routed, with the resolution postures
     stated (discovery: closed mode set, operational selection; sleep:
     behaviour-grade state doctrine, pause-not-cancel).

F-2  Register Reconciliation Act items owed: recording of the DF-B
     working label and its promotion as ADR-0143 (expected); recording
     of the formerly-CAND-0135 lineage (the number now identifies
     ratified ADR-0130; no content transfer implied); recording of the
     FF-C Membership Record in the Canonical Contract Register;
     recording of the ADR-0142 MN-3 route discharge (the mesh-admission
     trigger defined here, D-3).

F-3  DF-C (Placement Policy Framework) — successor consumer: joins the
     mesh-owned responsibility principle (D-2), the participation and
     availability model (D-2/D-3) and the node-loss redistribution
     posture with the routed concerns F10-OQ3/OQ4/OQ5/OQ6 and the
     terminating route F9-FC10. DF-C authors the assignment and
     reassignment policy. DF-C is NOT commissioned by this record;
     commissioning requires its own authority act.

F-4  Second implementation-feasibility assessment — consumer (D-11):
     assesses distributed readiness against ADR-0142, this record and
     the DF-C outcome together before any distributed implementation
     programme is commissioned.

F-5  Standing open items — F10-OQ1, F10-OQ8, F7-FC1, F7-FC4, F7-FC5,
     F7-FC6, F10-FC1 through F10-FC11 (as dispositioned in D-11),
     F9-FC10 (terminating at DF-C), F11-OQ2, F12-OQ1, F12-OQ4, DA-FC1,
     CAND-0144-NQ1, F6-OQ1, F4-OQ4, F4-FC4, F5-FC8 and the F7-OQ1
     precedence remainder stand exactly where their owning records
     leave them (S-7 pattern). This record creates no new open
     question and closes none of the above except F10-OQ2 and F10-OQ7
     under the ownership ADR-0142 granted.

F-6  Canonical Contract Register — FF-C (Membership Record) enters the
     register per ADR-0140's post-ratification obligation; the contract
     derives mechanically from this record's responsibility structures;
     the register remains derived and non-authoritative beyond its
     source records.

F-7  Identity issuance composition — when a registry venue is
     eventually commissioned for F10-OQ1/F10-FC8, it must compose with
     this record's fixed Node Id semantics (D-1), the bootstrap
     identity-establishment posture (D-10) and the retirement identity
     recording (D-5) without redefining membership standing.

F-8  Cross-estate discovery interop — where deployments select
     different discovery modes (D-4), the interoperability posture is
     the agreed fabric contracts boundary (ADR-0142 D-1/F-7); no
     discovery-interoperability doctrine is authored here.
```

## Anti-Pattern Evaluation

The commissioned anti-pattern set, evaluated explicitly:

```text
Membership As Authority          NOT PRESENT — membership confers no
                                 authority class, governance role or
                                 decision right; the four-concept model
                                 separates standing from authority;
                                 records never confer authority (D-1,
                                 D-6, D-9)

Membership As Trust              NOT PRESENT — the intra-fabric scope
                                 distinction means no node-level trust
                                 relation exists for membership state
                                 to proxy; membership changes are
                                 candidate evidence consumed by
                                 governance-held events, never posture
                                 changes; the machinery never evaluates
                                 or gates on trust (D-7)

Membership As Governance         NOT PRESENT — membership acts are
                                 fabric participation records, not
                                 exercises of governance authority; no
                                 governance-gated membership semantics
                                 are created; destructive membership
                                 operations remain governance-bound per
                                 ADR-0138 consumed unchanged (D-6)

Membership As Visibility         NOT PRESENT — membership determines
                                 the contribution set, never the
                                 visibility determination; absence is
                                 safe per ADR-0129 consumed unchanged;
                                 membership state is never a visibility
                                 input (D-3)

Membership As Placement          NOT PRESENT — membership never
                                 assigns, locates, hydrates, caches or
                                 replicates; the belonging/movement
                                 principle is ratified while the
                                 assignment policy remains DF-C's;
                                 every placement-flavoured touchpoint is
                                 individually bounded (D-2, D-5, D-11)

Participation As Ownership       NOT PRESENT — the Authoritative
                                 Knowledge Model is consumed unchanged:
                                 nodes author, never exclusively own;
                                 recovery restores capability, not
                                 ownership (F:10.15 ratified by
                                 citation); participation confers no
                                 ownership of artefacts, responsibilities
                                 or surfaces (D-1, D-2)

Capability Advertisement         NOT PRESENT — membership standing and
  Becoming Membership            capability advertisement are distinct
                                 structures with distinct concerns; a
                                 member may withdraw all capabilities
                                 while retaining standing; capabilities
                                 determine contribution and partition
                                 formation, never estate belonging
                                 (D-3, D-9)

Topology Becoming Membership     NOT PRESENT — membership standing is
                                 estate relationship, never topology
                                 position; the bridge is Not A Topology
                                 Construct; topology remains operational
                                 per ADR-0142 D-10; discovery modes are
                                 locators, not topology doctrine (D-4,
                                 D-8)

Contract Authority Duplication   NOT PRESENT — ADR-0140 remains the sole
                                 contract authority; exactly one new
                                 record class (FF-C) is granted under
                                 Inventory Closed By Derivation with a
                                 load-bearing-history justification; the
                                 lease is explicitly excluded from
                                 contract grade (D-9)

Silent Concern Closure           NOT PRESENT — two resolutions (F10-OQ2,
                                 F10-OQ7) under the ownership ADR-0142
                                 granted; zero new routes; all other
                                 concerns preserved where ADR-0142 D-9
                                 and their owning records leave them;
                                 no open question closed beyond those
                                 grants (D-11, F-5)
```

Special review emphasis (commission-directed): Membership As Authority
is addressed structurally by D-1's four-concept model and D-6's
negations; Membership As Trust by D-7's scope distinction and one-way
contract; Membership As Placement by D-11's boundary; Membership As
Capability by D-3's distinct-structures doctrine; Membership As
Governance by D-6's participation-record posture; Participation As
Ownership by the Authoritative Knowledge Model consumed unchanged and
the recovery-restores-capability discipline.

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 D-9 (Controlled ADR Reconciliation Pass), executing ACA-08 condition AC-08-4. Addendum-only: the body of this ADR above is preserved unaltered as historical record, subject to the single administrative correction authorised by ACA-09 D-9 "Correct Administrative Drift" — the body §Status statement, corrected from "Draft" to "Ratified" under ACA-08 ADR-C21 with a bracketed provenance note; no other body text was touched.*

### ACA-09 D-9 Clarification — D-3 Admission Scope For First-Class Artefact Families (ADR-C20, Low)

This ADR's D-3 admission trigger (body, L662–681 — "Mesh admission
(the artefact-admission trigger — discharging the ADR-0142 MN-3
route)") enumerates knowledge-doctrine artefacts in its framing. This
clarification records that the admission trigger's scope is **any
ratified first-class artefact class**, and was not limited to
knowledge-doctrine artefacts.

The Evolution Evidence, Maturity Evidence and Dissonance Evidence
families (with Evolution State and the Candidate classes) were granted
canonical record-class status by ECOS-F ACA-09
(`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-ACA-09-adr-reconciliation-understanding-output-doctrine-artefact-authority-determination.md`
— D-3, act L294–347; D-4, L350–375; D-5, L377–401). Admission of these
families into the mesh follows the same D-3 admission trigger recorded
in this ADR. This clarification does not grant admission — admission
follows from the families' ratified first-class record-class status
together with IA-09's Evolution Artefact discipline (§2.4 Evolution
Artefacts, L169–187; §2.5 First-Class status, L191–193; note N4
Evolution Artefact Requirement, L1140–1144, in
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-09-registry-federation-and-mesh-resolution-contract.md`)
— it clarifies that the trigger's scope was never confined to
knowledge doctrine.

No ownership change, no new artefact class and no ratified-behaviour
change is made.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-09 D-9; Review basis
ACA-08 execution record (cited conflict IDs ADR-C20, ADR-C21; O2/O8);
Mutation type: addendum only, plus the single authorised ADR-0143
status-line correction.
