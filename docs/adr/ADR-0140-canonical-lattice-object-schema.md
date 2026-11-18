CAND-0150
Canonical Lattice Object Schema

Status: Ratified
 Date: 2026-11-12
 Category: Knowledge Fabric Architecture — Canonical Lattice Object Schema
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model); ADR-0123 (Understanding Model); ADR-0124 (Governance Stewardship Model); ADR-0125 (Collection Model); ADR-0126 (Discovery Model); ADR-0127 (Discovery Context Model); ADR-0128 (Discovery Ranking Strategy Model); ADR-0129 (Distributed Discovery Model); ADR-0130 (Federated Discovery Exchange Model); ADR-0131 (Discovery Analytics Model); ADR-0132 (Mesh Re-Evaluation and Contradiction Model); ADR-0133 (Visibility Model); ADR-0134 (Federation Trust and Governance Alignment Model); ADR-0135 (Bridge Lattice Pattern); ADR-0136 (Knowledge Lifecycle and Storage Tiering); ADR-0137 (Preservation, Snapshot, Backup and Recovery); ADR-0138 (Operational Governance and Knowledge Health); ADR-0139 (Relationship Storage Representation and Aggregates)
 Blocks: None (CAND-0149 (Governance Framework Implementation Form), DF-A/DF-B/DF-C (CAND-0146/0147/0148 working labels) and the second implementation-feasibility assessment consume this record as schema consumers and none is commissioned herein)
 Source Candidate: .fugue/work/adr-candidates/CAND-0150-canonical-lattice-object-schema.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-12)
 Numbering: Promoted as ADR-0140; CAND-0150 is the working label recorded by ADR-0139 Determination 10's successor contract (see Numbering Note)

