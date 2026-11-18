CAND-0144
Preservation, Snapshot, Backup and Recovery

Status: Ratified
 Date: 2026-11-12
 Category: Knowledge Fabric Architecture — Preservation, Snapshot, Backup and Recovery
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model); ADR-0123 (Understanding Model); ADR-0124 (Governance Stewardship Model); ADR-0125 (Collection Model); ADR-0126 (Discovery Model); ADR-0127 (Discovery Context Model); ADR-0128 (Discovery Ranking Strategy Model); ADR-0129 (Distributed Discovery Model); ADR-0130 (Federated Discovery Exchange Model); ADR-0131 (Discovery Analytics Model); ADR-0132 (Mesh Re-Evaluation and Contradiction Model); ADR-0133 (Visibility Model); ADR-0134 (Federation Trust and Governance Alignment Model); ADR-0135 (Bridge Lattice Pattern); ADR-0136 (Knowledge Lifecycle and Storage Tiering)
 Blocks: None (authorises CAND-0145 (Operational Governance and Knowledge Health) and the distributed-fabric successor contracts DF-A/DF-B/DF-C, which consume the preservation, snapshot, backup, recovery, rehydration and retention-enforcement mechanics and the successor contracts under this model)
 Source Candidate: .fugue/work/adr-candidates/CAND-0144-preservation-snapshot-backup-and-recovery.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-12)
 Numbering: Promoted as ADR-0137 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0137 Authority Disposition (ECOS-F Architecture Authority, 2026-11-12) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0137; authority findings A-01…A-10 satisfied with no ratification-blocking, promotion-impacting or dependency-impacting findings; the Preservation, Snapshot, Backup and Recovery model ratified as operational architecture subordinate to ADR-0136's recovery-state doctrine — preservation identity ratified (preservation distinct from storage, governance, visibility and trust; preservation cannot create authoritative state; preservation executes ratified stewardship seams and never authors semantics); the persistence-tier envelope ratified (Tier 1 Authoritative Knowledge must-persist with failure = knowledge loss, Tier 2 Materialised Understanding should-persist with failure = understanding drift and a regenerated Engram not guaranteed identical, Tier 3 Operational Knowledge regenerable, Tier 4 Runtime State transient) with persistence tier ≠ storage tier, envelope ≠ reclassification and ADR-0136 remaining the sole authority on persistence grades and storage tiers; the snapshot model ratified (the Snapshot Manifest plus the six snapshot layers — Assertion, Relationship, Collection, Engram, Governance, Exchange — preserving active knowledge state) with snapshot ≠ authoritative state and archived content excluded by reference, never inlined; the backup doctrine ratified (recoverable preservation packages with verification gates — unverified backup ≠ recovery input — lattice-scoped with meshes coordinating backup operations while lattices remain the authoritative backup boundary); recovery mechanics ratified as the primary disposition focus executing every ADR-0136 prohibition verbatim (no re-evaluation of trust, no re-derivation of status, no re-classification of visibility, no re-acceptance, no resurrection, no silent regeneration) with the restoration ordering Assertions → Relationships → Collections → Engrams → Governance → Exchange State → Operational unchanged, recovery ≠ rehydration, archived material restored as archived, partial recovery failing closed, and the remediated archive-reference seam ratified (an archive reference is a recovery input valid only against preserved archive state; unverifiable targets are reported and never silently skipped; recovery never substitutes active-state reconstruction for archived material); archive participation ratified as the five-surface exclusion envelope (Discovery, Understanding, Subscriptions, Re-Evaluation, Placement) with archive ≠ deletion, archive ≠ visibility demotion, archive ≠ governance signal and archived artefacts remaining authoritative; rehydration ratified as governance-authorised participation restoration with no re-adjudication (rehydration ≠ recovery, rehydration ≠ re-acceptance, rehydration ≠ re-classification, rehydration ≠ trust re-evaluation) and deleted knowledge unable to be rehydrated; engram regeneration and drift detection ratified with F12-OQ5 resolved as discipline-determined (recorded drift observation, evidence discipline and review routing) and the quantitative comparison standards honestly deferred as CAND-0144-NQ1 — recorded as deferred, unowned and not discharged, with no silent regeneration and no auto-correction; retention enforcement ratified (enforcement fails closed, silence retains, governance records disposed only by a governance act, dark-tier handling operational) executing ADR-0136's retention doctrine without redefining it and executing F12-OQ3's operational dimension with the doctrine unchanged; the ADR-0128 Observation O-3 subscription-volume obligation discharged (rates, quotas, backpressure, batching and retry positioned behind the ratified Notification Contract with no discovery change, no ranking change, no subscription semantic change and no silent drop); the remediated estate-onboarding classification support ratified (existing records enter the persistence envelope by ADR-0136 grade at adoption; the first verification-gated backup establishes the recovery baseline, fail-closed until then; retention enforcement attaches to recorded policy; no retroactive doctrine change and no new grade, state, class or tier); successor contracts ratified — CAND-0145 consumes preservation act records, recovery outcomes, drift observations and retention/disposal records as metric sources with DA-FC1 standing and no exemption from visibility or governance; DF-A/DF-B/DF-C consumed read-only with fabric identity, mesh membership and placement policy untouched; monitoring items recorded at disposition — O-1 CAND-0144-NQ1 deferred unowned, O-2 F12-OQ1/OQ4 standing jointly owned by CAND-0143/CAND-0144, O-3 register updates, O-4 distributed-fabric fabric-identity dependency; no promotion-time editorial application of architectural substance; F:12 remains unratified corpus consumed by reference and never ratified or redefined herein; no silent resolution, no boundary leakage
    - `.fugue/work/adr-candidates/CAND-0144-preservation-snapshot-backup-and-recovery-quality-review.md` (quality assessment: 48/50 PASS — Strong ADR; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical findings; one Major finding F-1 (the ADR-0136 Determination 12 routed obligation estate-onboarding classification support silently unexecuted — omitted from the Context routed-contract enumeration, absent from the body and overclaimed in Determination 12) and one Minor finding F-2 (archive-reference recovery-input durability seam in Determination 5) — both remediated under the authority Remediation Act and verified landed in the candidate text; no outstanding remediation; effective recommendation READY)
    - `.fugue/work/adr-candidates/CAND-0144-preservation-snapshot-backup-and-recovery-readiness-determination.md` (readiness determination: Path A — quality only, no DECOR Assessment Present; readiness findings RD-01…RD-09 all PASS and RD-10 SUITABLE; READINESS STATUS: READY; candidate advanced to Authority Disposition; promotion target ADR-0137 confirmed as the next free corpus identifier with ADR-0136 the highest ratified; both remediations independently re-tested and verified landed — the estate-onboarding execution block leading Determination 12 with the Determination 12 execution claim made true, and the archive-reference seam in Determination 5 with fail-closed behaviour and no active-state substitution; the commission's focus surfaces all clean — recovery mechanics with the never-recomputes list verbatim, recovery/rehydration separation, F12-OQ5 disposition with CAND-0144-NQ1 recorded deferred unowned, archive participation, ADR-0128 O-3 execution, retention enforcement and dark-tier handling; open-question postures and successor non-overlap verified standing)
    - ECOS-F Wave 12 Commission — CAND-0144 Preservation, Snapshot, Backup and Recovery (ECOS-F Architecture Authority, 2026-11-12) — authorising commission; the authority act for this authoring under serial commissioning. Establishes the authoritative model for Preservation Strategy, Snapshot Semantics, Backup Doctrine, Recovery Mechanics, Archive Participation, Rehydration Behaviour, Operational Durability, Retention Enforcement, Engram Regeneration, Drift Detection and Recovery Boundaries; directs commission questions CQ-01…CQ-10, authority boundaries AB-01…AB-05 (recovery-state boundary, visibility boundary, trust boundary, governance boundary, metrics boundary), the explicit routed inputs ADR-0136 Determinations 8, 9 and 12 and the ADR-0128 disposition obligation (subscription volume governance), explicit non-goals (lifecycle semantics, persistence grades, retention doctrine and recovery-state doctrine — ADR-0136; trust, bridge, visibility, governance and discovery semantics — ADR-0134/ADR-0135/ADR-0133/ADR-0124/ADR-0126; operational health metrics, lifecycle analytics, governance health and operational KPIs — CAND-0145), and target ratification identifier ADR-0137
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; Iceberg = Preservation Stewardship — owning Snapshots, Archives, Backups, Recovery, Rehydration, Retention, Dark Tier and Preservation Catalogues under the principle that Iceberg preserves knowledge through time and does not own knowledge semantics; Synthesis owns Engram Generation and Engram Refresh — preservation executes ratified stewardship seams and never authors semantics)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge with canonical identity, lifecycle, authority and immutability rules; snapshots, backups and recovery preserve and restore canonical content exactly as recorded and never mutate it)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status belongs to knowledge; recovery restores recorded status and never re-derives it)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent artefacts; relationship snapshots and restoration treat them as record material preserved as recorded, never as products of preservation)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; preservation consumes record material and never interprets predicate meaning)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — storage represents, never defines; materialised forms are non-authoritative and may be rebuilt from authoritative records — the basis of the ephemeral/derived persistence classes)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; preservation is governance-context-neutral machinery and never an interpretation preference)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; Engram Acceptance State distinct from Fact Status; materialised understanding is preserved where practical (F:12.1) and a regenerated Engram is not guaranteed identical — regeneration mechanics and drift detection are this candidate's workload; ADR-0136 Determination 12 routes them here)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — Understanding Event as canonical execution construct; Understanding is preserved where practical; understanding provenance and derivation material are governed record material that survives preservation and recovery)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — Governance = Authority Fabric; Governance owns Trust, Authority, Visibility, Policies, Promotion and Challenge, including Retention Policies and deletion authority; preservation follows governance and never creates authority or governance decisions; disposal of governance records is a governance act)
    - `docs/adr/ADR-0125-collection-model.md` (ratified — Collection = Scope And Purpose; Membership ≠ Ownership; collection snapshots preserve membership as recorded and preservation never acquires collection authority)
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; canonical pipeline, monotonic narrowing, fail-closed; archived-knowledge participation boundaries are consumed, not authored herein; preservation never redefines discovery execution)
    - `docs/adr/ADR-0127-discovery-context-model.md` (ratified — Discovery Context = Accumulated Discovery State; context snapshot treatment never redefines the six-class context family or the reserved Mesh class)
    - `docs/adr/ADR-0128-discovery-ranking-strategy-model.md` (ratified — Ranking = Ordering Discipline Over Candidate Sets with the nine read-only surfaces and the no-tenth-surface rule; Subscription = Registered Discovery Interest with the four-state lifecycle; the Notification Contract ratified with the fail-closed delivery-time visibility discipline V-1…V-4 binding every delivery mechanism and the no-silent-drop rule requiring content-free denial records; Observation O-3 routes subscription volume governance — rates, quotas and load controls over subscription delivery and notification volume — to this candidate; ranking contexts are provenance-complete by construction and recoverable with their results)
    - `docs/adr/ADR-0129-distributed-discovery-model.md` (ratified — Discovery Partition = Node-Local Execution Scope; the R-2 input/outcome binding is the pattern for preservation act records)
    - `docs/adr/ADR-0130-federated-discovery-exchange-model.md` (ratified — exchange is a boundary-composed concern with XB-1…XB-6, per-fabric trust and the D-5 provenance floor; the exchange snapshot layer preserves exchange records with provenance intact and never redefines exchange semantics)
    - `docs/adr/ADR-0131-discovery-analytics-model.md` (ratified — Discovery Analytics = read-only observation capability; observation records are retained operational records; DA-FC1 stands — preservation never converts observation into governance input)
    - `docs/adr/ADR-0132-mesh-re-evaluation-and-contradiction-model.md` (ratified — Mesh Re-Evaluation = the event-driven knowledge reassessment capability with the seven negations; the trigger set is closed and not extended by preservation events; archived knowledge is not a re-evaluation subject unless rehydrated; contradiction record material persists)
    - `docs/adr/ADR-0133-visibility-model.md` (ratified — Visibility = the Governed Determination Of What May Be Seen with the seven negations; classification recorded, evaluation at access, current governance state, never cached past event; visibility classification persists as governance metadata; retention, archive, tiering and recovery never change visibility outcomes — preservation machinery is a visibility consumer, never a visibility actor)
    - `docs/adr/ADR-0134-federation-trust-and-governance-alignment-model.md` (ratified — Trust = a governed, per-fabric posture of capability confidence in agreement-anchored Trust Posture Records with the seven negations plus Not Transitive; Governance Alignment with Alignment Records and levels 0–3; evaluation at use, current record state, never cached, fail-closed; contract-grade persistence with lineage reconstructability executed by ADR-0136; recovery restores recorded state and never re-evaluates it; terminated postures remain recorded as terminal history — never resurrected)
    - `docs/adr/ADR-0135-bridge-lattice-pattern.md` (ratified — Bridge Lattice = an autonomous governance estate established by agreement for knowledge exchange; four-leg posture graph with no bridge-level aggregation; two-boundary crossing discipline; bridge records persist at contract grade per ADR-0136 Determination 7; a retired bridge's records persist as history and are never consumed as current-state posture; termination persists through recovery; preservation must never produce a bridge-level aggregate or re-evaluate leg postures)
    - `docs/adr/ADR-0136-knowledge-lifecycle-and-storage-tiering.md` (ratified — the lifecycle foundation: the six-state knowledge-artefact lifecycle signal-driven by the nine-signal read-only set with decay never implying deletion; the five storage tiers Hot/Warm/Cold/Archive/Dark with tier transitions changing operational treatment and never truth; the three-grade record classification with contract-grade governance records and lineage reconstructability; the recovery-state doctrine — authoritative state is recorded state, recovery restores recorded state and never recomputes, with the never-recomputes list binding this candidate's mechanics verbatim (no re-evaluation of trust, no re-derivation of status, no re-classification of visibility, no re-acceptance, no resurrection, no silent regeneration); rehydration governance-authorised with rehydrate ≠ governance-free and the knowledge's doctrinal standing never re-adjudicated; archived artefacts remain authoritative; dark records are governance records whose disposal is a governance act; Determination 12 routes to this candidate the persistence-tier envelope, snapshot/backup/recovery mechanics restoring recorded state, the archive participation envelope and rehydration operational model, engram regeneration and drift detection (F12-OQ5) and the operational enforcement of recorded retention policy including dark-tier retention)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0144 entry — Preservation, Snapshot, Backup and Recovery Model; Group OP position; source F:12 §4–9 (F:12.3–12.8) — the FINAL archive/snapshot positions, F:12 Discovery Complete; decision summary — persistence requirements tiered by consequence of loss with Tier 1 Authoritative Knowledge must-persist (failure = knowledge loss), Tier 2 Materialised Understanding should-persist (failure = understanding drift; a regenerated Engram is not guaranteed identical), Tier 3 Operational Knowledge optional and regenerable, Tier 4 Runtime State transient; every node maintains local operational storage for caching/hydration/snapshot/recovery staging outside authoritative knowledge governance; snapshots are hierarchical layered preservation units governed by a manifest — Snapshot Manifest plus Assertion/Relationship/Collection/Engram/Governance/Exchange snapshot layers — preserving active knowledge state and excluding archived content by reference; archived artefacts do not participate in Discovery, Understanding, Subscriptions, Re-Evaluation or Placement unless rehydrated; backups are recoverable preservation packages — snapshots, manifest, archive references, metadata, verification, signatures, encryption — lattice-scoped with meshes coordinating backup operations while lattices remain the authoritative backup boundary; recovery is hierarchical and ordered Assertions → Relationships → Collections → Engrams → Governance → Exchange State → Operational; division of roles — replication preserves availability, snapshots preserve active state, archives preserve historical knowledge, backups preserve recoverability, governance preserves integrity; engram drift detection Open (F12-OQ5); Authority Flag (2026-11-11, ADR-0128 disposition): subscription volume governance is an explicit CAND-0144 obligation deferred from ADR-0128 (Observation O-3), acknowledged and executed herein)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (clustering record; family assignment for this candidate to be recorded by the register — the commission classifies it as core knowledge operations architecture within the Operations family)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (dependency graph — CAND-0144 downstream of the ratified lifecycle, knowledge, governance, visibility, trust and bridge tracks; consumers CAND-0145 and the distributed-fabric cluster)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (serial commissioning recorded — wave authoring retired; CAND-0144 confirmed as the Wave 12 commission)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - ECOS-F Register Reconciliation Act 2026-01 (ECOS-F Architecture Authority) — reconciliation act; wave authoring retired in favour of serial single-candidate commissioning; the register state this candidate composes against is post-reconciliation
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/operational-model.md` (F:12 — §4/F:12.3 persistence and materialisation — persistence tiered by consequence of loss: Tier 1 Authoritative Knowledge must persist (Assertions, Relationships, Collections, governance metadata, provenance, trust metadata; failure = knowledge loss), Tier 2 Materialised Understanding should persist (Engrams, Engram Derivation Instructions, Understanding Provenance, Understanding Snapshots; failure = understanding drift; an Engram may be regenerated and a regenerated Engram is not guaranteed identical), Tier 3 Operational Knowledge optional (derived assertions, discovery results, candidate sets, activation windows, hydration state; may be regenerated), Tier 4 Runtime State transient (live sessions, temporary context, streaming operations, traversal state, work queues; need not survive restart); §5/F:12.4 local operational storage — all nodes require operational storage supporting caching, hydration, streaming, temporary processing, snapshot operations and recovery operations, and operational storage does not participate in authoritative knowledge governance; §6/F:12.5 snapshot model — snapshots preserve active knowledge state, a snapshot captures active artefacts at a point in time and archived artefacts are not included; six snapshot layers (Assertion with confidence/governance/provenance, Relationship with metadata, Collection with membership/metadata, Engram with derivation instructions/understanding metadata, Governance with governance state/trust policies/retention policies, Exchange with subscriptions/federation agreements/exchange state); a Lattice Snapshot is the Snapshot Manifest plus the six layers; the manifest contains snapshot metadata, artefact counts, version information, dependency ordering and archive references; snapshots preserve active knowledge state and do not preserve archived knowledge content; §7/F:12.6 archive model — archives preserve inactive knowledge; archived artefacts no longer participate in Discovery, Understanding, Subscriptions, Re-Evaluation or Placement unless rehydrated; rehydration returns archived knowledge to the active fabric; archive is preferred over deletion; §8/F:12.7 backup model — backups are recoverable preservation packages containing snapshots, snapshot manifest, archive references, backup metadata, verification data, signatures and encryption metadata; backup operations compress, encrypt, sign and verify; backups are lattice-scoped; in multi-lattice environments meshes coordinate backup operations while lattices remain the authoritative backup boundary; replication provides availability, snapshots provide preservation, archives provide retention, backups provide recovery; §9/F:12.8 recovery model — recovery is hierarchical with the restoration sequence Assertions → Relationships → Collections → Engrams → Governance → Exchange State → Operational; lattice restoration is performed through ordered knowledge-layer restoration rather than monolithic restore operations; open questions F12-OQ5 engram drift detection (how should regenerated Engrams be compared against historical Understanding — resolved herein as discipline-determined); future concerns F12-FC1 autonomous lifecycle management, F12-FC2 knowledge vitality standards, F12-FC3 large-scale fabric operation, F12-FC4 knowledge tier optimisation, F12-FC5 historical understanding preservation, F12-FC6 operational digital preservation; core principle — replication preserves availability, snapshots preserve active state, archives preserve historical knowledge, backups preserve recoverability, governance preserves integrity. Unratified corpus, consumed by reference and never ratified or redefined herein)
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0144 is promoted as
ADR-0137, accepting the continuing candidate/corpus offset. The register
placeholders DF-A, DF-B and DF-C (Distributed Fabric Foundations; Node
and Mesh Membership Model; Placement Policy Framework) carry no reserved
corpus identifiers and shall receive the next available corpus
identifiers at the time of their recommissioning and ratification.

# ADR-0137 — Preservation, Snapshot, Backup and Recovery

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-12 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED;
Promotion Status: AUTHORISED as ADR-0137; Effective Date: 2026-11-12).
Promoted from
`.fugue/work/adr-candidates/CAND-0144-preservation-snapshot-backup-and-recovery.md`
per the promotion authorisation. The quality review recorded no Critical
findings and one Major finding (F-1 the ADR-0136 Determination 12 routed
obligation estate-onboarding classification support silently
unexecuted) and one Minor finding (F-2 the archive-reference
recovery-input durability seam in Determination 5), both remediated
under the authority Remediation Act and verified landed before review
close; the readiness determination recorded readiness findings
RD-01…RD-09 all PASS with RD-10 SUITABLE and READINESS STATUS READY,
and re-tested both remediations in the candidate text. No promotion-time
editorial application of architectural substance was required: the
ratified-baseline block in the Context section already records
ADR-0115 through ADR-0136 as ratified.

The commission directs that preservation mechanics, recovery execution
and durability doctrine be authored without redefining previously
ratified behaviour. This record therefore treats every ratified
boundary discipline — the knowledge and governance foundations
(ADR-0115 through ADR-0124), the ADR-0133 visibility model, the
ADR-0134 trust and alignment discipline, the ADR-0135 bridge pattern
and the lifecycle, tiering, retention and recovery-state doctrine of
ADR-0136 — as fixed inputs and authors the operational mechanics over
them. ADR-0136 remains the sole authority on what persists and what
recovery restores; this record defines how preservation is performed.
Metrics and lifecycle analytics remain CAND-0145's workload (AB-05).

F12-OQ5 (engram drift detection), routed by ADR-0136 Determination 12,
the register source F:12 and the Wave 12 Commission, is resolved by
Determination 9 and stands closed as discipline-determined. Open-item
postures are recorded and must not be silently resolved:

- **CAND-0144-NQ1** (quantitative engram drift-comparison standards)
  remains Deferred and Unowned — recorded, not discharged; no successor
  may treat the metric question as closed until explicitly claimed.
- **F12-OQ1** (perspective-specific confidence) and **F12-OQ4**
  (governance profile templates) remain Open and jointly owned by
  CAND-0143/CAND-0144 with the ADR-0117 confidence boundary fixed.
- **F12-OQ2** (relationship aggregate model) stands with the
  ADR-0120/CAND-0121 record family.
- **F12-OQ3** (dark-tier retention) was resolved by ADR-0136 as
  policy-determined; its operational dimension (retention enforcement,
  dark-tier handling, disposal discipline) is executed herein by
  Determination 10 with the doctrine unchanged.
- **F12-FC1…FC6** remain deferred exactly as the source records them
  (Follow-On F-4).

## Context

The knowledge, governance, discovery, visibility, trust, bridge and
lifecycle layers are ratified:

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
ADR-0131    Discovery Analytics Model
ADR-0132    Mesh Re-Evaluation and Contradiction Model
ADR-0133    Visibility Model
ADR-0134    Federation Trust and Governance Alignment Model
ADR-0135    Bridge Lattice Pattern
ADR-0136    Knowledge Lifecycle and Storage Tiering
```

