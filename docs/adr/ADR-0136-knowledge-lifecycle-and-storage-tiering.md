CAND-0143
Knowledge Lifecycle and Storage Tiering

Status: Ratified
 Date: 2026-11-12
 Category: Knowledge Fabric Architecture — Knowledge Lifecycle and Storage Tiering
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model); ADR-0123 (Understanding Model); ADR-0124 (Governance Stewardship Model); ADR-0125 (Collection Model); ADR-0126 (Discovery Model); ADR-0127 (Discovery Context Model); ADR-0128 (Discovery Ranking Strategy Model); ADR-0129 (Distributed Discovery Model); ADR-0130 (Federated Discovery Exchange Model); ADR-0131 (Discovery Analytics Model); ADR-0132 (Mesh Re-Evaluation and Contradiction Model); ADR-0133 (Visibility Model); ADR-0134 (Federation Trust and Governance Alignment Model); ADR-0135 (Bridge Lattice Pattern)
 Blocks: None (authorises CAND-0144 (Preservation, Snapshot, Backup and Recovery Model), CAND-0145 (Operational Governance and Knowledge Health) and the distributed-fabric successor contracts DF-A/DF-B/DF-C, which consume the lifecycle, tiering, retention and recovery-state doctrine and the record classification under this model)
 Source Candidate: .fugue/work/adr-candidates/CAND-0143-knowledge-lifecycle-and-storage-tiering.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-12)
 Numbering: Promoted as ADR-0136 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0136 Authority Disposition (ECOS-F Architecture Authority, 2026-11-12) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0136; authority findings A-01…A-10 satisfied with no ratification-blocking, promotion-impacting or dependency-impacting findings; the Knowledge Lifecycle and Storage Tiering model ratified as operational architecture over the ratified knowledge, governance and visibility disciplines — the six-state knowledge-artefact lifecycle ratified (Active → Ageing → Decaying → Review → Archive → Rehydrate-or-Delete), signal-driven by the nine-signal read-only set (usage, confidence, relationship and governance signals) with the only lifecycle consequence of decay being review candidacy and decay never implying deletion (F:12.2 consumed verbatim), with the six structural negations ratified and enforced (Not A Fact Status Change, Not A Governance Decision, Not An Acceptance Act, Not A Visibility Outcome, Not A Trust Signal, Not Discovery Behaviour) and governance records explicitly exempt from the lifecycle as retained records that are never aged, decayed or archived by the operational lifecycle; the five-tier storage model ratified (Hot, Warm, Cold, Archive, Dark) with tier transitions ratified as operational acts that change operational treatment and never truth — identity, canonical content, authority, governance state, provenance, Fact Status, visibility classification and participation rights invariant across every tier transition — with the tier negations ratified (Not A Visibility Mechanism, Not A Governance Act, Not A Trust Input, Not A Ranking Surface) and the Dark Tier ratified as the record of deletion holding deletion metadata (reason, authority, timestamp) and not the deleted knowledge, preserving proof of deletion rather than deleted knowledge, deletion without a dark-tier record prohibited, and dark records persisting as governance records; the three-grade record classification ratified (contract-grade / retained operational / ephemeral-derived) with the classification, not the storage technology, as the doctrine, governance records defaulting to contract grade, the remediated precedence discipline ratified (unclear governance character defaults to contract grade — uncertainty resolves toward preservation; no default path leads to ephemeral; no governance record is ever ephemeral); the remediated rehydration authorisation doctrine ratified — rehydration remains governance-authorised (rehydrate ≠ governance-free) while the knowledge's doctrinal standing (identity, authority, acceptance and classification) is never re-adjudicated at rehydration and remains exactly as recorded; the adoption posture ratified — existing records are classified at adoption under Determination 3 with no retroactive change to ratified doctrine and no new lifecycle state or persistence grade created by adoption; governance record persistence ratified (storage never decides, never promotes, never expires; challenge survives; current governance state is what the current records record, never what storage recomputes); visibility metadata persistence ratified with ADR-0133 consumed verbatim (classification persists as governance metadata across every tier transition; retention, archive and tiering never change visibility outcomes; archive is not a visibility demotion and rehydration is not a visibility grant; no tier class; the derived-artefact discipline consumed without exemption); trust and alignment persistence ratified executing the ADR-0134 Determination 12 contract verbatim (Trust Posture Records, Alignment Records and event histories at contract grade with lineage reconstructability; preserved, never re-evaluated; evaluation at use reads the preserved current record state; no storage-side events — the five-event taxonomy remains closed and only governance acts produce events; terminated postures remain recorded as terminal history, never resurrected); bridge record persistence ratified executing the ADR-0135 Determination 12 contract verbatim (the Bridge Lattice Agreement, per-leg records, bridge governance records and bridge lifecycle records at contract grade; no bridge-level aggregate ever persisted in place of per-leg records; a retired bridge's records persist as history and are never consumed as current-state posture; termination persists through recovery); the recovery-state doctrine ratified as the governing doctrine — authoritative state is recorded state; recovery restores recorded state and never recomputes, with the never-recomputes list ratified as binding on CAND-0144's mechanics (no re-evaluation of trust, no re-derivation of status, no re-classification of visibility, no re-acceptance, no resurrection, no silent regeneration; the R-2 input/outcome binding adopted for the restored record trail) and the doctrine/mechanics boundary fixed (this record defines what recovery restores, never how preservation is performed — AB-04); the retention and disposal doctrine ratified (preservation the standing posture, destruction the exception; deletion an exceptional, governance-authorised, dark-recorded operation; retention durations governance policy with the corpus fixing the discipline and no universal schedule); the scale and optimisation-integrity doctrine ratified (scale evaluated through knowledge density, metadata volume and relationship complexity; lattice separation a ratified governance and storage optimisation; relationship aggregates as materialised-form optimisations with F12-OQ2 unclaimed) with the F:12.11 integrity floor made structural (removing provenance, contradictions, relationships or governance history for performance prohibited without exception, each grounded in a ratified floor); F12-OQ3 (dark-tier retention) formally resolved as policy-determined — dark records are governance records whose retention duration is recorded estate policy and whose disposal is a governance act, the corpus fixing no schedule and the operational dimension routed to CAND-0144; open-item postures ratified standing — F12-OQ1 (perspective-specific confidence) and F12-OQ4 (governance profile templates) remain Open and jointly owned by CAND-0143/CAND-0144 with the ADR-0117 confidence boundary fixed, F12-OQ5 (engram drift detection) routed to CAND-0144, F12-OQ2 (relationship aggregate model) standing with the ADR-0120/CAND-0121 record family, and F12-FC1…FC6 deferred; successor contracts ratified — CAND-0144 owes the persistence-tier envelope per record class, snapshot/backup/recovery mechanics restoring recorded state, the archive participation envelope and rehydration operational model, engram regeneration and drift detection, estate-onboarding classification support and retention enforcement, with the Determination 8 prohibitions inherited as constraints; CAND-0145 consumes lifecycle signals, states and record grades as metric sources with DA-FC1 standing and AI-assistance gates under the governance-bound-transition doctrine (AI may recommend and may execute only what policy authorises; AI-controlled deletion is not recommended without explicit governance approval); DF-A/DF-B/DF-C consumed read-only; monitoring items recorded at disposition — O-1 F12-OQ1/OQ4 standing open questions, O-2 register updates, O-3 estate adoption posture, O-4 F12-FC2 signal-formality dependency; no promotion-time editorial application of architectural substance; F:12 remains unratified corpus consumed by reference and never ratified or redefined herein; no silent resolution, no boundary leakage
    - `.fugue/work/adr-candidates/CAND-0143-knowledge-lifecycle-and-storage-tiering-quality-review.md` (quality assessment: 48/50 PASS — Strong ADR; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical findings; no Major findings; three Minor findings F-1 (dual silence-default precedence ambiguity in Determination 3's closing rule), F-2 (rehydration authorisation wording in Determination 2 readable as governance-free rehydration against Determination 1) and F-3 (adoption posture for pre-existing records unrecorded in Consequences and Determination 12) — all remediated under the authority Remediation Act and verified landed in the candidate text; no outstanding remediation; effective recommendation READY)
    - `.fugue/work/adr-candidates/CAND-0143-knowledge-lifecycle-and-storage-tiering-readiness-determination.md` (readiness determination: Path A — quality only, no DECOR Assessment Present; readiness findings RD-01…RD-09 all PASS and RD-10 SUITABLE; READINESS STATUS: READY; candidate advanced to Authority Disposition; promotion target ADR-0136 confirmed as the next free corpus identifier with ADR-0135 the highest ratified; all remediations independently re-tested and verified landed — the classification default table total with no ephemeral path, rehydrate ≠ governance-free explicit with no Determination 1 contradiction, the adoption posture recorded in Consequences and Determination 12; the commission's five focus surfaces all clean — dark-tier semantics sealed, recorded-state recovery with the never-recomputes list complete and binding, contract-grade governance persistence, trust and bridge contracts executed verbatim, retention and rehydration doctrine internally consistent; open-question postures and successor non-overlap verified standing)
    - ECOS-F Wave 11 Commission — CAND-0143 Knowledge Lifecycle and Storage Tiering (ECOS-F Architecture Authority, 2026-11-12) — authorising commission; the authority act for this authoring under serial commissioning. Establishes the authoritative model for Knowledge Lifecycle States, Tiering Strategy, Retention Boundaries, Archival Behaviour, Record Durability Classes, Storage Responsibilities, Recovery-State Reconstruction, Governance Record Persistence and Knowledge Preservation Boundaries; directs commission questions CQ-01…CQ-10, authority boundaries AB-01…AB-05 (governance boundary, visibility boundary, trust boundary, operational boundary, metrics boundary), the explicit routed inputs ADR-0135 Determination 12 and ADR-0134 Determination 12 storage obligations, explicit non-goals (backup procedures, snapshot policies, recovery workflows, operational resilience, disaster recovery, availability targets — CAND-0144; metrics, monitoring, operational health, lifecycle analytics — CAND-0145; trust semantics, visibility semantics, exchange semantics, bridge semantics — ADR-0130/ADR-0133/ADR-0134/ADR-0135), and target ratification identifier ADR-0136
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; storage acquires no canonical-definition, stewardship or acceptance authority herein — storage preserves knowledge, it never defines or redefines it)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge with canonical identity, lifecycle, authority and immutability rules; storage and tiering never mutate an Assertion's identity, authority or immutable content; tier migration changes operational treatment, never canonical state)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status belongs to knowledge and confidence classes are knowledge-side disciplines; the lifecycle consumes confidence and governance signals as inputs and never re-derives, re-assigns or redefines Fact Status; a lifecycle stage is not a status signal)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent artefacts; lifecycle and tiering treat Relationships as governed artefacts of the fabric without redefining relationship identity or lifecycle)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; lifecycle signals consume relationship-decline evidence without interpreting predicate meaning)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — storage represents, never defines; materialised forms are non-authoritative; tier migration of materialised forms is an operational act with no doctrinal effect)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; lifecycle review is a governance-context discipline, never an interpretation preference)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; Engram Acceptance State distinct from Fact Status; materialised understanding is preserved where practical (F:12.1) and a regenerated Engram is not guaranteed identical — regeneration mechanics and drift detection are CAND-0144's workload)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — Understanding Event as canonical execution construct; Understanding is preserved where practical; lifecycle and archive treat Understanding provenance as governed record material)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — Governance = Authority Fabric; Governance owns Trust, Authority, Visibility, Policies, Promotion and Challenge; six authority classes exercised through four governing instruments; storage follows governance and never creates authority, governance decisions or permission mechanics; deletion authority is a governance act; formal RBAC and policy mechanics remain deferred to the GOV programme (F7-OQ3))
    - `docs/adr/ADR-0125-collection-model.md` (ratified — Collection = Scope And Purpose; Membership ≠ Ownership; collections participate in lifecycle and tiering as governed artefacts without acquiring authority)
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; canonical pipeline, monotonic narrowing, fail-closed; discovery state, candidate sets and activation windows are operational knowledge whose lifecycle and tier treatment never redefines discovery execution; archived-knowledge participation boundaries are consumed, not authored herein)
    - `docs/adr/ADR-0127-discovery-context-model.md` (ratified — Discovery Context = Accumulated Discovery State; context and snapshot lifecycle treatment never redefines the six-class context family or the reserved Mesh class)
    - `docs/adr/ADR-0128-discovery-ranking-strategy-model.md` (ratified — Ranking = Ordering Discipline Over Candidate Sets with the nine read-only surfaces and the no-tenth-surface rule; lifecycle signals are never a ranking input)
    - `docs/adr/ADR-0129-distributed-discovery-model.md` (ratified — Discovery Partition = Node-Local Execution Scope; R-2 input/outcome binding is the pattern for lifecycle act records; distributed execution never changes lifecycle or tier doctrine)
    - `docs/adr/ADR-0130-federated-discovery-exchange-model.md` (ratified — exchange is a boundary-composed concern with XB-1…XB-6, per-fabric trust and D-5 provenance floor; exchange records consumed unchanged; storage of exchange records never redefines exchange semantics)
    - `docs/adr/ADR-0131-discovery-analytics-model.md` (ratified — Discovery Analytics = read-only observation capability; observation records are retained operational records whose persistence never converts observation into governance input (DA-FC1 stands); lifecycle analytics belong to CAND-0145)
    - `docs/adr/ADR-0132-mesh-re-evaluation-and-contradiction-model.md` (ratified — Mesh Re-Evaluation = the event-driven knowledge reassessment capability with the seven negations; contradiction pressure is a lifecycle signal consumed read-only; re-evaluation is preferred over deletion (F:12.1); the trigger set is closed and not extended by lifecycle events)
    - `docs/adr/ADR-0133-visibility-model.md` (ratified — Visibility = the Governed Determination Of What May Be Seen with the seven negations; classification recorded, evaluation at access, current governance state, never cached past event; visibility classification persists as governance metadata; retention, archive and tiering never change visibility outcomes — ADR-0133 Determination 7 routes derived-artefact visibility to record discipline consumed herein)
    - `docs/adr/ADR-0134-federation-trust-and-governance-alignment-model.md` (ratified — Trust = a governed, per-fabric posture of capability confidence in agreement-anchored Trust Posture Records with the seven negations plus Not Transitive; Governance Alignment with Alignment Records and levels 0–3 (F11-OQ1 resolved); Trust Event taxonomy with Event Co-Occurrence Discipline (F11-OQ8 resolved); evaluation at use, current record state, event-bound outcomes, never cached, fail-closed; Determination 12's successor contract binds this candidate to persist Trust Posture Records and Alignment Records at contract grade — governance records with lineage reconstructability; recovery restores recorded state and never re-evaluates it)
    - `docs/adr/ADR-0135-bridge-lattice-pattern.md` (ratified — Bridge Lattice = an autonomous governance estate established by agreement for knowledge exchange; F11-OQ6 resolved with the four ownership postures and the joint-management deadlock discipline; four-leg posture graph with no bridge-level aggregation; two-boundary crossing discipline; Determination 12's successor contract binds this candidate to persist the Bridge Lattice Agreement, the per-leg Alignment Records and Trust Posture Records and the bridge estate's governance records at contract grade — governance records with lineage reconstructability; recovery restores recorded state and never re-evaluates it)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0143 entry — Knowledge Lifecycle and Storage Tiering; Group OP position; source F:12 §2, §3, §10–12 (F:12.1, F:12.2, F:12.9–12.11) — the FINAL lifecycle and archive positions, F:12 Discovery Complete; decision summary — knowledge preservation preferred over destruction, signal-driven lifecycle Active → Ageing → Decaying → Review → Archive → Rehydrate or Delete, decay never implies deletion, five storage tiers with the Dark Tier holding deletion metadata rather than deleted knowledge, dark-tier retention open (F12-OQ3), formal vitality/decay models Future (F12-FC2), operational scale evaluated through knowledge density, metadata volume and relationship complexity, lattice separation as governance/storage optimisation, optimisation must not reduce knowledge integrity; open decision areas routed — dark-tier retention (F12-OQ3), perspective-specific confidence (F12-OQ1), governance profile templates (F12-OQ4), engram drift detection (F12-OQ5) to CAND-0143/0144)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (clustering record; family assignment for this candidate to be recorded by the register — the commission classifies it as core knowledge operations architecture within the Operations family)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (dependency graph — CAND-0143 downstream of the ratified knowledge, governance, discovery, visibility, trust and bridge tracks; consumers CAND-0144, CAND-0145 and the distributed-fabric cluster)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (serial commissioning recorded — wave authoring retired; CAND-0143 confirmed as the Wave 11 commission)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - ECOS-F Register Reconciliation Act 2026-01 (ECOS-F Architecture Authority) — reconciliation act; wave authoring retired in favour of serial single-candidate commissioning; the register state this candidate composes against is post-reconciliation
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/operational-model.md` (F:12 — §2/F:12.1 foundational preservation principles — preserve history, lineage and provenance, prefer re-evaluation, archive over deletion, recovery over recreation, preserve understanding where practical, knowledge loss exceptional, deletion an exceptional operational activity; §3/F:12.2 knowledge lifecycle — Active → Ageing → Decaying → Review → Archive → Rehydrate or Delete, decay indicators (last used, last referenced, last traversed, confidence decline, relationship decline, supersession, contradiction pressure, governance status, review age), review by human/AI/governance per policy, outcomes (Remain Active, Increase Confidence, Decrease Confidence, Archive, Delete), decay indicates a need for review and never implies deletion; §10/F:12.9 scale model — scale driven by knowledge complexity rather than artefact count, governance-optimised lattice profiles (Deep Audit, Research, Lightweight Knowledge), relationship aggregates, scale evaluated through knowledge density, metadata volume and relationship complexity; §11/F:12.10 storage tier model — Hot, Warm, Cold, Archive, Dark tiers, the Dark Tier holds deletion metadata (reason, authority, timestamp) and not the deleted knowledge, preserving proof of deletion rather than deleted knowledge, tiers govern operational treatment while preserving logical continuity; §12/F:12.11 resource optimisation — valid optimisations (cache management, hydration reduction, replication rebalancing, compression, compaction, tier migration), invalid optimisations (removing provenance, contradictions, relationships, governance history for performance), optimisation may reduce resource consumption and must not reduce knowledge integrity; open questions F12-OQ1 perspective-specific confidence, F12-OQ2 relationship aggregate model, F12-OQ3 dark tier retention, F12-OQ4 governance profile templates, F12-OQ5 engram drift detection; future concerns F12-FC1 autonomous lifecycle management, F12-FC2 knowledge vitality standards, F12-FC3 large-scale fabric operation, F12-FC4 knowledge tier optimisation, F12-FC5 historical understanding preservation, F12-FC6 operational digital preservation; core principle — replication preserves availability, snapshots preserve active state, archives preserve historical knowledge, backups preserve recoverability, governance preserves integrity. Unratified corpus, consumed by reference and never ratified or redefined herein)
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0143 is promoted as
ADR-0136, accepting the continuing candidate/corpus offset. The register
placeholders DF-A, DF-B and DF-C (Distributed Fabric Foundations; Node
and Mesh Membership Model; Placement Policy Framework) carry no reserved
corpus identifiers and shall receive the next available corpus
identifiers at the time of their recommissioning and ratification.

# ADR-0136 — Knowledge Lifecycle and Storage Tiering

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-12 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED;
Promotion Status: AUTHORISED as ADR-0136; Effective Date: 2026-11-12).
Promoted from
`.fugue/work/adr-candidates/CAND-0143-knowledge-lifecycle-and-storage-tiering.md`
per the promotion authorisation. The quality review recorded no Critical
or Major findings and three Minor findings (F-1 record classification
default precedence in Determination 3, F-2 rehydration authorisation
wording in Determination 2, F-3 adoption posture clarification in
Consequences and Determination 12) remediated under the authority
Remediation Act and verified landed before review close; the readiness
determination recorded readiness findings RD-01…RD-09 all PASS with
RD-10 SUITABLE and READINESS STATUS READY, and re-tested all
remediations in the candidate text. No promotion-time editorial
application of architectural substance was required: the
ratified-baseline block in the Context section already records
ADR-0115 through ADR-0135 as ratified.

The commission directs that lifecycle, tiering, retention and
recovery-state doctrine be authored without reopening previously
ratified behaviour. This record therefore treats every ratified
boundary discipline — the knowledge and governance foundations
(ADR-0115 through ADR-0124), the ADR-0133 visibility model, the
ADR-0134 trust and alignment discipline, the ADR-0135 bridge pattern
and the storage obligations routed by ADR-0134 Determination 12 and
ADR-0135 Determination 12 — as fixed inputs and authors the
operational doctrine over them. Backup, snapshot and recovery
mechanics remain CAND-0144's workload (AB-04) and metrics and
lifecycle analytics remain CAND-0145's workload (AB-05): this record
defines what must persist and what recovery restores, never how
preservation is performed.

F12-OQ3 (dark-tier retention), routed by the register source F:12 and
the Wave 11 Commission, is resolved by Determination 9 and stands
closed. Open-item postures are recorded and must not be silently
resolved:

- **F12-OQ1** (perspective-specific confidence) and **F12-OQ4**
  (governance profile templates) remain Open and jointly owned by
  CAND-0143/CAND-0144 with the ADR-0117 confidence boundary fixed.
- **F12-OQ5** (engram drift detection) remains Open and routed to
  CAND-0144.
- **F12-OQ2** (relationship aggregate model) stands with the
  ADR-0120/CAND-0121 record family.
- **F12-FC1…FC6** remain deferred exactly as the source records them
  (Follow-On F-5).

## Context

The knowledge, governance, discovery, visibility, trust and bridge
layers are ratified:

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
```