Evidence basis (by reference):
  Origin: programme (ECOS-F — ECOS-ecosystem-expansion)
  Source Refs:
    - ECOS-F Architecture Authority Commission Act — Stage 2 Commission, Canonical Lattice Object Schema (ECOS-F Architecture Authority, 2026-11-12) — the authorising commission for this authoring under the Post-ADR-0138 Architecture Completion Phase following Stage 1 (ADR-0139); commissions the first canonical object-contract architecture for Lattice with expected ratification identifier ADR-0140; directs commission questions CQ-01…CQ-11 (canonical schema authority, canonical artefact inventory, contract element model, identity and reference discipline, validation authority, enumeration authority, YAML serialisation strategy, Chord boundary, future representation compatibility, fixture and test contract generation, successor and dependency analysis); authority boundaries AB-01…AB-06 (no redefinition of any ratified semantic model, no databases/protocols/languages/message buses/deployment technologies/identity providers, Meaning ≠ Representation preserved without exception, Schema ≠ Serialisation preserved without exception, no platform/API/storage architecture, no mandated dependency on Chord/Python/Go/JSON/YAML — representations may be evaluated, dependencies may not be mandated); and the anti-pattern set Schema As Semantic Authority, Schema As Governance Authority, YAML As Permanent Commitment, Schema As Storage Model, Schema As API Model, Schema As Runtime Model, Chord Dependency Creation, Implementation Technology Selection, Object Contract Re-definition, Representation Becoming Meaning
    - ECOS-F Architecture Authority Directive — Post-ADR-0138 Architecture Completion Phase (2026-11-12) — directs creation of the Canonical Lattice Object Schema candidate; records the architectural model under evaluation (Canonical Semantic Model → Canonical Object Schema → Current Serialisation Format → Runtime Representation) with the schema expected to become authoritative and serialisation replaceable; requests analysis of YAML as the current canonical interchange and fixture format evaluated as current representation, interchange, test-fixture and import/export format and explicitly not as a permanent architectural commitment; records the preferred Chord exploration direction (Chord → Chord AST → Lattice Provider → Canonical Lattice Schema) with Chord not a required dependency of Lattice
    - Register Reconciliation Act 2026-01 (ECOS-F Architecture Authority) — reconciliation act; serial single-candidate commissioning; the register state this candidate composes against is post-reconciliation
    - `.fugue/work/adr-candidates/CAND-0150-canonical-lattice-object-schema-quality-review.md` (quality review: 46/50 — Pass; DR-01 PASS with one registered exception; 0 Critical findings, 1 Major finding (F-1 Exchange Modes enumeration authority — Determination 6's closed-enumeration entry citing ADR-0130 for a value set ADR-0130's Non-Goals exclude) and 3 Minor findings (F-2 inventory naming precision, F-3 Understanding Event co-citation, F-4 enumeration carriage consistency); commissioned anti-pattern set 10/10 NOT FOUND; recommendation Proceed To Readiness Determination conditional on F-1 remediation)
    - ECOS-F Architecture Authority Remediation Act — CAND-0150 Canonical Lattice Object Schema (ECOS-F Architecture Authority, 2026-11-12) — targeted remediation authorised following the quality review: F-1 mandatory (Exchange Modes removed from the closed-enumeration block; the Authority-mandated open/unratified posture recorded; the repeated misattribution in the ADR-0130 provenance line corrected as strictly necessary), F-3 optional (Understanding Event contract derivation co-cites ADR-0123 with ADR-0122) and F-4 optional (enumeration carriage convention normalising value-carrying and reference-carrying entries); commission scope, architectural direction, options analysis, decision structure and authority boundaries not reopened
    - `.fugue/work/adr-candidates/CAND-0150-canonical-lattice-object-schema-remediation-report.md` (remediation report: F-1, F-3 and F-4 COMPLETE; change summary, evidence summary, boundary verification and F11-OQ2 preservation confirmation recorded — Determinations 1 and 3–5 and 7–11 unchanged, Determination 2 changed only by the authorised F-3 co-citation, Determination 6 changed only by the authorised F-1 and F-4 changes, the provenance register touched only at the ADR-0130 line as strictly necessary; fence parity preserved; the DR-01 exception eliminated)
    - `.fugue/work/adr-candidates/CAND-0150-canonical-lattice-object-schema-readiness-determination.md` (readiness determination: RD-01…RD-10 all READY / ACCEPTABLE / FINDINGS CLOSED; readiness anti-patterns RAP-01…RAP-08 absent or prevented; promotion risk LOW; open items preserved with unchanged ownership; DR-01 exception verified eliminated; recommendation Proceed To Authority Disposition)
    - ECOS-F Architecture Authority Disposition Act — CAND-0150 Canonical Lattice Object Schema (ECOS-F Architecture Authority, 2026-11-12) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0140; authority findings accepted — AF-01 the Canonical Lattice Object Schema is contract architecture, authoritative for object contracts, contract structure, reference structure and validation structure and not for meaning, governance, storage, runtime behaviour or API behaviour, with the semantic corpus remaining authoritative; AF-02 Inventory Closed By Derivation accepted as the governing admission rule (a class receives contract status only where a ratified ADR grants artefact or record status with a derivable structure) and recorded at AD-05 as the canonical contract-admission rule for Lattice artefacts — no artefact acquires contract status through inference, convention, implementation or shared understanding alone; AF-03 the four-layer validation model (schema, semantic, governance, runtime) accepted with no governance, semantic or runtime authority created in the schema layer; AF-04 the corrected enumeration model accepted — closed enumerations require ratified closure authority, open vocabularies require registry resolution, Registry Owns Meaning preserved throughout; AF-05 YAML accepted as the current canonical posture for interchange, fixtures, import and export and not a permanent architectural commitment, with schema survivability across representation changes structurally preserved; AF-06 the Chord → AST → Provider → Canonical Schema reference model accepted with Chord Not Required For Lattice and F4-FC4 and F5-FC8 untouched and unresolved exactly where their owning records leave them; AF-07 successor discipline accepted — CAND-0149, DF-A, DF-B and DF-C established as schema consumers rather than schema authorities, and no successor may redefine canonical contracts without formal amendment; AF-08 the canonical object-contract gap accepted as closed, providing an architectural basis for fixtures, validation suites, schema generation, import, export, migration testing and Chord targets without implementation technology selection; AD-04 records the ratified architectural layering Canonical Semantic Model → Canonical Object Schema → Current Serialisation Posture → Runtime Representation; AD-06 records the Exchange-Mode Boundary — exchange modes remain unratified and outside closed enumeration authority until an owning venue ratifies them, this disposition creates no new venue, no new owner and no interim taxonomy, and F11-OQ2 is preserved unchanged; AD-07 preserves CAND-0144-NQ1, F12-OQ1, F12-OQ4, DA-FC1, F11-OQ2, F12-FC1 through F12-FC6, F6-OQ1, F4-OQ4, F4-FC4 and F5-FC8 unchanged with no ownership transfer and no closure; AD-08 accepts the Canonical Contract Register as a bounded, owned, derived, mechanically produced, post-ratification obligation subordinate to this record; finding dispositions — F-1 REMEDIATED, F-2 ACCEPTED (routed to Canonical Contract Register production), F-3 REMEDIATED, F-4 REMEDIATED
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions, Lattice owns knowledge including Persistence and Archival for knowledge artefacts, Synaptic owns meaning between knowledge and relationship stewardship, Governance determines acceptance; the Fact definition Fact = Assertion + Fact Status with the ratified ladder values Supposed, Accepted, Evidenced, Authorised, Incontrovertible (F1-D5); the schema candidate is subordinate to this root and creates no competing definitional authority)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Determination 3's Assertion responsibility table as the normative field-level source for the Assertion contract: Id, Statement, Fact Status, Canonical Confidence, Perspective Confidence Profiles, Evidence, Provenance (Declared/Inferred/Correlated/Experiential/External), Authority, Behaviour, Perspective Interpretations, Derived From, Supersedes, Contradictions, Metadata; Referenced-By-Engrams excluded from the stored structure as service-mediated)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Determination 2 ratifies the Fact Status ladder semantics with the ladder values ratified at ADR-0115 F1-D5 and the default admission position Supposed; status-assignment governance owned here — the schema carries the field and the closed value set and never adjudicates status)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Determination 1 fabric-scoped relationship identity; Determination 2 polymorphic participants referenced never embedded; Determination 8's lifecycle, acceptance and Relationship Acceptance State doctrine including the normative relationship responsibility-table structure ratification and the lifecycle stages and acceptance transition discipline)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; one canonical entry per meaning; the relationship vocabulary is an open enumeration resolved by registry reference — schema carries the reference, never the meaning)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — Determination 8's storage invariants including references-never-embeddings and participant reference integrity; Determination 9's Representation-Is-Not-Semantics boundary — the foundational meaning ≠ representation doctrine this record's Schema ≠ Serialisation posture composes with; vocabulary reference integrity)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; Perspective and Lens as Registry Artefact classes with registry identity; immutable lens versions with the six-state lens lifecycle and separate evolution tracks (Determination 7); composition modes Additive/Override/Merge/Protected as governance controls; lens governance fields inheritable/composable/restricted/protected; F4-OQ4 Paradigm and F4-FC4 Chord representation deliberately deferred)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Determination 5's Engram structure as the normative Engram contract source: Identity, Version, Perspective Identity, Perspective Contributors, Source Knowledge, Understanding Event, Provenance, Attribution, Trust Metadata and the version-recording obligations; Engram = the ratified output artefact of Understanding Events; reconstructability classes Rebuildable/Partially Rebuildable/Non-Rebuildable and provenance states Full/Partial/Unavailable ratified; Evolved From lineage)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — the Understanding Event as the canonical execution construct and an execution artefact rather than a Registry Artefact; the deterministic definition of understanding with composition ordering; determinism profiles Strict/Deterministic/Stable/Probabilistic/Exploratory ratified as a property of the Understanding Event; exactly one primary Engram output plus candidate outputs; Reasoning Goal schema and registry governance detail routed and unratified — no contract may be authored for it herein)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — the governance stewardship model; governance authority and acceptance discipline; Schema ≠ Governance is an application of the ratified authority boundaries — schema validation grants no governance outcome)
    - `docs/adr/ADR-0125-collection-model.md` (ratified — Determination 6's Collection structure as the normative Collection contract source; Collection = Scope And Purpose)
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; canonical pipeline, monotonic narrowing, fail-closed; the discovery record surfaces discovery consumes and produces)
    - `docs/adr/ADR-0127-discovery-context-model.md` (ratified — discovery context records; the visibility class sets closed with the reserved Mesh class inactive)
    - `docs/adr/ADR-0128-discovery-ranking-strategy-model.md` (ratified — Ranking Position = Ordering Fact; the Ranking Selection record as audit-of-record; the nine read-only ranking input surfaces with the no-tenth-surface rule)
    - `docs/adr/ADR-0129-distributed-discovery-model.md` (ratified — distributed discovery record surfaces; discovery across node boundaries consumed structurally)
    - `docs/adr/ADR-0130-federated-discovery-exchange-model.md` (ratified — the exchange record classes and the exchange discipline records; the ratified exchange model is the source for the exchange record contracts; the five exchange modes are not ratified — they exist only as F:11 shared understanding excluded by ADR-0130 Non-Goals and ADR-0133 Non-Goals, with F11-OQ2 ownership posture preserved and unratified herein)
    - `docs/adr/ADR-0131-discovery-analytics-model.md` (ratified — Analytics Observation Records and Aggregate Observation Records; the source-anchoring rule — every observation resolves to a ratified record surface; DA-FC1 stands)
    - `docs/adr/ADR-0132-mesh-re-evaluation-and-contradiction-model.md` (ratified — re-evaluation trigger and outcome records)
    - `docs/adr/ADR-0133-visibility-model.md` (ratified — visibility evaluated at access over governed determinations; visibility classification as governance metadata carried on knowledge objects — no standalone visibility record class is created herein beyond what ADR-0133 ratifies)
    - `docs/adr/ADR-0134-federation-trust-and-governance-alignment-model.md` (ratified — the Trust Posture Record fields, the trust level taxonomy, Alignment Records with alignment levels 0–3 (F11-OQ1 resolved), the closed five-event Trust Event taxonomy with Event Co-Occurrence Discipline; Trust Posture Records and Alignment Records at contract grade with lineage reconstructability per the ADR-0136 Determination 12 contract)
    - `docs/adr/ADR-0135-bridge-lattice-pattern.md` (ratified — the Bridge Lattice Agreement, per-leg posture records with no bridge-level aggregation, bridge governance records and bridge lifecycle records at contract grade; four ownership postures as a closed set)
    - `docs/adr/ADR-0136-knowledge-lifecycle-and-storage-tiering.md` (ratified — Determination 1's six-state lifecycle Active → Ageing → Decaying → Review → Archive → Rehydrate-or-Delete; Determination 2's five storage tiers Hot/Warm/Cold/Archive/Dark with the Dark Tier holding deletion metadata (reason, authority, timestamp) and not the deleted knowledge; Determination 3's three-grade record classification contract-grade / retained-operational / ephemeral-derived with governance records defaulting to contract grade and no governance record ever ephemeral; Determination 4's governance and authority record persistence; the nine-signal read-only set with the only lifecycle consequence of decay being review candidacy; the recovery-state doctrine — recorded state = authoritative state, the never-recomputes list; the remediated precedence discipline — unclear governance character defaults to contract grade)
    - `docs/adr/ADR-0137-preservation-snapshot-backup-and-recovery.md` (ratified — Determination 3's Snapshot Manifest and six snapshot layers; verification gates with unverified backup ≠ recovery input; recovery outcome records; rehydration records; drift observation records; retention enforcement records with silence retains; Snapshot ≠ Authoritative State)
    - `docs/adr/ADR-0138-operational-governance-and-knowledge-health.md` (ratified — Determination 1's health-record identity: health records are derived material under source-anchoring, indicators derive exclusively from ratified record surfaces; the four operation classes Knowledge/Preservation/Fabric/Destructive with hybrid operations classified by most consequential effect; the five metric families with prohibited uses — metrics are not ranking, visibility, trust, discovery, governance-decision, lifecycle-signal or acceptance inputs; Metric Recomputation ≠ Recovery Recomputation)
    - `docs/adr/ADR-0139-relationship-storage-representation-and-aggregates.md` (ratified — Determination 3's six-responsibility aggregate structure (Aggregate Id, Linked Artefact Id, Outgoing Relationships, Incoming Relationships, Aggregate Metadata, Last Rebuilt) as the artefact-class contract source with metadata operational-only and references never embeddings; Determination 6's integrity model with canonical records always winning; Determination 10's successor contract naming CAND-0150 (Canonical Lattice Object Schema) as primary successor — this record is that successor and consumes the aggregate structure as a contract without redefining aggregate semantics, classification, ownership, lifecycle or integrity)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (register state; the canonical-schema scope recorded as the successor obligation from the relationship family and the Architecture Completion Phase priority set)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (clustering record; family assignments consumed for the artefact inventory derivation)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (dependency graph; the schema candidate positioned as a downstream consumer of the ratified semantic corpus and upstream supplier of CAND-0149, DF-A/DF-B/DF-C and the second feasibility assessment)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (sequencing notes; Architecture Completion Phase ordering)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - ECOS-F Lattice Implementation Feasibility Report (post-ADR-0138, 2026-11-12) — implementation-readiness assessment; concludes BUILDABLE WITH GAPS and identifies the absence of canonical object contracts as the named schema gap creating ambiguity for testing, fixtures, import, export, validation, migration, schema generation, Chord integration and future wire protocols; identifies the canonical schema candidate as the closure vehicle
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2 — §F:2.10 Chord and Knowledge: Chord = Declaration Format and not a storage format, with knowledge assertions representable as first-class Chord artefacts (Finding F:2.9); §F:2.8 declaration, storage and execution as independent concerns — Declared in Chord, Stored in Lattice, Correlated by Synaptic, Exposed through Projections; closure summary — Chord declares knowledge, Lattice stores knowledge, Declaration is not Storage. Unratified corpus, consumed by reference and never ratified or redefined herein)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/perspective-model.md` (F4-FC4 Chord Representation — the representational model for Perspectives and Lenses within Chord remains intentionally unresolved. Unratified corpus, consumed by reference; no closure or re-ownership herein)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/engram-model.md` (F5-FC8 Chord Representation — the representational model for Engrams within Chord remains intentionally undefined. Unratified corpus, consumed by reference; no closure or re-ownership herein)
  Disposition Authority: external — ACCEPTED / RATIFIED / PROMOTED as ADR-0140, recorded 2026-11-12

The listed references constitute the evidence basis.

Numbering Note (authority-recorded): CAND-0150 is the working label
recorded for the Canonical Lattice Object Schema scope by ADR-0139's
Determination 10 successor contract; it is ratified and promoted here as
ADR-0140, the next free corpus identifier. The Stage 2 Commission's
mandatory-input label drift (ADR-0134 described as "Trust Model"; an
"ADR-0135 Knowledge Exchange Model" listed) is recorded in Status and
shall be mapped at the next Register Reconciliation Act, which shall also
record this record's candidate-numbering assignment and the Canonical
Contract Register obligation (Follow-On F-4).

# ADR-0140 — Canonical Lattice Object Schema

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-12 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED;
Promotion Status: AUTHORISED as ADR-0140; Effective Date: 2026-11-12).
Promoted from
`.fugue/work/adr-candidates/CAND-0150-canonical-lattice-object-schema.md`
per the promotion authorisation. The quality review recorded 46/50
(Pass), DR-01 PASS, no Critical findings, one Major finding (F-1
Exchange Modes enumeration authority — Determination 6's
closed-enumeration entry citing ADR-0130 for a value set whose ratifying
ADR's Non-Goals exclude that scope) and three Minor findings. Under the
authority's Remediation Act, F-1 was remediated (the Exchange Modes
entry removed from the closed-enumeration block; the Authority-mandated
open/unratified posture recorded in the Open Enumerations block; the
repeated misattribution in the ADR-0130 provenance line corrected as
strictly necessary), eliminating the DR-01 exception; F-3 (Understanding
Event contract derivation co-cites ADR-0123 with ADR-0122) and F-4
(enumeration carriage convention) were remediated in the same pass; F-2
(inventory naming precision) was accepted and routes to Canonical
Contract Register production. The readiness determination recorded
RD-01…RD-10 all READY/ACCEPTABLE/FINDINGS CLOSED with readiness
anti-patterns absent and promotion risk LOW. By the disposition act's
Exchange-Mode Boundary Record (AD-06), exchange modes remain unratified
and outside closed enumeration authority until an owning venue ratifies
them; F11-OQ2 stands unchanged and no new venue, owner or interim
taxonomy is created.

**Numbering lineage.** CAND-0150 is the working label recorded for this
candidate by ADR-0139's Determination 10 successor contract (which names
CAND-0150, Canonical Lattice Object Schema, as primary successor). The
candidate number is a working label pending the Register Reconciliation
Act the Architecture Completion Phase owes; this record is ratified and
promoted as ADR-0140, the next free corpus identifier, with the register
assignment to be recorded at that Act (see the Numbering Note).