ADR-0136 ratified the persistence doctrine — what persists, at what
grade, in which storage tiers, under what retention policy and what
recovery restores — and deliberately stopped at the doctrine/mechanics
boundary: it defines what must persist and what recovery restores,
never how preservation is performed. Three of its determinations route
the mechanics here explicitly. Determination 12 owes this candidate the
persistence-tier envelope per record class, snapshot/backup/recovery
mechanics restoring recorded state, the archived-knowledge participation
envelope and rehydration operational model, node-local operational
storage, engram regeneration and drift detection (F12-OQ5), estate-onboarding
classification support for adopting estates (the adoption posture) and
the operational enforcement of recorded retention policy including
dark-tier retention. Determination 8 fixes the governing rule — authoritative
state is recorded state — and imposes the never-recomputes list as
binding constraints on these mechanics. Determination 9 fixes the
retention doctrine — preservation the standing posture, destruction the
exception, dark records as governance records — whose operational
execution lands here.

The stewardship seam is also already ratified: ADR-0115's stewardship
decomposition assigns preservation to Iceberg — Snapshots, Archives,
Backups, Recovery, Rehydration, Retention, Dark Tier and Preservation
Catalogues — under the principle that Iceberg preserves knowledge
through time and does not own knowledge semantics. Synthesis owns
Engram Generation and Engram Refresh. This record therefore authors
preservation as an executed stewardship discipline, not a new steward
and not a new authority.