The corpus now contains a large family of first-class record types —
Assertions, Relationships, Understanding records, discovery artefacts,
visibility classification metadata, Trust Posture Records, Alignment
Records, Trust and alignment event histories, the Bridge Lattice
Agreement, bridge governance records and bridge lifecycle records.
These records possess identity, governance, ownership and evaluation
semantics under the ratified doctrine. Two of the newest ratifications
route their persistence obligations here explicitly: ADR-0134
Determination 12 binds CAND-0143 to persist Trust Posture Records and
Alignment Records at contract grade, and ADR-0135 Determination 12
binds CAND-0143 to persist the Bridge Lattice Agreement, the per-leg
records and the bridge estate's governance records at contract grade —
governance records with lineage reconstructability, where recovery
restores recorded state and never re-evaluates it.

The source corpus (F:12, Discovery Complete with closure assessed)
establishes the operational positions this record ratifies: knowledge
preservation is preferred over destruction; deletion is an exceptional
operational activity; knowledge artefacts follow a signal-driven
lifecycle (Active → Ageing → Decaying → Review → Archive → Rehydrate
or Delete); decay indicates a need for review and never implies
deletion; knowledge progresses through storage tiers — Hot, Warm,
Cold, Archive and Dark — where the Dark Tier preserves proof of
deletion rather than deleted knowledge; tiers govern operational
treatment while preserving logical continuity; scale is driven by
knowledge complexity rather than artefact count; and optimisation may
reduce resource consumption but must not reduce knowledge integrity.

