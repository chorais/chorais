CAND-0121
Relationship Storage Representation and Aggregates

Status: Ratified
 Date: 2026-11-12
 Category: Knowledge Fabric Architecture — Relationship Storage Representation and Aggregates
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model); ADR-0125 (Collection Model); ADR-0126 (Discovery Model); ADR-0128 (Discovery Ranking Strategy Model); ADR-0131 (Discovery Analytics Model); ADR-0133 (Visibility Model); ADR-0134 (Federation Trust and Governance Alignment Model); ADR-0136 (Knowledge Lifecycle and Storage Tiering); ADR-0137 (Preservation, Snapshot, Backup and Recovery); ADR-0138 (Operational Governance and Knowledge Health)
 Blocks: None (completes the relationship family with ADR-0118, ADR-0119 and ADR-0120; CAND-0149 (Governance Framework Implementation Form), CAND-0150 (Canonical Lattice Object Schema) and DF-A/DF-B/DF-C consume this record read-only and none is commissioned herein)
 Source Candidate: .fugue/work/adr-candidates/CAND-0121-relationship-aggregates.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-12)
 Numbering: Promoted as ADR-0139; completes the register's reserved CAND-0121 entry alongside its first authoring, ratified as ADR-0120 (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0139 Authority Disposition (ECOS-F Architecture Authority, 2026-11-12) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0139; authority findings AF-01…AF-07 accepted with no ratification-blocking, promotion-impacting or dependency-impacting findings — the relationship aggregate model ratified (Relationship Aggregates = Derived Material; Not Knowledge, Not Authority, Not Observation Constructs, Not Lifecycle State, Not Preservation Records; consistent with ADR-0120, ADR-0136 and ADR-0137 with no contradiction introduced); the aggregate stewardship model ratified (creation, maintenance, rebuild and retirement as operational stewardship acts; No New Authority, No Governance Dependency, No Stewardship Reassignment); the six-responsibility aggregate structure ratified as Architectural Structure and not Schema Definition, Storage Format or Implementation Representation, with field-level schema authority reserved to the future Canonical Lattice Object Schema candidate; the discovery and observation boundaries ratified (Aggregates may change cost, Aggregates may not change outcome; No tenth ranking surface, No observation source surface, No hidden participation path created); the recovery boundary ratified (Aggregate Recovery ≠ Aggregate Recomputation accepted as the correct architectural boundary, preserving ADR-0136 and ADR-0137 recovery doctrine without amendment); the F12-OQ2 disposition ratified as RESOLVED (Relationship Aggregates are operational optimisations realised as materialised views over canonical relationship records; Relationship Aggregates are not first-class artefacts); the relationship family completion ratified (ADR-0118, ADR-0119, ADR-0120, ADR-0139; no remaining routed concern exists within the relationship family); finding dispositions recorded — F-1 (successor-contract numbering labels) Administrative, to be recorded at the next Register Reconciliation Act; F-2 (regeneration-record wording robustness) and F-3 (typographic) Editorial with optional clarification permitted during promotion; register actions directed — the next Register Reconciliation Act shall record F12-OQ2 = Resolved and Closed with lineage to ADR-0120 and ADR-0139, and Relationship Family = Complete consisting of ADR-0118, ADR-0119, ADR-0120 and ADR-0139; open-question preservation recorded — CAND-0144-NQ1, F12-OQ1, F12-OQ4, DA-FC1, F11-OQ2 and F12-FC1…FC6 remain unchanged with no ownership changes by virtue of this disposition; no promotion-time editorial application of architectural substance beyond the recorded F-2/F-3 editorial clarifications
    - `.fugue/work/adr-candidates/CAND-0121-relationship-aggregates-quality-review.md` (quality assessment: 49/50 PASS — Strong ADR; DR-01 PASS; no anti-pattern instances in the commission AP-01…AP-10 set or the standard catalogue; no Critical findings; no Major findings; three Minor findings F-1 (successor-contract venue labels referencing not-yet-reconciled candidate numbers CAND-0149/CAND-0150), F-2 (regeneration-recording qualifier readable as optional) and F-3 (typo "Staleness-markering"); effective recommendation Proceed To Readiness Determination)
    - `.fugue/work/adr-candidates/CAND-0121-relationship-aggregates-readiness-determination.md` (readiness determination: Path A — quality only, no DECOR Assessment Present; readiness findings RD-01…RD-08 all READY/PASS; READINESS STATUS: READY; candidate advanced to Authority Disposition; promotion target ADR-0139 confirmed as the next free corpus identifier with ADR-0138 the highest ratified; F12-OQ2 READY TO CLOSE and the relationship family READY TO COMPLETE; boundary preservation confirmed; successor set acceptable; architectural risk LOW; readiness anti-patterns RAP-01…RAP-07 all absent)
    - ECOS-F Stage 1 Commission — CAND-0121 Relationship Storage Representation and Aggregates (ECOS-F Architecture Authority, 2026-11-12) — the authorising commission for this authoring under the Post-ADR-0138 Architecture Completion Phase and the serial commissioning process established by Register Reconciliation Act 2026-01; commissions the relationship aggregate model as a Family Completion Candidate with expected ratification identifier ADR-0139; directs commission questions CQ-01…CQ-10 (aggregate identity, aggregate ownership, aggregate storage representation, aggregate lifecycle, relationship materialisation, aggregate integrity, aggregate participation in discovery, aggregate participation in lifecycle and preservation, F12-OQ2 resolution, successor and dependency disposition); authority boundaries AB-01…AB-05 (no redefinition of ADR-0118/0119/0120 semantics, no knowledge/governance redefinition, no storage products/databases/protocols/languages, Representation ≠ Meaning preserved, no claim over schema/governance/distributed-fabric work); and the anti-pattern set Aggregate As Knowledge, Aggregate As Authority, Aggregate As Ranking Surface, Aggregate As Lifecycle State, Aggregate As Preservation Record, Aggregate As Truth Source
    - ECOS-F Architecture Authority Directive — Post-ADR-0138 Architecture Completion Phase (2026-11-12) — places CAND-0121 in the priority architecture set with the objective of completing the relationship architecture family: ASSERT-01-REL elaboration, aggregate ownership, aggregate maintenance model, and closure of F12-OQ2, without technology selection
    - Register Reconciliation Act 2026-01 (ECOS-F Architecture Authority) — reconciliation act; serial single-candidate commissioning; the register state this candidate composes against is post-reconciliation
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge incl. Persistence and Archival for knowledge artefacts; Synaptic owns meaning between knowledge and relationship stewardship; Governance determines acceptance — aggregate stewardship composes with the Synaptic seam and creates no new authority)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge with canonical identity; aggregates attached to participant artefacts grant no ownership of and no semantic authority over participant content)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent first-class artefacts with fabric-scoped identity, Determination 1; polymorphic participants referenced never embedded, Determination 2; the sixteen-field responsibility table as the normative record structure, Determination 8; Determination 10's persistence bounding of A.6 and its reservation of materialisation strategy to CAND-0121)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; one canonical entry per meaning; lenses own preference — aggregate metadata is never a preference, weighting or meaning surface)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — the foundational record for this candidate: Determination 7 ratifies Relationship Aggregates as derived, non-authoritative, rebuildable operational structures; the rebuildability invariant resolving F3-OQ10; the restore-last snapshot posture; the no-conceptual-alteration rule; the bounded update coupling with canonical-writes-succeed-independently and convergence-by-rebuild; Determination 8's storage invariants (independent addressability, participant reference integrity, content-independent traversal, vocabulary reference integrity); Determination 9's Representation-Is-Not-Semantics boundary; this record elaborates the aggregate model on that foundation and redefines none of it)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; regenerated ≠ identical; the ADR-0137 Determination 9 drift-detection discipline is engram-scoped — aggregate staleness is an operational integrity condition, never engram-grade semantic drift)
    - `docs/adr/ADR-0125-collection-model.md` (ratified — Collection = Scope And Purpose; aggregates are never collections and hold no membership semantics)
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; canonical pipeline, monotonic narrowing, fail-closed; discovery consumes canonical record surfaces — aggregate-mediated traversal is an acceleration of ratified surfaces, never a pipeline stage)
    - `docs/adr/ADR-0128-discovery-ranking-strategy-model.md` (ratified — the nine read-only ranking input surfaces with the no-tenth-surface rule; Ranking Position = Ordering Fact; aggregate presence, staleness or posture is never a ranking input and no surface is created herein)
    - `docs/adr/ADR-0131-discovery-analytics-model.md` (ratified — the source-anchoring rule: every observation resolves to a ratified record surface and an observation with no ratified source surface is not recorded; aggregates are not observation source surfaces; DA-FC1 stands)
    - `docs/adr/ADR-0133-visibility-model.md` (ratified — visibility evaluated at access over governed determinations; aggregate material is visibility-bound like all derived material and no visibility exemption is created herein)
    - `docs/adr/ADR-0136-knowledge-lifecycle-and-storage-tiering.md` (ratified — Determination 3 classifies materialised forms as ephemeral and derived state that may be discarded and reconstructed, naming ADR-0120 as the basis; Determination 2's five storage tiers with tier transitions changing operational treatment and never truth; Determination 8's recovery-state doctrine — recorded state = authoritative state, the never-recomputes list, and regeneration recorded as regeneration; Determination 9's retention doctrine — deletion exceptional, governance-authorised, dark-recorded; Determination 10's scale doctrine — relationship aggregates as materialised forms for direct retrieval, with first-class status recorded as F12-OQ2's open concern owned by the ADR-0120/CAND-0121 record family and dispositioned there; Determination 11's governance-bound-transition doctrine — acts changing no governance state are operational acts requiring no governance approval; Determination 12's successor contract)
    - `docs/adr/ADR-0137-preservation-snapshot-backup-and-recovery.md` (ratified — Determination 3's six-layer snapshot model with Snapshot ≠ Authoritative State and archived content excluded by reference; Determination 4's verification gates with unverified backup ≠ recovery input; Determination 5's restoration ordering Assertions → Relationships → Collections → Engrams → Governance → Exchange State → Operational with the never-recomputes constraints verbatim, partial recovery failing closed and no layer synthesised to fill a gap; Determination 6's archive participation five-surface exclusion; Determination 10's retention enforcement failing closed with silence retains; the record's open-item posture — F12-OQ2 stands with the ADR-0120/CAND-0121 record family; Determination 12's successor contracts and boundary preservation record)
    - `docs/adr/ADR-0138-operational-governance-and-knowledge-health.md` (ratified — Determination 1's health identity: health indicators derive exclusively from ratified record surfaces under source-anchoring and an indicator with no ratified source surface is not computed; Determination 5's preservation-health negations — Not A Verification Act, Not A Recovery Act, Not An Enforcement Act, Not A Preservation Semantics Author; this record creates no health indicators and no metrics)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0121 entry — settled principle: aggregates are operational, not conceptual; materialisation strategy Open (F3-OQ10, F12-OQ2) with "the materialisation decision is reserved for this ADR"; source: Addendum B Relationship Aggregates, F:3.13, F:3.14, operational-model §10 F:12.9, knowledge-ontology §10 Relationship Stewardship; the open-question routing at register line 334 — relationship aggregate materialisation status (F12-OQ2) → CAND-0121)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (Relationship ADR family — ADR-0118 core model, ADR-0119 vocabulary, CAND-0121 storage; keep-independent ruling)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (CAND-0121 optional track; depends on 0119; persistence treatment from the Operations family noted as beneficial)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (sequencing note 1 — later-Wave operational concepts consumed at concept grade until ratified)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - ECOS-F Lattice Implementation Feasibility Report (post-ADR-0138, 2026-11-12) — implementation-readiness assessment; finds ASSERT-01-REL "named but unelaborated" with the aggregate model detail (F12-OQ2 → CAND-0121) the highest-value standalone authoring gap in the relationship layer; classifies F12-OQ2 Moderate with CAND-0121 as owning candidate and CAND-0121 authoring as its closure dependency
    - `.fugue/work/adr-candidates/CAND-0121-relationship-storage-representation.md` (historical working record — the first authoring of this register entry, quality-reviewed 48/50 and ratified as ADR-0120 on 2026-11-11; retained as history; its Determination 7 is the ratified foundation this record elaborates; this record does not amend, supersede or reopen it)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/synaptic-model.md` (F:3 — §2 ownership split incl. Synaptic maintaining meaning and Lattice maintaining knowledge; Addendum B Relationship Aggregates — Status "Operational Model, Introduced F:12 Operational Model"; Purpose — an operational representation of relationship participation for a Knowledge Artefact improving lookup, traversal, recovery and scale without altering the conceptual model; Example ASSERT-01 → ASSERT-01-REL; Candidate Structure — Aggregate Id, Linked Artefact Id, Outgoing Relationships, Incoming Relationships, Aggregate Metadata, Last Rebuilt; Principle — Relationships remain independent first-class artefacts, aggregates are operational stewardship structures maintained by Synaptic; Operational Behaviour — Relationship Creation → Update Source Aggregate → Update Destination Aggregate; F:3.13 — aggregates may be maintained as operational optimisation structures and do not replace Relationships as first-class Synaptic artefacts; F:3.14 — relationship stewardship and relationship storage representation are independent concerns; F3-OQ10 Relationship Aggregate Materialisation — persisted / rebuilt / cached / snapshot included; §13 fabric-spanning relationship identity. Unratified corpus, consumed by reference and never ratified or redefined herein)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/operational-model.md` (F:12 — §4/F:12.3 persistence tiers and the consequence-of-loss principle; §6/F:12.5 snapshot model Relationship layer; §9/F:12.8 hierarchical restoration sequence; §10/F:12.9 scale model — relationship aggregates as implementation-provided participation indexes for direct retrieval; F:12.11 valid and invalid optimisations; the F12-OQ2 register text — should relationship aggregates become First-Class Artefacts, Materialised Views or Operational Optimisations. Unratified corpus, consumed by reference and never ratified or redefined herein)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-ontology.md` (F:1 §10 — storage/retrieval model is an implementation concern; aggregates do not alter the conceptual model; Relationships remain first-class regardless of storage representation; emergent relationships may not be explicitly stated anywhere. Unratified corpus, consumed by reference and never ratified or redefined herein)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (F:10 — relationships traverse node boundaries; distribution semantics for aggregate instances remain DF territory, consumed read-only. Unratified corpus, consumed by reference and never ratified or redefined herein)
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the register's reserved CAND-0121
entry has been completed in two stages — its first authoring ratified as
ADR-0120 (Relationship Storage Representation, 2026-11-11) and this
record, its completion authoring, ratified as ADR-0139 (2026-11-12).
The successor labels CAND-0149 (Governance Framework Implementation
Form) and CAND-0150 (Canonical Lattice Object Schema) are the working
labels of the Post-ADR-0138 Architecture Completion Phase; their
register assignments shall be recorded at the next Register
Reconciliation Act, which shall also record F12-OQ2 = Resolved and
Closed (lineage ADR-0120, ADR-0139) and Relationship Family = Complete
(ADR-0118, ADR-0119, ADR-0120, ADR-0139) per the disposition act's
register directions.

# ADR-0139 — Relationship Storage Representation and Aggregates

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-12 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED;
Promotion Status: AUTHORISED as ADR-0139; Effective Date: 2026-11-12).
Promoted from
`.fugue/work/adr-candidates/CAND-0121-relationship-aggregates.md`
per the promotion authorisation. The quality review recorded no Critical
findings, no Major findings and three Minor findings (F-1
successor-contract numbering labels, F-2 regeneration-record wording
robustness and F-3 a typographic issue), all dispositioned by the
authority as Administrative or Editorial with no architectural impact:
F-2 and F-3 were resolved at promotion by applying the quality review's
recorded improvement paths as editorial, non-architectural
clarifications (Determination 8's regeneration-recording clause and the
Costs-section typo), and F-1 is recorded for discharge at the next
Register Reconciliation Act (see the Numbering Note). The readiness
determination recorded readiness findings RD-01…RD-08 all READY with
READINESS STATUS READY and promotion target ADR-0139 confirmed as the
next free corpus identifier. With this record's ratification the
relationship family completes — ADR-0118 (semantics), ADR-0119
(vocabulary), ADR-0120 (storage representation) and this record (the
aggregate model) — and F12-OQ2 stands Resolved and Closed upon
ratification, with recording directed to the next Register
Reconciliation Act.

**Numbering lineage.** CAND-0121 is the register's reserved entry for the
relationship storage-and-aggregates scope. Its first authoring was ratified
and promoted as ADR-0120 (Relationship Storage Representation) on 2026-11-11,
discharging the entry's storage-representation scope: the relationship record
representation, the vocabulary reference model, alias representation, registry
representation, persistence and historical integrity, and the aggregate
classification with the rebuildability invariant (ADR-0120 Determination 7).
The register retains CAND-0121 for the entry's remaining scope — the complete
relationship aggregate model — which ADR-0136 Determination 10 and ADR-0137
both record as standing with the ADR-0120/CAND-0121 record family. This
record is that completion. It elaborates the aggregate model on ADR-0120's
ratified foundation without amending, redefining or reopening any part of
ADR-0120, ADR-0118 or ADR-0119; it dispositions F12-OQ2 explicitly; and it
completes the relationship architecture family upon this record's
ratification.

The record consumes ADR-0115 through ADR-0138 unchanged; it answers
commission questions CQ-01…CQ-10 within authority boundaries AB-01…AB-05;
it selects no storage product, database, protocol or programming language;
and Representation ≠ Meaning (ADR-0120 Determination 9) is preserved
structurally throughout.

## Context

The relationship family is partly ratified:

```text
ADR-0118    Relationship Model                — what Relationships are
ADR-0119    Relationship Vocabulary           — what Relationships mean
ADR-0120    Relationship Storage
            Representation                    — how they are represented
```

ADR-0120 ratifies relationship storage as representation subordinated to
ratified semantics, and its Determination 7 fixes the aggregate baseline:

```text
Relationship Aggregates are derived, non-authoritative,
rebuildable operational structures.

the rebuildability invariant     an aggregate must be fully
                                 reconstructible from canonical
                                 relationship records at any time

materialisation                  may be persisted, cached, snapshotted,
                                 rebuilt on demand, or any combination —
                                 the choice is operational and may vary
                                 by deployment

snapshot posture                 aggregates restore last, after the
                                 Operational tier, or are rebuilt from
                                 restored canonical records; never a
                                 restoration dependency of canonical
                                 content

update coupling                  aggregate update failure never fails
                                 or rolls back canonical relationship
                                 persistence; aggregates converge by
                                 rebuild
```

The lifecycle and preservation corpus has since been ratified. ADR-0136
Determination 3 classifies materialised forms — naming ADR-0120 — as
ephemeral and derived state that may be discarded and reconstructed, and its
Determination 10 records that the aggregates' first-class status remains
F12-OQ2's open concern, owned by the ADR-0120/CAND-0121 record family and
dispositioned there. ADR-0137 ratifies the restoration ordering, the
never-recomputes constraints and the regeneration-recording discipline, and
records that F12-OQ2 stands with this record family. ADR-0138 ratifies the
health and observation disciplines whose source-anchoring bounds what may be
observed about aggregate posture.

The Shared Understanding supplies the aggregate substrate at working-model
grade (Addendum B, F:3.13, F:3.14, F3-OQ10, F:12.9): a candidate structure of
six fields, an operational update behaviour (Relationship Creation → Update
Source Aggregate → Update Destination Aggregate), the principle that
aggregates never replace first-class Relationships, and an unresolved
materialisation and classification question routed here.

What the fabric lacks is the aggregate model itself. The corpus names the
pattern — `ASSERT-01-REL` as a per-artefact participation index — but no
ratified record states what an aggregate is at identity grade, who owns each
aggregate lifecycle act, what structure is canonical, what integrity
invariants bind it, whether and how it participates in discovery and
observation, how it composes with lifecycle, preservation, recovery and
regeneration doctrine, or what its ratification does to F12-OQ2. The
implementation-feasibility assessment records the consequence: ASSERT-01-REL
is named but unelaborated, and every implementation must improvise the
aggregate's identity, integrity and participation rules.

The problem is therefore not what Relationships are — ADR-0118 — or what they
mean — ADR-0119 — or how they are represented — ADR-0120 — but **how the
aggregate model completes the relationship family without aggregates ever
becoming knowledge, authority, ranking surfaces, lifecycle states,
preservation records or truth**.

## Problem Statement

The ratified relationship family has no ratified aggregate model. Consequently:

1. The aggregate's architectural identity is unrecorded at model grade: the
   corpus fixes derived and non-authoritative (ADR-0120 Determination 7) but
   does not state what an aggregate is as a construct — knowledge, derived
   material, storage construct or observation construct — nor preserve the
   Relationship ≠ Aggregate separation as a named structural rule.
2. Aggregate ownership is unelaborated: ADR-0120 assigns stewardship to
   Synaptic as an operational concern, but creation, maintenance, rebuild and
   retirement ownership boundaries are unrecorded, and their composition with
   the ADR-0115 stewardship seams and ADR-0136's governance-bound-transition
   doctrine is unstated.
3. No canonical aggregate structure exists: the Addendum B candidate
   structure (Aggregate Id, Linked Artefact Id, Outgoing Relationships,
   Incoming Relationships, Aggregate Metadata, Last Rebuilt) is a working
   model; its field responsibilities, reference discipline and staleness
   marker semantics are unratified, so implementations cannot represent
   aggregates consistently and the Canonical Lattice Object Schema candidate
   has no aggregate contract to consume.
4. Aggregate lifecycle behaviour is undefined: whether aggregates can be
   rebuilt, preserved, archived or deleted, and with which authority, is
   unrecorded — and the boundary between operational aggregate acts and
   governance-bound lifecycle acts is unstated.
5. Materialisation treatments lack a model: the rebuildability invariant
   permits every strategy, but the treatments themselves — persisted, cached,
   snapshotted, rebuilt — are unenumerated at doctrine grade, and the
   relationship between materialisation and meaning is carried only by
   ADR-0120's general representation boundary.
6. Aggregate integrity is unbounded: derivation determinism, reference
   integrity, conflict resolution when aggregate and canonical records
   diverge, completeness posture, staleness detection and convergence
   discipline are unrecorded.
7. Participation boundaries are unstated: whether aggregate-mediated
   traversal may affect discovery outcomes, ranking inputs, understanding or
   observation is unrecorded, and the no-tenth-surface rule (ADR-0128) and
   source-anchoring rule (ADR-0131) have no aggregate-side application.
8. The F12-OQ2 disposition is incomplete: the first-class-status dimension
   was architecturally fixed by ADR-0120 Determination 7, but the register
   question — first-class artefacts, materialised views or operational
   optimisations — has no recorded closure, and no record owns its
   completion.

The problem is bounded: every concern above composes with ratified doctrine
and none of it redefines relationship semantics, vocabulary, storage
representation, lifecycle, preservation, governance, discovery or health
doctrine.

## Decision Drivers

- **DD-1 — ADR-0120 Determination 7 is the immutable baseline.** Aggregates
  are derived, non-authoritative and rebuildable; the rebuildability
  invariant, the restore-last posture, the no-conceptual-alteration rule and
  the bounded update coupling are ratified and are elaborated, never
  redefined, by this record (AB-01).
- **DD-2 — ADR-0136 record classification.** Materialised forms are ephemeral
  and derived state, discardable and reconstructable (Determination 3);
  uncertainty never resolves toward contract-grade for derived material whose
  classification is already ratified; aggregate acts never change governance
  state and are operational acts requiring no governance approval
  (Determination 11).
- **DD-3 — ADR-0136 Determination 10 routes F12-OQ2 here.** The first-class
  status of aggregates is "F12-OQ2's open concern, owned by the
  ADR-0120/CAND-0121 record family and dispositioned there, not here" — this
  record is the disposition venue.
- **DD-4 — ADR-0136 Determination 8 / ADR-0137 Determination 5 recovery
  doctrine.** Recovery restores recorded state and never recomputes; the
  restoration ordering is fixed; no layer is synthesised to fill a gap; and
  regeneration of derived material is permitted but recorded as regeneration
  — never silent.
- **DD-5 — ADR-0137 Determination 10 / ADR-0136 Determination 9 disposal
  discipline.** Deletion of knowledge is exceptional, governance-authorised
  and dark-recorded; discard of ephemeral and derived state is not knowledge
  deletion and must not be conflated with it.
- **DD-6 — F:3 Addendum B at working-model grade.** The candidate structure,
  operational behaviour, F:3.13 and F:3.14 findings and F3-OQ10 are consumed
  by reference; where the working model and ratified semantics differ, ratified
  semantics govern (the ADR-0120 working-model discipline).
- **DD-7 — F:12.9 and F:12.11.** Aggregates are participation indexes
  improving lookup, traversal, recovery and scale; optimisation may reduce
  resource consumption but never knowledge integrity, and the invalid
  optimisations (removing provenance, contradictions, relationships,
  governance history) are prohibited without exception — aggregate machinery
  is never a vehicle for them.
- **DD-8 — ADR-0128 and ADR-0131 observation boundaries.** Nine read-only
  ranking input surfaces with no tenth surface; source-anchored observation
  only; DA-FC1 stands — no aggregate pathway into ranking, admissibility,
  strategy definition or governance input exists or may be created here.
- **DD-9 — ADR-0138 health boundaries.** Health indicators derive exclusively
  from ratified record surfaces; this record creates no health indicators,
  metrics or risk constructs.
- **DD-10 — Technology neutrality and boundary discipline.** No storage
  products, databases, protocols or languages; no claim over schema,
  governance-mechanics or distributed-fabric work (AB-03, AB-05); the
  relationship family's independence ruling (F:3.14) is preserved.

## Options Considered

**OC-1 — Aggregates as first-class knowledge artefacts.** Aggregates join
Relationships as canonical Synaptic artefacts with their own identity grade,
lifecycle state and governance surface. Rejected: contradicts F:3.13,
F:1 §10 and ADR-0120 Determination 7; would make an operational index
load-bearing for knowledge correctness, force aggregate lifecycle into the
governance-bound transition doctrine, and give a derived structure authority
over the meaning it merely indexes.

**OC-2 — One mandated materialisation strategy.** Doctrine picks a single
treatment — for example always-persisted or always-rebuilt — and mandates it
for all estates. Rejected: ADR-0120 Determination 7 deliberately makes the
materialisation choice operational and deployment-varying; mandating one
strategy would ratify an operational deployment decision as architecture,
would retroactively narrow the ratified invariant, and would serve no
semantic purpose.

**OC-3 — No aggregate doctrine; leave the model entirely to implementation.**
Relationship aggregates remain an implementation pattern with no ratified
identity, structure, integrity or participation rules. Rejected: leaves
F12-OQ2 open indefinitely with no owner beyond the register routing, forces
every implementation to improvise identity, integrity and participation
rules, denies the Canonical Lattice Object Schema candidate an aggregate
contract to consume, and leaves unstated whether aggregates may influence
discovery or observation — the highest-risk ambiguity the feasibility
assessment identified.

**OC-4 — Aggregates as observation constructs.** Aggregates are treated as
health or analytics structures whose posture (staleness, rebuild counts) is
their primary purpose. Rejected: inverts the observation boundary —
observation consumes ratified record surfaces (ADR-0131, ADR-0138); making
the aggregate an observation construct would make aggregate posture
semantically load-bearing and would create an unanchored observation source.

**OC-5 — Aggregates as derived materialised forms under ratified invariants
(selected).** Aggregates are derived material — operational optimisation
structures realised as materialised views over canonical relationship
records — with a ratified identity rule, canonical structure, ownership
model, lifecycle treatment, materialisation treatments, integrity invariants
and participation boundaries, all subordinate to ADR-0118, ADR-0119,
ADR-0120 and the lifecycle and preservation corpus, and with F12-OQ2
explicitly dispositioned.

## Decision

Relationship Aggregates are **derived materialised forms — operational
optimisation structures over canonical relationship records — never
first-class artefacts, never authoritative and never semantically
load-bearing**. The aggregate model is ratified in ten determinations.

### Determination 1 — Aggregate Identity And Classification (CQ-01)

**A Relationship Aggregate is derived material: an operational
optimisation structure maintained over canonical relationship records,
realised as a materialised view attached to a participant artefact — it is
not knowledge, not governance, not an observation construct, and it can
never create authoritative state.**

```text
The classification answer (CQ-01)

First-Class Knowledge    No — aggregates are never knowledge artefacts,
                         never canonical, never authoritative and never
                         a storage prerequisite for relationship
                         correctness (ADR-0120 Determination 7.1;
                         F:3.13; F:1 §10)

Derived Material         Yes — a member of ADR-0136 Determination 3's
                         ephemeral and derived state family (the
                         materialised-forms class), discardable and
                         reconstructable from canonical records at
                         any time

Storage Construct        Its home — the aggregate exists as an
                         operational representation and indexing
                         construct; it is not a storage tier, not a
                         persistence grade and not a record family
                         under ADR-0136 Determination 3's governance
                         and operational families

Observation Construct    No — aggregates are not observation records,
                         not observation source surfaces (ADR-0131
                         source-anchoring) and not health indicators
                         (ADR-0138 Determination 1); their posture may
                         be observed only through ratified surfaces,
                         never as a semantic source
```

```text
The structural separations

Relationship ≠ Aggregate      structural and permanent — an aggregate is
                              attached to a participant artefact and
                              indexes relationships; it grants no
                              ownership over, and no semantic authority
                              on, the participant or the relationships
                              indexed (ADR-0120 Determination 7.2)

Aggregate Cannot Create       an aggregate's creation, maintenance,
State                         staleness or absence never creates
                              knowledge, governance state, lifecycle
                              state, visibility, trust or acceptance —
                              aggregate existence, structure or
                              maintenance never alters the conceptual
                              relationship model, participation
                              semantics or vocabulary (ADR-0120
                              Determination 7.5)

No Semantic Consequence       aggregate existence, absence, staleness or
                              failure has no semantic consequence; an
                              aggregate inconsistency is an operational
                              defect, never a semantic statement
                              (ADR-0120 Determinations 7.5 and 9.5)
```

The `ASSERT-01-REL` form is the canonical example posture: an aggregate
bound to the artefact `ASSERT-01` holding that artefact's relationship
participation. The naming convention is an operational convention, not a
semantic identity rule; estates may name aggregate instances operationally
provided the identity discipline in Determination 6 holds.

### Determination 2 — Aggregate Ownership And Maintenance (CQ-02)

**Synaptic owns aggregate stewardship as an operational concern — creation,
maintenance, rebuild and retirement are Synaptic-side operational acts;
aggregate stewardship creates no new authority and consumes no
governance.**

```text
The ownership model (elaborating ADR-0120 Determination 7.2)

creation             optional and operational — an estate's Synaptic
                     stewardship may create aggregates for any
                     participant artefact or none; aggregate absence is
                     never a defect of knowledge and never blocks any
                     canonical operation

maintenance          operational — relationship creation and evolution
                     may update source and destination aggregates
                     (F:3 Addendum B operational behaviour:
                     Relationship Creation → Update Source Aggregate →
                     Update Destination Aggregate); maintenance is
                     best-effort operational behaviour, and aggregate
                     update failure never fails or rolls back canonical
                     relationship persistence (ADR-0120
                     Determination 7.6)

rebuild              operational — rebuild reconstructs an aggregate
                     from canonical relationship records at any time;
                     rebuild requires no governance authorisation and
                     is the universal convergence mechanism
                     (Determination 6)

retirement           operational — an aggregate may be discarded at any
                     time as derived material (Determination 4);
                     retirement is never a knowledge lifecycle event
```

```text
The ownership boundaries

No New Authority     aggregate stewardship composes with the ADR-0115
                     seams — Synaptic maintains meaning-stewardship
                     surfaces, and aggregates are among them; stewardship
                     of aggregates confers no authority over
                     relationships (ADR-0118), vocabulary (ADR-0119),
                     participants (ADR-0116), knowledge persistence
                     (Lattice), preservation (Iceberg) or governance
                     (Governance Framework)

No Governance        aggregate acts change no governance state and are
Consumed             operational acts requiring no governance approval
                     (ADR-0136 Determination 11); governance-gating
                     cache maintenance would convert optimisation into
                     governance and is rejected (AR-2)

No Storage           storage engines host aggregates; they never own
Redefined            aggregate stewardship policy — where storage
                     products provide indexing machinery, its behaviour
                     is governed by this record's invariants, not by
                     product semantics
```

### Determination 3 — Canonical Aggregate Structure And Representation (CQ-03)

**The canonical aggregate structure is ratified at architectural grade:
six field responsibilities elaborated from the Addendum B working model,
bound by the ADR-0120 reference discipline — aggregates hold references,
never embeddings, and their metadata is operational, never semantic.**

```text
The canonical aggregate structure
(elaborated from F:3 Addendum B at working-model grade)

Aggregate Identity          the operational identity of the aggregate
                            instance — operational, not semantic;
                            derived from and bound to the linked
                            artefact's identity; grants no semantic
                            authority (Determination 6)

Linked Artefact Reference   the globally resolvable identity of the
                            participant artefact this aggregate serves
                            (ADR-0116/ADR-0118 identity discipline;
                            ADR-0120 Determination 8.2 reference form)

Outgoing Relationship
References                  the relationship identities originating at
                            the linked artefact — references, never
                            embedded records (ADR-0120
                            Determination 8.2)

Incoming Relationship
References                  the relationship identities terminating at
                            the linked artefact — references, never
                            embedded records; direction is explicit and
                            distinguished

Aggregate Metadata          estate-local operational metadata
                            (caching hints, rebuild bookkeeping,
                            operational counters) — never semantic:
                            no preference, weighting, meaning or
                            governance content (ADR-0119
                            Determination 7 via ADR-0120
                            Determination 8.5)

Last Rebuilt                the staleness marker — mandatory where an
                            aggregate is persisted; records the
                            rebuild point against which staleness is
                            detectable and repairable (ADR-0120
                            Determination 7.3)
```

```text
The representation rules

references never embeddings   aggregate entries hold relationship
                              identities resolvable per ADR-0120
                              Determination 8.1; embedded relationship
                              records or participant content are
                              prohibited (AR-5) — embedding would
                              create dual-authority content and hidden
                              coupling between aggregate and canonical
                              state

no completeness claim         the reference sets are operational
                              indexes; their content at any moment
                              carries no completeness guarantee
                              (Determination 6)

metadata is inert             Aggregate Metadata never participates in
                              evaluation, ranking, visibility, trust or
                              governance; a metadata value is never a
                              semantic statement

structure is not storage      this structure is a record responsibility
                              model; physical representation, encoding
                              and indexing remain implementation
                              concerns (no storage product, database
                              or protocol is selected — AB-03)
```

The Canonical Lattice Object Schema candidate (CAND-0150) consumes this
structure as the aggregate artefact-class contract (Determination 10).

### Determination 4 — Aggregate Lifecycle (CQ-04)

**Aggregates hold no lifecycle state of their own: every aggregate act —
creation, maintenance, rebuild, discard — is an operational act on derived
material, and no aggregate act is ever a knowledge lifecycle event,
a governance-bound transition or a knowledge deletion.**

```text
The four lifecycle questions (CQ-04)

Can aggregates be rebuilt?      Yes — at any time, from canonical
                                relationship records, requiring no
                                governance authorisation; rebuild is the
                                universal repair and convergence
                                mechanism (ADR-0120 Determination 7.3)

Can aggregates be preserved?    Yes, operationally and optionally —
                                persistence is a deployment and estate
                                operational choice (the rebuildability
                                invariant makes every strategy safe);
                                persisted aggregates are derived
                                material under estate operational
                                policy; aggregates may be included in
                                snapshots and backups purely as
                                acceleration (ADR-0120
                                Determination 7.4); preservation of an
                                aggregate is never preservation of
                                knowledge

Can aggregates be archived?     No — archive is a knowledge participation
                                state (ADR-0136 Determination 9;
                                ADR-0137 Determination 6): archived
                                artefacts remain authoritative but exit
                                Discovery, Understanding, Subscriptions,
                                Re-Evaluation and Participation unless
                                rehydrated; aggregates never carry
                                archive state, never enter the archive
                                tier as knowledge, never produce archive
                                acts and never produce archive-state
                                semantics; where canonical records touch
                                archived knowledge, those records persist
                                as recorded and aggregate treatment of
                                them follows operational policy

Can aggregates be deleted?      Aggregates may be discarded as derived
                                material — an operational act requiring
                                no governance authorisation and
                                producing no Dark Tier record (dark
                                records record knowledge deletion,
                                ADR-0136 Determination 9); aggregate
                                discard never touches canonical
                                relationship records; deletion of a
                                canonical relationship remains a
                                governance-authorised destructive
                                operation with a dark record, after
                                which aggregates converge by rebuild
```

```text
The lifecycle boundaries

No lifecycle state             the ADR-0136 six-state knowledge-artefact
                               lifecycle never attaches to aggregates;
                               no lifecycle signal applies to them; no
                               aggregate state is ever Ageing, Decaying,
                               Review, Archive or any other lifecycle
                               state

No governance-bound acts       aggregate acts change no governance state
                               and require no governance approval
                               (ADR-0136 Determination 11)

No knowledge deletion          discarding an aggregate deletes no
                               knowledge; conflating aggregate discard
                               with deletion would misapply the Dark
                               Tier to cache management and is
                               prohibited

Tier posture                   aggregates occupy operational storage
                               across the ADR-0136 storage tiers as
                               operational material; storage-tier
                               transitions of canonical records change
                               aggregate operational treatment and never
                               truth (ADR-0136 Determination 2)
```

### Determination 5 — Materialisation Treatments (CQ-05)

**Every materialisation treatment is permitted and none is mandated: the
rebuildability invariant governs all treatments, and materialisation is
representation — it never changes meaning.**

```text
The materialisation treatments (doctrine-grade enumeration
of ADR-0120 Determination 7.3's permitted strategies)

persisted          the aggregate is stored as derived material under
                   estate operational policy; Last Rebuilt mandatory;
                   discard permitted at any time

cached             the aggregate is held in operational cache outside
                   durable storage; loss is a performance event, never
                   a correctness event

snapshotted        the aggregate is included in snapshot or backup
                   packages purely as acceleration (ADR-0120
                   Determination 7.4); snapshot inclusion is never
                   authority and never a recovery dependency of
                   canonical content

rebuilt on demand  no standing aggregate exists; participation views
                   are reconstructed from canonical records when
                   operationally required

hybrid             any combination of the above, varying by artefact,
                   estate or deployment; the treatment may change over
                   time without architectural consequence
```

```text
The materialisation boundaries

Representation ≠ Meaning    materialisation is representation change
                            with no semantic effect (ADR-0120
                            Determination 9.2); switching treatments,
                            re-aggregating or re-indexing never
                            constitutes a relationship lifecycle event,
                            a vocabulary change or a governance act

Operational optimisations   F12-OQ2's "materialised views" and
and materialised views      "operational optimisations" are the same
are one answer              architectural answer emphasised differently:
                            aggregates are operational optimisations
                            realised as materialised views over
                            canonical records; "first-class artefacts"
                            is excluded (Determination 1 and
                            Determination 9)

Distribution posture        multiple operational instances of an
                            aggregate may exist (caches, replicas,
                            per-node indexes); each is an instance of
                            the same derived structure and convergence
                            is by rebuild; replication, membership and
                            placement semantics for aggregate instances
                            are DF-A/DF-B/DF-C territory, consumed
                            read-only (AB-05)
```

### Determination 6 — Aggregate Integrity (CQ-06)

**Aggregate integrity is derivation integrity: an aggregate is correct
exactly when it faithfully reflects the canonical relationship records it
derives from — and every integrity property is repairable by rebuild,
while canonical records are never repairable by aggregates.**

```text
The integrity invariants

derivation integrity     a rebuild derives the aggregate solely from
                         canonical relationship records; given the same
                         canonical record set, a rebuild produces the
                         same aggregate content modulo representation
                         (rebuild determinism); no aggregate content
                         may originate from any non-canonical source

reference integrity      every entry resolves to a relationship identity
                         per ADR-0120 Determination 8.1; participant
                         references follow ADR-0120 Determination 8.2;
                         unresolvable or dangling entries are
                         operational defects repaired by rebuild —
                         never semantic findings and never grounds for
                         relationship invalidation

non-authority on
conflict                 where aggregate content and canonical records
                         diverge, canonical records govern and the
                         aggregate is stale or defective (ADR-0120
                         Determination 9.1 extended to aggregates); no
                         consumer may resolve a semantic question from
                         aggregate content against canonical records

completeness
non-guarantee            an aggregate is never completeness-bearing
                         (ADR-0120 Determination 7.3); absence of an
                         entry is never evidence of the absence of a
                         relationship; consumers may rely on aggregates
                         for operational acceleration only, and any
                         semantic question resolves against canonical
                         records

staleness
detectability            where an aggregate is persisted, Last Rebuilt
                         (or an equivalent recorded marker) is
                         mandatory; staleness must be detectable and is
                         repairable by rebuild (ADR-0120
                         Determination 7.3)

convergence
discipline               divergence resolves by rebuild, never by
                         mutating canonical records to match an
                         aggregate; aggregate maintenance never writes
                         canonical relationship state (ADR-0120
                         Determination 7.6)

operational lineage      rebuild and regeneration acts are recorded
                         wherever they occur, at the estate's
                         operational record venue (Determination
                         8); aggregate lineage is operational lineage —
                         it is never the contract-grade lineage of
                         knowledge (ADR-0136 Determination 3)
```

### Determination 7 — Aggregate Participation In Discovery And Observation (CQ-07)

**Aggregates accelerate ratified surfaces and change nothing else:
aggregate-mediated traversal is an acceleration of traversal over
relationship records, outcomes are computed from canonical surfaces, and
no aggregate pathway into ranking, admissibility, understanding,
visibility, governance or analytics source material exists.**

```text
The participation rules

discovery acceleration     discovery consumes canonical record surfaces
                           through the ADR-0126 pipeline; aggregate-
                           mediated retrieval is an implementation
                           acceleration of the ratified traversal
                           surface (ADR-0120 Determination 8.3); an
                           aggregate changes the cost of discovery,
                           never its outcome

no new ranking surface     aggregate presence, staleness, posture,
                           density or content is never a ranking input;
                           the ADR-0128 nine read-only input surfaces
                           and the no-tenth-surface rule are consumed
                           verbatim and no surface is created herein
                           (Aggregate ≠ Hidden Ranking Surface)

semantic
indistinguishability       discovery, understanding and lens outcomes
                           computed through aggregate-mediated
                           acceleration must be semantically
                           indistinguishable from outcomes computed
                           through record-mediated traversal; if they
                           differ, the aggregate is defective — the
                           difference is never a semantic statement

unavailability degrades
performance, never
correctness                aggregate absence, staleness or failure may
                           degrade operational performance; no
                           discovery, understanding, lens, visibility,
                           trust or governance outcome may depend on
                           aggregate state; correctness falls back to
                           canonical traversal

not an observation source  aggregates are not observation source
                           surfaces: ADR-0131's source-anchoring rule
                           and ADR-0138 Determination 1's health
                           source-anchoring are consumed verbatim —
                           observation and health derive only from
                           ratified record surfaces and recorded act
                           records (Determination 8), never from
                           aggregates as semantic sources; DA-FC1
                           stands

no hidden participation    no aggregate pathway into admissibility,
                           acceptance, visibility, trust, re-evaluation
                           triggers or governance input exists or may
                           be created by this record (ADR-0128,
                           ADR-0131, ADR-0132, ADR-0133, ADR-0134)
```

### Determination 8 — Preservation, Recovery And Regeneration Composition (CQ-08)

**Aggregates compose with preservation and recovery as pure acceleration:
they ride in snapshots and backups without ever being recovery inputs for
canonical state, restore last, are rebuilt rather than awaited, and every
regeneration is recorded — while the never-recomputes prohibitions remain
exactly as ratified, because aggregate rebuild recomputes nothing the
corpus assigns to knowledge or governance doctrine.**

```text
The composition rules

snapshot participation     aggregates may be included in the snapshot
                           and backup machinery purely as acceleration
                           (ADR-0120 Determination 7.4); Snapshot ≠
                           Authoritative State holds for aggregate
                           content exactly as for any layer content,
                           and archived content is excluded by
                           reference (ADR-0137 Determination 3)

not a recovery input       aggregate material inside a backup or
                           snapshot package is never a recovery input
                           for canonical state; canonical restoration
                           comes from the canonical layers; unverified
                           backup ≠ recovery input applies to aggregate
                           content a fortiori (ADR-0137
                           Determinations 4 and 5)

restore last               in recovery, aggregates restore last — after
                           the Operational tier in the ratified
                           restoration ordering — or are rebuilt from
                           restored canonical records; they are never a
                           restoration dependency of canonical content
                           (ADR-0120 Determination 7.4)

no gap-filling             partial recovery fails closed for canonical
                           layers, and no aggregate may synthesise,
                           bridge or mask a canonical gap: recovery
                           never substitutes derived reconstruction for
                           recorded state (ADR-0137 Determination 5 —
                           no layer is synthesised to fill a gap)

regeneration is recorded   post-recovery aggregate rebuild, and any
                           rebuild that replaces prior aggregate state,
                           is regeneration of derived material and is
                           recorded as regeneration — recording is
                           mandatory wherever a regeneration act occurs,
                           at the estate's regeneration-record venue —
                           never silent
                           (ADR-0136 Determination 8; ADR-0137
                           Determination 5)

retention posture          persisted aggregates are derived material
                           under estate operational policy; their
                           disposal is operational (Determination 4)
                           and never a governance act; they never enter
                           the Dark Tier; the ADR-0137 Determination 10
                           enforcement machinery is consumed unchanged
```

```text
The recomputation boundary (CQ-08 special verification)

Aggregate Recovery ≠
Aggregate Recomputation    the ADR-0136/ADR-0137 never-recomputes
                           prohibitions govern knowledge, governance,
                           status, visibility, acceptance, trust and
                           truth state — recovery never re-derives what
                           the corpus assigns to doctrine; aggregate
                           rebuild is categorically different: it
                           reconstructs a derived structure from
                           canonical records, which is exactly the
                           permitted reconstruction of ephemeral and
                           derived state (ADR-0136 Determination 3) —
                           aggregate rebuild recomputes nothing the
                           corpus assigns to governance or knowledge
                           doctrine, and no prohibition is narrowed or
                           extended

staleness is not drift     aggregate staleness is an operational
                           integrity condition (Determination 6); it is
                           never engram-grade semantic drift — the
                           ADR-0137 Determination 9 drift-detection
                           discipline remains engram-scoped (ADR-0122:
                           regenerated ≠ identical applies to
                           understanding, and an aggregate rebuilt from
                           the same canonical record set is determinate,
                           Determination 6)

no drift doctrine here     this record creates no drift-detection
                           mechanics, no drift-observation records and
                           no drift-observation consumption — all such
                           doctrine remains ADR-0137's and ADR-0138's
```

### Determination 9 — F12-OQ2 Disposition (CQ-09)

**F12-OQ2 is resolved: Relationship Aggregates are operational
optimisations realised as derived materialised views over canonical
relationship records — never first-class artefacts. The classification
dimension was architecturally fixed by ADR-0120 Determination 7; this
record completes the aggregate model and, upon ratification, closes the
question. No portion remains open, and nothing is silently closed.**

```text
The disposition lineage

F12-OQ2 (posed)            should relationship aggregates become
                           First-Class Artefacts, Materialised Views
                           or Operational Optimisations?
                           (operational-model.md register; routed to
                           CAND-0121 by ECOS-F-01 and by ADR-0136
                           Determination 10)

classification dimension   architecturally fixed by ADR-0120
                           Determination 7 — derived,
                           non-authoritative, rebuildable; never
                           first-class (F:3.13, F:1 §10)

model completion           ratified by this record — identity and
                           classification (Determination 1), ownership
                           and maintenance (Determination 2), canonical
                           structure (Determination 3), lifecycle
                           (Determination 4), materialisation
                           treatments (Determination 5), integrity
                           (Determination 6), participation boundaries
                           (Determination 7), preservation and recovery
                           composition (Determination 8)

disposition                RESOLVED — upon ratification, F12-OQ2
                           stands Resolved and Closed: aggregates are
                           operational optimisations realised as
                           materialised views; the first-class-artefact
                           option is excluded; no residual portion is
                           deferred, and no successor may reopen the
                           classification without amending ADR-0120 or
                           this record

F3-OQ10 (materialisation   stands Resolved by ADR-0120
strategy)                  Determination 7 (the rebuildability
                           invariant makes the strategy operational
                           and semantically inert); restated, not
                           reopened, by Determination 5
```

```text
The register posture

closure is explicit        this determination is the explicit closure
                           record; the disposition is committed for
                           recording at the next register
                           reconciliation act — no silent closure
                           occurs, and the question's route (register
                           → this record) is preserved in this text

nothing else moves         CAND-0144-NQ1 remains Deferred and Unowned;
                           F12-OQ1 and F12-OQ4 stand as recorded;
                           DA-FC1 stands; F12-FC1…FC6 remain
                           trigger-gated future concerns — in
                           particular F12-FC3 (large-scale fabric
                           operation) and F12-FC4 (knowledge tier
                           optimisation) remain open future concerns
                           whose scale and tier-optimisation subject
                           matter this record does not discharge; F11-
                           OQ2 stands untouched; no open question,
                           future concern or deferred concern is
                           resolved, re-owned or re-venued herein
```

### Determination 10 — Successor Contracts And Boundary Preservation (CQ-10)

**The relationship family is complete upon ratification: semantics
(ADR-0118), vocabulary (ADR-0119), storage representation (ADR-0120) and
the aggregate model (this record) exhaust the family's architectural
scope; successor obligations are explicit, and every consumed doctrine is
preserved unchanged.**

```text
Successor contracts

CAND-0150 (Canonical       consumes the canonical aggregate structure
Lattice Object Schema)     (Determination 3) as an artefact-class
                           contract alongside the relationship record
                           structure; authors field-level schema,
                           validation, cardinality, enumerations and
                           invariants without redefining aggregate
                           semantics, classification, ownership,
                           lifecycle or integrity; Schema ≠ Serialisation
                           and Meaning ≠ Representation are inherited
                           unchanged

CAND-0149 (Governance      consumed read-only: aggregate acts are
Framework Implementation   operational and create no governance
Form)                      surfaces, no policy objects and no authority
                           mechanics; governance mechanics remain its
                           scope and unchanged by this record

DF-A (Distributed Fabric   consumed read-only: fabric identity and
Foundations)               foundational distributed concepts are DF-A's;
                           aggregate instances traversing node
                           boundaries inherit F:10's traversal posture
                           through lineage; if DF-A refines fabric
                           identity, aggregate operational identity
                           inherits the refinement through lineage,
                           never through retroactive rewrite

DF-B (Node And Mesh        consumed read-only: aggregate replication,
Membership Model)          cache placement across nodes and multi-
                           instance convergence mechanics are DF
                           territory; membership is untouched by this
                           record

DF-C (Placement Policy     consumed read-only: whether and where
Framework)                 aggregate instances reside is placement
                           policy; no placement semantics, locality
                           rules or traversal budgets are authored
                           herein

optional candidates        no dependency is created on CAND-0116 (Chord
(CAND-0116, Chord          Knowledge Representation), Collection
Knowledge Representation,  Subscription and Eventing, or RegistryHub
Collection Subscription    Shared Ecosystem Fabric; none of them may
and Eventing, RegistryHub  treat aggregate doctrine as a dependency
Shared Ecosystem Fabric)   they must satisfy
```

```text
Boundary preservation record — consumed unchanged

ADR-0115   stewardship seams unchanged — aggregate stewardship is a
           Synaptic-side operational concern composing with the seams,
           creating no new authority (Determination 2)
ADR-0116   Assertion identity and immutability unchanged — aggregates
           reference participants and grant no authority over them
ADR-0117   Fact Status unchanged — aggregate content never touches
           status, confidence or behaviour profiles
ADR-0118   relationship semantics, lifecycle, state and stewardship
           unchanged — aggregates never alter the conceptual model
           (ADR-0120 Determination 7.5 restated at Determination 1)
ADR-0119   Registry Owns Meaning unchanged — aggregate metadata is
           never preference, weighting or meaning (Determination 3)
ADR-0120   storage representation, registry invariants, reference
           discipline and the aggregate classification unchanged — this
           record elaborates Determination 7 and redefines nothing
           (AB-01); ADR-0120 remains authoritative for the record
           structure, storage invariants and representation boundary
ADR-0121   Perspective = Why, Lens = How unchanged — aggregates are
           governance-context-neutral and never carry perspective or
           lens state
ADR-0122   Engram = What Is Understood unchanged — aggregate staleness
           is never engram drift, and aggregate machinery never
           regenerates or corrects Engrams (Determination 8)
ADR-0125   collections unchanged — aggregates are never collections
           and hold no membership semantics
ADR-0126   discovery pipeline unchanged — aggregates accelerate
           traversal and never become a pipeline stage (Determination 7)
ADR-0128   ranking surfaces unchanged — no tenth surface; aggregate
           posture is never a ranking input (Determination 7)
ADR-0131   analytics boundary unchanged — aggregates are not
           observation source surfaces; DA-FC1 stands (Determination 7)
ADR-0133   visibility unchanged — aggregate material is visibility-bound
           like all derived material; no exemption is created
ADR-0134   trust unchanged — aggregate machinery never evaluates,
           scores or adjusts trust
ADR-0136   lifecycle, record classification, storage tiers,
           recovery-state doctrine, retention doctrine and the
           governance-bound-transition doctrine consumed verbatim —
           aggregates are materialised forms (Determination 3) whose
           acts are operational (Determination 4); the never-recomputes
           list is consumed verbatim with the aggregate-rebuild
           boundary made explicit, not narrowed (Determination 8)
ADR-0137   preservation, snapshot, backup, recovery, archive,
           rehydration, regeneration and retention doctrine consumed
           verbatim — aggregates are pure acceleration throughout
           (Determination 8)
ADR-0138   health and observation boundaries consumed verbatim — this
           record creates no health indicators, metrics or risk
           constructs, and observation of aggregate acts proceeds only
           under the ratified disciplines (Determinations 7 and 8)
```

## Non-Goals

This record does not define:

```text
Relationship semantics        ADR-0118 — consumed verbatim (AB-01)

Vocabulary semantics          ADR-0119 — consumed verbatim (AB-01)

Storage representation of     ADR-0120 — consumed verbatim; the record
relationship records          structure, storage invariants and
                              representation boundary are ADR-0120's
                              (AB-01)

Lifecycle doctrine            ADR-0136 — the six-state lifecycle and its
                              signals never attach to aggregates
                              (Determination 4)

Persistence grades and        ADR-0136 Determinations 2 and 3 — the
storage tiers                 classification of aggregates as derived
                              material is consumed, not re-authored

Retention doctrine            ADR-0136 Determination 9 and ADR-0137
                              Determination 10 — consumed verbatim;
                              aggregate disposal is operational, and no
                              retention schedule is authored

Recovery and preservation     ADR-0137 — the restoration ordering,
mechanics                     verification gates, archive participation,
                              rehydration and regeneration disciplines
                              are consumed verbatim (Determination 8)

Drift-detection mechanics     ADR-0137 Determination 9 — engram-scoped;
                              aggregate staleness is not drift
                              (Determination 8)

Health and metrics doctrine   ADR-0138 — no indicators, metrics or risk
                              constructs are created (Determination 7)

Governance mechanics          ADR-0124 and CAND-0149 — aggregate acts
                              consume no governance and create none
                              (AB-02)

Discovery, visibility,        ADR-0126, ADR-0128, ADR-0133, ADR-0134 —
trust semantics               consumed verbatim (Determination 7)

Fabric identity, membership   DF-A, DF-B, DF-C — consumed read-only
and placement                 (AB-05)

Object schema contracts       CAND-0150 — the canonical structure is
                              ratified as a responsibility model;
                              field-level schema, validation and
                              serialisation are the schema candidate's
                              (Determination 10)

Storage technologies          no storage product, database, engine,
                              protocol or programming language is
                              selected (AB-03)
```

## Consequences

### Benefits

```text
A named pattern becomes a     ASSERT-01-REL is elaborated from a working
buildable model               model into a ratified identity, structure,
                              ownership, lifecycle, integrity and
                              participation model — the relationship
                              layer's principal implementation gap
                              (feasibility report) is closed

F12-OQ2 is dispositioned      the register's longest-standing
                              relationship-family open question receives
                              an explicit, lineage-recorded resolution
                              with no silent closure (Determination 9)

The family is complete        semantics, vocabulary, storage
                              representation and aggregate model exhaust
                              the relationship scope; the Canonical
                              Lattice Object Schema candidate receives a
                              stable aggregate contract to consume
                              (Determination 10)

Performance with semantic     the materialisation-treatment model gives
safety                        estates full operational freedom while the
                              integrity invariants and participation
                              boundaries make every choice semantically
                              inert — acceleration can never become
                              authority, ranking surface or truth
```

### Costs

```text
Regeneration recording        estates that rebuild aggregates after
obligations                   recovery or divergence must record the
                              regeneration at their regeneration-record
                              venue; rebuild machinery with
                              derivation determinism is an operational
                              obligation wherever aggregates are used

Staleness-marker
obligations                   persisted aggregates require Last Rebuilt
                              (or equivalent) and staleness detection;
                              consumers carry the discipline of never
                              resolving semantic questions from
                              aggregate content

Boundary discipline in        implementers must resist the natural
implementation                optimisation of embedding relationship
                              content in aggregates for speed — the
                              references-never-embeddings rule makes
                              some fast paths structurally unavailable
```

### Trade-offs

```text
Materialisation freedom       every treatment is safe, but behaviour
versus uniformity             varies by deployment; estates choose their
                              own trade-off between standing cost
                              (persisted, kept fresh) and latency cost
                              (rebuilt on demand) — doctrine fixes only
                              the invariants, not the profile

Acceleration versus           the completeness non-guarantee means
guaranteed fast paths         consumers cannot rely on aggregates for
                              semantic completeness; correctness paths
                              must always exist against canonical
                              records, which forecloses designs that
                              would make aggregates mandatory
```

## Risks

```text
Aggregate over-trust          consumers may gradually treat aggregates
                              as authoritative — mitigated structurally
                              by the non-authority-on-conflict and
                              completeness-non-guarantee invariants
                              (Determination 6), which make any such
                              reliance a defect rather than a design

Divergence at scale           large estates may accumulate stale or
                              divergent aggregates — mitigated by
                              convergence-by-rebuild and by the
                              operational (never semantic) consequence
                              of divergence; rebuild storms after mass
                              relationship evolution remain an
                              operational risk with no semantic
                              consequence

Distributed multi-instance    aggregate instances across nodes raise
convergence                   convergence questions whose semantics are
                              DF territory — until DF-A/B/C are ratified,
                              distributed deployments must treat
                              multi-instance convergence as an open
                              operational concern (recorded at
                              Determination 5), not as ratified
                              distributed doctrine

Misreading regeneration       regeneration records may be misread as
records                       semantic events — mitigated by the
                              explicit operational-lineage boundary
                              (Determination 6) and by the observation
                              disciplines of ADR-0131/ADR-0138

Family-completion claim       the claim that the relationship family is
                              complete may be challenged — it is stated
                              in Determination 10 as a ratification-
                              conditional claim for authority
                              verification, not as a self-executing
                              closure
```

## Alternatives Rejected

**AR-1 — Aggregate content as authoritative on staleness conflict.**
Where an aggregate is fresher-looking than canonical records, treat the
aggregate as current. Rejected: inverts the recorded-state doctrine —
canonical records are the only authoritative relationship state (ADR-0120
Determination 9.1); an aggregate can never be fresher than the records it
derives from, and treating it so would make a cache a truth source.

**AR-2 — Governance-gated aggregate maintenance.** Require governance
authorisation for aggregate creation, rebuild or discard. Rejected:
converts cache management into governance, contradicts ADR-0136
Determination 11 (acts changing no governance state are operational), and
would make the ADR-0136 governance-bound-transition doctrine unadministrable
by attaching it to derived material.

**AR-3 — Aggregates as archive participants.** Let aggregates carry archive
state or enter the archive tier alongside knowledge. Rejected: archive is a
knowledge participation state with governance-bound transitions (ADR-0136
Determination 9, ADR-0137 Determination 6); attaching it to derived
material would create a governance-facing state on a non-governance
construct and would let cache posture masquerade as lifecycle posture.

**AR-4 — Semantic aggregate identity in the fabric identity space.** Assign
aggregates fabric-scoped semantic identities parallel to relationship
identity. Rejected: fabric-scoped identity is the identity grade of
authoritative artefacts (ADR-0118 Determination 1, ADR-0120 Determination
8.1); aggregates are operational, and fabric identity refinement is DF-A's
unratified territory (AB-05) — assigning semantic identity would
pre-empt DF-A and elevate aggregates toward first-class status.

**AR-5 — Embedded relationship content in aggregates.** Store relationship
records (or participant content) inside aggregates for faster access.
Rejected: violates the reference discipline (ADR-0120 Determination 8.2),
creates dual-authority content that would make aggregate staleness a
correctness hazard, couples aggregate evolution to participant content, and
re-introduces exactly the coupling ADR-0118 Determination 2 prohibits.

**AR-6 — A mandated estate-wide materialisation profile.** Ratify one
default treatment (for example persisted-with-rebuild) that estates may
deviate from only by documented exception. Rejected: ADR-0120
Determination 7.3 deliberately makes the choice operational; a mandated
profile would ratify an operational posture as doctrine and create
amendment pressure for every deployment variation — the doctrine-grade
enumeration of treatments (Determination 5) provides the shared vocabulary
without the mandate.

## Follow-On Considerations

F-1  CAND-0150 (Canonical Lattice Object Schema) — primary successor:
     consumes the canonical aggregate structure (Determination 3) as an
     artefact-class contract alongside the relationship record structure;
     the schema candidate authors field-level contracts without redefining
     aggregate semantics, classification, ownership, lifecycle or integrity.

F-2  DF-A/DF-B/DF-C — consumed read-only (Determination 10): distributed
     aggregate instance semantics (replication, cache placement, multi-
     instance convergence) are open operational concerns until those
     candidates are ratified; no distributed doctrine is created or
     pre-empted here.

F-3  Register reconciliation — F12-OQ2's disposition (Determination 9) and
     the relationship-family completion claim (Determination 10) are
     committed for recording at the next register reconciliation act; the
     closure becomes effective upon ratification, not upon this draft.

F-4  F12-FC3 (large-scale fabric operation) and F12-FC4 (knowledge tier
     optimisation) remain trigger-gated future concerns — scale behaviour
     and tier-migration algorithms for aggregate machinery are not
     discharged by this record.

F-5  Observation of aggregate act records — where estates record rebuild
     and regeneration acts, their observation proceeds only under the
     ratified ADR-0131/ADR-0138 disciplines; this record creates no health
     indicators and claims no observation surface (Determinations 7 and 8).

F-6  CAND-0149 (Governance Framework Implementation Form) — consumed
     read-only; no governance surface is created for aggregates, and the
     governance candidate owes no aggregate mechanics.