The source corpus (F:12 §4–9, Discovery Complete with closure assessed)
establishes the operational positions this record ratifies: persistence
requirements are tiered by consequence of loss (Tier 1 authoritative
knowledge must persist, Tier 2 materialised understanding should
persist, Tier 3 operational knowledge is optional and regenerable,
Tier 4 runtime state is transient); every node maintains local
operational storage outside authoritative knowledge governance;
snapshots preserve active knowledge state as layered preservation units
governed by a manifest and exclude archived content by reference;
archived artefacts do not participate in Discovery, Understanding,
Subscriptions, Re-Evaluation or Placement unless rehydrated; backups
are recoverable preservation packages — lattice-scoped, with meshes
coordinating backup operations while lattices remain the authoritative
backup boundary; recovery is hierarchical and ordered; and the division
of roles holds — replication preserves availability, snapshots preserve
active state, archives preserve historical knowledge, backups preserve
recoverability, governance preserves integrity.

Two routed obligations complete the commission's inputs. ADR-0128
Observation O-3 defers subscription volume governance — rates, quotas
and load controls over subscription delivery and notification volume —
to this candidate explicitly, with the ratified Notification Contract,
the fail-closed delivery-time visibility discipline (V-1…V-4) and the
no-silent-drop rule standing as fixed boundaries. And F12-OQ5 (engram
drift detection — how should regenerated Engrams be compared against
historical Understanding?) is routed here by ADR-0136 Determination 12
and must be dispositioned rather than silently deferred.

## Problem Statement

ADR-0136 gives the corpus a complete persistence doctrine but no
preservation doctrine. The ratified corpus cannot answer:

```text
What a snapshot preserves

What a backup preserves

How recovery reconstructs state

How archives participate in recovery

How rehydration executes

How retention policy is enforced

How preservation differs from storage

How engram regeneration operates

How drift detection behaves

What durability obligations exist
```

Without preservation doctrine:

```text
ADR-0136 cannot be operationalised — its
recovery-state and retention doctrine have
no executing mechanics

Bridge recovery cannot be bounded — the ADR-0135
records persist at contract grade but nothing
bounds how their restoration preserves the
four-leg independence doctrine

Trust record recovery cannot be constrained —
ADR-0134's terminal-state and no-re-evaluation
discipline needs mechanical enforcement

Archive participation cannot be evaluated —
ADR-0136 fixes that archived knowledge remains
authoritative but no surface discipline says
what participation means

Engram drift detection remains unresolved —
F12-OQ5 is routed and open

Operational durability is undefined — Tier 1
through Tier 4 durability is a consequence-of-loss
classification with no envelope
```

and the subscription-volume obligation routed by ADR-0128 Observation
O-3 remains unexecuted.

## Decision Drivers

```text
DD-1    The source positions are settled — F:12 §4–9 is Discovery
        Complete with closure assessed; the persistence, snapshot,
        archive, backup and recovery positions are ratified source
        material awaiting architectural ratification, not open
        exploration

DD-2    ADR-0136's prohibitions are non-negotiable — the
        never-recomputes list (no re-evaluation of trust, no
        re-derivation of status, no re-classification of visibility,
        no re-acceptance, no resurrection, no silent regeneration)
        binds this candidate's mechanics verbatim; preservation
        mechanics that drift into recomputation would breach a
        ratified determination

DD-3    Preservation is not storage — ADR-0136 keeps records; this
        record keeps them recoverable, restorable and retained across
        time and failure; the distinction must be structural, not
        incidental, or the doctrine/mechanics boundary collapses

DD-4    Preservation operations are operational, governance outcomes
        are not — snapshots, backups and recovery require no
        governance act because they create no governance state; only
        the governance-bound outcomes (archive, delete, rehydrate,
        governance-record disposal) are governance-authorised, per
        ADR-0136 and ADR-0124

DD-5    Archive exclusion must be real without demotion — archived
        knowledge is excluded from five operational surfaces yet
        remains authoritative, visible-classified and recoverable by
        design; the participation envelope must never become a
        visibility, governance or trust signal

DD-6    The ADR-0128 obligation must execute without semantic change —
        subscription volume governance bounds delivery; it must never
        alter ranking, subscription or discovery behaviour, never
        weaken the V-1…V-4 fail-closed delivery-time visibility
        discipline and never drop silently without the content-free
        denial record

DD-7    F12-OQ5 is routed and must be dispositioned — the drift
        question is answerable at architectural grade from the
        ADR-0122/ADR-0123 record discipline; deferral without an
        architectural answer would strand a routed concern

DD-8    Successors are waiting — CAND-0145 (operational governance and
        knowledge health) and the distributed-fabric successors
        DF-A/DF-B/DF-C compose against this record's preservation
        model; the contracts must be explicit and non-overlapping
```

## Options Considered

```text
O-1  No preservation doctrine — leave snapshot, backup, recovery and
     retention-enforcement mechanics to implementation discretion.
     Viable in the narrow sense that ADR-0136 does not forbid it.
     Rejected as the decision basis: it strands the ADR-0136
     Determination 12 successor contract (DD-2), leaves the routed
     ADR-0128 obligation unexecuted (DD-6), strands F12-OQ5 (DD-7)
     and deprives CAND-0145 and the distributed-fabric successors of
     the preservation model they compose against (DD-8).

O-2  Ratify the preservation, snapshot, backup, recovery, archive-
     participation, rehydration, engram-regeneration, drift-detection
     and retention-enforcement model as Iceberg-executed operational
     architecture, entirely subordinate to ADR-0136's recovery-state
     and retention doctrine (CHOSEN). Satisfies DD-1…DD-8 without
     amending any ratified doctrine; the never-recomputes list is
     executed verbatim as binding mechanics constraints; metrics
     remain with CAND-0145.

O-3  Snapshots include archived content — inline archived artefacts
     into snapshot layers so that a snapshot is fully self-contained.
     Rejected: it breaks the ratified snapshot identity (F:12.5 —
     snapshots preserve active knowledge state and archived artefacts
     are not included), inflates snapshot size against the archive
     tier's purpose, and conflicts with the manifest's archive-
     reference design, which exists precisely so that archived
     knowledge is preserved in its archive state, not duplicated
     into active-state packages.

O-4  Recovery as monolithic restore — restore the estate as a single
     atomic operation rather than ordered layers. Rejected: F:12.8
     fixes ordered knowledge-layer restoration as the ratified
     position; a monolithic restore would have to recompute layer
     consistency internally, which is exactly the recomputation
     ADR-0136 Determination 8 prohibits (DD-2), and it destroys the
     partial-recovery and dependency-ordering properties the manifest
     exists to provide.

O-5  Governance act per preservation operation — require a governance
     act for every snapshot, backup or recovery run. Rejected: it
     collapses the distinction between preservation mechanics and
     governance decisions (DD-4); preservation creates no governance
     state and therefore requires none; the governance-bound acts
     (archive, delete, rehydrate, governance-record disposal) already
     carry their governance authority under ADR-0136, ADR-0124 and
     Determination 7 herein.
```

## Decision

