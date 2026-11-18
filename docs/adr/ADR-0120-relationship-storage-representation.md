ADR-0120
Relationship Storage Representation

Status: Ratified
 Date: 2026-11-11
 Category: Knowledge Fabric Architecture — Relationship Storage Representation
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary)
 Blocks: None (authorises CAND-0122, CAND-0126, CAND-0128, CAND-0130, CAND-0137; concept-grade consumption by CAND-0143/0144)
 Source Candidate: .fugue/work/adr-candidates/CAND-0121-relationship-storage-representation.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-11)
 Numbering: Promoted as ADR-0120 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0120 Promotion Record (ECOS-F Architecture Authority, 2026-11-11) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0120; numbering policy reaffirmed (CAND-0121 → ADR-0120 accepted and intentional); optional-track candidate CAND-0116 retains no reserved corpus identifier
    - `.fugue/work/adr-candidates/CAND-0121-relationship-storage-representation-quality-review.md` (quality assessment: 48/50 PASS; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical/Major findings; Minor findings F-1/F-2 remediated during authoring before review close; Observations O-1…O-4 recorded)
    - `.fugue/work/adr-candidates/CAND-0121-relationship-storage-representation-readiness-determination.md` (readiness determination: Path A; Category C; all determination questions D-01…D-12 satisfied; disposition recommendation Recommend Ratification; CAND-0123 storage-consumption obligation explicitly recorded)
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root; refined, not redefined — RegistryHub canonical-definition ownership grounds the registry's Tier-1 persistence classification; Lattice-owned knowledge persistence and the Governance-determines-acceptance boundary consumed)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified; refined, not redefined — referenced-not-embedded participants and evidence-as-Relationship preserved by Determinations 1–2)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified; refined, not redefined — Determination 8's sixteen-field responsibility table is the normative record structure, including its ratified "Fact Status" → Relationship Acceptance State naming correction; Determination 10's persistence bounding of A.6 and its Non-Goals routing of storage representation, aggregates, materialisation strategy and persistence technology fully consumed)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified; refined, not redefined — one canonical entry per meaning, the alias model, deprecation retention and the registry-owns-meaning/lenses-own-preference boundary translated into enforceable storage structure)
    - `.fugue/work/adr-candidates/CAND-0120-relationship-vocabulary-readiness-determination.md` (Output 6 Successor Guidance to CAND-0121: Registry Storage Boundaries; Alias Representation; Vocabulary Reference Model; Canonical Entry Preservation — all four consumed in Determinations 3–5)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` … `ECOS-F-05-architectural-understanding-review.md` (reviewed extraction package; F3-OQ10/F12-OQ2 aggregate materialisation resolved here at architectural grade; CAND-0121 optional-track sequencing per ECOS-F-04 note 1 — operational persistence treatment consumed at concept grade)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/synaptic-model.md` (F:3 §2 ownership split incl. Lattice-owned Persistence/Archival for knowledge; §13 fabric-spanning relationship identity; Addendum B Relationship Data Model — working model consumed at working-model grade with ratified-semantics naming corrections; Relationship Aggregates incl. the Last Rebuilt marker; F:3.13, F:3.14, F3-D5, F3-D7, F3-D8, F3-OQ10; A.6 persistence open questions bounded by ADR-0118 Determination 10)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/operational-model.md` (F:12 — §4 persistence tiers and the F:12.3 consequence-of-loss principle; §6 Snapshot Model Relationship layer; §9 F:12.8 hierarchical restoration sequence; §10 F:12.9 aggregate participation indexes)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-ontology.md` (F:1 §10 — storage/retrieval as implementation concern; aggregates do not alter the conceptual model; Relationships remain first-class regardless of storage representation)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (F:10 — relationships traverse node boundaries)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2.7 — Lattice/Synaptic ownership split)
    - ECOS-F ADR Authoring Commission — CAND-0121 Relationship Storage Representation (architect direction, 2026-11-11) — authorising commission; ten required outcomes, five immutable storage constraints, explicit Non-Goals and AC-01…AC-10
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0121 is promoted as ADR-0120,
accepting the continuing candidate/corpus offset. The optional-track
candidate CAND-0116 (Declaration, Storage and Execution Independence — not
yet drafted) retains no reserved corpus identifier and shall receive the next
available corpus identifier at the time of its ratification.

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on 2026-11-11
(Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion Status:
AUTHORISED as ADR-0120; Effective Date: 2026-11-11). Promoted from
`.fugue/work/adr-candidates/CAND-0121-relationship-storage-representation.md`
per the promotion authorisation. The two Minor quality-review findings
(F-1, F-2) were remediated during authoring before review close; no
promotion-time editorial applications of architectural substance were
outstanding.