## Problem Statement

The ratified corpus gives its records identity and governance but
cannot answer:

```text
When records become archival

Whether archival records remain authoritative

How governance records are retained

How preservation differs from storage

How recovery reconstructs record state

Which records require lineage reconstruction

Which lifecycle stages are mandatory

What storage-tier transitions mean

How lifecycle and governance interact
```

Without lifecycle and storage doctrine:

```text
ADR-0133 visibility classifications
possess identity but lack retention semantics

ADR-0134 Trust Posture and Alignment Records
possess evaluation semantics but lack
persistence rules

ADR-0135 Bridge Agreements and Bridge Records
possess governance semantics but lack
contract-grade persistence

CAND-0144 cannot size preservation mechanics
against a record classification

CAND-0145 cannot read lifecycle signals as
metric sources
```

and the fabric's operational estate remains ungoverned at exactly the
point where the corpus's own preservation principles (F:12.1) demand
discipline.

## Decision Drivers

```text
DD-1    The source positions are settled — F:12 is Discovery Complete
        with closure assessed; the lifecycle, tier and optimisation
        doctrine is ratified source material awaiting architectural
        ratification, not open exploration

DD-2    Persistence obligations are routed and binding — ADR-0134
        Determination 12 and ADR-0135 Determination 12 both bind this
        candidate to contract-grade persistence with lineage
        reconstructability; leaving it unauthored would strand two
        ratified successor contracts

DD-3    Preservation is the standing posture — F:12.1 prefers
        re-evaluation over deletion, archive over deletion and
        recovery over recreation; the doctrine must encode
        preservation as the default, deletion as the exception

DD-4    Decay never implies deletion — F:12.2 fixes that decay
        indicates a need for review; the lifecycle must make review
        the response to decay and deletion a governance act, never a
        lifecycle automatic

DD-5    Tiers change treatment, never truth — F:12.10 fixes that
        storage tiers govern operational treatment while preserving
        logical continuity; tier transitions must never alter
        identity, authority, visibility outcomes or governance state

DD-6    Optimisation has an integrity floor — F:12.11 names the valid
        optimisations and names the invalid ones (removing provenance,
        contradictions, relationships or governance history for
        performance); the doctrine must make the floor structural

DD-7    Storage follows governance — ADR-0124 fixes that governance
        owns deletion authority and policy; lifecycle mechanics must
        consume governance outcomes and never manufacture them

DD-8    Successors are waiting — CAND-0144 (preservation, snapshot,
        backup and recovery) and CAND-0145 (operational governance and
        knowledge health) both compose against this record's
        classification and retention doctrine; the contracts must be
        explicit and non-overlapping
```

## Options Considered

```text
O-1  No lifecycle or tier doctrine — leave operational treatment to
     implementation discretion. Viable in the narrow sense that the
     ratified corpus does not forbid it. Rejected as the decision
     basis: it strands the ADR-0134 and ADR-0135 persistence
     obligations (DD-2), leaves the preservation posture unenforced
     (DD-3) and deprives CAND-0144/0145 of the classification they
     compose against (DD-8).

O-2  Ratify the lifecycle, tiering, retention and recovery-state
     doctrine as operational architecture over the ratified knowledge,
     governance and visibility disciplines, with record classification
     fixing what must persist at contract grade (CHOSEN). Satisfies
     DD-1…DD-8 without amending any ratified doctrine; mechanics
     remain with CAND-0144 and metrics with CAND-0145.

O-3  Lifecycle as a governance mechanism — make every lifecycle
     transition a governance act of the ADR-0124 instruments, so
     ageing and tier migration require governance approval. Rejected:
     it converts operational treatment into governance overhead the
     corpus never assigns (DD-7), collapses the distinction between
     storage operations and governance decisions, and would make
     routine tier migration unworkable; only the transitions that
     change governance state (archive, delete) are governance-bound.

O-4  Corpus-fixed retention schedules — ratify universal retention
     durations (for example, a fixed dark-tier retention period for
     every estate). Rejected: retention requirements are estate- and
     regulatory-dependent (F12-FC6 anticipates decades-long regulated
     retention); a corpus-fixed schedule would over-constrain
     governance profiles the corpus deliberately permits (DD-6,
     F:12.9); retention duration is governance policy, and the corpus
     ratifies the discipline, not the numbers.

O-5  Performance-first tiering with integrity-relaxing optimisation —
     permit provenance, contradiction, relationship and
     governance-history pruning as tier-migration side effects.
     Rejected: directly violates the F:12.11 integrity floor (DD-6);
     every named invalid optimisation removes record material the
     corpus treats as load-bearing (ADR-0130 D-5 provenance floor,
     ADR-0132 contradiction lifecycle, ADR-0118 relationship
     independence, ADR-0124 governance history).
```

## Decision