```text
Preservation, snapshot, backup, recovery, archive participation,
rehydration, engram regeneration, drift detection and retention
enforcement are ratified as operational architecture executed under
the Iceberg stewardship seam, entirely subordinate to ADR-0136: the
persistence-tier envelope sizes durability by consequence of loss
over ADR-0136's record grades; snapshots preserve active state as
manifest-governed layered packages that never are the authoritative
state; backups are verifiable, lattice-scoped recoverability packages;
recovery restores recorded state through ordered layers and never
recomputes; archived knowledge is excluded from the five operational
surfaces without demotion; rehydration is governance-authorised and
re-adjudicates nothing; engram regeneration is recorded, never silent,
with drift detected against recorded understanding material and routed
to review; retention enforcement fails closed toward preservation; and
no preservation or load-control activity alters ranking, subscription
or discovery behaviour.
```

The decision is rendered in twelve determinations.

### Determination 1 — Preservation Identity (CQ-01)

**Preservation is the corpus-grade operational discipline by which an
estate's recorded state is kept recoverable, restorable and retained
across time and failure — the Iceberg stewardship discipline (ADR-0115)
executed over recorded state: preservation consumes what the records
record and never creates, re-derives or re-evaluates it. Preservation
is not storage, not governance and not knowledge doctrine.**

```text
Preservation versus storage (the DD-3 distinction)

storage (ADR-0136)     where records live and how they are treated —
                       the five storage tiers, the record grades, the
                       lifecycle; a synchronic discipline over the
                       estate's records as they are

preservation (herein)  what keeps records recoverable, restorable and
                       retained across time and failure — snapshots,
                       backups, archive participation, recovery,
                       rehydration mechanics, retention enforcement; a
                       diachronic discipline over the estate's records
                       across events

the seam               preservation machinery takes recorded state as
                       its sole input and produces preservation
                       artefacts (snapshot packages, backup packages,
                       recovery outcomes, act records); it never
                       produces new authoritative state — the output
                       of preservation is either the recorded state
                       restored, or a record of a preservation act
```

```text
The division of roles (F:12.7 principle ratified)

replication   preserves availability    copies of live service; never
                                        doctrine
snapshots     preserve active state     point-in-time packages of the
                                        active estate
archives      preserve historical       the archive tier's recoverable
              knowledge                 inactive knowledge (ADR-0136)
backups       preserve recoverability   verifiable restoration
                                        packages spanning snapshots,
                                        manifests and archive
                                        references
governance    preserves integrity       ADR-0124 — governance owns
                                        what the records mean; no
                                        preservation act does
```

The preservation negations are structural:

```text
Not A Knowledge-Semantics Owner   Iceberg preserves knowledge through
                                  time and does not own knowledge
                                  semantics (ADR-0115); preservation
                                  consumes the ratified disciplines
                                  and authors none of them

Not A Governance Act              snapshot, backup and recovery
                                  operations are operational acts that
                                  create no governance state; only the
                                  governance-bound outcomes (archive,
                                  delete, rehydrate, governance-record
                                  disposal) are governance-authorised,
                                  and then under ADR-0136/ADR-0124 —
                                  preservation never creates authority

Not A Visibility Mechanism        preservation never widens, narrows
                                  or overrides a visibility evaluation;
                                  classifications are preserved as
                                  recorded and evaluated at access
                                  (ADR-0133; AB-02)

Not A Trust Input                 recovery restores trust records as
                                  recorded and never re-evaluates them;
                                  no preservation act is a trust,
                                  alignment or capability signal
                                  (ADR-0134; AB-03)

Not A Ranking Or Discovery        no preservation activity alters
Surface                           ranking, subscription or discovery
                                  behaviour (ADR-0128, ADR-0126;
                                  executed in Determination 11)

Not A Persistence-Grade Authority the persistence envelope
                                  (Determination 2) sizes durability
                                  over ADR-0136's grades; it never
                                  reclassifies a record
```

**The staging estate (F:12.4 ratified).** Every node maintains local
operational storage — independent from the estate's authoritative
knowledge persistence — supporting caching, hydration, streaming,
temporary processing, snapshot operations and recovery operations. The
staging discipline is structural:

```text
staging is outside authoritative  operational storage does not
governance                        participate in authoritative
                                  knowledge governance (F:12.4); it
                                  holds no contract-grade records in
                                  its own right

nothing authoritative lives       no contract-grade record may exist
only in staging                   only in staging; if a preservation
                                  or recovery flow stages record
                                  material, the recorded source of
                                  truth remains the estate's recorded
                                  state, and staged material that has
                                  not been promoted through the
                                  ratified record disciplines is
                                  disposable

staging is never an authority     a staged copy of a record is never
                                  more authoritative than the
                                  recorded original; recovery rebuilds
                                  from recorded state, never from
                                  staging convenience
```

### Determination 2 — The Persistence-Tier Envelope (CQ-01; ADR-0136 Determination 12 routed obligation)

**The F:12.3 persistence tiers are ratified as the preservation
envelope over ADR-0136's record grades: Tier 1 authoritative knowledge
must persist, Tier 2 materialised understanding should persist, Tier 3
operational knowledge persists optionally and is regenerable, and Tier
4 runtime state is transient — durability is assigned by consequence of
loss, and the mapping from ADR-0136's grades into the envelope is
one-directional: the envelope sizes preservation and never reclassifies
a record.**

```text
The four persistence tiers (F:12.3 ratified)

Tier 1  Authoritative Knowledge     must persist; failure impact =
                                    knowledge loss
        Assertions, Relationships, Collections, governance metadata,
        provenance, trust metadata — the ADR-0136 contract-grade
        record families; every contract-grade record lives in the
        Tier 1 envelope and is covered by the backup discipline
        (Determination 4)

Tier 2  Materialised Understanding  should persist; failure impact =
                                    understanding drift, not knowledge
                                    loss
        Engrams, Engram derivation instructions, Understanding
        provenance, Understanding snapshots; a regenerated Engram is
        not guaranteed identical (ADR-0122); derivation instructions
        and understanding provenance are the record material that
        regeneration (Determination 8) and drift detection
        (Determination 9) depend on

Tier 3  Operational Knowledge       optional persistence; regenerable
        Derived assertions, discovery results, candidate sets,
        activation windows, hydration state — ADR-0136's
        retained-operational and ephemeral/derived classes per estate
        policy

Tier 4  Runtime State               transient; need not survive restart
        Live sessions, temporary context, streaming operations,
        traversal state, work queues; never authoritative
```

```text
The mapping rules (one-directional)

contract-grade ⇒ Tier 1        mandatory — no contract-grade record may
                               reside only below Tier 1; the ADR-0134
                               and ADR-0135 contract-grade families
                               (trust records, alignment records,
                               bridge records, the agreement) are
                               Tier 1 material

governance records ⇒ Tier 1    always — governance records are never
                               lower-tier material (ADR-0136
                               Determination 4)

retained operational ⇒ Tier 3  unless estate policy elevates a family
                               to Tier 1-style durability; elevation is
                               estate policy, never a grade change

ephemeral/derived ⇒ Tier 3/4   the ADR-0120 non-authoritative forms and
                               the ADR-0136 ephemeral class

no reverse mapping             a persistence tier never changes a
                               record's grade, its storage tier
                               (ADR-0136 Determination 2), its
                               authority, its classification or any
                               other doctrinal standing — the envelope
                               sizes preservation, it never reclassifies
```

**The two-axes distinction is explicit.** ADR-0136's five storage tiers
(Hot, Warm, Cold, Archive, Dark) and F:12.3's four persistence tiers
are different axes and must not be conflated: the storage tier is the
operational treatment of a live record; the persistence tier is the
durability and regenerability consequence class of the record family. A
Tier 1 record may sit in any storage tier (including Archive) and
remains Tier 1 material for preservation purposes; a Tier 3 artefact in
the Hot tier remains regenerable. No storage-tier transition and no
persistence-tier assignment implies the other.

### Determination 3 — The Snapshot Model (CQ-02)

**A snapshot is a point-in-time preservation package of the active
estate: it captures active artefacts at a moment, excludes archived
content by referencing it rather than inlining it, and is never itself
the authoritative state — the estate's authoritative state remains its
recorded state (ADR-0136 Determination 8).**

```text
The Lattice Snapshot (F:12.5 ratified)

Snapshot Manifest
+ Assertion Snapshot
+ Relationship Snapshot
+ Collection Snapshot
+ Engram Snapshot
+ Governance Snapshot
+ Exchange Snapshot
```

```text
The layers (F:12.5 contents, ratified at doctrine level)

Assertion Snapshot     Assertions with confidence, governance and
                       provenance exactly as recorded (ADR-0116,
                       ADR-0117)

Relationship Snapshot  Relationships and relationship metadata as
                       recorded (ADR-0118, ADR-0119)

Collection Snapshot    Collections, membership and collection metadata
                       as recorded (ADR-0125)

Engram Snapshot        Engrams, derivation instructions and
                       understanding metadata as recorded (ADR-0122,
                       ADR-0123) — Tier 2 material, captured where
                       present

Governance Snapshot    governance state, trust policies, retention
                       policies — and, per ADR-0136's classification,
                       the estate's governance record families:
                       authority outcomes, review records, audit
                       trails, visibility classification metadata,
                       Trust Posture Records, Alignment Records, event
                       histories, the Bridge Lattice Agreement, bridge
                       governance and lifecycle records, and the Dark
                       Tier deletion records (proof of deletion
                       persists — ADR-0136 Determination 9)

Exchange Snapshot      subscriptions, federation agreements and
                       exchange state as recorded, with the ADR-0130
                       provenance floor intact (ADR-0130; ADR-0128)
```

```text
The Snapshot Manifest (F:12.5, ratified)

snapshot metadata      identity, timestamp, scope, producer
artefact counts        per-layer counts for completeness verification
version information    the recorded-state versions captured
dependency ordering    the layer order recovery must follow
                       (Determination 5)
archive references     pointers to archived knowledge — archived
                       artefacts are not inlined; the archive is
                       referenced, preserved in its archive state
```

The snapshot negations are structural:

```text
Snapshot ≠ Authoritative State   the estate's authoritative state is
                                 its recorded state (ADR-0136); a
                                 snapshot is a point-in-time
                                 preservation copy — capturing never
                                 makes the copy authoritative, and the
                                 active estate never defers to a
                                 snapshot as its state

Not A Governance Act             snapshot creation, scheduling and
                                 retention are operational acts under
                                 estate policy; no governance act is
                                 required to snapshot (DD-4)

Not A State Change               a snapshot captures; it never mutates
                                 — tier assignments, record grades,
                                 lifecycle states, governance state,
                                 classifications and trust records are
                                 unchanged by being snapshotted

Not A Visibility Mechanism       classification metadata is captured as
                                 recorded; a snapshot never re-derives
                                 or re-evaluates visibility (AB-02)

Not A Trust Evaluation           captured trust and alignment records
                                 are preserved as recorded; no
                                 snapshot act evaluates them (AB-03)
```

