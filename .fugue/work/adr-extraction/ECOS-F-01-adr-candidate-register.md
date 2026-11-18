# Output 1 — ECOS-F ADR Candidate Register

Complete register of architectural decisions that have already been made in the ECOS-F Shared Understanding series, grouped by concern area. Candidate numbers are pre-allocated from CAND-0115 (ADR-0114 is the highest ratified corpus ADR) and follow the recommended authoring order (Output 4). Un-numbered entries at the end are deferred/future candidates to be numbered at draft time.

Entry format: Title / Source / Decision Summary / Architectural Scope / Confidence / Implementation Impact / Dependencies.

---

## Register Reconciliation Act 2026-11 — Architecture Completion Phase Reconciliation

Executed 2026-11-13 under the ECOS-F Architecture Authority Register
Reconciliation Act (Architecture Completion Phase Reconciliation).
Administrative only: registers aligned to the already-ratified corpus
under RP-01…RP-04 — ADRs are authoritative, registers follow, no ADR
content is amended. Full work-package results (WP-01…WP-10):
`ECOS-F-06-register-reconciliation-2026-11.md`.

### Corpus Promotions Recorded (WP-01)

| Corpus record | Title | Promoted | Working label / lineage |
|---|---|---|---|
| ADR-0142 | Distributed Fabric Foundations | 2026-11-12 (Stage 4) | DF-A; formerly registered as CAND-0134 (that number now identifies the ratified ADR-0129 Distributed Discovery Model; no content transfer) |
| ADR-0143 | Node And Mesh Membership Model | 2026-11-13 (Stage 5) | DF-B; formerly registered as CAND-0135 (that number now identifies the ratified ADR-0130 Federated Discovery Exchange Model; no content transfer) |
| ADR-0144 | Placement Policy Framework | 2026-11-13 (Stage 6) | DF-C; formerly registered as CAND-0136 (that number now identifies the Discovery-family CAND-0136 Discovery Analytics Model, uncommissioned; no content transfer) |

All three records are ACTIVE in the ratified corpus. The DF-A, DF-B and
DF-C entries below retain their historical concern summaries; their
Status lines record the promotion outcomes.

### Corpus Promotions Recorded — Stages 1–3 (RRA-01)

Recorded 2026-11-18 under ECOS-F RRA-01 (Register Reconciliation &
Ownership Recording Authority Act), discharging the promotion-recording
obligations of ADR-0139 F-3, ADR-0140 F-3 and ADR-0141 F-6 / AD-08:

| Corpus record | Title | Promoted | Working label / lineage |
|---|---|---|---|
| ADR-0139 | Relationship Storage Representation and Aggregates | 2026-11-12 (Stage 1) | CAND-0121; candidate number remains a valid register identifier for this ratified record |
| ADR-0140 | Canonical Lattice Object Schema | 2026-11-12 (Stage 2) | CAND-0150; working label allocated per ADR-0139 Determination 10 successor contract, which names CAND-0150 as primary successor |
| ADR-0141 | Governance Framework Implementation Form | 2026-11-12 (Stage 3) | CAND-0149; formerly the un-numbered optional-register row "Governance Framework Implementation Form" (now updated below) |

All three records are ACTIVE in the ratified corpus.

### Concern Resolution Recorded — F12-OQ2 (RRA-01, per ADR-0139 disposition)

- F12-OQ2 (relationship aggregate materialisation status) — RESOLVED
  and CLOSED by ADR-0139 Determination 9 (Relationship Aggregates are
  operational optimisations realised as materialised views over
  canonical relationship records; Relationship Aggregates are not
  first-class artefacts), with lineage to ADR-0120 (relationship
  storage representation) and ADR-0139. The "Open decision areas" line
  below is updated accordingly.

### Relationship Family Completion Recorded (RRA-01, per ADR-0139 disposition)

- Relationship Family = COMPLETE, consisting of ADR-0118 (Fact Status
  and Behaviour Profiles), ADR-0119 (Relationship Model), ADR-0120
  (Layered Relationship Vocabulary) and ADR-0139 (Relationship Storage
  Representation and Aggregates). No remaining routed concern exists
  within the relationship family.

### Administrative Recordings Discharged (RRA-01)

- ADR-0139 F-1 (successor-contract numbering labels) — ADMINISTRATIVE:
  recorded. ADR-0139 Determination 10 names CAND-0150 Canonical Lattice
  Object Schema as primary successor (promoted as ADR-0140, above); the
  numbering labels are recorded as ratified by the disposition.
- ADR-0140 F-3 (commission title drift) — recorded. The Stage 2
  Commission's mandatory-input list labelled ADR-0134 as "Trust Model"
  and listed "ADR-0135 Knowledge Exchange Model"; the ratified corpus
  is authoritative: ADR-0134 = Federation Trust and Governance Alignment
  Model, ADR-0130 = Federated Discovery Exchange Model, ADR-0135 =
  Bridge Lattice Pattern. ADR-0140 consumes the ratified records under
  their ratified identifiers and titles. No architectural effect.
- ADR-0140 F-3 (candidate-numbering assignment) — recorded: CAND-0150
  allocated per ADR-0139 Determination 10; promoted as ADR-0140.
- ADR-0141 F-6 / AD-08 (F7-family dispositions) — recorded: F7-OQ2,
  F7-OQ3, F7-OQ4, F7-OQ5, the F7-OQ8 remainder and F7-FC7 RESOLVED by
  ADR-0141 (GOV-programme handoff discharged at implementation-form
  grade); F7-OQ1 precedence remainder, F7-FC2 and F7-FC3 intentionally
  incomplete with ownership preserved. F3-FC1 disposition recorded per
  ADR-0141's determination chain.
- ADR-0141 F-6 (GOV Formal Models future-concern row partial closure) —
  recorded: the "GOV Formal Models" row in the Future-Concern table
  below is partially closed by ADR-0141 (policy, RBAC, workflow and
  audit-profile representation resolved at implementation-form grade);
  governance providers and deployment form remain open in that row.
- ADR-0141 F-6 (GF-3 challenge reason enumeration) — recorded as an
  awaiting-ratification item within the governance-form estate.
- ADR-0141 AD-08 (CAND-0136 routing-label collision) — recorded: the
  identifier CAND-0136 identifies the Discovery-family CAND-0136
  Discovery Analytics Model (uncommissioned); the former Group DF
  working label CAND-0136 was promoted as ADR-0144 Placement Policy
  Framework with no content transfer, as recorded in the 2026-11-13
  reconciliation (WP-03).
- ADR-0141 AD-08 (R-1 recording) — recorded: CAND-0149 finding R-1
  ACCEPTED as wording-precision only; correction applied during
  promotion; no remediation required.
- ADR-0142 F-1/F-2 items owed — confirmed DISCHARGED by the 2026-11-13
  reconciliation (WP-01, WP-04, WP-05, WP-07; FF-A/FF-B contract
  register entries per WP-06/WP-08). No further action owed.

### Authority Closures Recorded (RRA-01, per ACA-10 execution record)

- ADR-C11 (reference-resolution degradation doctrine) — CLOSED.
- AR-02 — CLOSED.
- AC-08-2 — DISCHARGED.
Established by ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02
Authority Determination, 2026-11-18): Discovery fails closed; Visibility
fails closed; Governance fails closed; Resolution and Retrieval may
degrade per policy with mandatory degradation identifiability (ACA-10
D-1…D-7). Annotations applied addendum-only to ADR-0126, ADR-0133,
ADR-0129, PSU-006 and PSU-007. ACA-09 readiness condition RC-1 is
DISCHARGED by ACA-10. The ACA-09 Outstanding Items Register row for
ADR-C11/AR-02 is closed; the authoritative record is
`ECOS-F-ACA-10-resolution-failure-doctrine-ar-02-execution-record.md`.

### Ownership Recording (RRA-01 D-2, per ACA-11 O6 recommendations)

Recorded ownership positions — the ECOS-F Architecture Authority is
recorded as owner; no concern is resolved, closed or re-venued by this
recording:

| Concern | Subject | Ownership position | Class / priority |
|---|---|---|---|
| F12-OQ1 | Perspective-specific confidence | Authority-Owned (ECOS-F Architecture Authority) | Future Concern, Medium |
| F12-OQ4 | Governance profile templates | Authority-Owned (ECOS-F Architecture Authority) | Future Concern, Medium |
| CAND-0144-NQ1 | Drift-comparison standards | Authority-Owned (ECOS-F Architecture Authority) | Future Concern, Low |
| F10-OQ8 | Distributed governance integration | Authority-Owned (ECOS-F Architecture Authority); requires its own authority act | Future Concern |
| F12-FC1 / F12-FC2 | Autonomous lifecycle; vitality standards | Trigger-Gated | Future Concern |
| Design Note A (external concepts) | Argumentation relationship vocabulary | Authority-Owned (dormant until exercised; synaptic A.3 admission path) | Future Concern, Low |
| Design Note B (external concepts) | Assertion qualifier extension | Authority-Owned (dormant until exercised; Assertion Metadata amendment path) | Future Concern, Low–Medium |

DA-FC1 ownership is confirmed unchanged (Authority-Owned via the
CAND-0136 F-4 amendment path). No other ownership is altered.

### Concern Resolutions Recorded (WP-04, WP-05, WP-07)

- F10-OQ2 (mesh discovery mechanism) — RESOLVED by ADR-0143 D-4
  (routed by ADR-0142 D-9).
- F10-OQ7 (mesh sleep semantics) — RESOLVED by ADR-0143 D-5
  (routed by ADR-0142 D-9).
- ADR-0142 MN-3 (mesh-admission trigger) — DISCHARGED by ADR-0143 D-3
  (mesh admission ratified there).
- F10-OQ3 (re-evaluation placement) — RESOLVED by ADR-0144 D-4
  (routed by ADR-0142 D-9).
- F10-OQ4 (knowledge locality optimisation) — RESOLVED by ADR-0144 D-5
  (routed by ADR-0142 D-9).
- F10-OQ5 (policy framework representation) — RESOLVED by ADR-0144 D-6
  (routed by ADR-0142 D-9).
- F10-OQ6 (understanding locality) — RESOLVED by ADR-0144 D-7
  (routed by ADR-0142 D-9).
- F9-FC10 (cross-node traversal budgeting) — RESOLVED by ADR-0144 D-8
  (route per ADR-0129 D-10, confirmed by ADR-0142 D-9).

No other concern status is altered by this reconciliation.

### Contract Register (WP-06, WP-08)