This ADR refines ADR-0115, ADR-0116, ADR-0118 and ADR-0119 and must not
redefine their ratified ontology, stewardship boundaries, relationship
semantics or vocabulary semantics. Successor ADRs (CAND-0122, CAND-0126,
CAND-0128, CAND-0130, CAND-0137; concept-grade consumers CAND-0143/0144)
refine this ADR's storage representation and must not redefine record
structure, registry invariants or the aggregate classification without an
explicit amendment to this record (Determination 8, position 7). Aggregate
materialisation (F3-OQ10, F12-OQ2) is resolved within this ADR at
architectural grade; operational persistence mechanics remain routed to
CAND-0143/0144.

## Context

The Synaptic conceptual layer is ratified:

```text
ADR-0118   Relationship Model        — what Relationships are
ADR-0119   Relationship Vocabulary   — what Relationships mean
```

ADR-0118 ratifies the relationship information structure at **responsibility
grade** — a sixteen-field table with per-field ownership — and explicitly
rules that "no implementation representation is ratified. Field-level storage
and serialisation belong to CAND-0121 and implementation concerns"
(Determination 8). ADR-0118's Determination 10 bounds open area A.6:
relationships must persist (F:12 Tier-1), while per-relationship persistence
strategy — materialisation, aggregation, caching — is reserved to this ADR.
ADR-0119 ratifies the vocabulary registry, the alias model and the invariant
that one canonical entry exists per meaning, and routes registry storage
boundaries, alias representation and canonical entry preservation here.

The Shared Understanding supplies the storage substrate:

- **Independence of concerns (F:3.14, F:1 §10):** relationship stewardship and
  relationship storage representation are independent concerns; the storage
  and retrieval model is an implementation concern that does not alter the
  conceptual model; Relationships remain first-class fabric artefacts
  regardless of storage representation.
- **Relationship Aggregates (Addendum B, F:3.13, F:12.9):** per-artefact
  participation structures (e.g. `ASSERT-01-REL` holding incoming and
  outgoing relationships) may be maintained as operational optimisation
  structures improving lookup, traversal, recovery and scale — and never
  replace Relationships as first-class artefacts.
- **Unresolved materialisation (F3-OQ10, F12-OQ2):** whether aggregates should
  be persisted, rebuilt, cached, snapshotted or some combination was
  explicitly deferred to ADR extraction — to this ADR.
- **Persistence tiers (F:12.3):** Relationships are Tier 1 Authoritative
  Knowledge — must persist; loss is knowledge loss. Regenerable artefacts are
  Tier 3 — optional persistence.
- **Snapshots and recovery (F:12 §6, §9):** a Relationship Snapshot layer
  (Relationships + Relationship Metadata) participates in the Lattice
  Snapshot; restoration is hierarchical — Assertions, then Relationships,
  then Collections, Engrams, Governance, Exchange, Operational.
- **Open persistence questions (A.6):** whether all relationships persist, some
  are recomputed, can be archived, materialised on demand, or rebuilt from
  source knowledge — bounded by ADR-0118 Determination 10 (relationships must
  persist) and resolved here at storage grade.

What the fabric lacks is the storage contract: how relationship records
represent the ratified field structure, how they reference vocabulary
without embedding meaning, how aliases and deprecated entries survive, what
persistence and history must be preserved, and what status Relationship
Aggregates hold. Without this, every consumer — discovery, lens
interpretation, governance, mesh re-evaluation — must improvise
representation, and the ADR-0119 registry invariants have no enforced
storage form.

## Problem Statement

The ratified relationship model and vocabulary have no ratified storage
representation. Consequently:

1. The sixteen-field relationship structure ratified at responsibility grade
   (ADR-0118 Determination 8) has no storage form, so implementations cannot
   represent relationship records consistently.
2. The ADR-0119 registry invariants — one canonical entry per meaning,
   aliases ≠ canonical entries, deprecated entries retained — have no
   storage model and no reference discipline from relationship records.
3. The alias-candidate state introduced by ADR-0119 (pre-registry asserted
   verbs, synonym proposals) has no representation.
4. Aggregate materialisation is unresolved (F3-OQ10, F12-OQ2): the fabric
   cannot state whether aggregates are authoritative, derived, persisted,
   rebuilt or cached, nor what invariants govern each choice.
5. Persistence and historical requirements are unbounded at storage grade:
   which history must survive, what deprecated vocabulary retention means in
   storage, and how snapshots and hierarchical recovery treat relationships
   and aggregates.
6. Storage invariants needed by successors — independent addressability,
   participant reference integrity, content-independent traversal,
   fabric-wide spanning — are unrecorded, so CAND-0122, CAND-0126, CAND-0128,
   CAND-0130 and CAND-0137 cannot author against a stable contract.