```text
Knowledge lifecycle, storage tiering, retention, archival and
recovery-state doctrine are ratified as operational architecture over
the ratified knowledge, governance and visibility disciplines: knowledge
artefacts follow a signal-driven lifecycle in which decay prompts
review and never deletion; storage progresses through the five ratified
tiers in which tier transitions change operational treatment and never
truth; record classification fixes which records persist at contract
grade — including the trust, alignment and bridge records whose
persistence is routed herein by ADR-0134 and ADR-0135; authoritative
state is recorded state, and recovery restores recorded state and never
re-evaluates it; and optimisation may reduce resource consumption but
never knowledge integrity.
```

The decision is rendered in twelve determinations.

### Determination 1 — Lifecycle Identity (CQ-01)

**The knowledge-artefact lifecycle is the corpus-grade model of how
knowledge artefacts progress through operational vitality states
driven by vitality, relevance, confidence, governance and usage
signals — a governance-observed operational state model that changes
no knowledge doctrine: it is not a Fact Status change, not a governance
decision, not an acceptance act and not a visibility outcome.**

```text
The lifecycle model (F:12.2 ratified)

Active      the artefact participates fully in the active fabric;
            all participation surfaces evaluate it normally

Ageing      usage, confidence or relationship signals indicate
            declining vitality; the artefact remains fully active —
            ageing changes no evaluation outcome, it is a signal
            state only

Decaying    accumulated decline crosses the estate's policy
            thresholds; the artefact remains fully active and is
            now a review candidate

Review      the artefact is presented for review — human, AI or
            governance review depending on the estate's policy
            (F:12.2); review is the only path onward

Archive     a review outcome moves the artefact to the archive
            tier (Determination 2); an archiving review outcome is
            a governance-authorised act under estate policy

Rehydrate   an archived artefact may be returned to the active
            fabric by governance-authorised rehydration; archive is
            recoverable by design (F:12.10)

or Delete   deletion is the exceptional terminal outcome — a
            destructive operation requiring governance authority,
            recorded in the Dark Tier (Determination 9)
```

```text
The signal set (F:12.2 ratified, read-only inputs)

usage signals          last used, last referenced, last traversed
confidence signals     confidence decline under the ADR-0117
                       confidence doctrine
relationship signals   relationship decline under the ADR-0118
                       doctrine
governance signals     supersession, contradiction pressure
                       (ADR-0132 read-only), governance status,
                       review age

signals are inputs     signals drive review candidacy; they never
                       directly change Fact Status, visibility
                       outcomes, trust, acceptance or authority —
                       the only lifecycle consequence of decay is
                       review candidacy
```

The lifecycle negations are structural:

```text
Not A Fact Status Change    Fact Status belongs to knowledge
                            (ADR-0117); lifecycle stages are
                            operational vitality states and never
                            appear as status signals or re-derive
                            status

Not A Governance Decision   ageing, decay and tier migration are
                            operational; only archive and delete
                            are governance-authorised, and then by
                            the estate's policy under ADR-0124 —
                            the lifecycle mechanism itself creates
                            no authority

Not An Acceptance Act       lifecycle progression neither accepts
                            nor rejects knowledge; acceptance
                            remains governance's alone

Not A Visibility Outcome    lifecycle stage is not a visibility
                            class and never alters a visibility
                            evaluation (Determination 5)

Not A Trust Signal          lifecycle stage is never a trust input
                            or evaluation failure (ADR-0134
                            discipline unchanged)

Not Discovery Behaviour     lifecycle candidacy never redefines
                            discovery execution, goal types or
                            pipeline positions (ADR-0126)
```

**What lifecycle means for governance records.** The knowledge-artefact
lifecycle applies to knowledge artefacts — Assertions, Relationships,
Collections, Engrams and their provenance. Governance records — Trust
Posture Records, Alignment Records, event histories, review records,
audit trails, the Bridge Lattice Agreement and the bridge record
classes — do **not** follow this lifecycle: their progression is
already governed by their own ratified disciplines (the ADR-0134 event
taxonomy with its Event Co-Occurrence Discipline; the ADR-0135 bridge
lifecycle). Governance records are **retained records**, not lifecycle
participants: they persist per Determinations 4, 6 and 7, they are
never aged, decayed or archived by the operational lifecycle, and no
signal in the set above is ever applied to them. A terminated trust
posture is terminal by ADR-0134 doctrine, not "deleted" by lifecycle
doctrine.

### Determination 2 — The Storage Tier Model (CQ-02)

**Knowledge progresses through five ratified storage tiers — Hot,
Warm, Cold, Archive and Dark — in which tiers govern the operational
treatment of knowledge while preserving logical continuity: a tier
transition changes where and how a record is kept and evaluated for
operational purposes, and never changes its identity, authority,
governance state, visibility classification or participation rights.**

```text
The five tiers (F:12.10 ratified)

Hot       frequently used knowledge; full operational treatment,
          optimised for active evaluation

Warm      available but less active knowledge; full participation,
          reduced operational priority

Cold      rarely used knowledge; full participation preserved,
          further reduced operational priority

Archive   inactive recoverable knowledge; the archive tier is the
          storage home of the lifecycle's Archive state; archived
          knowledge remains authoritative knowledge of its estate —
          archive is a storage and participation state, never a
          governance demotion, never a loss of identity, authority
          or provenance, and never a visibility change

Dark      the record of deletion: the Dark Tier holds deletion
          metadata — deletion reason, deletion authority, deletion
          timestamp (F:12.10) — and not the deleted knowledge; the
          Dark Tier preserves proof of deletion rather than deleted
          knowledge
```

```text
Tier transition doctrine

transitions are operational   tier migration is an operational act
                              (a valid optimisation, F:12.11) driven
                              by the lifecycle signals and estate
                              policy; it requires no governance act
                              except where it realises a lifecycle
                              outcome that is governance-bound
                              (archive, delete per Determination 1)

transitions change no truth   identity, canonical content, authority,
                              governance state, provenance, Fact
                              Status, visibility classification and
                              participation rights are invariant
                              across every tier transition; a Hot
                              assertion and its Cold copy are the
                              same assertion with the same rights

archive excludes nothing      archive changes operational priority,
                              never doctrinal standing; the
                              participation envelope of archived
                              knowledge (which active surfaces
                              evaluate it, and how rehydration
                              restores full participation) is
                              CAND-0144's operational contract —
                              this record fixes only that archive
                              is recoverable by design and that
                              restoration of participation never
                              requires re-authorisation of the
                              knowledge itself; rehydration itself
                              remains governance-authorised
                              (Determination 1) — rehydrate ≠
                              governance-free — and the no-re-
                              authorisation clause means only that
                              the knowledge's doctrinal standing
                              (identity, authority, acceptance and
                              classification) is never re-adjudicated
                              at rehydration: it remains exactly as
                              recorded

dark is terminal and          the Dark Tier is the only deletion
recorded                      record; deletion without a dark-tier
                              record is prohibited; dark records
                              persist as governance records of the
                              deletion event (Determination 9)
```

```text
Tiering negations

Not A Visibility Mechanism    no tier is a visibility class; tiering
                              never widens, narrows or overrides a
                              visibility evaluation (AB-02)

Not A Governance Act          tier migration is operational; storage
                              never creates governance (AB-01)

Not A Trust Input             tier is never a trust or alignment
                              input, evaluation failure or capability
                              signal (AB-03)

Not A Ranking Surface         tier is never a ranking input and never
                              becomes a tenth ranking surface
                              (ADR-0128)
```

### Determination 3 — Record Classification (CQ-03)

**Corpus record families are classified by persistence grade —
contract-grade records that must persist, retained operational records
that persist under estate retention policy, and ephemeral or derived
state that may be discarded and reconstructed — and the classification,
not the storage technology, is the doctrine.**

```text
Contract-grade records (must persist; lineage reconstructable)

knowledge records         Assertions, Relationships, Collections —
                          canonical knowledge with provenance and
                          governance history (ADR-0116, ADR-0118,
                          ADR-0125); loss is knowledge loss

governance records        review records, authority outcomes, audit
                          trails, governance metadata — the record
                          of what governance did and why
                          (ADR-0124); removing governance history
                          is a named invalid optimisation
                          (F:12.11)

provenance                provenance is contract-grade everywhere it
                          attaches (ADR-0130 D-5 floor applies at
                          exchange; locally, provenance is never
                          removable for performance)

trust records             Trust Posture Records, Alignment Records
                          and their event histories — persisted at
                          contract grade per the ADR-0134
                          Determination 12 contract executed herein
                          (Determination 6)

bridge records            the Bridge Lattice Agreement, the bridge
                          estate's governance records, bridge
                          lifecycle records and the per-leg records
                          — persisted at contract grade per the
                          ADR-0135 Determination 12 contract
                          executed herein (Determination 7)

visibility metadata       visibility classification records persist
                          as governance metadata (Determination 5)

deletion records          Dark Tier records (Determination 9)
```

```text
Retained operational records (persist under estate retention policy)

discovery records         discovery outcomes, candidate sets and
                          search records persist as operational
                          records under estate policy; their
                          persistence never redefines discovery
                          (ADR-0126)

analytics records         observation and aggregate observation
                          records (ADR-0131) persist under estate
                          retention policy; retention never converts
                          observation into governance input
                          (DA-FC1 stands)

exchange records          exchange-side records persist under estate
                          policy with the ADR-0130 provenance floor
                          intact

lifecycle records         lifecycle act records (review outcomes,
                          archive acts, rehydration acts, deletion
                          acts) persist as governance records of the
                          acts themselves (the R-2 pattern,
                          ADR-0129)
```