The Canonical Contract Register (ADR-0140 Follow-On F-4 derived
artefact) is initiated at `canonical-contract-register.md` with the
class-level entries FF-A, FF-B and FF-C; field-level contract
production remains the outstanding Follow-On F-4 obligation. No FF-D
exists. ADR-0140 remains the sole contract authority.

---

## Group FN — Fabric Foundations

### CAND-0115 — Knowledge Ontology and Stewardship Foundations
- **Source:** `knowledge-ontology.md` (F:1 all; Decisions F1-D1–D5 accepted), `service-nomenclature-and-stewardship-model.md` (N:1–3), `knowledge-foundations.md` §2.1
- **Decision Summary:** Establishes the canonical ontology progression — Content → Information → Perspective → Lens Chain → Understanding → Engram; Assertions + Relationships = Knowledge Fabric. Understanding is a process, not an artefact (F1-D1); the Engram is its output (F1-D2); the Assertion is the atomic knowledge unit (F1-D3); Facts are Assertions with Fact Status (F1-D5); Evidence is itself Knowledge. Knowledge is not dependent upon Relationships — a single Assertion is valid Knowledge, and the Knowledge Fabric is the enriched whole (F:1.1); Knowledge is distinct from Memory (persistence does not redefine Engrams as Memory, F:1 §14). Lattice is a Knowledge Fabric — not a graph database, knowledge base or knowledge store — providing many Knowledge Collections behind one logical Knowledge Surface. Seven stewardship services with firm responsibility boundaries: Lattice (knowledge), Synaptic (relationships), Pathfinder (discovery), Synthesis (understanding), Iceberg (preservation), RegistryHub (registry), Governance Framework (governance). Service names fix responsibility, not deployment/implementation/scaling (N:3).
- **Architectural Scope:** Entire ecosystem; root vocabulary for every later ADR.
- **Confidence:** Settled (accepted decision register; authoritative naming convention).
- **Implementation Impact:** Canonical terminology and service decomposition; forbids graph-database/storage-partition framing of Lattice; establishes stewardship boundaries as the seam map for all subsequent ADRs.
- **Dependencies:** None (root ADR).

### CAND-0116 — Declaration, Storage and Execution Independence (Chord as Declaration Language)
- **Source:** `knowledge-foundations.md` §2.9–2.10 (F:2.8, F:2.9); `perspective-model.md` F4-OQ5/F4-FC4; `engram-model.md` F5-FC8
- **Decision Summary:** Declaration ≠ Storage ≠ Execution are independent concerns (declared in Chord, stored in Lattice, correlated by Synaptic, exposed through Projections). Chord is positioned as the canonical ecosystem *declaration* language (not storage format); Knowledge Assertions should be representable as first-class Chord artefacts. Syntax is exploratory; representability is the finding. Whether Perspectives, Lenses and Engrams become Chord constructs is explicitly deferred.
- **Architectural Scope:** Chord; Lattice; all declaration surfaces.
- **Confidence:** Settled for the independence principle (F:2.8/2.9); Chord-as-canonical-declaration-language is a potential long-term direction, not settled (F:2.10); Chord representation of specific artefact classes Open/Future-Concern.
- **Implementation Impact:** Declaration surfaces must not constrain internal storage choices; a future Chord knowledge-representation ADR is anticipated but not committed.
- **Dependencies:** CAND-0115; CAND-0128 (Collections for registry discovery of declared artefacts).

---

## Group KN — Knowledge

### CAND-0117 — Knowledge Assertion Model
- **Source:** `knowledge-foundations.md` §2.4–2.5, §2.6, §2.11–2.13, Addendum B; `knowledge-ontology.md` §8–9, §13; `distributed-fabric-model.md` §F:10.4
- **Decision Summary:** The Knowledge Assertion is the smallest authoritative unit stored in Lattice: a single subject-verb-object concern. Structure: Id, Statement, Fact Status, Canonical Confidence plus Perspective Confidence Profiles, Evidence, Provenance, Authority, Behaviour, Perspective Interpretations, Derived From, Supersedes, Contradictions, Metadata. Assertions exist once; perspectives interpret rather than duplicate them (one Assertion / many interpretations — prevents fact drift, divergence, update inconsistency, lifecycle fragmentation). When an Assertion changes, its Perspective Interpretations may be invalidated and recomputed (F:2.6). Assertions are self-contained and globally authoritative mesh objects: they do not embed Relationships, Engrams or Collections — linkage is service-mediated. Assertions may reference Content, Collections, External Systems and other Assertions (cross-collection and cross-mesh composition). Evidence is itself Knowledge (an assertion may serve as evidence for another). Assertions are the first identified canonical output representation of Lattice — not the only one.
- **Architectural Scope:** Lattice (primary); Synaptic, Synthesis, Governance Framework as consumers.
- **Confidence:** Settled (core model, canonicality, self-containment); data model Provisional ("Addendum B"); Fact Status governance Open (F1-OQ3: who assigns status, can it change, per-collection status values).
- **Implementation Impact:** Primary Lattice data model; assertion store with evidence/provenance/authority/behaviour fields; interpretation linkage out-of-band; promotion of derived assertions required by CAND-0130.
- **Dependencies:** CAND-0115; CAND-0119 (Relationship Model) for reference/linkage semantics; CAND-0122 (Perspectives) for interpretation layer; CAND-0126 (Governance) for authority.

### CAND-0118 — Fact Status and Knowledge Behaviour Profiles
- **Source:** `knowledge-ontology.md` §9, F1-OQ3; `knowledge-foundations.md` §2.3, §2.5 (Behaviour)
- **Decision Summary:** Facthood is not binary: Fact = Assertion + Fact Status (Supposed / Accepted / Evidenced / Authorised / Incontrovertible), governed by confidence, authority, evidence and governance. Knowledge behaviour (Deterministic / Governed / Experiential / Adaptive) defines mutability, authority, evidence requirements, reconstruction and lifecycle; behaviour is distinct from ownership, and multiple collections may share a behaviour profile.
- **Architectural Scope:** Lattice (lifecycle/authority mechanics); Governance Framework.
- **Confidence:** Settled (definitions); status-assignment governance Open (F1-OQ3).
- **Implementation Impact:** Status and behaviour fields on assertions and relationships; behaviour profile drives lifecycle machinery; status governance model must be resolved during authoring.
- **Dependencies:** CAND-0115, CAND-0117, CAND-0126 (Governance).

---

## Group RE — Relationships

### CAND-0119 — Relationship Model (Synaptic)
- **Source:** `synaptic-model.md` (F:3 all; Decisions F3-D1–D10), `knowledge-foundations.md` §2.7–2.8, `knowledge-ontology.md` §10, `engram-model.md` F:5.8, `distributed-fabric-model.md` §F:10.7
- **Decision Summary:** Lattice owns facts; Synaptic owns meaning between facts (F3-D1/D2 accepted). Synaptic is a fabric-wide Relationship Stewardship and Understanding Correlation Engine — explicitly not a graph database or knowledge store (the engine-identity formulation carries a Provisional Position marker in F:3 §3; the accepted decisions are F3-D1/D2). Relationships are first-class fabric artefacts with assertion-grade metadata (Addendum B Working Model: Id, Type, Participants, Fact Status, Confidence, Strength, Evidence, Provenance, Authority, Behaviour, Lifecycle, Classification, Perspective Context, Derived From, Contradictions, Metadata). Participants are polymorphic: Assertion↔Assertion, Assertion↔Engram, Engram↔Engram (F3-D6), with Engrams as first-class participants rather than mere containers (F:3.12), and openness to Relationships-as-participants and future fabric structures. Engram-level (and future fabric-structure-level) relationship abstraction is motivated by relationship-proliferation reduction, explainability, perspective-specific reasoning and explicit divergence modelling (F:1.8/F:1.10). Relationships have an independent lifecycle (strengthen, weaken, decay, contradict, merge, split, supersede, archive) that never mutates Assertions (F3-D4). Relationship confidence/evidence are Synaptic-managed state, not Knowledge (F3-D5); Strength and Confidence are intentionally separate. Discovery and Classification are separate responsibilities (F3-D9); content ingestion produces both Knowledge and Relationship Assertions (F3-D3); relationship provenance spans content/understanding/synaptic derivation and user/human/AI classification. Perspectives contribute vocabulary, relationship preference, weighting and classification context without owning relationships (F3-D8). The relationship fabric is traversable independently of original content (F3-D7); fabric-wide correlation across Collections, Domains and Mesh Nodes is the preferred direction (F3-D10, provisionally accepted). Synaptic evolves confidence; Lattice stores resulting knowledge (Derived Knowledge promotion principle). Contradiction is distinct from uncertainty; Synaptic models contradiction without necessarily resolving it.
- **Architectural Scope:** Synaptic (primary); Lattice, Synthesis, Pathfinder, Governance Framework.
- **Confidence:** Settled for the stewardship split, lifecycle, state, participants, traversal and classification (accepted register); data model Provisional (Working Model / Not Final); fabric-wide correlation Provisionally Accepted; Open areas: relationship governance/ratification (A.1), candidate→accepted policy (A.2), vocabulary governance (A.3), contradiction mechanics (A.4), correlation governance/visibility (A.5), persistence strategy (A.6 — bounded by the F:12 Tier-1 final position that Relationships must persist; per-relationship strategy remains open), provenance representation (A.7), reasoning-over-relationships promotion (A.9).
- **Implementation Impact:** Primary Synaptic data model and engine responsibilities; polymorphic participant typing; candidate-state pipeline with human escalation; promotion path Synaptic→Lattice; contradiction as first-class relationship state.
- **Dependencies:** CAND-0115, CAND-0117 (Assertions), CAND-0122 (Perspectives), CAND-0123 (Engrams), CAND-0126 (Governance for acceptance).

### CAND-0120 — Layered Relationship Vocabulary
- **Source:** `synaptic-model.md` §9; `distributed-fabric-model.md` §F:10.7 (contradiction vocabulary)
- **Decision Summary:** Relationship vocabulary is layered: Core built-in types (supports, contradicts, contains, references, governs, depends_on, supersedes, related_to); Extended domain-specific terms supplied by Collections, Perspectives, Governance or Plugins; Emergent AI-discovered types that enter as candidates requiring classification and acceptance. A candidate epistemic set exists for re-evaluation contexts (Contradicts, Challenges, Supports, Corroborates, Supersedes, Refines, Derived From). Collections additionally need a relationship vocabulary (contains / related_to / depends_on / extends — unresolved, F8-OQ4).
- **Architectural Scope:** Synaptic vocabulary registry; Collection, Perspective, Governance, Plugin suppliers.
- **Confidence:** Settled layering model; vocabulary governance Open (A.3); collection vocabulary Open (F8-OQ4).
- **Implementation Impact:** Three-tier vocabulary registry with a candidate-acceptance path; naming authority rules to be resolved during authoring.
- **Dependencies:** CAND-0119, CAND-0122, CAND-0126.