**Commission label note.** The Stage 2 Commission's mandatory-input list
describes ADR-0134 as "Trust Model" and lists an "ADR-0135 Knowledge
Exchange Model". The ratified corpus is authoritative: the trust and
alignment model is ADR-0134 (Federation Trust and Governance Alignment
Model), the exchange model is ADR-0130 (Federated Discovery Exchange Model),
and ADR-0135 is the Bridge Lattice Pattern. This record consumes the
ratified records under their ratified identifiers and titles; the label
drift is recorded here for the next Register Reconciliation Act and has no
architectural effect.

The candidate consumes ADR-0115 through ADR-0139 unchanged; it answers
commission questions CQ-01…CQ-11 within authority boundaries AB-01…AB-06;
it selects no database, storage engine, protocol, programming language,
message bus, deployment technology or identity provider; it mandates no
dependency on Chord, Python, Go, JSON or YAML — YAML is evaluated and
ratified only as the current replaceable serialisation posture (CQ-07,
AB-06); and the corpus doctrines Meaning ≠ Representation (ADR-0120
Determination 9) and Schema ≠ Serialisation are preserved structurally
throughout.

## Context

The ECOS-F corpus ratified through ADR-0139 contains complete, ratified
semantic models for the Lattice domain: knowledge ontology and stewardship
(ADR-0115), assertions (ADR-0116), fact status (ADR-0117), relationships
(ADR-0118, ADR-0119), relationship storage and aggregates (ADR-0120,
ADR-0139), perspectives and lenses (ADR-0121), engrams (ADR-0122),
understanding events (ADR-0123), governance stewardship (ADR-0124),
collections (ADR-0125), discovery (ADR-0126 through ADR-0132), visibility
(ADR-0133), trust and alignment (ADR-0134), bridge exchange (ADR-0135),
lifecycle and tiering (ADR-0136), preservation and recovery (ADR-0137) and
operational governance and health (ADR-0138).

What the corpus has never ratified is a canonical object contract: the
field-level, artefact-class architecture that states what each Lattice
object must carry, how objects reference one another, which value sets are
closed, what structural conformance means, and how the ratified semantics
map to an interchange representation. Responsibility models exist; contract
architecture does not.

The post-ADR-0138 implementation-feasibility assessment concluded that a
standalone single-estate Lattice implementation is BUILDABLE WITH GAPS, and
named the absence of canonical object contracts as a principal gap: without
contracts there is no stable basis for test fixtures, validation suites,
import and export, migration testing, schema generation, Chord integration
targets or future wire protocols. The same assessment confirmed that the
remaining architectural concerns — including this one — can be addressed
without making technology choices.

The authority directive for this phase records the architectural model this
candidate evaluates:

```text
Canonical Semantic Model
        ↓
Canonical Object Schema
        ↓
Current Serialisation Format
        ↓
Runtime Representation
```

with the schema expected to become authoritative, the serialisation
explicitly replaceable, and the principles Meaning ≠ Representation and
Schema ≠ Serialisation preserved as mandatory constraints.

This record establishes that contract architecture. It derives every
contract from ratified semantics; it defines none; it ratifies a YAML-based
current serialisation posture without committing the architecture to YAML;
it fixes the Chord boundary as declaration-into-schema with Chord not
required for Lattice; and it binds the remaining Architecture Completion
Phase candidates as consumers of the schema model rather than authors of
competing contract structures.

## Problem Statement

The corpus ratifies what Lattice objects mean. It does not ratify what
Lattice objects are, contractually:

```text
Which artefact classes receive canonical contracts,
and on what derivation rule?

What elements does a canonical contract contain,
and which layer owns each element?

What identity and reference discipline binds
contracted objects to one another?

What does schema validation authorise,
and what does it never authorise?

Which enumerations are closed, and which are
open references into the registry?

What is the current serialisation posture, and how
is replaceability architecturally guaranteed?

Where does Chord begin and end relative to the schema?

How do fixtures and conformance suites derive from
contracts without acquiring semantic authority?

What obligations do successor candidates inherit?
```

Until these are answered, every implementation improvises its own object
shapes; fixtures test nothing portable; import and export have no defined
target; the feasibility assessment's schema gap remains open; and the
successor candidates (CAND-0149, DF-A/DF-B/DF-C) would each invent local
contract structures that later require reconciliation.

## Decision Drivers

```text
DD-1   The Stage 2 Commission directs a canonical
       object-contract architecture across the ratified
       artefact classes, without technology selection
       (CQ-01…CQ-11, AB-01…AB-06)

DD-2   Meaning ≠ Representation is ratified corpus
       doctrine (ADR-0120 Determination 9); any contract
       architecture must preserve it structurally

DD-3   Registry Owns Meaning (ADR-0119); a schema may
       reference meaning but never define it (ADR-0115
       RegistryHub canonical-definition ownership)

DD-4   Derived-material discipline (ADR-0136
       Determination 3; ADR-0139): contracts for derived
       classes must not promote them to authority

DD-5   The feasibility assessment names canonical object
       contracts as the schema gap blocking fixtures,
       validation, interchange and migration testing

DD-6   Record classification is ratified doctrine
       (ADR-0136 Determination 3): contracts must record
       each class's classification as its owning ADR
       determines it

DD-7   Successor contracts already name this record:
       ADR-0139 Determination 10 binds CAND-0150 to
       consume the aggregate structure; CAND-0149 and
       DF-A/DF-B/DF-C await a schema to consume

DD-8   The authority directive fixes the Chord
       exploration direction (Chord → AST → Provider →
       Canonical Schema) with Chord not required for
       Lattice (F:2.10 consumed: Chord = Declaration
       Format, Declaration is not Storage)
```

## Options Considered

**OC-1 — Schema as semantic authority.** Author the canonical schema first
and let semantic ADRs be reinterpreted through it: the schema becomes the
primary definition of what objects mean. Rejected: inverts the ratified
order of authority — semantics are ratified by ADRs (ADR-0115 through
ADR-0139), and a schema that defines meaning would silently amend every
semantic record, violate AB-01, and make field-level text a rival corpus.
The commissioned anti-pattern Schema As Semantic Authority describes
exactly this failure.

**OC-2 — No schema candidate; defer contracts to implementation.** Leave
object contracts to each implementation to define. Rejected: the feasibility
assessment names this gap as blocking fixtures, validation, interchange and
migration; implementation-defined contracts would diverge per estate, give
CAND-0149 and DF-A/B/C no stable consumption target, and force every future
wire protocol to reconcile N local dialects.