**Snapshot scope.** Snapshots are lattice-scoped preservation units
(F:12.5). Where the estate is a bridge lattice (ADR-0135), the bridge
estate's contract-grade records are captured within its own governance
boundary, consistent with the four-leg independence doctrine: no
snapshot construct produces a bridge-level aggregate posture, and the
per-leg records are captured as the separate records they are.

### Determination 4 — Backup Doctrine (CQ-03)

**A backup is a recoverable preservation package composed of
snapshots, their manifests, archive references and the metadata that
makes restoration verifiable — lattice-scoped, with meshes coordinating
backup operations while lattices remain the authoritative backup
boundary; a backup's restoration eligibility is determined by
verification, and an unverified backup is not a recovery input.**

```text
Backup contents (F:12.7 ratified)

snapshots              the captured layer packages (Determination 3)
snapshot manifest      the manifest governing dependency ordering and
                       completeness verification
archive references     pointers to archived knowledge preserved in its
                       archive state
backup metadata        scope, timestamp, provenance of the backup act
verification data      integrity material for post-restore and
                       pre-restore verification
signatures             integrity and origin attestation
encryption metadata    protection posture of the package
```

```text
Backup operations (F:12.7 ratified)

compress, encrypt, sign, verify — operational acts under estate policy;
verification gates eligibility: a backup whose verification or
signature check fails is not a recovery input (fail-closed). Eligibility
is determined by verification, never by recency, convenience or
availability.
```

**Scope and coordination.** Backups are lattice-scoped (F:12.7). In
multi-lattice environments, meshes coordinate backup operations —
scheduling, de-duplication and coordination of cross-lattice activity —
while lattices remain the authoritative backup boundary. The coordination
discipline is structural: mesh coordination changes no membership
(DF-B consumed read-only), creates no cross-lattice backup authority,
and never aggregates one estate's records into another's boundary. Where
the estate is a bridge lattice (ADR-0135), the bridge estate's records
are backed up within its own governance boundary, and no backup
construct may produce a bridge-level aggregate posture — the per-leg
records are backed up as the separate records they are.

The backup negations are structural:

```text
Not A Governance Act             backup creation, scheduling and
                                 verification are operational; the
                                 governance-bound acts are unchanged
                                 (DD-4)

Not An Authoritative State       a backup package is a recoverability
                                 artefact; restoring it restores
                                 recorded state (Determination 5) — the
                                 package itself never becomes
                                 authoritative by existing

Not A Visibility Mechanism       backup and restore never change
                                 visibility outcomes; classifications
                                 travel as recorded (AB-02)

Not A Trust Re-Evaluation        restoration of trust records re-
                                 evaluates nothing (AB-03)
```

### Determination 5 — Recovery Mechanics (CQ-04; Primary Commission Focus)

**Recovery restores recorded state, hierarchically and in order —
Assertions → Relationships → Collections → Engrams → Governance →
Exchange State → Operational — never as a monolithic operation; the
sole recovery input is recorded state carried by verified backups,
manifests and archive references, and every ADR-0136 recovery
prohibition binds these mechanics verbatim.**

```text
The restoration sequence (F:12.8 ratified, manifest-ordered)

Assertions      canonical knowledge first — the record base
     ↓
Relationships   the meaning-bearing links between knowledge
     ↓
Collections     scope and membership structure
     ↓
Engrams         materialised understanding (Tier 2 — restored where
                recorded; regenerable where absent, per
                Determination 8)
     ↓
Governance      governance records, trust records, alignment records,
                bridge records, visibility classifications, deletion
                records — restored as recorded, in their recorded
                states, including archive state and terminal states
     ↓
Exchange State  subscriptions, agreements, exchange records — restored
                as recorded with provenance intact
     ↓
Operational     Tier 3/4 operational state — restored or regenerated
                as recorded state permits; never authoritative
```

```text
Recovery inputs (fail-closed eligibility)

verified backups       packages whose verification and signatures pass
                       (Determination 4)

snapshot manifests     dependency ordering and completeness counts —
                       recovery follows the manifest's ordering and
                       verifies layer completeness against the counts

archive references     archived knowledge is restored to its archive
                       state — recovery of an archive reference
                       restores archived material as archived, never
                       as active (rehydration is a separate,
                       governance-authorised act, Determination 7);
                       an archive reference is a recovery input only
                       against preserved archive state — a reference
                       whose target cannot be verified is reported,
                       never silently skipped, and recovery never
                       substitutes active-state reconstruction for
                       archived material

recorded state         nothing else — recovery consumes recorded state
                       and never synthesises state to fill a gap
```

**The ADR-0136 never-recomputes constraints, executed verbatim as
binding mechanics constraints (ADR-0136 Determination 8; AB-01):**

```text
no re-evaluation of trust      no posture, level or capability is
                               recomputed at recovery; restored trust
                               and alignment records are consumed as
                               recorded (ADR-0134)

no re-derivation of status     Fact Status is never re-assigned by
                               recovery; restored knowledge carries its
                               recorded status (ADR-0117)

no re-classification           visibility classifications are restored,
                               never re-derived (ADR-0133)

no re-acceptance               restored knowledge is not re-accepted;
                               the recorded acceptance state is what
                               governs (ADR-0124)

no resurrection                terminated postures, retired bridges,
                               withdrawn legs and deleted knowledge are
                               never resurrected; a dark record proves
                               deletion — the deleted knowledge is not
                               restored (ADR-0136 Determinations 6, 7
                               and 9; ADR-0135)

no silent regeneration         materialised forms and understanding
                               state may be regenerated after recovery
                               where recorded state permits; every
                               regeneration is recorded as
                               regeneration (Determination 8) and drift
                               detection applies (Determination 9)
```

**Partial recovery and recovery posture.** Ordered layers permit
partial restoration. While recovery is incomplete, the estate operates
fail-closed: surfaces evaluate against restored recorded state only,
absent layers are absent — never presumed — and no layer is synthesised
to fill a gap. A completed layer is verified against the manifest's
counts and versions; what passes verification is recorded state, and
what does not is reported, never silently repaired.

**Recovery is not a governance act and not rehydration.** Recovery
requires no new governance decision because it creates none — it
restores the recorded state, including its governance-bound states
(archive state, terminal states) exactly as recorded. Rehydration of
archived knowledge after recovery is a separate, governance-authorised
act (Determination 7): recovery returns the estate to what its records
record; rehydration changes what participates.

### Determination 6 — Archive Participation (CQ-05)

**Archived knowledge does not participate in Discovery, Understanding,
Subscriptions, Re-Evaluation or Placement unless rehydrated — an
operational participation discipline that excludes without demoting:
archived knowledge remains authoritative knowledge of its estate,
recoverable by design, with identity, authority, provenance and
visibility classification invariant (ADR-0136 consumed).**

```text
The exclusion envelope (F:12.6 ratified, surface by surface)

Discovery       archived artefacts are not candidate material and not
                discovery targets; candidate construction excludes
                them (ADR-0126 consumed — the pipeline is unchanged;
                exclusion is a participation boundary on inputs, not a
                new pipeline stage)

Understanding   archived artefacts are not understanding inputs;
                Synthesis consumes active knowledge (ADR-0115 seam
                consumed)

Subscriptions   no subscription matching against archived artefacts;
                no subscription-matched discovery event arises from
                archived material (ADR-0128 consumed)

Re-Evaluation   archived artefacts are not mesh re-evaluation
                subjects; the ADR-0132 trigger set is closed and not
                extended by archive state

Placement       archived artefacts are not placement subjects
                (placement itself remains DF-C's, consumed read-only)
```

**What archived knowledge still participates in.** The exclusion is a
participation boundary on operational surfaces, never a wall around
governance: governance review, lifecycle review, challenge and audit
reach archived knowledge as recorded material — governance always sees
its own records. Where a governance surface legitimately accesses
archived knowledge, the ADR-0133 evaluation-at-access discipline applies
unchanged to that access.

```text
The archive participation negations

Archive ≠ Deletion             archived knowledge remains authoritative
                               knowledge of its estate (ADR-0136
                               Determination 2); deletion is the
                               exceptional, governance-authorised,
                               dark-recorded act (ADR-0136
                               Determination 9, consumed)

Not A Visibility Demotion      exclusion is a participation rule, not a
                               visibility class or demotion; the
                               archived artefact's classification is
                               unchanged and no tier or archive state
                               is ever a visibility input (AB-02)

Not A Governance Signal        archive state is not an authority,
                               acceptance, trust or capability signal
                               (AB-01, AB-03)

Not A Lifecycle Shortcut       exclusion does not age, decay or delete;
                               lifecycle progression remains ADR-0136's
                               discipline
```

**Archived knowledge in preservation artefacts.** Snapshots reference
archived content rather than inlining it (Determination 3); backups
carry archive references (Determination 4); recovery restores archived
material to its archive state (Determination 5). The archive tier is
thus a first-class preservation participant — historical knowledge
preserved in its own state, recoverable by design.

### Determination 7 — Rehydration Behaviour (CQ-06)

**Rehydration is the governance-authorised return of an archived
artefact to the active fabric: it restores full participation exactly
as recorded and re-adjudicates nothing — the artefact's identity,
canonical content, authority, acceptance, classification, provenance
and governance history are invariant, exactly as recorded.**

```text
The rehydration doctrine (ADR-0136 Determinations 1 and 2, executed)

who authorises      governance, under the estate's recorded policy —
                    rehydration remains governance-authorised
                    (rehydrate ≠ governance-free; ADR-0136)

what changes        participation — the five excluded surfaces
                    (Determination 6) re-include the artefact; storage
                    tier — Archive to the estate-policy restored tier;
                    lifecycle state — the artefact resumes the state
                    its records record (ADR-0136 Determination 8)

what does not       everything doctrinal: identity, canonical content,
change              authority, acceptance and classification remain
                    exactly as recorded; no re-acceptance, no
                    re-classification, no re-authorisation of the
                    knowledge itself (ADR-0136's rehydration clause,
                    consumed verbatim)

the act record      the rehydration act is recorded — who authorised,
                    when, what was rehydrated, with the act and its
                    outcome bound (the R-2 pattern, ADR-0129); the
                    record is a governance record of the act
```