### CAND-0121 — Relationship Storage Representation and Aggregates
- **Status:** PROMOTED — ratified as ADR-0139 Relationship Storage Representation and Aggregates (ECOS-F Architecture Authority Disposition, 2026-11-12; Stage 1 of the Architecture Completion Phase). F12-OQ2 RESOLVED and CLOSED by ADR-0139 Determination 9; Relationship Family COMPLETE (ADR-0118, 0119, 0120, 0139). Recorded at RRA-01, 2026-11-18. Record: `docs/adr/ADR-0139-relationship-storage-representation-and-aggregates.md`.
- **Source:** `synaptic-model.md` Addendum B (Relationship Aggregates; F:3.13, F:3.14; F3-OQ10), `operational-model.md` §10 (F:12.9), `knowledge-ontology.md` §10 (Relationship Stewardship)
- **Decision Summary:** Relationship stewardship and storage representation are independent concerns (F:3.14). Relationship Aggregates (e.g. ASSERT-01-REL holding relationship participation per artefact) are operational optimisation structures that improve lookup, traversal, recovery and scale without altering the conceptual model; Relationships remain first-class artefacts. Aggregate materialisation strategy (persisted / rebuilt / cached / snapshotted) was explicitly deferred to ADR extraction (F3-OQ10).
- **Architectural Scope:** Synaptic operational layer; storage/persistence.
- **Confidence:** Settled principle (aggregates are operational, not conceptual); materialisation strategy Open (F3-OQ10, F12-OQ2).
- **Implementation Impact:** Optional per-artefact participation indexes; aggregate maintenance on relationship creation; the materialisation decision is reserved for this ADR.
- **Dependencies:** CAND-0119; CAND-0143/0144 (Operations) for persistence treatment.

---

## Group UN — Understanding

### CAND-0122 — Perspective and Lens Registry Model
- **Source:** `perspective-model.md` (F:4 all; OQ2 and OQ5 Closed), `understanding-model.md` §5–6, §16
- **Decision Summary:** Perspective and Lens are distinct: Perspective defines *why* understanding occurs (intent, viewpoint, significance context); Lens defines *how* (behaviour: goals, filters, vocabulary, relationship preferences, fact/confidence thresholds); Engram represents *what* was understood (tripartite distinction settled by F:4.5). Lenses are governed Registry Artefacts — persisted, versioned, governed, composable, discoverable, shared — but never Knowledge Artefacts and never participate in the Knowledge Fabric (F4-OQ5 closed). A Perspective Definition assembles one or more Lens Definitions into an ordered Lens Chain; the relationship is many-to-many (F:4.19). Lens execution may be AI provider, deterministic logic, or both (F:4.3). Lens composition order is part of the deterministic definition of Understanding (F:4.4); Compound Lenses are ordered execution pipelines, not inheritance (F:4.6), with composition participation modes (Additive/Override/Merge/Protected) as governance concerns. Lens conflict is an interpretation concern, never a knowledge concern — the Knowledge Preservation Principle: lenses may prioritise, weight, suppress or hide but must not remove Knowledge (F:4.10), with candidate conflict-resolution modes (Override/Merge/Preserve/Abort/Escalate/Least Privilege). Both Lenses and Perspectives carry governed, versioned lifecycles (Draft → Review → Approved → Active → Superseded → Archived); Lens change = behavioural change, so versions are immutable and historical versions are retained for replay and audit (F:4.15, F:4.20); Lens and Perspective changes are versioned and governed as separate artefact classes.
- **Architectural Scope:** RegistryHub (stewardship); Synthesis (consumption); Governance Framework (governance rules).
- **Confidence:** Settled for the tripartite distinction, registry-artefact status (closed OQs) and versioning principle; Lens execution (F:4.1–4.3) is Provisionally Accepted and some lifecycle findings are Candidate Findings (F:4 is In Progress) — treated as settled-at-interview, not formally ratified; execution flows Settled (F4-OQ2 closed); data models Provisional (candidate structures); Perspective inheritance Open (F4-OQ6/FC2); Perspective conflict resolution deferred to Governance (F4-FC3).
- **Implementation Impact:** Two new Registry artefact classes with candidate schemas; ordered chain execution with intermediate state; immutable versioning with dependency tracking to consuming engrams.
- **Dependencies:** CAND-0115, CAND-0126 (Governance), RegistryHub artefact model (per ECOS-E/Chorais registry precedent).

### CAND-0123 — Engram Model
- **Source:** `engram-model.md` (F:5 all), `perspective-model.md` §F:4.13, `understanding-model.md` §10, `knowledge-ontology.md` F:1.9
- **Decision Summary:** An Engram is a persistent understanding trace recording the outcome of an Understanding Event over Assertions, Relationships and optionally existing Engrams — an understanding artefact, not knowledge, never an independent source of truth (Knowledge remains authoritative in Lattice; engrams hold references, not copies, and must not introduce untraceable assertions). An Engram shall belong to exactly one Perspective (F:4.18) while Perspective Contributors provide provenance rather than ownership; a Perspective Identity of "none" is valid (composite-perspective identity unresolved, F5-OQ1). Engrams are governable artefacts independent of their source Assertions (accepted assertions + experimental engram is valid), with mandatory attribution and trust metadata independent of source-assertion trust. Candidate preservation modes: Mutable, Immutable, Historical, Snapshot, Materialised, Transient, Reconstructable; candidate lifecycle: Draft → Active → Materialised → Stale → Reconstructed → Archived; decay/dormancy (Active/Inactive/Dormant/Archived) without loss of identity or deletion. Engram evolution is an Understanding Event, not a structural merge — composition of engrams A+B creates a new trace; multi-input understanding yields a single resulting engram, not permutations (F:5.7); partitioning preserves identity via parent/umbrella references; lineage uses "Evolved From" (explicitly replacing "Merged From"). Knowledge challenges and understanding challenges are separate: assertion change marks affected engrams Stale/Review Required rather than cascading rebuilds (reconstitution strategy open, F5-OQ3). Multiple Engrams may coexist over the same Assertions with divergent or conflicting interpretations — Engram Conflict is distinct from Assertion Conflict, and divergence is expected rather than an error condition (F:1.9). Engrams support three consumption modes — Opaque Consumption, Partial Unpacking, Full Unpacking — as a consumption-level choice (F:4.8/F:4.11). Engrams are discoverable first-class fabric artefacts and may serve as retrieval optimisation — understanding-first retrieval, Understanding Cache, Knowledge Rollup, Prefetched Understanding Set.
- **Architectural Scope:** Synthesis (generation/refresh), Lattice (persistence/authority), Iceberg (preservation), Pathfinder (discovery/ranking), Governance Framework.
- **Confidence:** Settled principles (definition, referential integrity, governance independence, single-perspective boundary, evolution-as-understanding-event, challenge separation); lifecycle/preservation modes and data model Provisional; Open: composite perspective identity (F5-OQ1), lens provenance persistence (F5-OQ2), reconstitution strategy (F5-OQ3), evolution governance (F5-OQ4), materialisation policy (F5-OQ5).
- **Implementation Impact:** Engram persistence schema; single-perspective ownership field with contributor provenance; preservation-mode attribute driving versioning/history; stale/review state machinery; discovery indexing.
- **Dependencies:** CAND-0117 (Assertions), CAND-0119 (Relationships), CAND-0122 (Perspectives/Lenses), CAND-0124 (Understanding Model, as producer), CAND-0126 (Governance), CAND-0144 (Preservation for snapshots).

### CAND-0124 — Understanding Model (Process, Goals, Strategies, Providers, Promotion, Replay)
- **Source:** `understanding-model.md` (F:6 all), `perspective-model.md` §F:4.11, §F:4.14
- **Decision Summary:** Understanding is a governable reasoning process — not knowledge, not an artefact — consuming Knowledge, Meaning and Context and producing Interpretation, Significance, Explanation, Prioritisation and Synthesis. It never creates authoritative facts. Inputs may include Assertions, Relationship Assertions, Relationships, Engrams and External Context simultaneously; External Context need not be converted into Assertions (F:6.3–6.4). Every Understanding Event requires an explicit Reasoning Goal (Explain, Summarise, Prioritise, Compare, Validate, Challenge, Correlate, Assess Risk) — different goals produce different outcomes from identical inputs. Goal = What; Strategy = How: Understanding Strategies (Reasoning Style, Determinism Profile, Confidence/Conflict/Escalation/Replay Behaviour) are a second new Registry artefact class; both inherit the standard Registry model. Understanding Providers are responsible for prompt construction and goal/strategy/perspective application and are distinct from AI Providers ("Understanding determines what reasoning should occur; AI performs the reasoning") — execution capabilities, not Registry Artefacts. The primary output is Engrams; additional Assertion/Relationship/Metadata/Classification *Candidates* may be produced — Understanding does not directly mutate Lattice or Synaptic; owning subsystems decide promotion ("Understanding may propose; owning systems decide"). Understanding is governable — for Consistency, Replayability, Auditability, Safety and Trust (F:6 §11) — and requires one or more Perspectives (F:6 §5): policy may bound allowed perspectives, lens chains, providers, goals, strategies, confidence thresholds and authority requirements. Determinism is a property of the Understanding Event, not the Engram (candidate profiles: Strict/Deterministic/Stable/Probabilistic/Exploratory). Replay reconstructs an event from recorded metadata; replay is an Understanding concern; lineage should be preserved where practical and partial lineage is valid. Understanding supports multiple execution flows — Direct, Serial, Parallel, Federated, Engram Rehydration, Hybrid (F4-OQ2 closed) — as an accumulation process rather than a single transformation. Human participation (review, validation, declaration, override, curation) is complementary and attributable. Understanding operates at the Lattice layer; Personas and Scenas consume its artefacts from above.
- **Architectural Scope:** Synthesis (primary); Lattice, Synaptic, RegistryHub, Governance Framework, AI provider layer.
- **Confidence:** Settled principles (process boundary, goal requirement, provider distinction, candidate promotion, governance bounds, event determinism, human attribution, flow types); Reasoning Goal and Understanding Strategy data models Open (F6-OQ1/OQ2); determinism taxonomy Open (F6-OQ3); replay governance Open (F6-OQ4); provider framework Future (F6-FC2).
- **Implementation Impact:** Synthesis execution pipeline with pluggable flows; candidate/proposal interface to Lattice and Synaptic instead of direct writes; two new registry artefact classes; replay metadata capture; governance gates on the execution path.
- **Dependencies:** CAND-0122 (Perspectives/Lenses), CAND-0123 (Engrams as output/input), CAND-0126 (Governance), RegistryHub artefact model.