```text
Ephemeral and derived state (may be discarded and reconstructed)

materialised forms        storage representations and materialised
                          views are non-authoritative (ADR-0120);
                          they may be rebuilt from authoritative
                          records

understanding state       materialised Engrams and derivation
                          state are Tier-2 materialised
                          understanding (F:12's persistence
                          classification, CAND-0144's envelope);
                          a regenerated Engram is not guaranteed
                          identical (ADR-0122)

discovery state           activation windows, hydration state,
                          traversal and session state are
                          regenerable operational knowledge

lineage reconstruction    contract-grade records carry lineage
                          reconstructability: the record, its
                          provenance and its governance history
                          suffice to reconstruct how the record
                          came to be and what was done to it —
                          recovery of contract-grade records is
                          restoration of recorded state, never
                          recomputation (Determination 8)
```

The classification is closed by this record: a new record family
introduced by future doctrine states its grade in its own record, and
silence defaults to **contract-grade** for governance records and to
**retained operational** for operational records — never to ephemeral.
Where a record family's governance character is unclear — a hybrid or
boundary-crossing family — the default is **contract-grade**:
uncertainty resolves toward preservation. No default path leads to
ephemeral, and no governance record is ever ephemeral.

### Determination 4 — Governance And Authority Record Persistence (CQ-04)

**Governance records persist as governance records: storage preserves
what governance decided, when, under which authority and with what
outcome — and storage never becomes a governance actor, never creates
authority and never converts a preserved record into a new governance
decision.**

```text
What persists (governance-side)

authority outcomes        every outcome of the ADR-0124 authority
                          classes is recordable governance material
                          and persists at contract grade

review records            review processes and their outcomes —
                          including the lifecycle review outcomes
                          (Remain Active, Increase Confidence,
                          Decrease Confidence, Archive, Delete) —
                          persist as governance records of the acts
                          themselves

audit trails              audit expectations under ADR-0124 persist;
                          audit material is never pruned for
                          performance (F:12.11 invalid
                          optimisations)

policy state              the estate's policies as governance records
                          persist; policy changes are recorded, never
                          silently replaced
```

```text
What storage never does

storage never decides     a preserved governance record is evidence
                          of a past act; replaying, re-deriving or
                          re-computing governance state from stored
                          records is prohibited — current governance
                          state is what the current records record
                          (the ADR-0133/ADR-0134 evaluation posture),
                          not what storage recomputes

storage never promotes    no persistence mechanism holds authority,
                          creates an authority class or exercises a
                          governing instrument (AB-01; ADR-0124
                          unchanged)

storage never expires     retention policy may retire operational
                          records; governance records are never
                          expired by storage-side rules — their
                          disposal is a governance act (Determination
                          9)

challenge survives        preserved governance history is what makes
                          challenge meaningful; storage preserves the
                          record challenge reaches (ADR-0124
                          challenge-initiates-review unchanged)
```

### Determination 5 — Visibility Metadata Persistence (CQ-05)

**Visibility classification persists as governance metadata attached
to the artefacts it governs — retention, archive and tiering never
change a visibility outcome: an archived or cold artefact carries its
classification intact, and evaluation remains at access under the
current governance state, exactly per ADR-0133.**

```text
What persists

classification records    visibility classifications are governance
                          metadata (ADR-0133 Determination 3) and
                          persist at contract grade attached to
                          their artefacts across every tier
                          transition

classification history    classification changes are governance
                          acts (ADR-0133) and persist as governance
                          records; storage never rewrites
                          classification history

deletion records          the Dark Tier record of a deleted artefact
                          carries the deletion metadata; it records
                          that visibility governance ended with the
                          deletion act — it is not a visibility
                          class and grants nothing
```

```text
The preservation invariants (AB-02, ADR-0133 unchanged)

retention never alters    retention duration, tier position and
outcomes                  archive state are invisible to visibility
                          evaluation; evaluation is at access, under
                          current governance state, never cached past
                          its event — whether the artefact is Hot or
                          Dark-adjacent

archive changes nothing   an archived artefact's classification is
                          exactly what it was at archiving; archive
                          is not a visibility demotion and rehydration
                          is not a visibility grant

no tier class             no storage tier is or becomes a visibility
                          class; the ADR-0127 class sets remain
                          closed and the reserved Mesh class remains
                          inactive (CAND-0135-NQ2 intact)

derived artefacts         the ratified derived-artefact visibility
                          discipline (ADR-0133 Determination 7 — no
                          observational, operational or governance
                          exemption) is consumed unchanged; persistence
                          machinery is an operational consumer of
                          visibility, never an exempt one
```

### Determination 6 — Trust And Alignment Persistence (CQ-06)

**Trust Posture Records, Alignment Records and their event histories
persist at contract grade — storage preserves the records exactly as
their events recorded them, and storage never re-evaluates, recomputes
or re-derives trust: evaluation at use reads the preserved current
record state, per ADR-0134.**

```text
What persists (the ADR-0134 Determination 12 contract, executed)

posture records           every Trust Posture Record persists at
                          contract grade with lineage
                          reconstructability — the record, its
                          agreement anchor, its event history and
                          its outcomes

alignment records         every Alignment Record persists at contract
                          grade with its level state and governance
                          mapping representation (F11-OQ1 resolution
                          preserved)

event histories           every Established, Reassessed, Adjusted,
                          Suspended and Terminated event persists
                          with its outcome and provenance per the
                          Event Co-Occurrence Discipline (F11-OQ8
                          resolution preserved); terminated postures
                          remain recorded as terminal — their records
                          are history, never resurrected
```

```text
The persistence invariants (AB-03, ADR-0134 unchanged)

preserved, never          storage preserves trust records; it never
re-evaluated              re-evaluates posture, never recomputes a
                          level, never infers symmetric or transitive
                          state from preserved records, and never
                          re-derives a terminated posture's
                          capability

current record state      evaluation at use reads the current record
                          state (ADR-0134 evaluation discipline) —
                          storage's obligation is that the current
                          record state is faithfully preserved and
                          event-bound, so that evaluation reads what
                          governance actually recorded

no storage-side events    storage operations (tier migration,
                          replication, compaction) never generate
                          trust events; the five-event taxonomy
                          remains closed and only governance acts
                          produce events (ADR-0134 Determination 8)

recovery restores         recovery of trust records restores recorded
                          state and never re-evaluates it — the
                          exact obligation ADR-0134 Determination 12
                          routes herein (Determination 8)
```

### Determination 7 — Bridge Record Persistence (CQ-07)

**The Bridge Lattice Agreement, the bridge estate's governance records,
bridge lifecycle records and the per-leg records persist at contract
grade with lineage reconstructability — the ADR-0135 Determination 12
successor obligation is executed herein, and recovery restores
recorded state and never re-evaluates it.**

```text
What persists (the ADR-0135 Determination 12 contract, executed)

the agreement             the Bridge Lattice Agreement persists as a
                          governing record — its ownership posture,
                          exchange policies, retention, audit and
                          termination rules are contract-grade record
                          material; agreement amendments persist as
                          recorded amendments, never silent rewrites

per-leg records           the per-leg Alignment Records and Trust
                          Posture Records persist per Determination 6
                          — each leg's records are independent
                          contract-grade records, and no bridge-level
                          aggregate is ever persisted in place of
                          them (ADR-0135 Determination 5 discipline
                          unchanged)

governance records        the bridge estate's governance records —
                          admission decisions, publish-into-bridge
                          and consume-from-bridge boundary acts —
                          persist as governance records at contract
                          grade

lifecycle records         bridge lifecycle acts (establishment,
                          activation, maintenance, retirement) and
                          the leg event records persist per the
                          ADR-0134 event discipline; a retired
                          bridge's records persist as history —
                          provenance only, never consumed as
                          current-state posture (ADR-0135
                          Determination 10)
```

```text
The persistence invariants

lineage reconstructable   every bridge record reconstructs its
                          lineage: which agreement, which legs, which
                          events, which acts — recovery rebuilds the
                          recorded estate, never a recomputed one

no re-evaluation on       recovery of a bridge estate restores the
restore                   agreement and records exactly as recorded;
                          no posture is re-evaluated, no leg is
                          re-established by storage, no capability is
                          recomputed — post-recovery evaluation
                          proceeds by the ordinary at-use discipline
                          against restored current record state

termination persists      a Terminated posture or retired bridge
                          stays terminated after any recovery;
                          recovery never resurrects terminated
                          postures, retired agreements or withdrawn
                          legs (ADR-0134 Terminated-is-terminal;
                          ADR-0135 Determination 10)
```

### Determination 8 — Recovery-State Doctrine (CQ-08)

**Authoritative state is recorded state: recovery reconstructs the
recorded state of contract-grade records and never recomputes
governance outcomes — what recovery restores is what the records
record, and what recovery never does is re-derive truth the corpus
assigns to governance, evaluation or knowledge doctrine.**

```text
What recovery restores (doctrine; mechanics are CAND-0144's)

recorded knowledge        contract-grade knowledge records with
                          provenance and governance history,
                          restored as recorded

recorded governance       governance records, trust records,
                          alignment records, bridge records,
                          visibility classifications and deletion
                          records — restored as recorded, in their
                          recorded states (including archive state
                          and terminal states)

recorded lifecycle        lifecycle act records — restored as
                          recorded; a restored artefact resumes the
                          lifecycle state its records record

the R-2 binding           restored outcomes bind to the restored acts
                          (the ADR-0129 R-2 pattern): recovery
                          reproduces the record trail, never a new
                          trail
```