**Rehydration ≠ recovery.** Recovery restores the estate to its
recorded state, including archive state (Determination 5); rehydration
moves an artefact from archive to active participation — a distinct,
governance-authorised act. A recovered estate whose records record
archived artefacts has archived artefacts; rehydration is what returns
them to the active fabric, and nothing in recovery performs it
implicitly.

**Rehydration never:** re-accepts knowledge, re-derives Fact Status,
re-classifies visibility, re-evaluates trust or alignment, resurrects
deleted knowledge (a dark record is terminal — deleted knowledge has no
archive state to rehydrate from), or widens visibility. Restored
participation is the artefact's own recorded participation, evaluated
at access under the ADR-0133 discipline as always.

### Determination 8 — Engram Regeneration (CQ-07)

**A materialised Engram may be regenerated from its derivation
instructions, underlying knowledge and recorded understanding
provenance; regeneration replaces materialised understanding and never
mutates knowledge, never re-adjudicates acceptance and is always
recorded as regeneration — a regenerated Engram is not guaranteed
identical to the original (ADR-0122, unchanged).**

```text
What is regenerated     only the materialised Engram — the Tier 2
                        artefact (Determination 2); regeneration
                        rebuilds materialised understanding, never
                        knowledge

what is preserved       the record material that makes regeneration
                        possible and accountable: derivation
                        instructions, understanding provenance and
                        Understanding Event records (ADR-0122,
                        ADR-0123; ADR-0136's classification) — never
                        destroyed, overwritten or pruned by
                        regeneration; the replaced Engram's record
                        history persists

what is reconstructed   the materialised artefact only — derivation
                        instructions and provenance are inputs, not
                        products

who regenerates         Synthesis, per the ratified stewardship seam
                        (ADR-0115: Synthesis owns Engram Generation
                        and Engram Refresh); preservation machinery
                        may trigger or stage regeneration and never
                        performs the understanding itself
```

```text
The regeneration act record (R-2 pattern, ADR-0129)

the act, its inputs and its outcome are bound: which Engram was
regenerated, from which derivation-instruction and provenance record
versions, against which knowledge state — recorded as regeneration
(ADR-0136 Determination 8: no silent regeneration); a regeneration
without its act record is prohibited
```

Regeneration never:

```text
mutates knowledge          the underlying Assertions, Relationships and
                           Collections are inputs, never products
                           (ADR-0116; AB-01)

re-adjudicates acceptance  regeneration itself is not an acceptance
                           act; whether a regenerated Engram requires
                           acceptance review is the estate's
                           understanding doctrine (ADR-0122, ADR-0123
                           consumed) — Engram Acceptance State is
                           distinct from Fact Status and neither is
                           changed by the regeneration act alone

changes status,            Fact Status, visibility classifications and
visibility or trust        trust/alignment records are untouched
                           (AB-02, AB-03)

proceeds silently          every regeneration is recorded and drift-
                           detectable (Determination 9)
```

**Preservation prefers the original.** Preserving a materialised Engram
where practical (F:12.1; Tier 2 should persist) is the standing
posture; regeneration is the fallback when the materialised artefact is
lost or decayed — not the default path and never a substitute for
preservation. Understanding snapshots (F:12.5; Tier 2) exist precisely
so that historical materialised understanding survives as recorded
material.

### Determination 9 — Engram Drift Detection (CQ-08; F12-OQ5 Dispositioned)

**F12-OQ5 is resolved as discipline-determined: regenerated Engrams are
compared against historical Understanding by consuming recorded
understanding material only — derivation instructions, understanding
provenance and Understanding Event records — and the comparison
produces a drift observation that routes to review; drift is detected
and recorded, never auto-corrected, and the comparison method itself is
deliberately estate policy.**

**Why the concern is resolvable at architectural grade.** ADR-0122
guarantees that a regenerated Engram is not identical to the original —
identity-restoring comparison is architecturally unavailable, so the
corpus's answer cannot be "how to restore identity" but "how divergence
is observed, recorded and governed." The ADR-0122/ADR-0123 record
discipline supplies exactly the evidence base that comparison requires:
the original's derivation instructions, understanding provenance and
Understanding Events are preserved record material (Determination 8).
F12-OQ5 asks how comparison should work; the architectural answer is
the evidence discipline, the record and the routing — the metric is
operational.

```text
The drift-observation discipline (F12-OQ5 resolved)

what is compared        a regenerated Engram against the historical
                        understanding material recorded for it —
                        derivation instructions, understanding
                        provenance and Understanding Event records
                        (Determination 8's preserved material)

what evidence is        recorded understanding material only — no
admissible              comparison against unrecorded state, no
                        inference from confidence or usage signals as
                        drift evidence (those are lifecycle signals
                        under ADR-0136 Determination 1, consumed
                        read-only and distinct)

what the comparison     a drift observation — a recorded operational
produces                record of what was compared, what evidence was
                        consumed and what divergence was observed
                        (retained per estate policy, ADR-0136's
                        retained-operational class)

what drift may cause    review candidacy — lifecycle review under
                        ADR-0136, Synthesis refresh consideration
                        under the ADR-0115 seam, mesh re-evaluation
                        where its ratified triggers apply (ADR-0132,
                        consumed; the trigger set is closed and not
                        extended by drift observations) — and never
                        auto-mutation

what drift never does   drift never changes the Engram's acceptance
                        state, never changes Fact Status, never
                        changes knowledge, never changes visibility
                        classifications and never changes trust or
                        alignment records (AB-01, AB-02, AB-03)

the comparison method   similarity models, metrics and thresholds are
                        estate policy; the corpus fixes the admissible
                        evidence, the record, the routing and the
                        prohibitions — deliberately not the algorithm
```

**F12-OQ5 disposition: RESOLVED (discipline-determined).** The
architectural question — how regenerated Engrams are compared against
historical Understanding — is answered: by consuming recorded
understanding material only, producing a recorded drift observation,
routed to review, never auto-corrected. The quantitative comparison
standards (formal drift metrics and similarity models) are deferred as
a new concern — **CAND-0144-NQ1 (formal drift-comparison standards)** —
deferred without an owner until explicitly claimed (the F9-FC5 and
CAND-0141-NQ1 precedent); no successor may treat the metric question as
discharged by this record.

### Determination 10 — Retention, Disposal And Dark-Tier Enforcement (CQ-09)

**Retention enforcement is the operational execution of recorded
governance policy: machinery evaluates recorded schedules and executes
disposal only where policy authorises — and governance records are
disposed only by governance act; where policy is absent, ambiguous or
evaluation fails, records are retained — enforcement fails closed
toward preservation.**

```text
How recorded policy becomes operational behaviour

recorded policy     the estate's retention durations and disposal rules
                    as governance records (ADR-0136 Determination 9:
                    policy-determined, no universal schedule)
     ↓
operational         enforcement machinery materialises the recorded
schedules           policy into evaluation schedules — a faithful
                    execution of policy, never an amendment of it
     ↓
evaluation          scheduled evaluation against record classes and
                    recorded policy
     ↓
disposal            executed only where policy authorises, producing
                    its act record with the act and outcome bound
                    (R-2, ADR-0129)
```

```text
The enforcement boundaries

enforcement never decides   machinery stages, evaluates and executes;
                            governance-record disposal decisions are
                            governance acts (ADR-0124; ADR-0136
                            Determinations 4 and 9) — enforcement may
                            surface candidates for governance disposal
                            and never performs the disposal itself

enforcement never changes   no enforcement act changes a record's
doctrine                    grade, storage tier, lifecycle state,
                            visibility classification, trust record or
                            governance state — retention enforcement is
                            not a lifecycle actor (ageing, decay,
                            review and archival remain ADR-0136's
                            discipline)

enforcement fails closed    absent policy, ambiguous policy or
                            evaluation failure ⇒ retain; silence
                            retains; enforcement never defaults to
                            disposal; enforcement errors are recorded,
                            never silent
```

**Dark-tier operational handling (F12-OQ3's operational dimension,
executed per the ADR-0136 Determination 9 resolution).** Dark records
persist as governance records: how long a dark record is physically
kept is the estate's recorded retention policy; disposal of a dark
record is a governance act, operationally executed through the same
enforcement discipline with its own act record; dark records are never
aged, pruned or expired by storage-side or enforcement-side rules, and
no enforcement schedule may dispose a dark record without the
governance act behind it.

### Determination 11 — Subscription-Volume Governance (ADR-0128 Observation O-3)

**The ADR-0128 subscription-volume obligation is acknowledged and
executed at operational grade: rates, quotas and load controls bound
subscription delivery and notification volume — and no preservation or
operational-load activity can alter ranking, subscription or discovery
behaviour: volume controls bound delivery, never semantics.**

```text
The obligation (ADR-0128 Observation O-3, acknowledged)

subscription volume governance — rates, quotas and load controls over
subscription delivery and notification volume — is an explicit CAND-
0144 obligation deferred from ADR-0128. The architectural side —
subscription lifecycle states, admissibility bounds and the fail-closed
delivery-time visibility discipline — is ratified in ADR-0128 and is
consumed, never redefined. This determination executes the operational
side.
```

```text
The load-discipline surface (operational, behind the ratified contract)

delivery rates         bounds on notification delivery velocity
quotas                 per-subscriber and per-surface delivery quotas
backpressure           load-driven degradation of delivery throughput
batching and fan-out   operational delivery mechanics (ADR-0128
control                Determination 9: channels, transports,
                       guarantees, batching, fan-out and retry are
                       operational concerns behind the ratified
                       Notification Contract)

retry                  bounded retry under the same visibility
                       discipline — a retried delivery re-evaluates
                       visibility at the delivery event, never caches
                       a past evaluation
```

**The disposition (commission expected answer: No — affirmed).** No
preservation activity — snapshot, backup, recovery, rehydration,
retention enforcement, engram regeneration or drift detection — can
alter ranking, subscription or discovery behaviour:

```text
ranking remains    the nine ratified surfaces and the no-tenth-surface
the nine           rule (ADR-0128); no preservation signal, load
                   signal or preservation act is ever a ranking input

subscriptions      subscription matching remains subscription-matched
match as           discovery events over active knowledge (ADR-0128);
ratified           archived knowledge generates no matching events
                   (Determination 6); volume controls bound delivery,
                   never what matches

discovery          discovery execution remains ADR-0126's canonical
remains            pipeline; preservation consumes discovery records
ratified           and never participates in discovery semantics

visibility         the V-1…V-4 fail-closed delivery-time visibility
bounds every       discipline binds every delivery mechanism (ADR-0128,
delivery           Determination 9) — load controls degrade delivery,
                   never relax the discipline

no silent drop     no operational posture may deliver what visibility
                   denies or silently drop without the content-free
                   denial record (ADR-0128, binding verbatim);
                   degradation under load is recorded — queueing,
                   backpressure and denial records — and never becomes
                   a semantic change
```