The problem is therefore not how relationships are stewarded — ADR-0118 — or
what they mean — ADR-0119 — but **how ratified relationship semantics are
represented and persisted without storage redefining meaning**.

## Decision Drivers

- **DD-1 — ADR-0118 immutable constraints.** Relationships are independent
  first-class artefacts (storage must preserve independent addressability);
  relationships evolve while Assertions remain unchanged (storage must not
  create hidden coupling between relationship records and participant
  content); the ratified 16-field responsibility table is the normative
  field structure.
- **DD-2 — ADR-0119 immutable invariants.** One canonical entry per meaning;
  aliases ≠ canonical entries; the registry owns meaning while lenses own
  preference; deprecated vocabulary is retained for historical interpretation.
- **DD-3 — F:3.14 / F:1 §10.** Storage representation is independent of
  relationship stewardship and must not alter the conceptual model.
- **DD-4 — F:3.13 / F:12.9.** Aggregates are operational optimisation
  structures, never replacements for first-class Relationships; their
  materialisation strategy is reserved to this ADR (F3-OQ10, F12-OQ2).
- **DD-5 — F:12.3 tier discipline.** Relationships are Tier 1 — must persist;
  persistence requirements vary by consequence of loss.
- **DD-6 — F:12 §6/§9.** Snapshots include a Relationship Snapshot layer;
  recovery is hierarchical with relationships restored after Assertions and
  before later layers.
- **DD-7 — Concept-grade consumption.** Per ECOS-F-04 sequencing note 1,
  operational persistence treatment (CAND-0143/0144) is consumed at concept
  grade only; this ADR fixes architectural storage invariants, not
  operational mechanisms.
- **DD-8 — Technology neutrality.** Storage engines, graph products and
  physical technologies remain out of scope; the ADR ratifies
  representation responsibilities and invariants, not implementations.

## Options Considered

**OC-1 — Storage as semantic authority.** The stored record *is* the
relationship; storage-level definitions (field values, type strings) carry
the semantics directly, with the conceptual model treated as documentation.
Rejected: collapses F:3.14's independence ruling; storage would redefine
meaning, violating the ADR-0119 boundary that the registry owns meaning and
making every storage migration a semantic amendment.

**OC-2 — Representation subordinated to ratified semantics (selected).**
Storage represents the ratified field structure through references and
records; semantics remain owned by ADR-0118/ADR-0119 and their registries;
storage carries invariants that *preserve* rather than define meaning.

**OC-3 — Aggregates as canonical store.** Per-artefact aggregate structures
are the primary storage; relationship records are derived views over them.
Rejected: inverts the ratified model — F:3.13 and F:1 §10 rule that
aggregates never replace first-class Relationships; it would also break
independent addressability of relationships and couple relationship
evolution to participant-side structures.

**OC-4 — No dedicated registry storage.** Vocabulary lives only in code or
configuration; relationships store type strings directly. Rejected:
eliminates the ADR-0119 registry invariants (one entry per meaning, alias
reconciliation, deprecated-entry retention) at storage level, invites
fragmentation, and makes vocabulary evolution unrecordable.