---

## Group GO — Governance

### CAND-0126 — Governance Stewardship Model
- **Source:** `governance-model.md` (F:7 all; inline decision F:7-D1)
- **Decision Summary:** Governance owns Trust — authority, trustworthiness, visibility and acceptance — as a cross-cutting capability across Knowledge Artefacts (Assertions, Relationships), Understanding Artefacts (Engrams), Registry Artefacts (Perspectives, Lenses, Reasoning Goals, Understanding Strategies) and Candidate Artefacts, operating through one common framework with per-artefact-type rules. Governance determines *what may occur*; services determine *how*. Key separations: authority is role-based while attribution is identity-based (Knowledge Curator, Reviewer, Approver, Collection Owner, Governance Officer, Administrator); delegation is a role permission, not a separate mechanism; ownership ("responsible for"), stewardship (maintenance responsibility) and visibility ("permitted to see") are independent concerns. Engines determine **admissibility** (structural validity — Lattice validates Assertions, Synaptic Relationships, Understanding validates its outputs); Governance determines **acceptance** (should this be accepted, promoted, trusted, visible). Candidates flow: Candidate → Admissibility → Governance Review → Accepted, with outcomes Accepted / Rejected / Restricted / Escalated / Pending Review. Challenge initiates a governance review, never automatic invalidation; challenge thresholds scale with confidence, evidence volume, authority and acceptance status. Governance provenance and auditability tiers (No / Basic / Governed / Regulated Audit) are policy-driven, as is governance automation (automatic acceptance, automatic/conditional promotion, mandatory human review). Collections may shape governance behaviour within the common framework; Perspectives may inform governance expectations without changing the framework. Governance must operate consistently across the distributed mesh regardless of artefact location ("One Logical Surface, Many Physical Locations"). Tentative architectural decision F:7-D1: the Governance Framework is a shared ecosystem capability consumed by both Chorais and Lattice (implementation form — shared library / shared service / independent capability — explicitly unresolved, F7-FC2).
- **Architectural Scope:** Governance Framework (primary); all artefact-producing services; Chorais.
- **Confidence:** Settled for scope, separations, admissibility/acceptance, promotion flow, challenge principle, policy-driven provenance/automation, mesh consistency; F:7-D1 Provisional ("Tentatively Accepted"); formal models F7-OQ1–OQ5 (policy representation, governance registry artefacts, RBAC, challenge workflow, automation conditions, audit models) are explicitly deferred to the GOV programme; F7-OQ6 (collection governance variation), F7-OQ7 (perspective-informed governance) and F7-OQ8 (governance provenance profiles) are Open, with resolution venue to be determined (GOV programme or within governance/collection/perspective ADR authoring).
- **Implementation Impact:** Governance as a distinct cross-cutting capability — never content/lifecycle ownership inside a stewardship service; separate engine-validation and governance-acceptance stages; proposal/review/outcome states for all candidate artefact types; policy-driven audit and automation configuration.
- **Dependencies:** CAND-0115; consumed by CAND-0117/0119/0123/0124/0128/0130; formal models handled by the future GOV-programme ADR set (see Un-numbered — Future).

---

## Group CO — Collections

### CAND-0128 — Collection Model
- **Source:** `collection-model.md` (F:8 all; Decisions F8-D1–D10 all accepted)
- **Decision Summary:** Collections are first-class artefacts representing scoped, purpose-driven bodies of knowledge — organisation, navigation, discovery, governance context and visibility boundaries over the Fabric; explicitly not databases, storage partitions or physical containers (F8-D1/D2). Collections hold references, never authoritative copies: one Assertion / Many Collections / No Duplication (F8-D3/D5); membership is many-to-many and non-mutating (F8-D4), and membership references are authoritative *for membership* while the Fabric remains authoritative *for knowledge*. Collections possess independent identity (immutable System Id + queryable Name), may exist empty, and must exist before attribution (F:8.4). Collection lifecycle (candidate states Draft/Active/Restricted/Archived/Retired) is independent of artefact lifecycle — archiving a Collection never archives its members (F8-D8). Collections carry a Stewardship field (Collection Owner / Collection Curator / Knowledge Steward); stewardship and governance are separate concerns (F:8 Addendum A). Behaviour defaults (governance, visibility, audit, lifecycle) apply at attribution; artefact-specific behaviour overrides collection defaults; cross-collection default conflict resolution remains open (F8-OQ1). Collections are knowledge domains providing a hierarchical, governance-aware human navigation layer without altering underlying relationships (F8-D6, F:8.5). Collection visibility acts as a pre-understanding filter: only artefacts visible through accessible collections are reachable, and relationship traversal is constrained by collection visibility (F8-D7). Hierarchy preference is one parent / many children with parent-query aggregation (F8-OQ5 — preference, not accepted). Collection discovery is primarily a Registry concern (F8-D9), governed by permission and visibility. Subscription represents interest, not membership (F8-D10) — subscribers (users, personas, Scenas, understanding/discovery services, external systems) observe membership, assertion/engram, lifecycle and governance events subject to visibility, gaining no stewardship or authority; the full eventing model is open (F8-OQ3). Collections are first-class Synaptic relationship participants (F:8.9; vocabulary open, F8-OQ4). Split and merge operate on membership references while knowledge artefacts remain unchanged; merge should preserve lineage (Merged From / Supersedes / Derived From). Population is manual or query-derived; queries need not persist while membership references persist independently (F:8.13); membership types Manual / Rule Derived / Query Derived / Imported with attribution sources. A working (explicitly "Not Final") data model exists for Collection and Collection Membership (Addendum A: 14-field Collection, 8-field Membership).
- **Architectural Scope:** Lattice (primary); RegistryHub (collection discovery), Pathfinder, Synaptic, Synthesis, Governance Framework.
- **Confidence:** Settled for the ten accepted decisions; hierarchy, defaults precedence and lifecycle state list Provisional; subscription eventing Open (F8-OQ3); collection relationship vocabulary Open (F8-OQ4); recommendation/ranking Open (F8-OQ2, Future F8-FC2); governance-aware collection discovery interaction Future (F8-FC5); collection analytics Future (F8-FC6); provider model Future (F8-FC3); dynamic membership Future (F8-FC4); collection federation and cross-lattice collections Future (F8-FC1, F8-FC7).
- **Implementation Impact:** Collection and Collection Membership entities in Lattice; attribution-time default application; visibility enforcement as a pre-stage in discovery/traversal/understanding; RegistryHub-held discovery; subscription record type separate from membership; split/merge stewardship operations on memberships only.
- **Dependencies:** CAND-0117, CAND-0119, CAND-0123 (member artefact types), CAND-0126 (governance/visibility policies), RegistryHub.

---

## Group DI — Discovery

### CAND-0130 — Discovery Model and Boundary
- **Source:** `discovery-model.md` §1–9, §17–22 (F:9.1–9.10)
- **Decision Summary:** Discovery is the progressive construction of contextual knowledge states through query, traversal, activation and context accumulation — it creates *candidate* knowledge sets and does not create Understanding. It is explicitly not Search, Understanding, Storage, Explanation or Interpretation, though it may participate in or support each (F:9 §2). Foundational ordering: Discovery Request → Governance Filter → Collection Filter → Discovery → Candidate Set → Understanding → Response; governance filtering precedes collection filtering, both precede discovery execution. Requests establish intent (candidate fields: Id, Query, Requester, Goal, Scope, Collections, Perspectives, Ranking Strategy, Pagination, Materialisation Policy, Visibility Context); requesters may be users, personas, Scenas, understanding processes or external systems. Discovery Scope is a first-class concern limiting participating artefact types (Assertions, Relationships, Engrams, Collections, Knowledge, Understanding, Everything). Discovery Goals (Find, Explore, Traverse, Recommend, Recall, Subscribe, Investigate, Expand) are distinct from Understanding Goals ("what should be found" vs "what should be explained"); their formal relationship is open (F9-OQ1). Results are candidate sets of references (never value copies) carrying ranking strategy, visibility context, materialisation policy and expiry; results may persist independently of the query (F:9.9) with candidate policies Transient / Session / Persisted / Collection. Traversal is iterative discovery, not filtering against a static result set (F:9.5). Collections are optional accelerators, never mandatory boundaries — discovery must operate directly against the Fabric (F:9.6). Discovery provenance exists to explain why artefacts appeared in candidate sets (keyword match, collection membership, relationship traversal, perspective filtering, ranking selection — F:9.10; detail level open, F9-OQ4). Discovery storage is a fabric-side hierarchy: Transient Discovery → Materialised Discovery → Lattice Storage, within user namespaces that serve as temporary working spaces consistent with wider lattice persistence models; Materialised Discovery remains a Knowledge Fabric concern rather than a client concern (F:9 §20). Understanding consumes discovery outputs rather than performing discovery; the Understanding Input contract (Discovery Tree, Current Activation State, Candidate Set, Perspectives, Lens Chain, Reasoning Goal, Understanding Strategy) fixes the Pathfinder→Synthesis boundary (F:9.7). Discovery assumes a single logical Lattice; cross-lattice discovery is deferred and later governed by the Exchange model (F9-FC3/FC4).
- **Architectural Scope:** Pathfinder (primary); Governance Framework (filters), Lattice, Synaptic, Synthesis (contract).
- **Confidence:** Settled principles and boundary; structures Provisional (candidate schemas); goal relationship Open (F9-OQ1); provenance detail Open (F9-OQ4); provider architecture Future (F9-FC6).
- **Implementation Impact:** Pathfinder request/result schemas; pre-discovery governance and collection filter stages; reference-based result payloads with expiry; fabric-side persistence (user namespaces as temporary working spaces; materialised discovery as a fabric concern); Synthesis input contract.
- **Dependencies:** CAND-0117, CAND-0119, CAND-0123, CAND-0128 (member artefacts and visibility), CAND-0126 (governance filters), CAND-0124 (Understanding Input contract).