### Determination 12 — Successor Contracts And Boundary Preservation Record (CQ-10)

**Successor ownership is explicit and non-overlapping; every ratified
doctrine is consumed unchanged and this record adds none.**

**Estate onboarding (the ADR-0136 adoption posture, executed).** The
ADR-0136 Determination 12 routed obligation — estate-onboarding
classification support for adopting estates — is executed here:
adopting estates bring their existing records into the preservation
envelope without new doctrine:

```text
The onboarding execution (ADR-0136 Determination 12 routed obligation)

existing records        classified at adoption under ADR-0136's
enter the envelope      adoption posture (ADR-0136 Determination 3)
by grade                and enter the persistence envelope
                        (Determination 2) by their recorded grade —
                        contract-grade records enter Tier 1 and are
                        covered by the backup discipline
                        (Determination 4); no reclassification
                        occurs

the recovery baseline   the estate's first verification-gated backup
                        (Determination 4) establishes the recovery
                        baseline — until a verified backup exists,
                        recovery eligibility is fail-closed exactly
                        as at any other time

retention attachment    retention enforcement (Determination 10)
                        attaches to recorded policy — wherever and
                        whenever the estate's retention policy is
                        recorded; absent recorded policy, the
                        fail-closed-toward-preservation posture
                        governs (silence retains)

no retroactive change   onboarding creates no new grade, no new
                        lifecycle state, no new governance class and
                        no new preservation tier; ADR-0136 remains
                        authoritative, and no ratified doctrine is
                        changed retroactively
```

```text
CAND-0145 (Operational Governance and Knowledge Health)
    Consumes: the preservation machinery's records as metric sources
    (candidate metrics: backup success and verification-failure rates,
    recovery duration and layer completeness, rehydration rates, drift-
    observation frequency and divergence distributions, retention-queue
    depth, disposal counts, dark-record inventory); produces no
    preservation semantics and holds no exemption from visibility or
    governance (DA-FC1 stands); operational health, dashboards and
    lifecycle analytics are its scope (AB-05) — this record's act
    records and observations are its raw material, never its authority.

DF-A (Distributed Fabric Foundations)
    Consumed read-only: preservation is estate-level doctrine; fabric
    identity is DF-A's; the lattice-scoped backup boundary references
    estate identity without authoring it; if DF-A refines fabric
    identity, preservation records inherit the refinement through
    lineage, never through retroactive rewrite.

DF-B (Node And Mesh Membership Model)
    Consumed read-only: meshes coordinate backup operations
    (Determination 4) while lattices remain the authoritative backup
    boundary; membership and operational participation are DF-B's, and
    no coordination mechanism herein changes membership, participation
    or exchange rights.

DF-C (Placement Policy Framework)
    Consumed read-only: preservation copies, snapshot packages and
    backup packages are not placement decisions; placement policy —
    where knowledge resides across the fabric — is DF-C's and remains
    preservation-neutral, visibility-neutral and trust-neutral; no
    placement decision may change a preservation boundary herein, and
    no preservation act may direct placement.
```

```text
Boundary preservation record — consumed unchanged

ADR-0115   stewardship seams consumed — Iceberg preserves, Synthesis
           understands, Governance decides; preservation authors no
           semantics (AB-01)
ADR-0116   Assertion identity, authority and immutability — snapshots,
           backups and recovery preserve and restore canonical content
           exactly as recorded
ADR-0117   Fact Status belongs to knowledge — recovery restores
           recorded status, never re-derives (the never-recomputes
           constraint)
ADR-0118   relationship independence — relationship records are
           preserved as recorded, never produced by preservation
ADR-0119   Registry Owns Meaning — preservation consumes record
           material, never interprets predicate meaning
ADR-0120   storage represents, never defines — the regenerability of
           materialised forms rests on it; regeneration records
           itself, never silently replaces
ADR-0121   Perspective = Why, Lens = How — preservation machinery is
           governance-context-neutral
ADR-0122   Engram = What Is Understood; regenerated ≠ identical —
           consumed verbatim; regeneration mechanics (Determination 8)
           and drift detection (Determination 9) execute its routing
ADR-0123   Understanding Event canonical — understanding provenance is
           the admissible drift evidence and preserved record material
ADR-0124   governance owns retention policy and deletion authority;
           preservation follows governance and never creates it;
           governance-record disposal is a governance act (AB-01)
ADR-0125   collections preserved as recorded scope and membership;
           preservation acquires no collection authority
ADR-0126   discovery execution untouched; archive exclusion is a
           participation boundary on inputs, not a pipeline change
ADR-0127   context and snapshot class sets closed; the Mesh class is
           not activated by any preservation construct
ADR-0128   ranking surfaces, subscription lifecycle and the
           Notification Contract consumed verbatim; the volume
           obligation executed (Determination 11) without semantic
           change; V-1…V-4 and the no-silent-drop rule bind every
           delivery mechanism
ADR-0129   the R-2 input/outcome binding adopted for every preservation
           act record (recovery layers, rehydration acts, regeneration
           acts, disposal acts)
ADR-0130   XB-1…XB-6 and the D-5 provenance floor consumed unchanged;
           the exchange snapshot layer preserves exchange records with
           provenance intact
ADR-0131   analytics records are retained operational material;
           DA-FC1 stands — preservation never converts observation
           into governance input
ADR-0132   the re-evaluation trigger set is closed and not extended by
           preservation or drift events; contradiction record material
           persists
ADR-0133   visibility classification persists as governance metadata;
           preservation, recovery, rehydration and retention never
           change visibility outcomes (AB-02)
ADR-0134   trust and alignment records restored as recorded, never
           re-evaluated; terminated postures remain terminal through
           recovery (AB-03)
ADR-0135   bridge records restored as recorded within the estate's own
           boundary; no bridge-level aggregate is ever produced by any
           snapshot, backup or recovery construct; retired bridges
           persist as history through recovery
ADR-0136   the recovery-state doctrine, retention doctrine, record
           classification and storage tiers consumed verbatim; the
           never-recomputes list binds these mechanics (AB-01); the
           Determination 12 routed obligations are executed by
           Determinations 2–10 and by the estate-onboarding
           execution herein (Determination 12) (AB-01…AB-05)
```

## Non-Goals

This record does not define:

```text
Lifecycle semantics           ADR-0136 — consumed verbatim; ageing,
                              decay, review, archival and deletion
                              doctrine are unchanged (AB-01)

Persistence grades            ADR-0136 Determination 3 — the envelope
                              maps over the grades and never
                              reclassifies (AB-01)

Retention doctrine            ADR-0136 Determination 9 — this record
                              executes the recorded policy, never
                              authors it (AB-01)

Recovery-state doctrine       ADR-0136 Determination 8 — recorded state
                              = authoritative state is consumed
                              verbatim (AB-01)

Trust semantics               ADR-0134 — consumed verbatim; recovery
                              restores trust records and re-evaluates
                              nothing (AB-03)

Bridge semantics              ADR-0135 — consumed verbatim; bridge
                              records are restored, never re-aggregated
                              (AB-03)

Visibility semantics          ADR-0133 — consumed verbatim; preservation
                              machinery is a visibility consumer (AB-02)

Governance semantics          ADR-0124 — consumed verbatim (AB-01)

Discovery semantics           ADR-0126 — consumed verbatim

Operational health metrics    CAND-0145 (AB-05)

Lifecycle analytics           CAND-0145 (AB-05)

Governance health and         CAND-0145 (AB-05)
operational KPIs

Backup products, storage      implementation — no technology is
engines or recovery tooling   selected herein (ADR-0120 neutrality)
```

This record does not introduce:

```text
New authority classes         ADR-0124 stands; AB-01

New governance instruments    ADR-0124 stands; AB-01

New visibility classes        ADR-0133 stands; no preservation state is
                              a class

New lifecycle states          ADR-0136's six-state lifecycle stands;
                              preservation adds none

New persistence grades        ADR-0136's three-grade classification
                              stands; the envelope adds none

New ranking surfaces          ADR-0128's nine surfaces stand; no
                              preservation signal is a tenth surface

New storage tiers             ADR-0136's five tiers stand

Resurrection semantics        terminated postures, retired bridges and
                              deleted knowledge stay as recorded

Silent regeneration           every regeneration is recorded and drift-
                              detectable

Universal retention           retention is recorded estate policy
schedules                     (ADR-0136; executed, not authored)
```

## Consequences

**Benefits.**

```text
ADR-0136 is operationalised   the routed obligations are executed: the
                              persistence-tier envelope, snapshot/
                              backup/recovery mechanics, archive
                              participation, rehydration, engram
                              regeneration and drift detection, and
                              retention enforcement now have
                              ratifiable doctrine, closing the last
                              open successor contract of the
                              lifecycle ratification

Recovery is bounded and       ordered-layer restoration with verifiable
predictable                   inputs, the never-recomputes list as
                              binding constraints and fail-closed
                              partial-recovery posture — implementers
                              and operators know exactly what a
                              restored estate means and what recovery
                              can never do

Archives participate on       the five-surface exclusion envelope makes
real terms                    archive state operational without
                              demotion — governance keeps full access,
                              operational surfaces have a clear rule

F12-OQ5 is dispositioned      drift detection has an architectural
                              answer — admissible evidence, recorded
                              observation, review routing, no auto-
                              correction — with the metric question
                              honestly deferred rather than silently
                              resolved

The exchange obligation is    ADR-0128's O-3 flag is executed: volume
closed                        governance exists, bounded by the
                              ratified visibility and no-silent-drop
                              disciplines

Successors are unblocked      CAND-0145 composes against a fixed
                              preservation record model; DF-A/DF-B/DF-C
                              contracts are explicit and read-only
```

**Costs and trade-offs.**

```text
Fail-closed recovery          partial recovery leaves an estate
posture                       operating against restored recorded state
                              only — absent layers are absent, and
                              operations may be degraded until recovery
                              completes; the cost of never
                              synthesising state is visible
                              incompleteness, accepted deliberately

Verification-gated backups    an unverified backup is not a recovery
                              input regardless of recency or
                              convenience — verification is a standing
                              operational obligation, and a failed
                              verification is a discovered risk, not a
                              hidden one

Drift is observed, not        drift detection routes to review rather
corrected                     than correcting — estates must staff the
                              review path or drift observations
                              accumulate as visible backlog; the
                              alternative (auto-correction) is
                              prohibited as silent regeneration

The metric is deferred        comparison methods are estate policy and
                              the formal standards are unowned
                              (CAND-0144-NQ1) — two estates may detect
                              divergent drift signals until a claimed
                              standard emerges; the architectural
                              record, evidence and routing disciplines
                              keep the observations comparable even
                              where the metrics are not

Snapshot and backup           the Tier 1 must-persist envelope plus
burden                        verifiable packages is real storage and
                              operational cost — the price of the
                              preservation posture, accepted because
                              the alternative is knowledge loss

Volume controls are           delivery under load degrades in recorded
visible degradation           ways rather than silently — operators
                              see backpressure and denial records, and
                              must operate to the recorded degradation
                              posture
```