```text
What recovery never recomputes

no re-evaluation of trust no posture, level or capability is
                          recomputed at recovery (Determination 6)

no re-derivation of       Fact Status is never re-assigned by
status                    recovery (ADR-0117); restored knowledge
                          carries its recorded status

no re-classification      visibility classifications are restored,
                          never re-derived (Determination 5)

no re-acceptance          restored knowledge is not re-accepted;
                          acceptance remains governance's, and the
                          recorded acceptance state is what governs

no resurrection           Terminated postures, retired bridges,
                          withdrawn legs and deleted knowledge (dark
                          records) are never resurrected by recovery

no silent regeneration    materialised forms and understanding state
                          may be regenerated after recovery (they are
                          ephemeral or derived per Determination 3);
                          regeneration is recorded as regeneration —
                          a regenerated Engram is not guaranteed
                          identical (ADR-0122) and drift mechanics
                          are CAND-0144's
```

The doctrine boundary is explicit: this determination fixes **what is
authoritative and what recovery restores**; how preservation, snapshot,
backup and restore are performed is CAND-0144's workload (AB-04), and
this record creates no recovery procedure, availability target or
resilience mechanism.

### Determination 9 — Retention, Archival And Disposal (CQ-09)

**Preservation is the standing posture and destruction the exception:
archive is preferred over deletion, recovery over recreation and
re-evaluation over destruction; deletion is a governance-authorised
destructive operation recorded in the Dark Tier; and retention
durations are governance policy — the corpus ratifies the discipline
and fixes no universal schedule.**

```text
The preservation doctrine (F:12.1 ratified)

preserve history          historical record material persists
preserve lineage          lineage reconstructability is a
                          contract-grade property (Determination 3)
preserve provenance       provenance is never removed for performance
                          (F:12.11)
prefer re-evaluation      contradiction pressure and supersession
                          route to review and ADR-0132 re-evaluation,
                          not to disposal
prefer archive            archive is the default disposition of
                          declining knowledge (recoverable by design)
prefer recovery           recovery restores recorded state rather than
                          recreating knowledge (Determination 8)
preserve understanding    materialised understanding is preserved
                          where practical (F:12.1)
```

```text
Disposal discipline

deletion is exceptional   deletion is an exceptional operational
                          activity (F:12.1) and a destructive
                          operation under estate governance — it
                          requires explicit governance authority
                          (ADR-0124; AB-01) and is never a lifecycle
                          automatic (DD-4)

deletion is recorded      every deletion produces a Dark Tier record
                          — reason, authority, timestamp (F:12.10);
                          deletion without a dark record is
                          prohibited; the dark record persists as a
                          governance record of the deletion event

dark records are          dark records are governance records: they
governance records        are never aged, decayed or pruned by storage
                          rules; their disposal is a governance act
                          against recorded retention policy

retention is policy       retention durations — including how long
                          deletion records remain in the Dark Tier —
                          are governance policy set per estate and
                          governance profile; the corpus fixes the
                          discipline (who may dispose, what must be
                          recorded, what never disposes storage-side)
                          and deliberately fixes no universal
                          schedule (O-4 rejected; F12-FC6 anticipates
                          decades-long regulated retention)
```

**F12-OQ3 disposition (dark-tier retention).** Resolved as
policy-determined: dark-tier records are governance records whose
retention duration is set by each estate's recorded governance policy;
the corpus fixes no duration, requires only that the duration be
recorded policy and that disposal of a dark record be a governance
act. The operational dimension (how long-lived dark records are
physically kept and how policy is enforced operationally) is
CAND-0144's workload; this record's answer is architectural and
complete for its scope.

### Determination 10 — Scale And Optimisation Integrity (F:12.9, F:12.11)

**Operational scale is evaluated through knowledge density, metadata
volume and relationship complexity rather than object counts alone;
lattice separation is a ratified governance and storage optimisation
strategy; and optimisation may reduce resource consumption but must
never reduce knowledge integrity — the valid optimisations and the
invalid optimisations are both ratified, and the floor is structural.**

```text
Scale doctrine (F:12.9 ratified)

scale is complexity       knowledge density, metadata volume and
                          relationship complexity dominate operational
                          scale, not assertion counts alone
                          (governance metadata, provenance volume,
                          historical state and audit trails are the
                          major factors)

lattice separation        different lattices may implement different
                          is optimisation         governance profiles (Deep Audit
                          Lattice, Research Lattice, Lightweight
                          Knowledge Lattice); lattice separation may
                          be used as a governance and storage
                          optimisation strategy — profile differences
                          are governance configuration, never
                          doctrinal differences

relationship aggregates   materialised relationship aggregates may be
                          provided as operational optimisations for
                          direct retrieval; they are materialised
                          forms — non-authoritative, reconstructable
                          (ADR-0120) — and their first-class status
                          remains F12-OQ2's open concern, owned by
                          ADR-0120/CAND-0121's record family and
                          dispositioned there, not here
```

```text
The integrity floor (F:12.11 ratified)

valid optimisations       cache management, hydration reduction,
                          replication rebalancing, compression,
                          compaction and tier migration — all valid,
                          all operational, all doctrine-neutral

invalid optimisations     removing provenance, removing
                          contradictions, removing relationships and
                          removing governance history for performance
                          reasons — prohibited without exception

the floor is structural   the prohibition is not advisory: every named
                          invalid optimisation removes contract-grade
                          record material (Determination 3) that
                          ratified doctrine treats as load-bearing
                          (ADR-0130 D-5 provenance floor; ADR-0132
                          contradiction lifecycle; ADR-0118
                          relationship independence; ADR-0124
                          governance history); no storage mechanism
                          may perform them, and no successor contract
                          may read this record as permitting them

semantics unchanged       optimisation is permissible provided
                          Knowledge Fabric semantics remain unchanged
                          (F:12.11) — an optimisation that changes an
                          evaluation outcome, a governance state or a
                          participation right is not an optimisation
```

### Determination 11 — Lifecycle–Governance Interaction And Open Questions

**Lifecycle acts that change governance state are governance-authorised
under estate policy; lifecycle acts that do not, are not — and the
open questions routed to this record are dispositioned explicitly,
with none silently resolved.**

```text
The interaction doctrine

review follows policy     review may be human, AI or governance review
                          depending on the estate's policy (F:12.2);
                          review authorisation is policy the estate
                          records, consumed under ADR-0124 — the
                          lifecycle mechanism creates no review
                          authority of its own

governance-bound          the lifecycle transitions that change
transitions               governance state — Archive and Delete —
                          are governance-authorised acts under estate
                          policy (Determination 1, Determination 9);
                          their outcomes persist as governance
                          records of the acts

operational transitions   Ageing, Decaying and tier migration change
                          no governance state and are operational
                          acts requiring no governance approval
                          (O-3 rejected); they remain fully recorded
                          where the estate's policy records them

no governance creation    no lifecycle signal, threshold or transition
                          manufactures authority, acceptance, visibility
                          or trust (Determinations 1, 2, 5, 6)
```

```text
Open-question dispositions (routed by the register to
CAND-0143/CAND-0144)

F12-OQ3                   RESOLVED as policy-determined by
dark-tier retention       Determination 9 — dark records are
                          governance records, duration is recorded
                          estate policy, disposal is a governance
                          act; the corpus fixes no schedule;
                          operational enforcement is CAND-0144's

F12-OQ1                   REMAINS OPEN — jointly owned by
perspective-specific      CAND-0143/CAND-0144 with the boundary
confidence                fixed herein: confidence representation
                          is knowledge doctrine (ADR-0117 owns
                          confidence classes), the lifecycle
                          consumes confidence signals and is
                          representation-agnostic, and neither
                          this record nor CAND-0144 may redefine
                          confidence representation; the
                          single-versus-per-profile question is
                          recorded standing, not discharged

F12-OQ4                   REMAINS OPEN — governance profile
governance profile        templates; profiles are governance
templates                 configuration (Determination 10) and
                          storage is profile-agnostic; whether
                          common profiles become reusable
                          operational templates is deferred with
                          ownership recorded (CAND-0143/CAND-0144
                          jointly; template mechanics would
                          naturally compose with CAND-0145's
                          operational-governance scope)

F12-OQ5                   ROUTED TO CAND-0144 — engram drift
engram drift detection    detection is the comparison of
                          regenerated Engrams against historical
                          Understanding; this record fixes only the
                          classification context (materialised
                          understanding is ephemeral/derived,
                          Determination 3; regeneration is recorded
                          and not guaranteed identical); the
                          detection mechanics and comparison
                          doctrine belong to CAND-0144's
                          regeneration workload

F12-OQ2                   NOT THIS RECORD'S — relationship
relationship aggregate    aggregate first-class status is owned by
model                     ADR-0120/CAND-0121's record family per the
                          register routing; consumed here only as
                          materialised-form optimisation
                          (Determination 10)
```

No silent resolution, no ownership drift, no venue reassignment, no
implied closure.

### Determination 12 — Successor Contracts And Boundary Preservation Record (CQ-10)

**Successor ownership is explicit and non-overlapping; every ratified
doctrine is consumed unchanged and this record adds none.**