**OC-3 — Schema as platform architecture.** Define the contracts together
with API shapes, storage schemas and runtime models so the schema is
directly executable. Rejected: AB-05 forbids platform, API and storage
architecture in this candidate, and the authority directive explicitly
defers platform-architecture and technology selection to a later phase;
fusing contracts to platforms would make the schema unratifiable now and
obsolete on the first platform change.

**OC-4 — JSON-first permanent format commitment.** Ratify JSON (or any
single format) as the permanent canonical representation to simplify
tooling. Rejected: AB-06 forbids mandating a format dependency, and a
permanent commitment contradicts the authority directive's explicit
requirement that the current serialisation be replaceable with schema
semantics surviving representation change (CQ-09). The commission's own
anti-pattern list includes Representation Becoming Meaning.

**OC-5 — Contract architecture derived from ratified semantics, with a
replaceable current serialisation posture (selected).** The canonical
schema is a contract architecture derived from — and subordinate to — the
ratified semantic corpus: a closed-by-derivation artefact inventory, nine
contract elements allocated across architecture/schema/implementation, a
typed identity and reference discipline, a four-layer validation model,
enumeration authority split between closed ratified sets and open registry
references, YAML ratified as the current serialisation/interchange/fixture
format with explicit replaceability, the Chord boundary fixed as
declaration-into-schema with Chord not required, and fixture and successor
disciplines that keep every downstream artefact non-authoritative.

## Decision

The Canonical Lattice Object Schema is ratified as **contract architecture
derived from ratified semantics — subordinate to every semantic ADR,
authoritative over object shapes and interchange structure, and silent on
meaning**. The model is recorded in eleven determinations.

### Determination 1 — Canonical Schema Authority (CQ-01)

The Canonical Lattice Object Schema is a ratified contract architecture. It
is authoritative over what a Lattice object must structurally carry and how
objects reference one another; it is subordinate to every semantic ADR over
what an object means. The schema composes with ADR-0115's definitional
ownership: RegistryHub owns canonical definitions (ADR-0115; Registry Owns
Meaning, ADR-0119), and the schema records contracts that reference those
definitions — it never defines, extends or re-grades meaning. Where a
contract cites an enumeration, class, state or vocabulary, the owning
semantic ADR or registry entry remains the sole authority; divergence
between a schema transcription and the owning record resolves to the owning
record.

The schema's contract scope is exactly:

```text
Identity            what identifies a contracted object
Field Definitions   which fields the object carries,
                    sourced from ratified responsibility tables
Field Types         the abstract type of each field
Cardinality         how many values each field carries
Optionality         which fields are required, optional
                    or conditionally present
Enumerations        closed value sets and open
                    vocabulary references
Cross References    typed references between objects
Validation Rules    structural conformance rules
Invariants          object-level structural invariants
```

The schema never becomes:

```text
Semantic Authority   the schema defines contracts, never
                     meaning (AB-01, AB-03; ADR-0119)
Governance Authority schema validation grants no governance
                     outcome (AB-01; ADR-0124)
Storage Model        the schema defines no storage
                     technology or physical layout (AB-02, AB-05)
API Model            the schema defines no endpoints,
                     wire protocols or transport (AB-02, AB-05)
Runtime Model        the schema defines no runtime
                     representation or execution model (AB-02, AB-05)
```

### Determination 2 — Canonical Artefact Inventory (CQ-02)

The inventory of contracted artefact classes is **closed by derivation**: a
class receives a canonical contract if and only if a ratified ADR grants it
artefact or record status with a normative structure the contract can
derive from. No class is contracted on the strength of shared-understanding
material, commission text or inference. The inventory is organised in five
contract families:

```text
F-A  Knowledge Objects
     Assertion                  ADR-0116 Determination 3
     Relationship               ADR-0118 Determination 8
     Relationship Aggregate     ADR-0139 Determination 3
     Collection                 ADR-0125 Determination 6
     Perspective                ADR-0121
     Lens                       ADR-0121 Determination 7
     Engram                     ADR-0122 Determination 5
     Understanding Event        ADR-0123 with ADR-0122
                                (combined source lineage: the
                                execution construct from ADR-0123;
                                the Engram structural field from
                                ADR-0122 Determination 5)

F-B  Governance, Trust And Bridge Records
     Governance Records         ADR-0124; ADR-0136 Determination 4
     Trust Posture Record       ADR-0134
     Alignment Record           ADR-0134
     Trust Event Records        ADR-0134
     Bridge Lattice Agreement   ADR-0135
     Bridge Per-Leg Posture
       Records                  ADR-0135
     Bridge Governance And
       Lifecycle Records        ADR-0135

F-C  Lifecycle And Preservation Records
     Lifecycle State Records    ADR-0136 Determinations 1 and 4
     Dark Tier Deletion
       Records                  ADR-0136 Determination 9
     Snapshot Manifest          ADR-0137 Determination 3
     Snapshot Layer Records     ADR-0137 Determination 3
     Verification Gate Records  ADR-0137
     Recovery Outcome Records   ADR-0137
     Rehydration Records        ADR-0137
     Drift Observation Records  ADR-0137
     Retention Enforcement
       Records                  ADR-0137

F-D  Discovery And Exchange Records
     Discovery Result Records   ADR-0126
     Discovery Context Records  ADR-0127
     Ranking Selection Records  ADR-0128
     Distributed Discovery
       Records                  ADR-0129
     Exchange Records           ADR-0130
     Re-Evaluation Trigger And
       Outcome Records          ADR-0132

F-E  Observation Records
     Analytics Observation
       Records                  ADR-0131
     Aggregate Observation
       Records                  ADR-0131
     Health Records             ADR-0138
```

Derivation rules for the inventory:

```text
D2-1  a class is contracted iff its owning ADR grants
      artefact or record status with a normative
      structure; no other source qualifies

D2-2  each contract records the classification its
      owning ADR determines under ADR-0136
      Determination 3 (governance records default
      contract grade; no governance record is ever
      ephemeral; health records are derived material
      per ADR-0138); the schema never re-grades a class

D2-3  visibility classification is contracted as
      governance metadata fields on the knowledge-object
      contracts per ADR-0133 and ADR-0136 Determination 5;
      no standalone visibility record class is created

D2-4  Relationship Aggregates are contracted as a
      derived class: the contract records the aggregate
      structure (ADR-0139 Determination 3) and never
      promotes the aggregate to authority, knowledge,
      truth source, ranking surface, observation source,
      lifecycle state or preservation record

D2-5  the inventory is closed: a new class enters only
      by ratification of an ADR granting it record status
      followed by an amendment to this record or by the
      derivation rule itself (an owning ADR ratified after
      this record grants the class status and the schema
      is amended to contract it)
```

Exclusions recorded explicitly — classes named in the corpus or register
that receive **no** contract here:

```text
Reasoning Goal            its field-level schema and registry
                          governance are routed and unratified
                          (ADR-0123 Status; F6-OQ1 detail);
                          contracting it would author unratified
                          semantics
Understanding Strategy    same routing; no ratified responsibility
                          structure exists to derive from
Chord Artefacts           Chord is a declaration language above
                          the schema boundary (Determination 8);
                          persona, scena, assembly, manifest,
                          facet and projection artefacts are not
                          Lattice objects
Personas And Scenas       above-Lattice consumers of understanding
                          artefacts (F:6 §16, consumed by
                          ADR-0123); not Lattice-owned objects
Distributed-Fabric
  Concepts                node, mesh, membership, placement and
                          fabric-boundary concepts await DF-A/B/C
                          (CAND-0146/0147/0148 working labels);
                          no record status is ratified for them
Platform Artefacts        API objects, deployment artefacts,
                          authentication identities, secrets —
                          deferred to the platform-architecture
                          phase and absent from every ratified ADR
```

### Determination 3 — Contract Element Model (CQ-03)

Every canonical contract consists of nine contract elements: Identity, Field
Definitions, Field Types, Cardinality, Optionality, Enumerations, Cross
References, Validation Rules and Invariants. Ownership of each element is
allocated across three layers, and the allocation is part of this record:

```text
Architecture Layer (this record and the semantic ADRs)
    identity semantics (which identifier grade an
      object's class carries, per its owning ADR)
    reference discipline (Determination 4)
    invariants that bind object classes to ratified
      doctrine
    the validation layering (Determination 5)
    enumeration authority (Determination 6)

Schema Layer (the canonical contracts)
    field definitions derived from ratified
      responsibility tables
    field types expressed in the abstract type
      vocabulary below
    cardinality and optionality
    enumeration references (closed sets cited to their
      owning ADR; open sets cited to their registry)
    typed cross references
    structural validation rules
    object-level structural invariants

Implementation Layer (owned by implementations and the
future platform phase)
    physical encoding and storage mapping
    runtime enforcement mechanics
    performance treatment
    wire representation
```

Field types are expressed in an abstract, semantic-neutral type vocabulary.
The vocabulary carries structure only — it defines no meaning:

```text
Identifier            a class-conformant object identifier
Record Reference      a typed reference to another
                      contracted object
Record Reference Set  a set of typed references
Text                  free or constrained text content
Temporal Instant      a point in time
Temporal Interval     a bounded time range
Magnitude             a bounded scalar measure
Confidence Value      a bounded, ordered confidence
                      measure (semantics owned by the
                      semantic ADRs)
Ladder Position       a value positioned on a ratified
                      ordered ladder
Closed Enum Value     a value of a closed set ratified
                      by an owning ADR (Determination 6)
Vocabulary Reference  a reference into a registry-owned
                      open vocabulary (ADR-0119)
Classification Marker a value of a ratified classification
                      (state, tier, grade, level, mode)
Structured Record     a nested contracted structure
Sequence              an ordered collection of values
Provenance Record     a provenance structure of the class
                      ratified for the owning artefact
Metadata              operational metadata (never semantic;
                      per ADR-0139 Determination 3's
                      metadata discipline)
Boolean               present only where a ratified ADR
                      fixes a binary distinction
```

The type vocabulary is deliberately minimal. Where a ratified responsibility
table names a field whose structure the owning ADR does not fully determine,
the contract records the field at the structure grade the ADR provides and
records the residual as deriving from the owning ADR — never as schema-owned
elaboration.

### Determination 4 — Identity And Reference Discipline (CQ-04)

Contracted objects observe a single identity and reference discipline,
composed from the ratified corpus without amendment:

```text
IR-1  every contracted object carries exactly one
      canonical identifier of the grade its owning ADR
      ratifies (fabric-scoped relationship identity per
      ADR-0118 Determination 1; canonical assertion
      identity per ADR-0116; registry identity per
      ADR-0121; record identity per the owning record ADR)

IR-2  identifier semantics are owned by the semantic
      ADRs; the schema records the identifier's presence,
      type and uniqueness — never its minting, scoping or
      resolution semantics

IR-3  references never embeddings: a contracted object
      refers to another object by typed reference;
      content is never embedded in place of a reference
      (ADR-0118 Determination 2; ADR-0120 Determination 8;
      ADR-0139 Determination 3)

IR-4  every cross reference is typed by the contract of
      its target class; an untyped or wrong-typed
      reference is structurally non-conformant

IR-5  reference integrity is a schema-grade structural
      check: referential existence, type conformance and
      cardinality conformance; reference integrity never
      repairs, reinterprets or re-adjudicates meaning —
      semantic integrity remains owned by the semantic
      services and governance

IR-6  canonical records always win: where a derived
      object's references disagree with canonical record
      state, the canonical record is authoritative and
      the derived object is stale (ADR-0139 Determination 6;
      ADR-0136 recovery-state doctrine)

IR-7  serialisation never mints identity: the
      interchange format carries identifiers; no
      serialisation mechanism assigns, aliases or
      transforms object identity (Determination 7)

IR-8  aggregate and derived-class references observe
      their owning ADRs' disciplines exactly — the
      aggregate's six responsibilities (ADR-0139
      Determination 3) and its rebuildability and
      convergence disciplines are contracted verbatim in
      structure and never extended
```

### Determination 5 — Validation Authority (CQ-05)

Validation is layered, and the layers are authority-separated:

```text
Schema Validation       structural conformance of an object
                        to its canonical contract: required
                        fields, types, cardinality, optionality,
                        closed-enum membership, reference typing,
                        structural invariants. Owned by the
                        canonical schema. Outcome: the object is
                        contract-conformant or contract-defective.

Semantic Validation     whether an object's content is
                        meaningful and correct per the ratified
                        semantic models. Owned by the semantic
                        services and the semantic ADRs. Never
                        performed by schema validation.

Governance Validation   whether an act, acceptance, transition
                        or determination is authorised. Owned by
                        governance (ADR-0124). Never performed by
                        schema validation.

Runtime Validation      operational and environmental checks
                        performed by an implementation. Owned by
                        the implementation layer. Grants no
                        architectural authority.
```

The boundary consequence is explicit:

```text
Schema ≠ Governance

A contract-conformant object is not thereby
governed, accepted, trusted, visible, ranked
or authoritative.

A contract-defective object is not thereby
rejected semantically — it is a record defect,
a structural finding about the record, never a
semantic finding about the knowledge.

Schema validation failure never triggers repair,
re-derivation, re-evaluation or re-classification
of the object's meaning; it marks the record
defective and the defect is remediated by the
record's owning discipline.
```

Schema validation composes with the ratified fail-closed postures
(ADR-0126 discovery pipeline) without extending them: a structurally
defective record is not consumed as a valid input by ratified pipelines,
because the pipeline's input surfaces require valid record surfaces — this
composition adds no new pipeline stage and no new failure semantics.

### Determination 6 — Enumeration Authority (CQ-06)

Enumerations divide by authority. An enumeration is **closed** in the
schema only where a ratified ADR closes the value set; otherwise it is an
**open reference** into registry-owned meaning:

```text
Closed Enumerations (values ratified; schema carries
the set, never the semantics; carriage convention:
value-carrying entries list the ratified set inline,
reference-carrying entries name the owning ADR
determination as the value source — both forms are
canonical, and divergence from the owning record
resolves per the precedence rule below)

Fact Status ladder          Supposed, Accepted, Evidenced,
                            Authorised, Incontrovertible
                            (ADR-0115 F1-D5; ladder semantics
                            ADR-0117 Determination 2; default
                            admission position Supposed;
                            status-assignment governance owned
                            by ADR-0117 — the schema never
                            adjudicates status)

Lifecycle States            Active, Ageing, Decaying, Review,
                            Archive, Rehydrate-or-Delete
                            (ADR-0136 Determination 1)

Storage Tiers               Hot, Warm, Cold, Archive, Dark
                            (ADR-0136 Determination 2)

Record Classification
  Grades                    contract-grade, retained-operational,
                            ephemeral-derived (ADR-0136
                            Determination 3)

Provenance Classes          Declared, Inferred, Correlated,
                            Experiential, External (ADR-0116
                            Determination 3)

Relationship Lifecycle
  Stages And Transitions    as ratified by ADR-0118
                            Determination 8

Lens Composition Modes      Additive, Override, Merge,
                            Protected (ADR-0121)

Lens Governance Fields      inheritable, composable,
                            restricted, protected (ADR-0121)

Lens Lifecycle States       the six-state lens lifecycle
                            (ADR-0121 Determination 7)

Reconstructability
  Classes                   Rebuildable, Partially Rebuildable,
                            Non-Rebuildable (ADR-0122)

Provenance States           Full, Partial, Unavailable
                            (ADR-0122)

Determinism Profiles        Strict, Deterministic, Stable,
                            Probabilistic, Exploratory
                            (ADR-0123)

Trust Levels                the trust level taxonomy
                            (ADR-0134)

Alignment Levels            0–3 (ADR-0134; F11-OQ1 resolved)

Trust Event Taxonomy        the closed five-event taxonomy
                            (ADR-0134)

Bridge Ownership Postures   the four closed postures
                            (ADR-0135)

Operation Classes           Knowledge, Preservation, Fabric,
                            Destructive (ADR-0138)

Visibility Classes          the ADR-0127 class sets, closed
                            with the reserved Mesh class
                            inactive (ADR-0127; ADR-0136
                            Determination 5)

Understanding Review
  Outcomes                  Remain Active, Increase Confidence,
                            Decrease Confidence, Archive, Delete
                            (ADR-0136 Determination 4)

Open Enumerations (meaning registry-owned; schema
carries a reference, never a value list)

Relationship Vocabulary     ADR-0119 Registry Owns Meaning;
                            one canonical entry per meaning;
                            execution consumes, never extends
Lens Vocabulary And
  Preferences               registry-resolved (ADR-0119,
                            ADR-0121)
Collection Purposes         per ADR-0125 scope-and-purpose
                            doctrine at the structure grade
                            ratified there
Exchange Modes              not a ratified closed enumeration;
                            any exchange-mode values remain
                            open and unratified (the value set
                            exists only as F:11 shared
                            understanding, consumed by
                            reference; ADR-0130 Non-Goals and
                            ADR-0133 Non-Goals exclude that
                            scope and ADR-0134 owns only the
                            trust-evaluation side); no canonical
                            enumeration authority exists until
                            ratified by the appropriate owning
                            venue — the schema carries no
                            exchange-mode value set and no
                            exchange-mode reference is
                            registry-resolved; F11-OQ2 ownership
                            posture preserved — no owner, venue
                            or interim taxonomy is created herein
Any future vocabulary       open unless and until a ratified
                            ADR closes it
```

The precedence rule is absolute:

```text
Registry Owns Meaning

Where any transcription of a closed enumeration in
a schema artefact, fixture or interchange document
diverges from the owning ADR or registry entry, the
owning record is authoritative; the transcription
is defective and is corrected; the divergence never
amends the meaning.
```

### Determination 7 — Serialisation Strategy: The YAML Posture (CQ-07)

YAML is ratified as the **current** canonical serialisation format for
Lattice interchange, fixtures and import/export — and as nothing more. The
ratification is of a posture, not a dependency:

```text
Y-1  YAML is the current canonical serialisation,
     interchange, test-fixture and import/export
     format, adopted because it is human-legible,
     diff-stable and expressively sufficient for every
     contracted structure; it is explicitly replaceable
     under Determination 9

Y-2  Schema ≠ Serialisation: no YAML mechanism is ever
     load-bearing for contract structure or meaning; the
     canonical schema survives verbatim under any
     replacement format

Y-3  the deterministic mapping profile prohibits YAML
     constructs that create semantics: anchors and
     aliases, merge keys, custom tags, multiple
     documents representing one object, and any
     mechanism that expresses identity, inheritance,
     override or reference in serialisation terms are
     prohibited; a reference in a document is a
     contracted Record Reference value, never a YAML
     mechanism

Y-4  documents are UTF-8; field names are the contract
     field names verbatim; representation is canonical
     (deterministic key order and scalar forms) for
     diff-stability and fixture comparability

Y-5  an unknown field, a malformed value or a cardinality
     violation is structural non-conformance under
     Determination 5; it is never silently dropped,
     coerced or reinterpreted

Y-6  documents carry no executable or
     implementation-resolved content; a document is data
     conforming to contracts, nothing else

Y-7  import and export are format transformations over
     contracted structures: importing a document
     validates it under Determination 5 and admits its
     content per the owning disciplines; exporting
     produces a canonical document per this profile;
     neither act creates, amends or re-evaluates meaning
     or governance state
```

The evaluation roles the commission required are covered exactly: current
representation (Y-1), interchange format (Y-1, Y-7), test-fixture format
(Determination 10), import/export format (Y-7). YAML is not ratified as a
storage format, a wire protocol, an API encoding or a permanent commitment;
storage and wire representations are implementation-layer concerns
(Determination 3) and remain deferred.

### Determination 8 — The Chord Boundary (CQ-08)

The architectural relationship between Chord, the canonical schema and the
Lattice runtime is fixed as a declaration boundary. The authority
directive's preferred direction is ratified as the reference model:

```text
Chord
  ↓
Chord AST
  ↓
Lattice Provider
  ↓
Canonical Lattice Schema
```

The boundary composes with the shared understanding consumed by reference
(F:2.10, F:2.9, F:2 closure — Chord = Declaration Format and not a storage
format; knowledge assertions representable as first-class Chord artefacts;
Chord declares knowledge, Lattice stores knowledge, Declaration is not
Storage) without ratifying any Chord syntax, artefact set or grammar:

```text
C-1  Chord is a declaration language above the schema
     boundary; the canonical schema is the semantic
     boundary Chord declarations reach through a Lattice
     Provider

C-2  Chord is not required for Lattice: every contracted
     object is creatable, validatable, serialisable and
     exchangeable without any Chord involvement; no
     contract, field or enumeration may require a Chord
     construct

C-3  the provider direction is one-way at the contract
     level: declarations resolve into contracted
     objects; contracted objects never require
     declaration provenance; a Lattice estate without
     Chord is architecturally complete

C-4  Chord syntax, grammar and artefact representability
     remain unratified and unowned here: the
     representational models for Perspectives and Lenses
     in Chord (F4-FC4) and for Engrams in Chord (F5-FC8)
     remain intentionally unresolved exactly where their
     sources leave them; this record neither closes nor
     re-owns them

C-5  a future Chord Knowledge Representation candidate
     (the register's optional CAND-0116) would consume
     the canonical schema as its target contract; it
     owns declaration representation, and this record
     owns object contracts — no overlap is created
```

### Determination 9 — Future Representation Compatibility (CQ-09)

The schema survives representation change by construction. The
compatibility rules are ratified:

```text
M-1  the canonical contracts are format-neutral: every
     contract element (Determination 3) is expressible
     in any candidate replacement format without
     semantic change

M-2  re-serialisation is never re-semantification:
     converting an object between ratified formats
     changes representation only — no field may gain or
     lose meaning, no enumeration may gain or lose
     values, no identity may transform, no reference may
     re-target, in any format transition

M-3  replacement formats map 1:1: a replacement format
     is adoptable only if every contracted structure
     maps losslessly; a format that cannot express a
     contract element without semantic extension is not
     adoptable as the canonical serialisation

M-4  no format introduces semantics: anchors, aliases,
     inheritance, reference-by-position, implicit
     typing or any representation-level construct that
     would carry contract or semantic load is
     prohibited in every format, current and future

M-5  adopting a replacement format is an authority act
     that amends this record's serialisation posture
     (Determination 7) — the contracts themselves are
     untouched; YAML's replacement does not and cannot
     require the re-authoring of any contract, and the
     reverse holds
```

Migration compatibility is thereby guaranteed for the commission's named
classes — JSON, binary formats, protocol formats, future serialisation
formats and future wire protocols — as consumers of contracted structures:
all of them are implementable over the schema, none of them is ratified
here, and none of them is required.

### Determination 10 — Fixtures And Test Contract Generation (CQ-10)

Canonical schemas generate test and reference material under a
non-authority discipline:

```text
T-1  conformant example objects, reference artefacts,
     fixture corpora, validation suites, conformance
     test sets and migration test fixtures are
     generable from the canonical contracts; fixture
     generation is a mechanical derivation from
     contracts, never a source of contracts

T-2  fixtures carry no semantic authority: a fixture
     proves structural conformance only; a fixture that
     passes validation is not thereby true, accepted,
     governed, trusted, visible or ranked, and fixture
     content never amends, extends or exemplifies
     meaning beyond what its owning ADR ratifies

T-3  fixtures are derived test material with no record
     status under ADR-0136 Determination 3: they are
     not estate records, enter no lifecycle, receive no
     tier and claim no preservation

T-4  conformance suites test the structural layer
     (Determination 5) and only that layer: schema
     conformance, reference typing, closed-enum
     membership, cardinality and invariants; no
     conformance suite may test or assert semantic or
     governance outcomes

T-5  migration testing derives from Determination 9:
     round-trip fixtures exercise the 1:1 mapping rule,
     verifying that re-serialisation preserves
     contracted structure and value sets exactly

T-6  fixtures serialise under the current format profile
     (Determination 7) and migrate with the posture;
     fixture corpora are replaceable without
     architectural effect
```

### Determination 11 — Successors, Dependencies And The Contract Register (CQ-11)

The schema creates dependencies downstream and inherits none upstream
beyond the ratified corpus it derives from. Successor disposition:

```text
S-1  CAND-0149 (Governance Framework Implementation
     Form) is a consumer: policy objects, authority
     execution records and governance mechanics
     ratified there become contracted record classes by
     the derivation rule (Determination 2) and must be
     authored as contract consumers, not as competing
     contract structures; CAND-0149 may not redefine
     any contract established here

S-2  DF-A, DF-B and DF-C (CAND-0146/0147/0148 working
     labels) are consumers: node, mesh membership,
     placement and fabric-boundary record classes they
     ratify become contracted classes by the derivation
     rule; the distributed-fabric candidates define
     semantics, this record defines the contracts those
     semantics will occupy

S-3  the second implementation-feasibility assessment
     directed by the Architecture Completion Phase is a
     consumer: it assesses schema readiness against
     these contracts rather than against improvised
     object shapes

S-4  no successor may redefine a contract established
     here without an explicit amendment to this record
     or to the owning semantic ADR; a successor
     requiring a contract change records the requirement
     and routes it to amendment, never forks the
     contract locally

S-5  this record creates no new open questions; every
     open item in the corpus (CAND-0144-NQ1, F12-OQ1,
     F12-OQ4, DA-FC1, F11-OQ2, F12-FC1…FC6, F6-OQ1
     detail, F4-OQ4, F4-FC4, F5-FC8) stands exactly
     where its owning record leaves it
```

**Post-ratification obligation — the Canonical Contract Register.** The
determinations above establish the contract architecture; the field-level
contracts themselves are produced after ratification as a named
obligation: the Canonical Contract Register, containing one contract per
inventory class (Determination 2), with fields derived mechanically from
the ratified responsibility tables, typed per Determination 3, referenced
per Determination 4, enumerated per Determination 6 and serialised per
Determination 7. The Register is a derived artefact of this record — it
has no authority beyond the contracts, and a divergence between Register
and record resolves to the record. Its production is recorded as
Follow-On F-4.

### Anti-Pattern Verification

The commission's ten anti-patterns were explicitly tested during authoring;
each is verified absent:

```text
AP-1  Schema As Semantic Authority            PASS — the
      schema derives from and is subordinate to the
      semantic ADRs (Determination 1); the derivation
      rule (Determination 2) admits no class and no
      field the corpus does not ratify

AP-2  Schema As Governance Authority          PASS — schema
      validation grants no governance outcome
      (Determination 5; Schema ≠ Governance explicit)

AP-3  YAML As Permanent Commitment            PASS — YAML is
      ratified as the current replaceable posture with
      the migration rules of Determination 9; Y-1 and M-5
      make replaceability structural

AP-4  Schema As Storage Model                 PASS — storage
      mapping is implementation-layer (Determination 3);
      no storage technology or physical layout appears
      anywhere in the model

AP-5  Schema As API Model                     PASS — no
      endpoints, transports or wire protocols are
      defined; wire representation is implementation-layer

AP-6  Schema As Runtime Model                 PASS — runtime
      representation and enforcement mechanics are
      implementation-layer (Determination 3)

AP-7  Chord Dependency Creation               PASS — C-2 fixes
      Chord as not required; C-3 makes a Chord-less estate
      architecturally complete; the direction is
      declaration-into-schema only

AP-8  Implementation Technology Selection     PASS — no
      language, database, protocol, bus, deployment
      technology or identity provider is selected,
      evaluated for adoption or required (AB-02, AB-06)

AP-9  Object Contract Re-definition           PASS — every
      contract source is a ratified responsibility table
      consumed verbatim at structure grade; ADR-0139's
      aggregate structure, ADR-0116's assertion table,
      ADR-0122's engram structure, ADR-0125's collection
      structure and ADR-0118's relationship structure are
      elaborated, never amended

AP-10 Representation Becoming Meaning        PASS — Y-3 and
      M-4 prohibit semantic load in any representation;
      Registry Owns Meaning precedence (Determination 6)
      resolves every transcription divergence to the
      owning record
```

## Non-Goals

```text
Semantic models               ADR-0115 through ADR-0139 own
                              every meaning; this record defines
                              contracts, never semantics (AB-01)

Governance mechanics          ADR-0124 and CAND-0149 — policy
                              representation, authority execution
                              and RBAC concerns are CAND-0149
                              scope; this record only reserves the
                              contract consumption path (S-1)

Distributed fabric            DF-A/DF-B/DF-C (CAND-0146/0147/0148
                              working labels) own node, membership
                              and placement architecture; no
                              fabric concept is contracted here

Storage and platform
  architecture                databases, storage engines, APIs,
                              wire protocols, messaging, identity
                              providers, deployment — deferred to
                              the platform-architecture phase
                              (AB-02, AB-05)

Chord representation          Chord syntax, grammar and artefact
                              representability (F4-FC4, F5-FC8,
                              optional CAND-0116) — unowned here;
                              the boundary only is fixed (C-1…C-5)

Enumeration meaning           Registry Owns Meaning (ADR-0119);
                              closed sets are carried by
                              reference to their owning ADRs,
                              never re-defined

Field-level semantics
  beyond ratified tables      where an owning ADR does not
                              determine a field's structure, the
                              contract records the structure
                              grade the ADR provides and no more;
                              the schema never elaborates
                              unratified semantics

Validation of meaning         semantic, governance and runtime
                              validation layers are owned
                              elsewhere (Determination 5);
                              schema validation is structural
                              only
```

## Consequences

### Benefits

```text
B-1  the feasibility assessment's named schema gap is
     closed at the architecture level: canonical object
     contracts now exist for every ratified artefact
     class, giving fixtures, validation suites, import/
     export, migration testing and schema generation a
     ratified basis

B-2  CAND-0149, DF-A/B/C and the second feasibility
     assessment consume contracts instead of inventing
     local object shapes — the reconciliation debt the
     feasibility assessment projected is avoided

B-3  interchange becomes well-defined: the YAML posture
     gives import/export and fixtures a deterministic,
     human-legible current format without committing the
     architecture to it

B-4  the Chord integration target is architecturally
     stable: declarations resolve into contracted
     objects through the provider direction, and a
     Chord-less estate loses nothing

B-5  meaning survives every representation change: the
     migration rules make schema-semantics independence
     structural rather than aspirational

B-6  the derivation rule keeps the schema honest: every
     contract cites a ratified source, so schema drift
     from the corpus is detectable by inspection
```

### Costs

```text
C-1  maintenance coupling: every semantic ADR amendment
     that touches a responsibility table ripples into the
     contract register; the derivation rule makes this
     mechanical but not free

C-2  the Canonical Contract Register is a new artefact
     requiring production and upkeep after ratification
     (Follow-On F-4); until it exists, the contract
     architecture is authoritative but not yet
     field-level operational

C-3  the YAML profile imposes authoring discipline
     (canonical key order, prohibited constructs) that
     tooling must enforce

C-4  the closed inventory requires an amendment path for
     every future artefact class, adding a step between
     a new record ADR and its contractual use

C-5  the abstract type vocabulary defers precision: the
     contracts are exact about structure but abstract
     about types until the Register fixes per-field types,
     leaving a residual interpretive step to
     implementations
```

### Trade-offs

```text
T-1  a closed-by-derivation inventory trades
     extensibility for integrity: no unratified class
     can be contracted (deliberate — it is the same
     discipline that keeps the corpus authoritative),
     at the cost of a formal amendment for each new class

T-2  ratifying YAML now trades format neutrality of
     practice for interchange determinism: the
     architecture stays neutral (Determination 9), but
     the estate's working practice becomes YAML-shaped
     until a successor posture is adopted

T-3  the four-layer validation model trades validation
     convenience for authority separation: structural
     defects are detectable mechanically, but semantic
     and governance validation remain elsewhere — a
     conformant object can still be semantically wrong
     or ungoverned, by design
```

## Risks

```text
R-1  Schema–corpus drift: as semantic ADRs are amended,
     the contracts could silently diverge.
     Mitigation: the derivation rule (D2-1) makes every
     contract's source citable, and Register review
     against owning records detects divergence;
     S-4 routes required changes to amendment, never
     local forking.

R-2  YAML semantics leakage: despite Y-3, practical
     authoring could reach for anchors, aliases or tags
     for convenience. Mitigation: the profile is
     normative; structural validation rejects
     prohibited constructs; conformance suites include
     negative fixtures for Y-3 violations.

R-3  Register staleness: the Canonical Contract
     Register could lag corpus amendments, becoming a
     false authority. Mitigation: the Register is
     declared a derived artefact with no authority
     beyond the record (Determination 11); divergence
     resolves to the record.

R-4  Enumeration transcription drift: copied value sets
     could diverge from owning records. Mitigation: the
     Registry Owns Meaning precedence rule (Determination 6)
     is absolute — divergence resolves to the owning
     record and is corrected as a defect.

R-5  Schema mistaken for meaning validation: consumers
     could treat contract conformance as correctness.
     Mitigation: Determination 5's layer separation and
     the explicit negation (conformant ≠ governed,
     accepted, trusted, visible, ranked, authoritative)
     are normative, and T-4 confines conformance suites
     to the structural layer.

R-6  Successor boundary erosion: CAND-0149 or DF-A/B/C
     could absorb contract authority. Mitigation: S-1/S-2
     fix both as consumers; S-4 requires amendment for
     any contract change.
```

## Alternatives Rejected

```text
AR-1  JSON as the permanent canonical format   Rejected:
      a permanent format commitment violates AB-06 and
      the replaceability requirement (CQ-09); JSON
      remains an adoptable future format under
      Determination 9, adoptable by amendment, never
      presumed

AR-2  Deferring serialisation entirely to
      implementation   Rejected: without a ratified
      current format, fixtures and interchange have no
      defined target, and each implementation invents a
      dialect — the exact fragmentation the feasibility
      assessment identified; the YAML posture removes
      the ambiguity while preserving replaceability

AR-3  Chord as the canonical representation   Rejected:
      Chord is a declaration format (F:2.10, consumed by
      reference), not a schema or storage format; making
      Chord canonical would mandate a declaration
      dependency on every estate (C-2 forbids) and
      collapse the declaration/storage boundary the
      corpus preserves

AR-4  Schema-owned enumeration registries   Rejected:
      value lists owned by the schema would rival
      Registry Owns Meaning (ADR-0119) and duplicate
      meaning in a second authority; closed sets are
      carried by reference to owning ADRs, open sets by
      registry reference

AR-5  Schema validation as a governance gate   Rejected:
      making structural conformance a governance act
      would create a governance authority in the schema
      (Determination 5 forbids; ADR-0124 owns authority);
      conformance is a record property, never an
      authorisation

AR-6  Contracts bound to storage or API shapes
      (executable schema)   Rejected: executable contract
      formats fuse the schema to a technology (AB-02,
      AB-05), forcing re-ratification on every platform
      change and violating the layer allocation of
      Determination 3
```

## Follow-On Considerations

F-1  CAND-0149 (Governance Framework Implementation
     Form) — primary downstream consumer: authors policy
     objects, authority execution records and governance
     mechanics as contract consumers per S-1; the
     governance deferred concerns it closes must compose
     with Determination 5's authority separation

F-2  DF-A/DF-B/DF-C (CAND-0146/0147/0148 working
     labels) — downstream consumers: node, membership,
     placement and fabric-boundary records they ratify
     become contracted classes by the derivation rule
     per S-2

F-3  Register Reconciliation Act items owed:
     ratification of the CAND-0150 working label and its
     promotion as ADR-0140; recording of the commission
     title drift noted in Status (ADR-0134 trust model,
     ADR-0130 exchange model); recording of the
     candidate-numbering assignment for this candidate

F-4  Canonical Contract Register — post-ratification
     obligation (Determination 11): one contract per
     inventory class, derived mechanically from ratified
     responsibility tables, typed per Determination 3,
     referenced per Determination 4, enumerated per
     Determination 6, serialised per Determination 7;
     a derived artefact with no authority beyond this
     record