### CAND-0131 — Discovery Context Model (Sessions, Activation States, Trees, Snapshots, Pruning)
- **Source:** `discovery-model.md` §10–16, Addendum A (F:9.8, F:9.9, F:9.11–9.14)
- **Decision Summary:** Discovery is not stateless — it operates within Discovery Sessions (evolving contextual knowledge journeys). The fundamental unit is the Activation State: a capture of current discovery context (activated artefacts, candidate set, context, ranking strategy) forming chains in which context accumulates additively and discovery is path-sensitive. Activation States are immutable (Candidate Model, Addendum A): operations create new states; children inherit parent context; branches evolve independently; chain merges create new states with union context and preserved lineage/provenance. Discovery Trees provide branching exploratory pathways with contextual continuity (F:9.8). Snapshots preserve discovery state immutably (state, activation window, path, candidate set, context), may seed new branches and may be materialised (F:9.14; snapshot visibility rules open, F9-OQ5). Activation Windows bound which states participate in active discovery; Logical Pruning adjusts active context without removing history — pruned states remain accessible, branchable, snapshotable and replayable; window movement is fully reversible (F:9.11–9.12). The preferred model is **Preserve History, Prune Activation, Retain Lineage, Avoid Deletion**. Physical Pruning (deletion of persisted discovery state) is an exceptional, governance-gated operational concern (F:9.13). Candidate decay modes bound chain growth (No Decay / Maximum Chain Length / Windowed Context / Explicit Pruning); F:9 §15's Weighted Decay candidate model is an alternative to reconcile at authoring time; the activation weighting model is open (F9-OQ3).
- **Architectural Scope:** Pathfinder state/context engine; Lattice storage; governance policies (physical pruning).
- **Confidence:** Settled principles (sessions, activation states, trees, snapshots, windows, logical/physical pruning split, history-preservation preference); Addendum chain semantics are a Candidate Model; weighting Open (F9-OQ3); snapshot visibility Open (F9-OQ5).
- **Implementation Impact:** Write-once activation state records with parent linkage; state-graph tree structure; immutable snapshots with branch/restore; window-bounded activation computation; reversible pruning as pointer/boundary operations.
- **Dependencies:** CAND-0130, CAND-0126 (physical-pruning governance), Lattice persistence models.
- **Authority Reconciliation (2026-11-11):** the CAND-0131 authoring commission named `discovery-context-model.md` as a primary source; no such file exists in the extraction corpus. Reconciled by the ECOS-F Architecture Authority: the authoritative source for CAND-0131 is `discovery-model.md` §10–16 and Addendum A, as recorded in this entry; no separate source file exists or is required. Ratified as ADR-0127 (docs/adr/ADR-0127-discovery-context-model.md).

### CAND-0132 — Discovery Ranking Strategy Model
- **Source:** `discovery-model.md` §7 (F:9.3)
- **Decision Summary:** Discovery has no single ranking model: different requests may apply different Ranking Strategies over identical candidate sets. Candidate ranking types: Confidence, Recency, Authority, Relationship Strength, Collection Affinity, Engram Priority, Novelty, Popularity, Hybrid. Ranking Strategy is a candidate structure (Ranking Type, Inputs, Weighting Rules, Tie Breaking Rules). Hybrid/weighted/composed ranking mechanisms remain open (F9-OQ2).
- **Architectural Scope:** Pathfinder; consumes Lattice confidence/authority, Synaptic strength, Collection affinity, Engram priority.
- **Confidence:** Settled principle (strategy-driven); mechanisms Open (F9-OQ2).
- **Implementation Impact:** Pluggable, per-request ranking configuration; no hard-coded ranking.
- **Dependencies:** CAND-0130; metadata surfaces from CAND-0117/0119/0123/0128.
- **Authority Reconciliation (2026-11-11):** the register title "Discovery Ranking Strategy Model" is confirmed authoritative. The subscription delivery and notification consumption contract (ratified in ADR-0126 Determination 9 and refined in ADR-0127 Determination 9) attaches to CAND-0132 as a co-equal authoring outcome; the forthcoming CAND-0132 commission shall direct both ranking strategy structures (F9-OQ2) and subscription delivery/notification mechanics. The two contracts are architecturally independent.

### CAND-0134 — Distributed Discovery Model (Discovery family)
- **Status:** Authored, reviewed, remediated — **READY** (quality review 49/50 PASS, DR-01 PASS; one minor finding remediated author-side with a remediation record appended to the review sidecar). Candidate: `.fugue/work/adr-candidates/CAND-0134-distributed-discovery-model.md`. Projected corpus number ADR-0129; the final identifier is assigned at ratification.
- **Source:** `discovery-model.md` (F:9); `distributed-fabric-model.md` (F:10) consumed by reference as unratified corpus, with an explicit recorded dependency on the forthcoming Distributed Fabric Foundations ADR (DF-A); ratified baseline ADR-0115–0128.
- **Decision Summary:** Claims and resolves **F9-FC4 (Distributed Discovery Execution)**. Discovery partitioning and execution boundaries; federated traversal under the ratified traversal discipline; distributed candidate construction; distributed visibility enforcement under each fabric's own governance; distributed ranking participation over merged candidate sets with the no-tenth-surface rule preserved; distributed context participation under ratified snapshot semantics; failure boundaries; recovery participation; successor contracts for CAND-0137/0143/0144.
- **Blocks:** CAND-0137, CAND-0143, CAND-0144.
- **Identity Reconciliation (2026-01):** the Wave 8 Commissioning Plan re-titled CAND-0134 from the former Group DF entry "Distributed Fabric Foundations"; the former concern is displaced to **DF-A** (Register Reconciliation Act 2026-01, Determinations 1–3) and remains uncommissioned architectural work. No content transfer is implied.

### CAND-0135 — Federated Discovery Exchange Model (Discovery family)
- **Status:** Authored, reviewed, remediated — **READY** (quality review 45/50 PASS, DR-01 PASS; five minor findings remediated author-side with a remediation record appended). Candidate: `.fugue/work/adr-candidates/CAND-0135-federated-discovery-exchange-model.md`. Projected corpus number ADR-0130.
- **Source:** `discovery-model.md` (F:9; F9-FC3); `knowledge-exchange-model.md` (F:11) consumed by reference as unratified corpus; ratified baseline ADR-0115–0128.
- **Decision Summary:** Claims the **F9-FC3 exchange portion** (Cross-Lattice Discovery). Discovery Exchange identity; exchange requests and responses; double-boundary admission discipline (XB-1…XB-6: source-governance-first, intersection admission under double filter-stage narrowing, per-fabric visibility never unioned across the boundary, fail-closed content-free denials); exchange provenance within the five ratified provenance classes (sixth-class extension routed, NQ1); trust boundaries under governance alignment; recovery expectations; mesh discovery contracts. The F9-FC3 delivery/notification portion remains routed to CAND-0144 (routed by the Wave 8 Commissioning Plan; ADR-0128 defers without naming a venue). The reserved Mesh snapshot visibility class is NOT activated (NQ2).
- **Blocks:** CAND-0137.
- **Identity Reconciliation (2026-01):** Wave 8 title authoritative; former Group DF entry "Node and Mesh Membership Model" displaced to **DF-B** (Register Reconciliation Act 2026-01, Determinations 1–3).