**OC-5 — Full recomputation regime.** Nothing persists except participant
artefacts; relationships and vocabulary are recomputed on demand from source
knowledge. Rejected: contradicts F:12.3 (Relationships are Tier 1 — must
persist; loss is knowledge loss) and F:12.4's A.6 bounding in ADR-0118
Determination 10; emergent relationship meaning is not derivable from source
content alone (F:1 §10 — emergent relationships "may not be explicitly
stated anywhere").

## Decision

Relationship storage is **representation subordinated to ratified semantics**.
Nine determinations follow.

### Determination 1 — Storage Principles

Relationship storage distinguishes four classes of information:

```text
Stored (canonical)     Relationship records and vocabulary
                       registry entries. The authoritative
                       representation of ratified semantics.
                       Loss is knowledge loss (Tier 1).

Referenced             Participants, vocabulary entries, evidence
                       and lineage targets. Held as references,
                       never embedded copies carrying semantics.

Derived                Relationship Aggregates, participation
                       indexes, caches. Reconstructible
                       optimisation structures. Never authoritative.

Non-authoritative      Locally cached names, display forms and
                       presentation data. No semantic weight;
                       always resolvable to an authoritative
                       source.
```

Ratified positions:

1. **Storage represents; it does not define.** Every stored value either
   represents ratified semantics (per ADR-0118's field responsibilities) or
   references an authoritative source. No storage construct introduces
   relationship meaning (F:3.14).
2. **References over embedding.** Participants, vocabulary entries, evidence
   and lineage are stored as references. This preserves ADR-0118
   Determination 2 (participants referenced, never embedded) and prevents
   hidden coupling between relationship records and participant content —
   the storage form of "relationships evolve; Assertions remain unchanged".
3. **Canonical means addressable.** A relationship record is canonically
   stored exactly once and is independently addressable by its global
   identity (ADR-0118 Determination 1). Denormalised copies for performance
   are derived or non-authoritative by definition.
4. **What is derived is always rebuildable.** Any derived structure must be
   reconstructible from canonical records (Determination 7).

### Determination 2 — Relationship Record Representation

The relationship record represents the ADR-0118 Determination 8 field
structure at responsibility grade. Storage responsibilities, not technology:

| Field | Storage Responsibility |
| --- | --- |
| **Id** | Globally unique, independently addressable relationship identifier; stable for the life of the record |
| **Type** | A **vocabulary reference** to an ADR-0119 registry entry (Determination 3) — never a bare semantic string carrying meaning |
| **Participants** | Ordered participant references; each reference carries participant identity and participant class (Assertion / Relationship / Engram / future fabric structure); referenced, never embedded (ADR-0118 Determination 2) |
| **Relationship Acceptance State** | The relationship's standing per ADR-0118 Determination 8. The Addendum B field name "Fact Status" is **not** used as the storage field name; storage names follow ratified semantics, so a relationship record has no Fact Status field |
| **Confidence** | The relationship's epistemic state (ADR-0118 Determination 4); Relationship Confidence is relationship state, never Fact Status |
| **Strength** | Structural significance (ADR-0118 Determination 5); stored separately from Confidence |
| **Evidence** | References to supporting Assertions, Relationships or Engrams (F3-D5: relationship state, not Knowledge) |
| **Provenance** | Mandatory per ADR-0118 Determination 10: origin class (Content Derived / Understanding Derived / Synaptic Derived / User Created) and classification actor (Human Classified / AI Classified), plus free-form origin detail such as pre-registry asserted verbs (Determination 4 below) |
| **Authority** | The authority responsible for accepting the relationship (System / Governance / User / External Authority); recorded by Synaptic, accepted-by attribution is Governance's |
| **Behaviour** | The relationship's lifecycle discipline (Static / Governed / Adaptive / Experiential per the working model); distinct from ADR-0117 Assertion behaviour profiles |
| **Lifecycle** | Current lifecycle stage per ADR-0118 Determination 8, plus the event history that produced it (Determination 6) |
| **Classification** | Classification status: Automatic / Human Reviewed / Governed / Ratified (F:3 §10) |
| **Perspective Context** | References to Perspectives that influenced creation or classification (F3-D8: contributed, never owned); stored as context references, never as preference state |
| **Derived From** | Lineage references: the Assertions, Relationships or Engrams from which the relationship derives (ADR-0118 Determination 9) |
| **Contradictions** | References to contradicting relationships (ADR-0118 Determination 6); contradiction participants remain in the fabric — no deletion events |
| **Metadata** | Extension area; may not carry semantic authority or shadow any ratified field |

Ratified positions:

1. **Field names follow ratified semantics.** Where the Addendum B working
   model and ratified semantics differ, ratified semantics govern storage
   naming and content. The working model's "Fact Status" field is stored as
   Relationship Acceptance State (ADR-0118 Determination 8's ratified
   correction).
2. **No implementation representation is ratified beyond responsibilities.**
   Serialisation, physical layout and encoding remain implementation
   concerns (ADR-0118 Determination 8).
3. **Polymorphic participant references are first-class.** A participant
   reference must be self-describing as to artefact class, supporting
   ADR-0118 Determination 2's polymorphic participation and future fabric
   structures without schema redesign.
4. **Records are steward-complete.** Every Synaptic-owned concern ratified in
   ADR-0118 has a storage home in the record; nothing Synaptic owns is
   stored outside the relationship record's canonical form.

### Determination 3 — Vocabulary Reference Model

Relationship records reference ADR-0119 registry entries; they do not carry
vocabulary semantics.

1. **Canonical type references.** The record's Type field stores a reference
   to a registry entry identity — the stable identifier of the canonical
   entry. The reference is to the entry, not to a spelling, a layer or a
   designation; layer (Core/Extended/Emergent) and designation (Core/
   Reserved) are registry metadata, never record metadata.
2. **Lookup discipline.** Interpretation of a relationship's meaning resolves
   through the registry at interpretation time. Any locally cached name or
   display form on a relationship record is non-authoritative presentation
   data (Determination 1) and carries no semantic weight; two records
   referencing the same entry are the same meaning regardless of any cached
   spelling.
3. **Reference integrity.** A stored relationship record must not reference a
   non-existent registry entry. A relationship whose asserted verb is not yet
   a registry entry is never stored referencing an unadmitted value — it is
   stored under the `related_to` fallback with the asserted verb preserved in
   provenance (ADR-0119 Determination 5, position 4).
4. **Versioning expectations.** Registry entries are semantically stable:
   semantic evolution creates new entries or deprecates existing ones — it
   never mutates an entry's meaning in place (ADR-0119 Determination 6).
   Relationship records therefore need no per-record type versioning: the
   entry identity remains valid across deprecation because deprecated entries
   are retained. Where the fabric later reclassifies a relationship to a
   different type, that occurs through the relationship lifecycle as a new
   recorded state — not through silent reference mutation.
5. **Registry resolution is authoritative.** Where a cached form and the
   registry disagree, the registry governs. Storage never arbitrates
   vocabulary disputes (ADR-0119 Determination 7).

### Determination 4 — Alias Representation

Aliases are registry-internal structures and never relationship-record
values.

1. **Alias storage.** An alias is stored as a registry record that maps an
   alternate form to exactly one canonical entry. Aliases carry no semantic
   facets of their own; interpretation always resolves through the canonical
   entry.
2. **Canonical resolution.** Alias-to-canonical resolution must be
   deterministic and unambiguous: each alias maps to exactly one canonical
   entry (ADR-0119 Determination 4, position 6). An alias is never stored as
   — or resolvable to the effect of — a canonical entry, preserving ADR-0119's
   "aliases ≠ canonical entries" invariant in storage.
3. **Alias lifecycle.** An alias's lifecycle follows its canonical entry:
   deprecating a canonical entry retires its aliases for new use while
   retaining them for historical interpretation. Aliases may be added,
   reconciled or retired through the ADR-0119 governance pipeline; storage
   records alias state, never adjudicates it.
4. **Alias candidates.** Pre-registry asserted verbs and synonym proposals
   exist in **candidate state**: stored in the registry's candidate area —
   not as entries, not as aliases, not as record type values. The asserted
   verb on an individual relationship is preserved in that record's
   provenance (Determination 2), so candidate rejection never loses the
   historical form.
5. **No duplicate canonical entries.** Storage enforces the one-entry-per-
   meaning invariant structurally: the registry's canonical-entry space
   admits exactly one entry per accepted meaning, with all competing forms
   held as aliases or candidates (ADR-0119 Determination 4, position 5).

### Determination 5 — Registry Representation

The vocabulary registry is persisted structure with its own storage model,
distinct from relationship records.

1. **Registry contents.** Storage represents: canonical entries (with their
   five semantic facets — Definition, Purpose, Interpretation, Expected
   Usage, Governance Expectations); designations (Core / Reserved) and layer
   (Core / Extended / Emergent) as registry metadata; alias records;
   deprecated entries retained for historical interpretation; and candidate
   entries (proposals, discovered candidates, alias candidates) not yet
   admitted.
2. **Registry persistence class.** The registry is **Tier 1**: it is the
   canonical definition of relationship meaning; registry loss is meaning
   loss for every dependent relationship record (F:12.3's consequence-of-loss
   principle applied to the registry's role per ADR-0115 — RegistryHub owns
   canonical definitions).
3. **Ownership boundary preserved in storage.** Storage of the registry does
   not transfer ADR-0119 ownership: RegistryHub stewards canonical
   definitions, Governance determines acceptance, Synaptic stewards usage
   and classification (ADR-0119 Determination 4). Storage enforces the
   structure; it never performs governance.
4. **Entry immutability discipline.** Accepted entries are semantically
   immutable; changes are expressed as new entries, deprecation, or alias
   reconciliation — never as in-place semantic mutation. Registry change
   history is retained, consistent with the governance pipeline's
   explainability requirements.
5. **Reserved designations are storage-enforced.** A Reserved entry's
   semantics may not be altered, competing entries may not be admitted
   against it, and aliases may not redirect its meaning — storage rejects
   rather than silently permits (ADR-0119 Determination 2, position 2).

### Determination 6 — Persistence and Historical Integrity

1. **Relationships are Tier 1.** Every accepted relationship record must
   persist (F:12.3); loss is knowledge loss. This bounds A.6: relationships
   are not recomputed from source knowledge as a persistence strategy —
   emergent relationship meaning is not derivable from content alone
   (F:1 §10).
2. **Relationship history is preserved.** The record retains the history
   that explains its present: lifecycle events, acceptance-state evolution
   (consistent with ADR-0117's status-history discipline as consumed by
   ADR-0118 Determination 8), confidence evolution (retained where it forms
   part of the lifecycle history; whether confidence changes are mandatory
   events is a relationship-semantics ruling under ADR-0118, not a storage
   ruling), supersession and lineage chains (ADR-0118 Determination 9), and
   classification changes. Current state alone is insufficient storage.
3. **Deprecated vocabulary survives.** Deprecated registry entries and their
   aliases are retained indefinitely for historical interpretation
   (ADR-0119 Determination 6); storage provides no expiry path for entries
   referenced by surviving relationship records.
4. **Supersession chains are unbroken.** Supersession and Derived From
   lineage must remain traversable across the full retained history —
   ADR-0118 Determination 9's lineage semantics depend on storage not
   pruning chain members while successors exist.
5. **Snapshots include relationships.** The Relationship Snapshot layer
   (Relationships + Relationship Metadata, F:12 §6) participates in the
   Lattice Snapshot. Snapshots are a persistence and recovery mechanism, not
   a semantic authority; a snapshot's relationship content is canonical
   record content, unmodified.
6. **Recovery is hierarchical.** Relationship records restore after
   Assertions and before Collections, Engrams, Governance and Exchange state
   (F:12.8). Storage must support this ordering: participant references
   resolve against already-restored knowledge where applicable, and
   references to not-yet-restored or remotely resident structures are
   validated after restoration completes, not during.
7. **Archived relationships retain interpretability.** Where lifecycle moves
   a relationship to Archived, the record (with history) remains stored and
   interpretable; archival is a lifecycle state, not a deletion event.

### Determination 7 — Relationship Aggregates (Resolution of F3-OQ10 / F12-OQ2)

Relationship Aggregates are **derived, non-authoritative, rebuildable
operational structures**.

1. **Classification.** Aggregates are derived (Determination 1): operational
   optimisation structures maintained by Synaptic for lookup, traversal,
   recovery and scale performance (F:3.13, F:12.9). They are never
   canonical, never authoritative, and never a storage prerequisite for
   relationship correctness.
2. **Ownership.** Synaptic owns aggregate stewardship as an operational
   concern. Aggregates are attached to participant artefacts (e.g.
   `ASSERT-01-REL` for ASSERT-01) but grant no ownership over, and no
   semantic authority on, the participant or the relationships indexed.
3. **The rebuildability invariant (resolves F3-OQ10).** An aggregate must be
   fully reconstructible from canonical relationship records at any time.
   This invariant governs all materialisation choices: an aggregate **may**
   be persisted, cached, snapshotted, rebuilt on demand, or any combination —
   the choice is operational and may vary by deployment — provided that:
   - the aggregate is never treated as authoritative or completeness-bearing;
   - aggregate loss or staleness never loses knowledge and never blocks
     canonical restoration;
   - staleness is detectable (e.g. the working model's Last Rebuilt marker)
     and repairable by rebuild from canonical records.
4. **Snapshot posture.** Aggregates may be included in snapshots purely as
   acceleration. In recovery, aggregates restore last — after the
   Operational tier in F:12.8's sequence — or are rebuilt from restored
   canonical records; they are never a restoration dependency of canonical
   content.
5. **No conceptual alteration.** Aggregate existence, structure or
   maintenance never alters the conceptual relationship model, participation
   semantics or vocabulary (F:3.13, F:1 §10). An aggregate inconsistency is
   an operational defect, never a semantic statement.
6. **Update coupling is bounded.** Relationship creation and evolution may
   update source and destination aggregates (Addendum B operational
   behaviour), but aggregate update failure never fails or rolls back
   canonical relationship persistence: canonical writes succeed
   independently; aggregates converge by rebuild.

### Determination 8 — Storage Invariants and Successor Consumption

The storage contract successors consume:

1. **Independent addressability.** Every relationship record is resolvable by
   its global identity alone, without resolving participants, collections or
   context (ADR-0118 Determination 1). Relationship identity is fabric-
   scoped, never collection- or node-scoped (F:3 §13 — relationships span
   Collections, Domains and Mesh Nodes).
2. **Participant reference integrity.** Participant references are globally
   resolvable identities with self-describing artefact class. Residency or
   local presence of a participant is an operational/hydration concern, not
   a structural validity condition — the fabric traverses relationships
   independently of participant content (F3-D7).
3. **Content-independent traversal support.** Storage must allow traversal
   over relationship records — identity, participants, type reference,
   state — without resolving participant content (F3-D7). Traversal
   behaviour itself remains CAND-0130's.
4. **Vocabulary reference integrity.** Type references resolve to registry
   entries; unadmitted values are unstorable as types (Determination 3).
5. **Preference separation.** Perspective Context is stored as context
   references; preference and weighting state has no home in relationship
   records or registry entries — lenses own preference (ADR-0119
   Determination 7). CAND-0122 authors preference storage against this
   boundary without redefining it.
6. **Consumption map.**
   - **CAND-0122 (Perspective & Lens Registry):** consumes Perspective
     Context references, non-authoritative cached names, and the
     registry/record separation; authors preference and lens-configuration
     storage.
   - **CAND-0126 (Governance Stewardship):** consumes acceptance-state
     history, Authority and Classification storage as the recording surface
     governance acts against; authors governance policy mechanics.
   - **CAND-0128 (Collection Model):** consumes fabric-scoped relationship
     identity (collection membership is never stored on relationship
     records); authors collection semantics.
   - **CAND-0130 (Discovery Model):** consumes Classification status, the
     `related_to` fallback discipline, and content-independent traversal
     support; authors discovery and classification behaviour.
   - **CAND-0137 (Mesh Re-Evaluation and Contradiction):** consumes
     Contradictions references, fabric-scoped identity and traversal
     invariants; authors re-evaluation and contradiction behaviour.
7. **No successor redefinition.** Successors refine storage-facing surfaces
   named here; none may redefine record structure, registry invariants or
   the aggregate classification without amendment to this ADR.

### Determination 9 — Storage Boundaries

Representation is not semantics. The boundary is enforced in both directions:

1. **Storage cannot redefine meaning.** No stored value, name, encoding or
   structure constitutes relationship meaning; meaning is ratified by
   ADR-0118 (semantics) and ADR-0119 (vocabulary) and only represented here.
   Where storage and ratified semantics appear to conflict, ratified
   semantics govern and storage is defective.
2. **Ratified semantics cannot be altered by storage evolution.** Migration,
   reindexing, re-aggregation and schema evolution are representation
   changes with no semantic effect; they never constitute relationship
   lifecycle events, vocabulary changes or governance acts.
3. **Boundary with ADR-0118.** ADR-0118 owns relationship semantics,
   lifecycle, state and stewardship; this ADR owns their representation.
   Storage responsibilities in Determination 2 are derived from, and
   subordinate to, ADR-0118's field responsibility table.
4. **Boundary with ADR-0119.** ADR-0119 owns vocabulary semantics,
   governance and evolution; this ADR owns registry and alias storage and
   the reference model. Storage enforces ADR-0119's invariants structurally
   (Determination 5) but performs none of its governance.
5. **Boundary with the conceptual model.** Aggregates, indexes and caches
   are invisible to semantics by construction (Determination 7): their
   presence, absence, staleness or failure has no semantic consequence.

## Non-Goals

This ADR does not define:

- **Relationship meaning, vocabulary semantics, governance semantics,
  acceptance-state semantics, confidence, strength or lifecycle** — owned by
  ADR-0118 and ADR-0119; represented here, never redefined.
- **Perspective semantics, lens behaviour or preference behaviour** —
  CAND-0122. Preference storage is explicitly excluded from relationship
  records and registry entries (Determination 8, position 5).
- **Governance workflows, RBAC or acceptance mechanics** — CAND-0126.
- **Discovery, classification or correlation algorithms** — CAND-0130.
- **Collection membership, visibility or governance** — CAND-0128.
- **Mesh re-evaluation behaviour or contradiction resolution** — CAND-0137.
- **Database products, storage engines, graph products, serialisation
  formats or physical technologies** — implementation remains out of scope;
  aggregate materialisation mechanics (caching strategy, rebuild scheduling,
  snapshot cadence) are operational concerns for CAND-0143/0144, bounded by
  the rebuildability invariant.
- **Operational persistence treatment** — backup cadence, retention
  scheduling and operational durability mechanisms are consumed at concept
  grade from F:12 and detailed by CAND-0143/0144.

## Consequences

### Benefits

- **A stable storage contract.** Successors author against named invariants
  (addressability, reference integrity, rebuildability) rather than
  improvising representation.
- **Registry invariants become enforceable.** One-entry-per-meaning,
  aliases ≠ canonical entries, deprecated-entry retention and Reserved
  protection are structural properties, not conventions.
- **Performance without semantic risk.** Aggregates and caches accelerate
  the fabric while being architecturally incapable of altering meaning.
- **Loss tolerance is explicit.** Tier classification distinguishes what
  must survive (records, registry, history) from what may be rebuilt
  (aggregates), aligning persistence cost with consequence of loss
  (F:12.3).
- **Historical interpretability.** Relationship history, supersession
  chains and deprecated vocabulary remain interpretable indefinitely,
  preserving ADR-0118 lineage semantics and ADR-0117-aligned status
  history.

### Costs

- **Reference indirection.** Every type interpretation resolves through the
  registry; hot paths require registry availability or disciplined caching
  of non-authoritative forms.
- **History retention burden.** Preserving relationship history, registry
  change history and deprecated entries indefinitely grows storage beyond
  current-state needs.
- **Aggregate consistency management.** Deriving aggregates permits
  staleness, so deployments must detect and repair divergence — an
  operational cost accepted in exchange for decoupled canonical writes.
- **Dual structure maintenance.** Records and registry are separate
  persisted structures with separate integrity rules.

### Trade-offs

- **Correctness over convenience.** Storing references rather than embedded
  semantics costs resolution latency and buys semantic stability under
  vocabulary evolution — the same trade ADR-0116 made for Assertions.
- **Derived optimism.** Permitting stale aggregates trades momentary
  read accuracy for write decoupling and rebuildability; the invariant
  makes staleness safe rather than preventing it.

## Risks

| Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- |
| Registry unavailability degrades type interpretation at scale | Medium | Medium | Non-authoritative cached names are explicitly permitted for presentation (Determination 1); resolution semantics remain registry-governed; availability treatment is operational (CAND-0143/0144) |
| Aggregate divergence treated as truth by consumers | Medium | High | Non-authority and rebuildability are ratified invariants (Determination 7); staleness markers and restore-last ordering are mandated; consumers are contractually bound to canonical records |
| History retention growth | High | Medium | Retention scheduling is operational (CAND-0143/0144); the architectural requirement is interpretability, not uniform format — archival states retain history without requiring active-path storage |
| Storage migrations silently altering meaning | Low | High | Determination 9 position 2: representation changes are semantically inert by definition; migrations that would alter ratified field content are semantic amendments and out of storage's authority |
| Participant reference integrity across mesh partitions | Medium | Medium | Structural validity is decoupled from residency (Determination 8, position 2); post-restoration validation and F3-D7 content-independent traversal bound the exposure |
| Field-naming drift reintroducing "Fact Status" for relationships | Low | High | Determination 2, position 1 names the correction explicitly; review and implementation checklists carry it forward |

## Alternatives Rejected

**AR-1 — Storage as semantic authority (OC-1).** Rejected because it
collapses F:3.14's independence ruling: storage definitions would carry
meaning, making storage migration a semantic act and every storage defect a
semantic defect. The ratified boundary — the registry owns meaning — requires
representation that cannot redefine it.

**AR-2 — Aggregates as canonical store (OC-3).** Rejected because it inverts
the ratified model: F:3.13 and F:1 §10 rule that aggregates never replace
first-class Relationships. Aggregate-canonical storage would break
independent addressability, couple relationship evolution to participant-side
structures (contradicting ADR-0118 Determination 3), and make aggregate loss
knowledge loss — contradicting F:12.3's tiering.

**AR-3 — No dedicated registry storage (OC-4).** Rejected because type
strings stored directly on records cannot preserve the ADR-0119 invariants:
one entry per meaning, alias reconciliation, deprecated-entry retention and
Reserved protection all require a persisted registry to exist as structure.
Configuration-resident vocabulary would also fragment across deployments —
the exact synonym fragmentation ADR-0119's alias model prevents.

**AR-4 — Full recomputation regime (OC-5).** Rejected because F:12.3 classes
Relationships as Tier 1 — must persist, with knowledge loss as the failure
impact — and because emergent relationships are not derivable from source
content (F:1 §10): recomputation cannot reconstruct meaning that was never
stated anywhere. ADR-0118 Determination 10 already bounded A.6 against this
outcome.

**AR-5 — Semantic versioning on relationship type references.** Considered
for per-record type version tracking and rejected: registry entries are
semantically immutable and deprecated entries are retained, so entry identity
alone preserves interpretability across evolution (Determination 3,
position 4). Per-record versioning would duplicate registry history onto
every record, adding write cost and drift risk for no interpretive gain.

## Follow-On Considerations

- **CAND-0122 (Perspective and Lens Registry Model).** Authors preference and
  lens-configuration storage against Determination 8's preference separation:
  Perspective Context references on records, preference state held by lenses,
  cached names non-authoritative. Vocabulary Conflict reconciliation remains
  interpretation-layer.
- **CAND-0126 (Governance Stewardship Model).** Consumes acceptance-state
  history, Authority and Classification storage as the recording surface;
  authors per-type policy mechanics and acceptance workflows without
  redefining the storage structure.
- **CAND-0128 (Collection Model).** Consumes fabric-scoped relationship
  identity: collection membership is never stored on relationship records;
  collection relationships (`contains`, `related_to` — F8-OQ4) are ordinary
  records with ordinary vocabulary references.
- **CAND-0130 (Discovery Model).** Consumes Classification status, the
  `related_to` fallback and content-independent traversal support; authors
  discovery and classification behaviour, including curation-signal
  surfacing for persistent `related_to` records.
- **CAND-0137 (Mesh Re-Evaluation and Contradiction).** Consumes
  Contradictions references and traversal invariants; authors re-evaluation
  and cross-mesh contradiction behaviour without redefining record
  structure.
- **CAND-0143/0144 (Operations).** Consume the Tier 1 classification, the
  rebuildability invariant and the restore-last aggregate posture; author
  backup cadence, retention scheduling, aggregate rebuild mechanics and
  operational durability. This ADR's invariants bind; their mechanisms are
  operational.