```text
CAND-0144 (Preservation, Snapshot, Backup and Recovery)
    Owes: the operational realisation of this record's doctrine —
    the persistence-tier envelope per record class (which contract-
    grade records live in which preservation regime and at what
    durability), snapshot/backup/recovery mechanics restoring
    recorded state (Determination 8), the archived-knowledge
    participation envelope and rehydration operational model,
    node-local operational storage, engram regeneration and drift
    detection (F12-OQ5), estate-onboarding classification support
    for adopting estates (the adoption posture, Consequences), and
    the operational enforcement of recorded
    retention policy including dark-tier retention (F12-OQ3's
    operational dimension); no preservation mechanic may re-evaluate,
    re-derive or resurrect (Determination 8's prohibitions are its
    constraints).

CAND-0145 (Operational Governance and Knowledge Health)
    Consumes: the lifecycle signals, lifecycle states and record
    classification as metric sources (candidate metrics: vitality
    and decay-candidate distributions, review backlog, archive and
    rehydration rates, tier distribution, deletion frequency);
    produces no lifecycle semantics and holds no exemption from
    visibility or governance (DA-FC1 stands); AI-assisted lifecycle
    recommendation and execution authorisation gates (F:12.13's
    AI-assistance discipline) are its scope, consuming this record's
    governance-bound-transition doctrine (Determination 11) — AI may
    recommend and may execute only what policy authorises, and
    AI-controlled deletion is not recommended without explicit
    governance approval.

DF-A (Distributed Fabric Foundations)
    Consumed read-only: storage tiers, lifecycle states and record
    grades are estate-level doctrine; fabric identity is DF-A's, and
    no lifecycle or tier semantic herein depends on a DF-A decision;
    if DF-A refines fabric identity, records inherit the refinement
    through lineage, never through retroactive rewrite.

DF-B (Node And Mesh Membership Model)
    Consumed read-only: node membership and operational participation
    are DF-B's; replication rebalancing (a valid optimisation,
    Determination 10) operates on the estate's storage and never
    changes membership or exchange rights.

DF-C (Placement Policy Framework)
    Consumed read-only: placement is distinct from tiering — tier
    migration is the estate's operational treatment of its own
    records; placement policy (where knowledge resides across the
    fabric) is DF-C's and remains visibility-neutral, trust-neutral
    and lifecycle-neutral; no placement decision may change a
    lifecycle state, tier discipline or retention boundary herein.
```

```text
Boundary preservation record — consumed unchanged

ADR-0115   canonical-definition, stewardship and acceptance seams —
           storage preserves knowledge and never defines it
ADR-0116   Assertion identity, authority and immutability — tiering
           and lifecycle never mutate canonical state
ADR-0117   Fact Status belongs to knowledge — lifecycle never
           re-derives status; confidence signals consumed read-only
ADR-0118   relationship independence — relationships are lifecycle
           participants, never lifecycle products
ADR-0119   Registry Owns Meaning — decline signals consume, never
           interpret
ADR-0120   storage represents, never defines — the classification's
           ephemeral/derived tier rests on it
ADR-0121   Perspective = Why, Lens = How — review is governance-
           context discipline
ADR-0122   Engram = What Is Understood; regenerated ≠ identical —
           consumed and routed to CAND-0144
ADR-0123   Understanding Event canonical — understanding provenance
           persists as record material
ADR-0124   governance owns deletion authority and policy; storage
           follows governance and never creates it (AB-01)
ADR-0125   collections are lifecycle participants, never authorities
ADR-0126   discovery execution untouched; discovery records classified
           as retained operational
ADR-0127   context and snapshot class sets closed; Mesh class inactive
ADR-0128   nine ranking surfaces closed; lifecycle signals are never
           a ranking input
ADR-0129   R-2 input/outcome binding adopted for lifecycle act records
ADR-0130   XB-1…XB-6 and the D-5 provenance floor consumed unchanged;
           exchange records classified per estate policy
ADR-0131   analytics records classified as retained operational;
           DA-FC1 stands
ADR-0132   contradiction pressure consumed read-only as a signal; the
           trigger set is closed and not extended by lifecycle events
ADR-0133   visibility classification persists as governance metadata;
           retention, archive and tiering never change outcomes (AB-02)
ADR-0134   trust and alignment records persist at contract grade;
           storage never re-evaluates (AB-03); the Determination 12
           successor contract is executed by Determination 6
ADR-0135   bridge records persist at contract grade with lineage
           reconstructability; the Determination 12 successor contract
           is executed by Determination 7
```

## Non-Goals

This record does not define:

```text
Backup procedures             CAND-0144 (AB-04)

Snapshot policies             CAND-0144 (AB-04)

Recovery workflows            CAND-0144 — this record fixes what
                              recovery restores, never how (AB-04)

Operational resilience        CAND-0144 (AB-04)

Disaster recovery             CAND-0144 (AB-04)

Availability targets          CAND-0144 (AB-04)

Metrics and monitoring        CAND-0145 (AB-05)

Lifecycle analytics           CAND-0145 (AB-05)

Trust semantics               ADR-0134 — consumed verbatim; this
                              record persists trust records and
                              re-evaluates nothing (AB-03)

Visibility semantics          ADR-0133 — consumed verbatim (AB-02)

Exchange semantics            ADR-0130 — consumed verbatim

Bridge semantics              ADR-0135 — consumed verbatim; bridge
                              records are classified and persisted,
                              never redefined

Governance semantics          ADR-0124 — consumed verbatim (AB-01)
```

This record does not introduce:

```text
New authority classes         ADR-0124 stands; AB-01

New governance instruments    ADR-0124 stands; AB-01

New visibility classes        ADR-0133 stands; no tier is a class

New Fact Status values        ADR-0117 stands; lifecycle is not status

New lifecycle-automatic       decay prompts review, never deletion
deletions

Universal retention           retention is recorded estate policy
schedules

Integrity-relaxing            the F:12.11 invalid optimisations are
optimisations                 prohibited without exception
```

## Consequences

**Benefits.**

```text
Persistence is doctrine    the routed obligations of ADR-0134 and
not accident               ADR-0135 are executed: trust, alignment
                           and bridge records now possess explicit
                           contract-grade persistence with lineage
                           reconstructability, closing the last
                           open successor contracts of the trust
                           and bridge ratifications

Preservation has a floor   the F:12.1 posture and the F:12.11
                           integrity invariant become structural:
                           provenance, contradictions,
                           relationships and governance history
                           cannot be optimised away by any
                           implementation

Deletion stays honest      every deletion is a governance-authorised,
                           dark-tier-recorded act; proof of deletion
                           outlives the deleted knowledge

Recovery is predictable    authoritative state is recorded state;
                           recovery restores and never recomputes —
                           implementers and operators know exactly
                           what a restored estate means

Successors are unblocked   CAND-0144 composes against a fixed record
                           classification and recovery-state
                           doctrine; CAND-0145 composes against a
                           fixed signal and state model
```

**Costs and trade-offs.**

```text
Contract-grade breadth     the contract-grade class is deliberately
                           broad (knowledge, governance, trust,
                           bridge, visibility, deletion records) —
                           the cost of the preservation posture is
                           real storage and lineage burden, accepted
                           because removing any member class would
                           breach ratified doctrine

Policy variation           retention is policy-determined with no
                           universal schedule — estates must actually
                           record retention policy, and a silent
                           estate has no retention discipline to fall
                           back on; drafting discipline shifts to
                           governance policy authors (the ADR-0135
                           agreement-burden precedent)

Two-record tension         governance records are exempt from the
                           knowledge lifecycle but subject to
                           governance-act disposal — operators must
                           hold both models distinctly; conflating
                           them would age terminated postures or
                           archive live agreements, both prohibited

No schedule certainty      F12-OQ1, F12-OQ4 and F12-OQ5 remain open
                           pending this record plus CAND-0144;
                           confidence representation, profile
                           templates and drift mechanics are
                           deliberately not resolved here

Adoption posture          an adopting estate's existing records —
                          predating this classification — are
                          classified at adoption under
                          Determination 3 (the silence default
                          applies where a family's grade is
                          undeclared); no retroactive change to
                          ratified doctrine occurs, and no new
                          lifecycle state or persistence grade is
                          created by adoption; estate-onboarding
                          classification support may be
                          operationalised by CAND-0144's
                          operational envelope
```

## Risks

```text
R-1  Lifecycle read as status change — mitigated: Determination 1's
     negations are structural; Fact Status belongs to knowledge
     (ADR-0117) and no lifecycle stage is a status signal

R-2  Tier migration read as governance or visibility act — mitigated:
     Determination 2's transition doctrine and negations; only
     governance-bound transitions (archive, delete) require
     governance authority, and no tier is a visibility class

R-3  Archive read as demotion or soft deletion — mitigated: archived
     knowledge remains authoritative, recoverable by design, with
     identity, authority, provenance and classification invariant
     (Determination 2)

R-4  Optimisation eroding integrity under performance pressure —
     mitigated: the F:12.11 floor is structural (Determination 10);
     every named invalid optimisation removes contract-grade
     material; CAND-0144's successor contract inherits the floor as
     a constraint

R-5  Recovery recomputing governance outcomes — mitigated:
     Determination 8's never-recomputes list is explicit and binds
     CAND-0144's mechanics; re-evaluation, re-classification,
     re-acceptance and resurrection are all prohibited

R-6  Retention policy silence — an estate that records no retention
     policy has no disposal discipline; mitigated: disposal requires
     recorded policy (Determination 9) and dark records are
     governance records that storage rules may never prune; the gap
     is visible governance debt, not silent deletion

R-7  F12-OQ1/OQ4/OQ5 left open — mitigated: ownership is recorded
     (Determination 11), the ADR-0117 boundary is fixed, and no
     successor may treat the open questions as discharged
```