### CAND-0136 — Discovery Analytics Model (Discovery family)
- **Status:** Authored, reviewed, remediated — **READY** (quality review 48/50 PASS, DR-01 PASS; two minor findings remediated author-side with a remediation record appended). Candidate: `.fugue/work/adr-candidates/CAND-0136-discovery-analytics-model.md`. Projected corpus number ADR-0131.
- **Source:** discovery and discovery-context source material (`discovery-model.md` §17–21 and related findings); ratified baseline ADR-0115–0128.
- **Decision Summary:** Claims and resolves **F9-FC5 (Discovery Analytics)** — removing its unowned status. A single analytics concern with four disciplines (Discovery Telemetry, Activation Analysis, Traversal Analytics, Knowledge Heatmaps); the Analytics Observation Record as a derived observational record (not an Assertion, Registry definition, Engram, Collection, Ranking Strategy or governance record); aggregate fail-closed visibility (V-A…V-D composed with ADR-0128's V-1…V-4 delivery-time rules); no position in the canonical pipeline; governance participation without governance authority. Records DA-FC1 as a future concern and carries the CAND-0144 subscription-volume flag (O-3) consumed-by-reference.
- **Blocks:** future analytics consumers.
- **Identity Reconciliation (2026-01):** Wave 8 title authoritative; former Group DF entry "Placement Policy Framework" displaced to **DF-C** (Register Reconciliation Act 2026-01, Determinations 1–3).

### CAND-0137 — Mesh Re-Evaluation and Contradiction Model (Discovery family; next commission)
- **Cluster and Sequencing (Register Reconciliation Act 2026-01, Determinations 6 and 8):** moved from Group DF to the **Discovery family** and confirmed as the **next architectural commission** under serial (single-candidate) commissioning. Mandatory consumed inputs: ADR-0118, ADR-0123, ADR-0126, ADR-0127, ADR-0128, CAND-0134, CAND-0135. No commissioning dependency on DF-A/DF-B/DF-C, provided those displaced concerns are treated as independent distributed-fabric work and not as hidden prerequisites.
- **Source:** `distributed-fabric-model.md` §F:10.6–10.7 (F:10.6–10.8), `knowledge-exchange-model.md` §12 (F:11.10), `engram-model.md` F:5.9
- **Decision Summary:** Lattice does not perform traditional conflict resolution; it performs **Knowledge Re-Evaluation** ("Databases reconcile state; Lattice reconciles understanding"). Reconnected/imported knowledge passes through a pipeline — confidence review, relationship review, governance review, understanding review — producing updated mesh knowledge state; new knowledge never requires existing knowledge to be discarded. Outcome taxonomy: Accepted (incorporated unmodified), Enriched (gains evidence/confidence/relationships/provenance), Contradictory (coexists via contradiction relationships), Governance Review (challenge workflow), Understanding Review (affected engrams marked for re-evaluation). Contradictions are represented explicitly as relationships, not deletion events; conflicting knowledge coexists while governance, confidence, provenance and understanding determine interpretation. Confidence is re-evaluated from evidence, authority, governance, provenance, supporting/contradictory assertions and relationship context; new knowledge may trigger engram review/reconstruction without deletion. Imported knowledge participates in local re-evaluation — exchange never bypasses validation (F:11.10). Mesh Re-Evaluation is a first-class capability; its deployment model is open (F10-OQ3).
- **Architectural Scope:** Mesh Re-Evaluation service; Synaptic, Synthesis, Governance Framework.
- **Confidence:** Settled (model and taxonomy); contradiction relationship-type list Provisional (candidate); pipeline internals per F:10 §F:10.6–10.8; deployment model Open (F10-OQ3 — returned to **Unassigned** status per the Register Reconciliation Act 2026-01, Determination 4; requires explicit recommissioning).
- **Implementation Impact:** Import/reintegration paths route through re-evaluation, not state merge/overwrite; five-outcome classification; engram stale/review marking rather than cascade rebuilds.
- **Dependencies:** CAND-0119 (contradiction relationships), CAND-0123 (engram review states), ADR-0126/0127/0128 (ratified discovery, context and ranking contracts), CAND-0134 (distributed discovery), CAND-0135 (exchange contracts). No commissioning dependency on DF-A/DF-B/DF-C.

---

## Group DF — Distributed Fabric (Reconstituted — Register Reconciliation Act 2026-01)

### DF-A — Distributed Fabric Foundations (Promoted as ADR-0142)
- **Status:** PROMOTED — ratified as ADR-0142 Distributed Fabric Foundations (ECOS-F Architecture Authority Disposition, 2026-11-12; Stage 4 of the Architecture Completion Phase). Formerly registered as CAND-0134 under the Group DF title; that candidate number now identifies the ratified ADR-0129 Distributed Discovery Model. No architectural content transfer was implied. Record: `docs/adr/ADR-0142-distributed-fabric-foundations.md`.
- **F10-OQ Reconciliation (Determination 4):** attached F10-OQ items (F10-OQ6 — understanding-placement trade-offs) are returned to **Unassigned** status; no F10-OQ ownership transfers automatically. **Reconciliation 2026-11:** F10-OQ6 is now RESOLVED by ADR-0144 D-7 (routed by ADR-0142 D-9).
- **Source:** `distributed-fabric-model.md` §1–6, §8, §10–12 (F:10.1–10.5, F:10.10, F:10.12–10.14, F:10.20, F:10.26–10.27, F:10.30–10.31)
- **Decision Summary:** The fabric presents **one logical Knowledge Fabric over many physical nodes** ("Logical Unity / Physical Distribution" — the fundamental model). Lattice is a peer fabric within the ecosystem (Chorais = Execution, Abyss = Content, Lattice = Knowledge, Governance = Authority, RegistryHub = Registry, Surarti = Mesh) — not a Chorais subsystem; it runs standalone and integrates with Chorais via agreed fabric contracts, with defined degradation behaviour (knowledge unavailability suspends assemblies/stages; scenas restartable — replay and restart preferred over permanent failure). Nodes advertise **capabilities, not roles**; five first-class Minimum Capability Definitions exist: Knowledge Stewardship, Synaptic, Discovery, Understanding, Mesh Re-Evaluation ("capabilities determine participation"). Authorship, ownership, stewardship and authority are independent concerns: knowledge artefacts are globally authoritative mesh objects — nodes may author but never exclusively own; the fabric assumes stewardship on mesh admission. Artefacts are independently addressable and assertions are self-contained (Id, Statement, Confidence, Provenance, Governance, Perspective, Metadata) with no embedded relationships/engrams/collections. The fabric is topology-agnostic (peer-to-peer, hub-and-spoke, federated, delegated, edge-and-core, hybrid all supported); topology selection and change are operational concerns that must never alter knowledge, discovery, understanding or governance semantics. Fabric Services may deploy independently of artefact stewardship provided contracts and authoritative knowledge semantics are preserved; Discovery may be fully distributed, Synaptic must support distributed deployment with no centralised relationship service, Understanding should preferentially execute near relevant knowledge where practical (trade-offs open, F10-OQ6). Artefacts are globally addressable regardless of placement or replication strategy.
- **Architectural Scope:** Entire Lattice fabric; Chorais integration surface; Surarti.
- **Confidence:** Settled (fundamental model, stated findings).
- **Implementation Impact:** Logical addressing/routing over node-local storage; capability advertisement; contract-based Chorais integration; semantic invariance under topology change; suspend/resume semantics keyed to knowledge availability in Chorais execution.
- **Dependencies:** CAND-0115, CAND-0117 (self-contained assertions), fabric contracts (per ECOS-E precedent), CAND-0126 (governance consistency). DF-B and DF-C are alignment-level companions within the reconstituted Distributed Fabric track, tracked independently.

### DF-B — Node and Mesh Membership Model (Promoted as ADR-0143)
- **Status:** PROMOTED — ratified as ADR-0143 Node And Mesh Membership Model (ECOS-F Architecture Authority Disposition, 2026-11-13; Stage 5 of the Architecture Completion Phase). Formerly registered as CAND-0135 under the Group DF title; that candidate number now identifies the ratified ADR-0130 Federated Discovery Exchange Model. No architectural content transfer was implied. Record: `docs/adr/ADR-0143-node-and-mesh-membership-model.md`.
- **F10-OQ Reconciliation (Determination 4):** attached F10-OQ items (F10-OQ2 — node discovery mechanism; F10-OQ7 — mesh sleep semantics) are returned to **Unassigned** status; no F10-OQ ownership transfers automatically. **Reconciliation 2026-11:** F10-OQ2 is RESOLVED by ADR-0143 D-4 and F10-OQ7 is RESOLVED by ADR-0143 D-5 (both routed by ADR-0142 D-9); ADR-0142 MN-3 (mesh-admission trigger) is DISCHARGED by ADR-0143 D-3.
- **Source:** `distributed-fabric-model.md` §7, §15 (F:10.9, F:10.22–10.25)
- **Decision Summary:** Nodes are dynamic members that join, leave, disconnect, reconnect, fail and recover without fabric reconstruction. Membership is managed through capability advertisement and **lease-based participation** (leases indicate participation, not health) rather than static configuration; node discovery must be pluggable (lookup services, introducer nodes, federation services, mesh registries — preferred mechanism open, F10-OQ2) and must not depend exclusively on broadcast, multicast or cloud-specific discovery mechanisms; capability advertisement is independent from node discovery (F:10.9). Nodes participate through an eight-state lifecycle: Bootstrap → Join → Operate → Suspend → Disconnect → Reconnect → Recover → Retire; bootstrap requires dependency validation (storage, AI providers, governance, registry, mesh connectivity, identity); planned suspension/retirement involves responsibility transfer, replication verification and work draining so no knowledge is lost; recovery restores capability, not ownership. Responsibilities (replication, hydration, recovery, caching, re-evaluation) **belong to the mesh** and move dynamically between nodes; nodes join as capability providers, not infrastructure resources. Planned shutdown is progressive (transfer responsibilities → verify replication → drain → withdraw lease → shutdown). Mesh "sleep" states (reduced activity/replication, paused re-evaluation, retained knowledge) support developer/test/edge/power-constrained environments; exact sleep semantics undefined (F10-OQ7).
- **Architectural Scope:** Lattice node runtime; mesh control plane; Surarti.
- **Confidence:** Settled; mesh sleep Provisional (F10-OQ7); discovery mechanism Open (F10-OQ2).
- **Implementation Impact:** Lease allocation/renewal/withdrawal machinery; eight-state runtime with pre-join validation and drain/transfer protocols; mesh-owned reassignable responsibility registry; pausable background work with state retention for sleep.
- **Dependencies:** DF-A, DF-C (placement interplay), RegistryHub/Governance services.

### DF-C — Placement Policy Framework (Promoted as ADR-0144)
- **Status:** PROMOTED — ratified as ADR-0144 Placement Policy Framework (ECOS-F Architecture Authority Disposition, 2026-11-13; Stage 6 of the Architecture Completion Phase). Formerly registered as CAND-0136 under the Group DF title; that candidate number now identifies the Discovery-family CAND-0136 Discovery Analytics Model (uncommissioned). No architectural content transfer was implied. Record: `docs/adr/ADR-0144-placement-policy-framework.md`.
- **F10-OQ Reconciliation (Determination 4):** attached F10-OQ items (F10-OQ4 — hydration/caching/replication transition conditions; F10-OQ5 — policy framework representation) are returned to **Unassigned** status; no F10-OQ ownership transfers automatically. **Reconciliation 2026-11:** F10-OQ3 RESOLVED by ADR-0144 D-4, F10-OQ4 RESOLVED by ADR-0144 D-5, F10-OQ5 RESOLVED by ADR-0144 D-6, F10-OQ6 RESOLVED by ADR-0144 D-7 (all routed by ADR-0142 D-9), and F9-FC10 RESOLVED by ADR-0144 D-8 (route per ADR-0129 D-10, confirmed by ADR-0142 D-9).
- **Source:** `distributed-fabric-model.md` §F:10.5, §9, §13, §14, §16 (F:10.5, F:10.11–10.12, F:10.15–10.21, F:10.28–10.32)
- **Decision Summary:** Hydration, caching, replication and placement are **independent but cooperating concerns**, each serving a distinct purpose and each independent of knowledge authority (F:10.16/F:10.19): *Hydration* is intentional acquisition improving usefulness (on-demand, responsibility-driven — a finance-responsible node hydrates finance artefacts; participation requires access, not possession — empty nodes may join and hydrate via discovery, subscriptions, collections, perspectives, snapshots, replication assignments and allocation policies); *caching* is emergent acquisition improving performance (local caches of hot assertions/relationships, recent engrams, memberships, discovery sessions — caching creates neither ownership nor authority; cache promotion may influence but never determine replication); *replication* is availability/recovery improving survivability (per-artefact-class scope: assertions replicate broadly, relationships per mesh policy, engrams selectively, collections per visibility/usage/governance; managed through internal **Replication Sets** with min/preferred/max counts, not public fabric artefacts). Knowledge placement is **policy-driven and evidence-informed**: declarative Placement Policies (Resource, Locality, Capability, Usage, Resilience, Governance, Cost categories) evaluated against mesh evidence (resource usage, request volumes, cache hit rates, latency, replication health, failure history, governance constraints); policies are authoritative, evidence informs execution. Placement is **neutral**: it must not create artificial ownership boundaries or semantic partitions (no exclusive "Finance Node" domains); operational optimisation is encouraged, semantic optimisation is prohibited. Optimisation must not reduce Fabric Capability and must not impose arbitrary restrictions on Discovery, Knowledge Placement, Replication, Understanding or Collection Usage (F:10.10, §16). The mesh continuously rebalances knowledge and service placement; knowledge placement is dynamic while knowledge authority is stable. Mesh decision-making follows Governance → Policies → Evidence → Operational Decision, with deterministic conflict resolution and a candidate priority ordering Governance → Resilience → Capability → Locality → Usage → Cost (candidate, F:10.32); integrity, governance and survivability always outrank locality, performance and cost. Policy framework representation is open (F10-OQ5); hydration/caching/replication transition conditions open (F10-OQ4).
- **Architectural Scope:** Lattice mesh control plane; all nodes; Governance Framework (policy sources).
- **Confidence:** Settled model (independence, per-class replication, policy-driven placement, neutrality, dynamic rebalancing); priority ordering Provisional (candidate); policy representation Open (F10-OQ5).
- **Implementation Impact:** Three distinct acquisition mechanisms with distinct triggers; internal replication-set manager; declarative policy framework with telemetry/evidence pipeline; invariant checks rejecting semantic-partition placement; continuous placement-evaluation loop in the mesh control plane.
- **Dependencies:** DF-A, DF-B, CAND-0126 (governance policy precedence), node telemetry.

---

## Group EX — Knowledge Exchange

### CAND-0139 — Knowledge Exchange Modes and Agreements
- **Source:** `knowledge-exchange-model.md` §1–12, §14, §16, §17, §19 (F:11.1–11.11, F:11.13, F:11.16, F:11.19–11.20, F:11.24–11.28, F:11.30–11.32)
- **Decision Summary:** Knowledge exchange occurs between independent Knowledge Fabrics and is **governed before it is connected** — connectivity never grants visibility, subscription, discovery, exchange or federation rights. Lattice, mesh and governance boundaries are independent; three boundary models are recognised (Intra-Mesh Multi-Lattice, Multi-Surface Multi-Lattice, Inter-Mesh Federation). Assertions, Relationships, Engrams and Collections are first-class exchangeable artefacts, exchanged with preserved identity wherever practical. Collection visibility is independent of artefact visibility (F:11.4/11.14); candidate collection operations: Expose, Subscribe, Mirror, Federate. Engrams are exchangeable but remain subject to local trust, governance, review and re-evaluation after import (F:11.5). Cross-lattice discovery is a governance-controlled capability requiring authorisation, trust, visibility and federation agreement (F:11.6). Cross-lattice Understanding consumes imported knowledge as **"Known-As-At-Creation" Knowledge** — engrams must not hold remote runtime dependencies (resilience, offline operation, governance simplicity, GDPR alignment, reduced coupling); imported-engram freshness signalling is open (F11-OQ7). Provenance is **preserved, extended and minimised**: import extends provenance chains (never replaces), but provenance is governed — not all provenance is exchangeable; restricted provenance (private governance decisions, sensitive evidence, protected sources) may remain in the originating lattice; sufficient provenance for trust/audit/governance/re-evaluation must travel (F:11.8/11.27/11.28; exact mandatory/optional/restricted rules open, F11-OQ2). Cross-organisational exchange is **default-deny** — denied unless explicitly permitted (F:11.9/11.18). Five exchange modes each establish a different relationship: **Import** (independent local copy, independent lifecycle), **Shared Reference** (governed visibility without duplication, remote resolution, revocable — lifecycle open, F11-OQ3), **Subscription** (awareness of change), **Mirror** (high-trust operational replication — "a survivability capability rather than a sharing capability"), **Federation** (trusted cooperation under agreement, which does not automatically grant visibility). Subscription semantics: continuing awareness relationships with trust-sensitive delivery levels (Event Only / Event Plus Metadata / Event Plus Artefact) and a pull model — receiving an event never implies ownership of, or the right to retrieve, the artefact (F:11.24); subscriptions are governed throughout their lifecycle (created, suspended, resumed, terminated). Exchange occurs only through **explicit, revocable agreements** (Federation, Subscription, Mirror, Bridge Lattice Agreement) covering allowed artefacts, modes, trust level, governance mapping, retention, audit and termination; breach may trigger revocation, suspension, escalation or audit; termination affects future exchange rights but never automatically invalidates previously imported knowledge.
- **Architectural Scope:** Governance Framework (primary gate); Lattice export/import; Pathfinder (federated discovery); RegistryHub (addressing); cross-mesh messaging.
- **Confidence:** Settled (modes, subscription semantics, provenance final position, default-deny, agreements, termination); Open: governance mapping representation (F11-OQ1), provenance boundaries (F11-OQ2), shared-reference lifecycle (F11-OQ3), subscription scale (F11-OQ4), event taxonomy (F11-OQ5), engram freshness (F11-OQ7).
- **Implementation Impact:** Five distinct mode semantics rather than a generic "share"; governed provenance-filtering stage in export; import materialises self-contained local snapshots; agreement artefact as a first-class governance record driving gating, breach response and termination; event delivery decoupled from artefact retrieval.
- **Dependencies:** CAND-0126 (Governance), CAND-0128 (Collections visibility), CAND-0137 (re-evaluation), CAND-0140 (trust/alignment), member artefact models.

### CAND-0140 — Federation Trust and Governance Alignment
- **Source:** `knowledge-exchange-model.md` §15, §18 (F:11.12, F:11.21, F:11.23, F:11.15, F:11.29)
- **Decision Summary:** Exchange rights are determined by **governance alignment rather than topology**. Governance alignment levels: 0 — No Trust (no exchange/federation/discovery/subscription); 1 — Governance Equivalence ("Agreement Through Equivalence": same posture, highest trust, reduced translation); 2 — Governance Mapping ("Agreement Through Mapping": explicit mappings between independent models, e.g. Confidential ↔ Internal); 3 — Governance Negotiation ("Agreement Through Intersection": capabilities negotiated per relationship). Trust operates on a five-level scale (None, Limited, Moderate, Strong, Equivalent) and determines which modes are permitted: "Trust extends capability. Governance constrains capability." Trust and governance jointly determine the effective exchange relationship. Mechanisms for trust scoring/evolution and the formal representation of governance mappings are open (F11-OQ1, F11-OQ8).
- **Architectural Scope:** Governance Framework; exchange negotiation surfaces.
- **Confidence:** Levels Settled; mechanisms Open (F11-OQ1/OQ8).
- **Implementation Impact:** Machine-consumable governance-mapping/negotiation representation (currently undefined); capability-gating logic combining trust dimension with governance constraints.
- **Dependencies:** CAND-0139, CAND-0126.

### CAND-0141 — Bridge Lattice Pattern
- **Source:** `knowledge-exchange-model.md` §15 (F:11.22)
- **Decision Summary:** Bridge Lattices are the **preferred pattern** for cross-organisational exchange: primary organisational lattices remain autonomous, and knowledge intended for exchange is published into a Bridge Lattice with a shared governance posture, explicit exchange policies and controlled visibility — giving governance clarity, strong auditability, reduced coupling, GDPR alignment and controlled sharing. Ownership model (Org A / Org B / jointly managed / neutral third party) is open (F11-OQ6).
- **Architectural Scope:** Lattice deployment topology; Governance Framework exchange policies.
- **Confidence:** Settled as preferred pattern; ownership Open (F11-OQ6).
- **Implementation Impact:** Publish-into-bridge-lattice flow instead of direct primary-lattice coupling; bridge-lattice agreement type.
- **Dependencies:** CAND-0139, CAND-0140.

---

## Group OP — Operations

### CAND-0143 — Knowledge Lifecycle and Storage Tiering
- **Source:** `operational-model.md` §2, §3, §10–12 (F:12.1, F:12.2, F:12.9–12.11) — F:12 is Discovery Complete; these are the FINAL lifecycle and archive positions
- **Decision Summary:** Knowledge preservation is preferred over destruction: preserve history, lineage and provenance; prefer re-evaluation, archive over deletion, recovery over recreation; deletion is an exceptional operational activity; Understanding is preserved where practical (F:12 §2). Knowledge artefacts follow a signal-driven lifecycle — **Active → Ageing → Decaying → Review → Archive → Rehydrate or Delete** — driven by vitality, relevance, confidence, governance and usage signals (last use/reference/traversal, confidence decline, relationship decline, supersession, contradiction pressure, governance status, review age); review may be human, AI or governance per policy, with outcomes Remain Active / Increase Confidence / Decrease Confidence / Archive / Delete. Decay never implies deletion. Storage tiers: Hot (frequently used), Warm (available, less active), Cold (rarely used), Archive (inactive but recoverable), **Dark** — the Dark Tier holds deletion metadata (reason, authority, timestamp), i.e. proof of deletion rather than deleted knowledge; dark-tier retention duration is open (F12-OQ3). Operational scale is evaluated through knowledge density, metadata volume and relationship complexity rather than object counts; Lattice separation may be used as a governance/storage optimisation strategy (e.g. Deep Audit Lattice, Research Lattice). Optimisation must not reduce knowledge integrity: cache management, hydration reduction, replication rebalancing, compression, compaction and tier migration are valid; removing provenance, contradictions, relationships or governance history for performance is not.
- **Architectural Scope:** Lattice; Iceberg (tiering, retention); Governance Framework (review policies, deletion authority).
- **Confidence:** Settled (Discovery Complete, closure ✓); dark-tier retention Open (F12-OQ3); formal vitality/decay models Future (F12-FC2).
- **Implementation Impact:** Lifecycle state machine with signal-driven decay evaluation; tier migration machinery; deletion pipeline writes dark-tier records rather than expunging; integrity invariant on optimisation features.
- **Dependencies:** CAND-0126 (governance review), CAND-0117, CAND-0123.

### CAND-0144 — Preservation, Snapshot, Backup and Recovery Model
- **Source:** `operational-model.md` §4–9 (F:12.3–12.8) — FINAL archive/snapshot positions
- **Decision Summary:** Persistence requirements are tiered by consequence of loss: **Tier 1 Authoritative Knowledge** (Assertions, Relationships, Collections, governance metadata, provenance, trust metadata — must persist; failure = knowledge loss); **Tier 2 Materialised Understanding** (Engrams, derivation instructions, understanding provenance/snapshots — should persist; failure = understanding drift; a regenerated engram is not guaranteed identical); **Tier 3 Operational Knowledge** (derived assertions, discovery results, candidate sets, activation windows, hydration state — optional, regenerable); **Tier 4 Runtime State** (sessions, temporary context, streaming, traversal state, queues — transient). Every node maintains local operational storage for caching/hydration/snapshot/recovery staging, outside authoritative knowledge governance. Snapshots are hierarchical layered preservation units governed by a manifest: Snapshot Manifest (metadata, counts, version info, dependency ordering, archive references) + Assertion / Relationship / Collection / Engram / Governance / Exchange snapshot layers; snapshots preserve *active* knowledge state and exclude archived content (archives are referenced, not inlined). Archives preserve inactive knowledge: archived artefacts do not participate in Discovery, Understanding, Subscriptions, Re-Evaluation or Placement unless rehydrated; rehydration returns them to the active fabric; archive is preferred over deletion. Backups are recoverable preservation packages (snapshots, manifest, archive references, metadata, verification, signatures, encryption) — lattice-scoped, with meshes coordinating backup operations but lattices remaining the authoritative backup boundary. Recovery is hierarchical and ordered: Assertions → Relationships → Collections → Engrams → Governance → Exchange State → Operational. Division of roles: replication preserves availability, snapshots preserve active state, archives preserve historical knowledge, backups preserve recoverability, governance preserves integrity.
- **Architectural Scope:** Lattice; Iceberg (snapshot/backup/recovery stewardship); Synthesis (engram regeneration).
- **Confidence:** Settled (Discovery Complete, closure ✓); engram drift detection Open (F12-OQ5).
- **Implementation Impact:** Tiered durability guarantees per artefact class; node-local scratch volumes excluded from governance; layered snapshot format with dependency-ordered manifest; archive as first-class active-exclusion state honoured by all participation surfaces; ordered restore tooling.
- **Dependencies:** CAND-0143 (lifecycle/archive stage), CAND-0139 (exchange snapshot layer), Iceberg stewardship (CAND-0115).
- **Authority Flag (2026-11-11, ADR-0128 disposition):** subscription volume governance — rates, quotas and load controls over subscription delivery and notification volume — is an explicit CAND-0144 obligation deferred from ADR-0128 (Observation O-3). The architectural side (subscription lifecycle states, admissibility bounds, the fail-closed delivery-time visibility discipline) is ratified in ADR-0128 and must be consumed, never redefined; the CAND-0144 commission shall acknowledge this obligation explicitly.

### CAND-0145 — Operational Governance and Knowledge Health
- **Source:** `operational-model.md` §13–14 (F:12.12–12.13)
- **Decision Summary:** The fabric shall expose **Knowledge Health metrics** in addition to operational metrics: knowledge metrics (vitality score, decay candidates, relationship density, connectivity, archive candidates, knowledge growth), understanding metrics (engram creation/refresh, repeated query patterns, collection utilisation, perspective quality), user quality metrics (false result reports, perspective/lens/governance challenges) alongside infrastructure and service metrics. Operational activities are classified and governed independently from knowledge activities: Knowledge Operations, Preservation Operations (snapshot/backup/archive/restore/rehydrate), Fabric Operations (replication, placement, hydration, recovery, re-evaluation), Destructive Operations (delete, purge snapshot). Knowledge lifecycle management is policy-driven and may use AI-assisted archival recommendation and execution where explicitly authorised: AI may recommend review/archive/rehydrate and may archive only where authorised; AI-controlled deletion is not recommended without explicit governance approval. Snapshot activities may nominate review candidates from vitality/decay/usage/relationship evaluation.
- **Architectural Scope:** Lattice observability; Iceberg; Governance Framework; AI capability layer.
- **Confidence:** Settled ("shall expose"; F:12 Discovery Complete).
- **Implementation Impact:** Knowledge-health metric dimension in the observability stack; distinct governance treatment per operation class; policy authorisation gates on AI lifecycle actions with a higher bar for deletion.
- **Dependencies:** CAND-0143 (lifecycle signals), CAND-0126 (governance automation).

---

## Un-numbered Candidates — Deferred, Optional and Future

These positions exist but are explicitly deferred, optional or dependent on other programmes. They are numbered at draft time (next free after CAND-0145) when taken up.

### Optional — authorable now without dependency blockers
| Working title | Source | Status | Note |
|---|---|---|---|
| Chord Knowledge Representation | F:2.10; F4-FC4; F5-FC8 | Open | Representability established (assertions as first-class Chord artefacts); F:2.10's candidate artefact list (Persona, Scena, Assembly, Manifest, Assertion, Facet, Projection) scopes the future representation ADR; syntax and coverage of perspectives/lenses/engrams intentionally undefined |
| Collection Subscription and Eventing | F8-OQ3; F:11 eventing | Open | Interest semantics settled; eventing model undefined — pair with exchange subscription taxonomy (F11-OQ5) |
| RegistryHub Shared Ecosystem Fabric | F10-OQ1; F10-FC8 | Open | Perspectives/Lenses/Goals/Strategies already cross-fabric registry artefacts; ownership model (Chorais capability vs shared fabric) unresolved; recorded trigger — investigation once F:10–F:12 completed (now satisfied) |
| Governance Framework Implementation Form | F:7-D1; F7-FC2 | PROMOTED as ADR-0141 (2026-11-12, Stage 3; working label CAND-0149; recorded at RRA-01) | Shared ecosystem capability ratified at implementation-form grade; F7-OQ2–OQ5, F7-OQ8 remainder, F7-FC7 resolved; F7-OQ1 remainder, F7-FC2, F7-FC3 intentionally incomplete |

### Future-Concern — deferred by the source documents
| Working title | Source | Trigger |
|---|---|---|
| Relationship Governance Framework | F:3 A.1; F3-FC1 | Governance programme (F7 formal models). A.2/A.4–A.7/A.9 resolve within CAND-0119; A.3 vocabulary governance resolves within CAND-0120 |
| Relationship Reasoning and Promotion | F:3 A.9 | Post-relationship-model maturity |
| Discovery Provider Architecture | F9-FC6 | Implementation phase |
| Discovery Recommendations, Analytics, Cognitive Workspaces | F9-FC2, FC5, FC7, FC8 | Operational maturity |
| GOV Formal Models (policy, RBAC, workflows, audit profiles, governance registry artefacts, providers) | F7-OQ1–OQ5, FC3, FC7 | Explicit GOV-programme handoff |
| Multi-Lattice and Cross-Mesh Governance | F7-FC1, FC4; F8-FC1, FC7; F10-FC1, FC11; F11-FC6 | Post-exchange federation work |
| Federated Reasoning and Cross-Lattice Understanding | F11-FC5; F6-FC5; F5-FC2 | Beyond Known-As-At-Creation guidance |
| Distributed Understanding Meshes (understanding farms, reasoning pools) | F10-FC9 | Distributed maturity |
| Distributed Knowledge Stewardship (delegation, elections) | F10-FC10 | Operational modelling |
| Knowledge Distribution Networks / Autonomous Placement | F10-FC2, FC3, FC4 | Operational optimisation phase |
| Large-Scale Fabric Operation | F10-FC6; F12-FC3 | Scale phase |
| Paradigm and Heuristic Model | F1-OQ1–OQ2; F4-OQ4, FC1; F:3 A.8 | Ontology exploration |
| Persona and Scena Integration | F6-FC8; F9-FC7; F7-FC6 | Persona architecture programme |
| Engram Distributed Synchronisation, Compression, Cross-Perspective Governance | F5-FC2, FC3, FC7 | Post-distributed/exchange |
| Autonomous Lifecycle Management; Historical Understanding Preservation; Digital Preservation | F12-FC1, FC5, FC6 | Long-horizon operational work |
| Knowledge Marketplaces, Treaties, Cross-Industry Networks | F11-FC1, FC3, FC7 | Ecosystem phase |
| Specialised Node Classes | F10-FC5 | Deployment patterns only |
| Additional Lattice Output Representations | F:2.11–2.12 | Future discovery of output representations beyond the Assertion (Graphs, Relationship Structures, Knowledge Paths, Evidence Views, Facets, Projections) |
| Engram Boundary Analysis; Engram Discovery Heuristics | F5-FC6; F5-FC5 | Post-engram-model maturity |
| Understanding Replay Infrastructure | F5-FC4; F6-FC4 | Replay infrastructure build-out |
| Reasoning Goal Standard Library and Extension Governance | F6-FC1 | Goal-library governance |
| Human Understanding Workflows | F6-FC3 | Human-workflow maturity |
| Understanding Security Boundaries | F6-FC6 | Security-boundary work |
| Understanding Cost Optimisation | F6-FC7 | Large-workload scale |
| Governance–Visibility–Discovery–Search–Recall Interaction | F7-FC5 | Later Discovery integration |
| Knowledge Lifecycle Analytics | F10-FC7 | Operational maturity (pairs with CAND-0145 knowledge-health metrics) |
| Bridge Lattice Automation; Federated Discovery Networks; Exchange Analytics | F11-FC2; F11-FC4; F11-FC8 | Post-exchange federation work |
| Multi-Lattice Organisation Topologies; Selective Knowledge Packaging; Service Federation | F11-FC9; F11-FC10; F11-FC11 | Ecosystem phase |
| RegistryHub Federation | F11-FC12 | Deferred pending F:12 completion and ADR consolidation (trigger satisfied by this exercise) |
| Knowledge Tier Optimisation (advanced placement/tier migration) | F12-FC4 | Operational optimisation phase |

### Open decision areas that must be resolved *within* their parent ADRs (not separate ADRs)
- Fact Status assignment governance (F1-OQ3) → CAND-0117/0118
- Lattice regenerability (F2-OQ1) → CAND-0144
- Relationship candidate acceptance policy, contradiction mechanics, correlation governance (A.2/A.4/A.5), relationship persistence (A.6), provenance representation (A.7) → CAND-0119
- Collection default conflict resolution (F8-OQ1), recommendation model (F8-OQ2), hierarchy constraints (F8-OQ5), relationship vocabulary (F8-OQ4) → CAND-0128
- Discovery goal framework convergence (F9-OQ1/FC1), activation weighting (F9-OQ3), snapshot visibility (F9-OQ5) → CAND-0130/0131/0132
- Mesh discovery mechanism (F10-OQ2) and mesh sleep (F10-OQ7) — RESOLVED by ADR-0143 (D-4, D-5; routed by ADR-0142 D-9). Re-evaluation placement (F10-OQ3), locality optimisation (F10-OQ4), policy representation (F10-OQ5), understanding locality (F10-OQ6) and F9-FC10 traversal budgeting — RESOLVED by ADR-0144 (D-4–D-8; routed by ADR-0142 D-9, F9-FC10 route per ADR-0129 D-10). Distributed governance integration (F10-OQ8) remains open and requires its own authority act. (Former route: CAND-0135/0136/0137 → lineage ADR-0143, ADR-0144.)
- Governance mapping representation (F11-OQ1), provenance exchange boundaries (F11-OQ2), shared-reference lifecycle (F11-OQ3), trust scoring (F11-OQ8), bridge ownership (F11-OQ6) → CAND-0139/0140/0141
- Dark-tier retention (F12-OQ3), perspective-specific confidence (F12-OQ1), governance profile templates (F12-OQ4), engram drift detection (F12-OQ5) → CAND-0143/0144. Relationship aggregate materialisation status (F12-OQ2) — RESOLVED and CLOSED by ADR-0139 Determination 9 (recorded at RRA-01, 2026-11-18).
- F12-OQ1, F12-OQ4 and CAND-0144-NQ1 ownership recorded at RRA-01 (Authority-Owned, ECOS-F Architecture Authority; Future Concern — not readiness debt).