## Risks

```text
R-1  Recovery mechanics drifting into recomputation — mitigated: the
     never-recomputes list is executed verbatim as binding mechanics
     constraints (Determination 5); re-evaluation, re-derivation,
     re-classification, re-acceptance, resurrection and silent
     regeneration are each prohibited; the ADR-0136 doctrine/mechanics
     boundary is restated in every relevant determination

R-2  Snapshot or backup read as authoritative state — mitigated: the
     negations are structural (Determinations 3 and 4); a preservation
     package is a copy, eligibility is verification-gated, and the
     estate's authoritative state remains its recorded state

R-3  Archive exclusion read as visibility demotion or governance signal
     — mitigated: the exclusion envelope is a participation boundary on
     five named operational surfaces (Determination 6); governance
     surfaces retain full access; classification is invariant and no
     archive state is a visibility, trust or authority input

R-4  Rehydration read as governance-free restoration — mitigated:
     rehydration remains governance-authorised (Determination 7;
     ADR-0136 consumed verbatim) and re-adjudicates nothing; recovery
     and rehydration are explicitly distinct acts

R-5  Regeneration read as silent recreation — mitigated: every
     regeneration is recorded with its act record (Determination 8),
     drift detection is mandatory where regeneration occurs
     (Determination 9), and regeneration is the fallback, never the
     default (preservation prefers the original)

R-6  Retention enforcement becoming disposal pressure — mitigated:
     enforcement fails closed toward preservation (Determination 10);
     governance records are disposed only by governance act; dark
     records are never pruned by storage-side or enforcement-side
     rules; silence retains

R-7  Volume controls silently degrading delivery — mitigated: the
     no-silent-drop rule binds verbatim (Determination 11); degradation
     is recorded through queueing, backpressure and content-free denial
     records; visibility is never relaxed under load

R-8  Bridge records aggregated through preservation constructs —
     mitigated: no snapshot, backup or recovery construct produces a
     bridge-level aggregate posture (Determinations 3, 4 and 5); per-leg
     records are captured and restored as the separate records they are
     (ADR-0135 consumed)
```

## Alternatives Rejected

```text
AR-1  Preservation as a storage-tier extension — folding snapshot,
      backup and recovery mechanics into ADR-0136's storage tiers so
      that tier position implies preservation treatment. REJECTED:
      ADR-0136 deliberately routed mechanics here and fixed the
      doctrine/mechanics boundary; collapsing them would make tier
      migration and preservation the same act, re-open a ratified
      determination and conflate two distinct axes (Determination 2's
      explicit two-axes rule).

AR-2  Snapshot as authoritative state — treating a snapshot as the
      estate's authoritative state while the estate operates. REJECTED:
      authoritative state is recorded state (ADR-0136 Determination 8);
      a snapshot is a point-in-time copy; treating it as authoritative
      would freeze governance state, bypass evaluation-at-access
      disciplines and make restoration a substitute for live records.

AR-3  Governance act per preservation operation — requiring a
      governance act for every snapshot, backup or recovery run.
      REJECTED: preservation operations create no governance state and
      therefore require none (Determination 1's negations); the
      governance-bound acts (archive, delete, rehydrate,
      governance-record disposal) already carry their authority under
      ADR-0136 and ADR-0124; per-act governance would make preservation
      unworkable and confuse mechanics with authority.

AR-4  Archive as pre-deletion staging — treating the archive tier as
      soft deletion with rehydration as an undead path. REJECTED:
      archive is recoverable by design and archived knowledge remains
      authoritative knowledge of its estate (ADR-0136 Determination 2,
      consumed); deletion is the exceptional, governance-authorised,
      dark-recorded act; the two postures must never blur, or deletion
      pressure would leak into the archive tier.

AR-5  Drift detection as automated correction — letting drift
      detection auto-correct or auto-regenerate divergent Engrams.
      REJECTED: drift is an observation routed to review
      (Determination 9); auto-correction would be silent regeneration
      plus governance-free mutation of materialised understanding —
      both prohibited by ADR-0136 Determination 8 and by this record's
      own negations; the review path is the ratified control point.

AR-6  Volume governance as a new subscription semantic — implementing
      load controls as changes to subscription matching, delivery
      visibility or event semantics. REJECTED: the architectural side
      is ratified in ADR-0128 and consumed, never redefined
      (Determination 11); volume controls bound delivery behind the
      ratified contract, and any semantic change would breach the
      no-redefinition boundary the obligation itself imposes.
```

## Follow-On Considerations

- **F-1 Ratification closure.** The follow-on disposition of the
  authoring commission (quality review → remediation → readiness
  determination → authority disposition) completed on 2026-11-12: this
  record is ratified and promoted as ADR-0137, and the concerns routed
  to it — the ADR-0136 Determination 12 routed obligations (the
  persistence-tier envelope, snapshot/backup/recovery mechanics
  restoring recorded state, the archive participation envelope and
  rehydration operational model, engram regeneration and drift
  detection, estate-onboarding classification support and retention
  enforcement) and the ADR-0128 Observation O-3 subscription-volume
  obligation — are formally resolved by the ratifying act recorded in
  the evidence basis. F12-OQ5 is resolved herein as
  discipline-determined (Determination 9) and the operations-family
  open-question register stands: CAND-0144-NQ1 deferred unowned,
  F12-OQ1 and F12-OQ4 open and jointly owned, F12-OQ2 standing with
  the ADR-0120/CAND-0121 record family, and F12-OQ3 resolved by
  ADR-0136 with its operational dimension executed herein (F-7).

- **F-2 CAND-0145 (Operational Governance and Knowledge Health)**
  composes against Determinations 5, 9, 10 and 12 (Determination 12):
  preservation act records, recovery outcomes, drift observations and
  retention/disposal records as metric sources; no metrics feedback
  (DA-FC1 stands); no exemption from visibility or governance.

- **F-3 Open questions stand with recorded ownership.** CAND-0144-NQ1
  (quantitative engram drift-comparison standards) is Deferred and
  Unowned — recorded, not discharged; no successor may treat the metric
  question as closed until explicitly claimed. F12-OQ1 (perspective-
  specific confidence) and F12-OQ4 (governance profile templates)
  remain Open and jointly owned by CAND-0143/CAND-0144 with the
  ADR-0117 confidence boundary fixed — none is discharged by this
  record; F12-OQ2 remains with the ADR-0120/CAND-0121 record family;
  F12-OQ3 was resolved by ADR-0136 and its operational dimension is
  executed herein (Determination 10).

- **F-4 Deferred future concerns stand unchanged:** F12-FC1
  (autonomous lifecycle management), F12-FC2 (knowledge vitality
  standards), F12-FC3 (large-scale fabric operation), F12-FC4
  (knowledge tier optimisation), F12-FC5 (historical understanding
  preservation — long-term preservation and replay of historical
  Engrams; the Understanding-snapshot and drift disciplines herein
  are its record base) and F12-FC6 (operational digital
  preservation). None is claimed by this record.

- **F-5 DF-A/DF-B/DF-C are consumed read-only (Determination 12):**
  fabric identity, mesh membership and placement policy are the
  distributed-fabric successors' concerns; the lattice-scoped
  backup boundary and mesh-coordination posture herein reference
  their concerns without authoring them, and refinements arrive
  through lineage, never retroactive rewrite.

- **F-6 Register updates** — the ECOS-F-01…ECOS-F-04 register updates
  (the CAND-0144 entry's status, the F12-OQ5 disposition class in the
  operations-family register resolved herein as discipline-determined,
  the CAND-0144-NQ1 deferred-concern registration and the successor-
  contract lines for CAND-0145) — are register matters for the
  authority at the next reconciliation, together with the monitoring
  observations O-1…O-4 recorded at disposition (CAND-0144-NQ1 deferred
  unowned, F12-OQ1/OQ4 standing jointly owned, register updates,
  distributed-fabric fabric-identity dependency).

- **F-7 The ADR-0128 subscription-volume obligation (Observation O-3)
  is executed by Determination 11:** the acknowledging note owed by
  the register's Authority Flag is discharged by this record's
  ratification, and no further ADR-0128 action is outstanding.

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 D-9 (Controlled ADR Reconciliation Pass), executing ACA-08 condition AC-08-4. Addendum-only: the body of this ADR above is preserved unaltered as historical record.*

### ACA-09 D-9 Clarification — Evidence Record Classes And Preservation Envelope (Prospective, ties to ACA-08 G-2)

This note records the inheritance relationship between the evidence
record classes granted canonical record-class status by ECOS-F ACA-09
(`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-ACA-09-adr-reconciliation-understanding-output-doctrine-artefact-authority-determination.md`
— D-3 Evolution Evidence and Evolution State plus the Candidate
classes, act L294–347; D-4 Maturity Evidence, L350–375; D-5 Dissonance
Evidence, L377–401) and this ADR's recorded-state preservation
doctrine.

The preservation doctrine this note invokes is this ADR's own ratified
doctrine: the preservation identity of Determination 1 (body, ~L385–416
— preservation consumes what the records record), the recorded-state
principle per ADR-0136 Determination 8 (recorded state is the
authoritative state; cited in this ADR at L142–159 and L1440–1448),
and recovery restoring recorded state (Determination 5, ~L762 onward).

The Evolution Evidence, Maturity Evidence, Dissonance Evidence,
Evolution State and Candidate record classes **inherit this ADR's
recorded-state preservation doctrine**: when their persistence
surfaces are built, what those surfaces preserve, snapshot, back up
and recover is the recorded state of those record classes, under the
same discipline this ADR ratifies for recorded state generally.

**Prospective status.** This note changes no ratified behaviour and
builds no persistence surface. The preservation envelope applies to
these classes when their persistence surfaces are built; until then it
is an inherited obligation awaiting its consuming build, not an active
mechanism. (Ties to ACA-08 G-2, which flagged evidence record-class
persistence as a forward obligation.) No ownership change and no new
concept is introduced.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-09 D-9; Review basis
ACA-08 execution record (O2/O8; ACA-08 G-2 tie); Mutation type:
addendum only.