## Alternatives Rejected

```text
AR-1  Lifecycle as knowledge status — folding the lifecycle into
      Fact Status so that Ageing/Decaying are status values.
      REJECTED: Fact Status belongs to knowledge (ADR-0117); lifecycle
      stages are operational vitality states observed by the estate,
      and merging them would let operational treatment mutate
      canonical knowledge doctrine.

AR-2  Tiering as a visibility or capability mechanism — letting tier
      position gate visibility or participation. REJECTED: ADR-0133's
      class sets are closed and tier-as-class would proliferate
      visibility classes the corpus forecloses; capability belongs to
      the ADR-0134 discipline, and tier is neither a trust input nor
      an evaluation failure.

AR-3  Dark Tier as storage of deleted knowledge — keeping deleted
      knowledge in the Dark Tier, recoverable. REJECTED: F:12.10
      fixes that the Dark Tier holds deletion metadata and not the
      deleted knowledge; storing the knowledge would make deletion
      reversible without governance and would break the recorded-
      deletion discipline; deletion that can be silently undone was
      never deletion.

AR-4  Uniform persistence grade — making every record contract-grade
      (or everything ephemeral). REJECTED both ways: universal
      contract-grade persistence would force session state, candidate
      sets and materialised forms into the preservation regime with
      no benefit and unbounded cost; universal ephemerality would
      make governance history disposable, which the F:12.11 floor and
      ADR-0124 audit expectations prohibit; the three-grade
      classification is the honest middle and the corpus's own
      persistence logic (F:12 §4, CAND-0144's envelope) presupposes
      it.

AR-5  Recovery-recompute doctrine — recovery re-evaluates trust,
      re-derives status and re-classifies visibility from surviving
      material. REJECTED: it violates the ADR-0134 and ADR-0135
      successor contracts verbatim ("recovery restores recorded state
      and never re-evaluates it"), would convert recovery into an
      unauthorised governance actor, and would make restored state
      diverge from recorded history; Determination 8 ratifies the
      recorded-state doctrine the routed contracts demand.
```

## Follow-On Considerations

- **F-1 Ratification closure.** The follow-on disposition of the
  authoring commission (quality review → remediation → readiness
  determination → authority disposition) completed on 2026-11-12: this
  record is ratified and promoted as ADR-0136, and the concern routed
  to it — F12-OQ3 (dark-tier retention), routed by the register source
  F:12 and the Wave 11 Commission — is formally resolved by the
  ratifying act recorded in the evidence basis, resolved as
  policy-determined by Determination 9. With this resolution the
  operations-family open-question register stands: F12-OQ1 and
  F12-OQ4 open and jointly owned, F12-OQ5 routed to CAND-0144,
  F12-OQ2 standing with the ADR-0120/CAND-0121 record family, and
  F12-OQ3 resolved herein.

- **F-2 CAND-0144 (Preservation, Snapshot, Backup and Recovery)**
  composes against Determinations 3, 8 and 9 (Determination 12): the
  persistence-tier envelope per record class, snapshot/backup/recovery
  mechanics restoring recorded state, the archive participation
  envelope and rehydration model, engram regeneration and drift
  detection (F12-OQ5), estate-onboarding classification support
  (remediation F-3) and the operational enforcement of recorded
  retention policy (F12-OQ3's operational dimension); it must
  acknowledge at commissioning the ADR-0128 disposition obligation
  regarding subscription volume governance, and the ADR-0134/ADR-0135
  recovery obligations executed herein become its mechanical
  constraints — the Determination 8 prohibitions bind as constraints
  on its mechanics.

- **F-3 CAND-0145 (Operational Governance and Knowledge Health)**
  composes against Determinations 1, 10 and 11 (Determination 12):
  lifecycle signals, states and record grades as metric sources,
  AI-assistance authorisation gates under the governance-bound
  transition doctrine, and no metrics feedback (DA-FC1 stands).

- **F-4 Open questions stand with recorded ownership (Determination
  11):** F12-OQ1 (perspective-specific confidence) jointly
  CAND-0143/CAND-0144 with the ADR-0117 boundary fixed; F12-OQ4
  (governance profile templates) jointly CAND-0143/CAND-0144 with
  profile mechanics composing with CAND-0145; F12-OQ5 (engram drift
  detection) routed to CAND-0144. None is discharged by this record;
  F12-OQ2 remains with the ADR-0120/CAND-0121 record family.

- **F-5 Deferred future concerns stand unchanged:** F12-FC1
  (autonomous lifecycle management — self-archiving, self-rehydration,
  lifecycle automation), F12-FC2 (knowledge vitality standards —
  formal vitality scoring and decay models), F12-FC3 (large-scale
  fabric operation), F12-FC4 (knowledge tier optimisation — advanced
  placement and tier migration), F12-FC5 (historical understanding
  preservation) and F12-FC6 (operational digital preservation —
  decades-long regulated retention) remain Deferred exactly as the
  source records them. Nothing herein claims any of them; the signal
  set of Determination 1 is deliberately informal pending F12-FC2's
  future standards.

- **F-6 Fabric-identity semantics** route read-only to DF-A
  (Determination 12): record lineage inherits any DF-A refinement
  through lineage, never through retroactive rewrite.

- **F-7 Register updates** — the ECOS-F-01…ECOS-F-04 register updates
  (the CAND-0143 entry's status, the F12-OQ3 disposition class in the
  operations-family register resolved herein as policy-determined and
  the successor-contract lines for CAND-0144/0145) — are register
  matters for the authority at the next reconciliation, together with
  the monitoring observations O-1…O-4 recorded at disposition
  (F12-OQ1/OQ4 standing open questions, register updates, estate
  adoption posture, F12-FC2 signal-formality dependency).

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 D-8/D-9 (Controlled ADR Reconciliation Pass), executing ACA-08 condition AC-08-4 (conflicts ADR-C07 / ADR-C13 as applicable). Addendum-only: the body of this ADR above is preserved unaltered as historical record.*

### ACA-09 D-8 Enhancement — Lifecycle Crosswalk And Dormancy/Tier Interplay (ADR-C13)

**Lifecycle crosswalk determination.** ADR-0136's six-state knowledge
lifecycle (Determination 1, L334–364; state definitions L337–361:
Active → Ageing → Decaying → Review → Archive → Rehydrate-or-Delete)
governs Knowledge-tier and archival mechanics for knowledge artefacts.
The IA-08 Engram lifecycle doctrine — lifecycle as operational
activity, with dormancy, hydration, rehydration, materialisation,
archival and pruning aspects (IA-08 §2.4, L168–186: example states
Active, Dormant, Archived, Rehydrated; extended per Foundations C-R6,
L736–741: materialised, hydrated, dormant, rehydrated, archived and
pruned) — governs Engram lifecycle state. The ownership split, per the
ACA-07 D-2 ownership determination and Foundations C-R4 (L704–723):

```text
IA-08 (Engram Lifecycle & Maturity) owns Engram lifecycle state
ADR-0136 owns tiers, archival and recovery mechanics
```

The populations overlap — Determination 1 names Engrams among the
knowledge artefacts that participate in this ADR's operational
lifecycle (L418–431) — but the state machines are distinct planes:
no state in one machine is a state in the other, and neither machine
redefines the other. Dormancy is an Engram lifecycle state (IA-08
§11.2, L630–634), not a knowledge-lifecycle state and not a tier.

**Dormancy × tier interplay determination (doctrine level).**

```text
Dormancy and tier placement are independent
    a dormant Engram may reside in any ratified tier (Hot, Warm,
    Cold, Archive, Dark, Determination 2, L442–466) according to
    estate policy; dormancy does not force a tier transition and a
    tier transition never forces a dormancy transition

A dormant Engram in the Archive tier
    retains the standing archived knowledge already holds — archive
    is a storage and participation state, never a governance
    demotion (Determination 2, L454–459); dormancy adds no further
    demotion and removes no rights

Rehydration from cold tiers
    rehydration of a dormant Engram from Cold or Archive tiers is a
    restoration of Engram lifecycle state under IA-08 ownership; it
    changes operational treatment only and never re-adjudicates
    identity, authority, provenance, Fact Status, visibility
    classification or governance state (the tier-transition doctrine,
    Determination 2, L469–514). Where the act performed is the
    knowledge lifecycle's Archive/Rehydrate transition, rehydration
    remains governance-authorised — rehydrate ≠ governance-free
    (Determination 2, L498–501); IA-08-owned Engram rehydration as an
    Understanding Event execution flow (ADR-0123 Determination 3,
    L502–512) remains subject to the same governance-bound boundaries

Recovery restores recorded state
    a recovered Engram resumes the lifecycle state its records record
    (Determination 8, L911–913); no recovery mechanism re-derives
    dormancy state (the never-recomputes list, Determination 8,
    L921–949)
```

No new tier names, no new lifecycle states and no new state machines
are introduced by this determination.

**Flagged note: none.** No clarification in this enhancement demanded
a new architectural concept; the crosswalk and interplay determinations
record only the already-determined ACA-07 D-2 ownership split and the
existing tier-transition and recovery-state doctrine of this ADR's
body, and are expressly authorised by ACA-09 D-8 (L474–498) under its
no-new-concepts constraint.

### Provenance

```text
Executed:      2026-11-18
Authority:     ECOS-F ACA-09 D-8/D-9
Review basis:  ACA-08 execution record (ADR-C13, O3 enhancement register)
Mutation type: addendum only, zero body-text changes
```