F-5  Second implementation-feasibility assessment —
     consumer per S-3: assesses standalone, distributed,
     governance, schema and platform-architecture
     readiness against these contracts before any
     implementation programme is commissioned

F-6  Chord representational concerns — F4-FC4
     (Perspectives and Lenses in Chord) and F5-FC8
     (Engrams in Chord) remain open exactly where their
     sources leave them (C-4); the optional CAND-0116
     (Chord Knowledge Representation) remains optional
     and would consume the schema as target contract per
     C-5; no venue change is made by this record

F-7  Standing open items — CAND-0144-NQ1, F12-OQ1,
     F12-OQ4, DA-FC1, F11-OQ2 and F12-FC1…FC6 stand
     unchanged (S-5); this record creates no new open
     question and dispositions none

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 D-6/D-7/D-9 (Controlled ADR Reconciliation Pass), executing ACA-08 conditions AC-08-3 and AC-08-4 (conflicts ADR-C15 / ADR-C14 as applicable). Addendum-only: the body of this ADR above is preserved unaltered as historical record.*

### ACA-09 D-6 Enhancement — Canonical Schema Extension To Evolution, Maturity And Dissonance Artefact Families (ADR-C15)

**Authority and conflict.** ACA-08 conflict ADR-C15 (Medium) recorded that
the Evolution, Maturity and Dissonance artefact families established by
IA-09 lacked canonical schema representation, and gap G-2 recorded that no
ratified record-status grant existed for their record classes. ECOS-F
ACA-09 D-6 determines that the canonical schema representation of the
seven classes is governed through this record (ADR-0140, Canonical Lattice
Object Schema) and authorises this record to perform the enhancement
activity identified by ACA-08 ADR-C15, extending the canonical schema
inventory accordingly. This annotation records that extension under
Determination 2's own amendment machinery. It changes no ratified
behaviour, makes no ownership change and introduces no architectural
concept beyond the grants it cites.

**Record-status grants — the ACA-08 gap G-2 closure.** ECOS-F ACA-09
grants canonical record-class status to exactly seven record classes:

```text
D-3  Evolution State, Evolution Evidence, Evolution
     Candidate — with the consequence that these
     artefacts are authorised to participate in
     Persistence, Governance, Addressability,
     Replication, Placement, Hydration and Discovery,
     subject to existing architectural constraints

D-4  Maturity Evidence, Maturity Candidate —
     ownership remaining IA-08 (Engram Lifecycle &
     Maturity) as determined by ACA-07 D-2

D-5  Dissonance Evidence, Dissonance Candidate —
     ownership remaining IA-08 (Engram Lifecycle &
     Maturity) as determined by ACA-07 D-2
```

This determination is the record-status grant that ACA-08 gap G-2
required. The grants are the ratified authority the derivation rule
(D2-1) demands; no class is contracted here on the strength of
shared-understanding material, IA-09 corpus text or inference alone.

**Inventory extension via D2-5.** D2-5 provides that "a new class enters
only by ratification of an ADR granting it record status followed by an
amendment to this record or by the derivation rule itself". The
ratification of ECOS-F ACA-09 D-3/D-4/D-5 is the record-status grant and
this addendum is the amendment; D-6's direct authorisation of this record
to extend the canonical schema inventory carries the authority the
amendment path demands. Determination 2's body sentence recording "five
contract families" is preserved verbatim as historical record; the
extension is recorded here as the D2-5 amendment the body itself
anticipates. Determination 2's inventory is extended by a sixth contract
family, following this ADR's own family-letter convention (F-A through
F-E) without inventing a new naming pattern:

```text
F-F  Evolution, Maturity And Dissonance Records
     Evolution State           ECOS-F ACA-09 D-3 (record-
                               status grant); ownership
                               lineage IA-07 per Foundations
                               C-R4; structure IA-09 §2.4,
                               §13
     Evolution Evidence        ECOS-F ACA-09 D-3 (record-
                               status grant); ownership
                               lineage IA-07 per Foundations
                               C-R4; structure IA-09 §2.4
     Evolution Candidate       ECOS-F ACA-09 D-3 (record-
                               status grant); ownership
                               lineage IA-07 per Foundations
                               C-R4; structure IA-09 §2.4
     Maturity Evidence         ECOS-F ACA-09 D-4 (record-
                               status grant); ownership
                               IA-08 per ACA-07 D-2 and
                               Foundations C-R4
     Maturity Candidate        ECOS-F ACA-09 D-4 (record-
                               status grant); ownership
                               IA-08 per ACA-07 D-2 and
                               Foundations C-R4
     Dissonance Evidence       ECOS-F ACA-09 D-5 (record-
                               status grant); ownership
                               IA-08 per ACA-07 D-2 and
                               Foundations C-R4
     Dissonance Candidate      ECOS-F ACA-09 D-5 (record-
                               status grant); ownership
                               IA-08 per ACA-07 D-2 and
                               Foundations C-R4
```

**Application of the existing derivation rules to the F-F family.** The
derivation rules are not rewritten; their application to F-F is
recorded:

```text
D2-1  applies: each F-F class is contracted iff its
      granting determination (ACA-09 D-3/D-4/D-5)
      grants record status with a normative structure
      the contract can derive from; the structure
      sources are the grant determinations and the
      owning records (IA-09 §2.4/§13 for the Evolution
      family; IA-08 and Foundations C-R4 for the
      Maturity and Dissonance classes); no other
      source qualifies

D2-2  applies: each F-F contract records the
      classification its granting determination and
      owning records determine — the schema never
      re-grades a class; where a grant leaves an
      ADR-0136 Determination 3 grade unstated, the
      contract records the structure grade the grant
      provides and the residual grade derivation is
      owed to Canonical Contract Register production
      (F-4), never elaborated here

D2-3  applies unchanged: no standalone visibility
      record class arises from the F-F extension;
      visibility classification remains governance
      metadata per ADR-0133 and ADR-0136 Determination 5

D2-5  executes this extension by its own procedure —
      grant ratification followed by amendment. Flag:
      D2-5's text reads "ratification of an ADR
      granting it record status"; the granting
      instrument here is the ECOS-F ACA-09 authority
      determination acting under D-6's explicit
      authorisation of this record. This annotation
      applies D2-5 on that basis and records the
      instrument-form question to authority rather
      than resolving it by redefining D2-5
```

**IR-3 confirmation.** Determination 4's IR-3 (references never
embeddings) applies in full to the new evidence records: an Evolution
State, Maturity Evidence or Dissonance Evidence record refers to its
stimulus, observations, engrams and referenced artefacts by typed
reference; content is never embedded in place of a reference (IR-3's
cited corpus authorities — ADR-0118 Determination 2, ADR-0120
Determination 8, ADR-0139 Determination 3 — stand unchanged). IR-1
through IR-8 apply to the F-F classes by the same mechanism as every
other contracted class.

**Canonical Contract Register follow-on (F-4) — tracking note only.** The
derived F-F-class lattice contracts for the seven classes enter the
Canonical Contract Register follow-on (F-4, Determination 11) by the same
mechanical derivation as every inventory class. Per ACA-08 condition
AC-08-5, that follow-on remains TRACKED for Tranche A. This annotation
records the tracking note only: no contract-register text is authored
here, and the Register remains a derived artefact with no authority
beyond this record.

**Authorities consumed by reference.** ECOS-F ACA-09 D-3, D-4, D-5 and
D-6 (the record-status grants, the ownership determinations, and the
authorisation to extend this inventory re ACA-08 ADR-C15 and gap G-2);
IA-09 §2.4 (Evolution Artefacts — the seven classes), §2.5 (First-Class
Artefact Principle), §13 (Evolution Artefacts In The Mesh, including
§13.3 global addressability and §13.4 stewardship in the same manner as
other Mesh Artefacts), N3 (Mesh Artefact Requirement — participation in
Placement, Hydration, Replication, Stewardship and Re-Evaluation
according to policy) and N4 (Evolution Artefact Requirement — global
addressability and Fabric-wide evolution workflow participation);
Foundations Addendum C C-R3 (Knowledge Evolution canonical flow), C-R4
(Maturity and Dissonance ownership — IA-08 owns Maturity and Dissonance
per ACA-07 D-2; IA-07 owns the Evolution classes) and C-R5 (Mesh
Authority, Stewardship and Re-Evaluation incorporation).

**Flagged note (naming precision, recorded not resolved).** IA-09 §2.4
and §13.2 render the candidate classes in the plural ("Evolution
Candidates", "Maturity Candidates", "Dissonance Candidates") while the
granting determinations ACA-09 D-3/D-4/D-5 grant the singular forms
("Evolution Candidate", "Maturity Candidate", "Dissonance Candidate").
This annotation contracts the singular forms exactly as granted and
records the plural-rendering divergence as a naming-precision item for
Canonical Contract Register production (F-4); it resolves nothing here
and no IA-09 text is amended.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-09 D-6/D-7/D-9; Review basis
ACA-08 execution record (ADR-C14/ADR-C15, G-2, O3); Mutation type:
addendum only, zero body-text changes.
