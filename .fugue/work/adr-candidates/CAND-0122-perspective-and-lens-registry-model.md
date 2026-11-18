**Candidate Number:** CAND-0122
**Status:** Dispositioned
**Created:** 2026-11-11
**Provenance:**
  Origin: programme (ECOS-F — ECOS-ecosystem-expansion)
  Source Refs:
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; Knowledge Fabric vocabulary)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions canonical; One Assertion, Many Interpretations; canonical knowledge principle)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status ladder; Canonical Confidence distinct from Perspective/Understanding/Relationship/Governance Confidence; challenge discipline: challenge → review, never direct demotion)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationship identity and independence; Relationship Confidence and Strength as Synaptic state; Relationship Acceptance State; contradiction → evidence → review; record responsibility table incl. Classification and Perspective Context fields; Perspective Context contributed-never-owned (F3-D8); independence principle — relationships evolve, Assertions unchanged)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — registry-owns-meaning / lenses-own-preference boundary, Determination 7; lens vocabulary fields are configuration referencing registry values; lenses may express Relationship Preference and Weighting over registry types but may not extend or alter type semantics; Vocabulary Conflict is registry reconciliation, never produces competing canonical entries; suppliers never own relationships)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — Perspective Context stored on relationship records as context references, never preference state; vocabulary references resolve through the registry, cached names non-authoritative; storage represents, never defines; Follow-On successor guidance to CAND-0122: author preference and lens-configuration positioning against the preference separation, keep Vocabulary Conflict reconciliation at the interpretation layer)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0122 entry — tripartite distinction settled; F4-OQ5 and F4-OQ2 closed; lens execution Provisionally Accepted; lens and perspective data models Provisional; Perspective inheritance Open (F4-OQ6 / F4-FC2); Perspective conflict resolution deferred to Governance (F4-FC3); scope: RegistryHub stewardship, Synthesis consumption, governance rules; dependencies incl. CAND-0126 and RegistryHub artefact model)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (Perspective/Lens family assignment; keep-independent rulings)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (CAND-0122 dependencies on 0118/0119/0120; consumers 0123/0124/0126/0130/0137)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (Wave 2 positioning; sequencing)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - `.fugue/work/adr-candidates/CAND-0121-relationship-storage-representation-readiness-determination.md` (Output 6 Successor Guidance to CAND-0122: Reference Consumption Rules, Canonical Record Boundaries, Perspective Context References, Aggregate Consumption Rules)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/perspective-model.md` (F:4 — §4.1/4.2 Perspective-as-why and Lens-as-how with lens configuration fields (Goals, Filters, Vocabulary, Relationship Preferences, Fact Thresholds, Confidence Thresholds); §4.4 lens composition order as part of the deterministic definition, composition modes (Additive/Override/Merge/Protected) as governance concerns, lens governance fields, "Lens describes how Understanding should occur"; §4.5 Lens ≠ Knowledge ≠ Understanding tripartite distinction — lenses may be Persisted/Versioned/Governed/Shared/Composed without becoming Knowledge Artefacts; §4.6 Compound Lens = execution pipeline, not inheritance; §4.10 Vocabulary Conflict — interpretation-level conflict, Knowledge Preservation Principle, five conflict classes, six resolution modes, constraint accumulation; §4.12 Lens data model (candidate structure); §4.15 Lens Lifecycle Draft→Review→Approved→Active→Superseded→Archived, immutable versions, Lens Behaviour = Understanding Behaviour, engram impact, compound-lens dependency tracking, Historical Reproducibility; §4.16 Lenses as governed Registry Artefacts; §4.17 Perspective Definition as executable registry representation, Perspective data model (candidate structure), many-to-many principle, hierarchy Paradigm→Perspective→Lens Chain→Understanding→Engram→Assertions+Relationships; §4.18 Engram belongs to exactly one Perspective, may exist without one; §4.19 lens reuse across Perspectives without coupling; §4.20 Perspective Lifecycle and separate version governance; Open Questions F4-OQ1…OQ6, Findings F4-FC2…FC4)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/synaptic-model.md` (Synaptic relationship stewardship boundaries consumed by the interpretation layer)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2 stewardship split)
    - ECOS-F ADR Authoring Commission — CAND-0122 Perspective and Lens Registry Model (architect direction, 2026-11-11) — authorising commission; directs the ten required outcomes, four immutable architectural constraints, explicit non-goals and AC-01…AC-10; the reviewed ECOS-F extraction package (ECOS-F-01…05) fulfils the analysis-package role for this commission
  Disposition Authority: external — recorded when dispositioned

# CAND-0122 — Perspective and Lens Registry Model

## Status

**Dispositioned.** Ratified and promoted as ADR-0121 (Perspective and Lens
Registry Model) within `docs/adr/` by the ECOS-F Architecture Authority on
2026-11-11 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED). Quality
review 49/50 PASS (DR-01 PASS, Minor finding F-1 remediated during
authoring); readiness determination Category C. This candidate is retained
as the historical working record; the authoritative corpus document is
`docs/adr/ADR-0121-perspective-and-lens-registry-model.md`. F4-OQ4
(Paradigm) and F4-FC4 (Chord representation) remain deliberately deferred.

## Context

The relationship architecture is ratified:

```text
ADR-0118   Relationship Model        — what Relationships are
ADR-0119   Relationship Vocabulary   — what Relationships mean
ADR-0120   Relationship Storage      — how Relationships are represented
```

ADR-0119 ratifies the boundary on which this ADR is built:

```text
Registry owns meaning.
Lenses own preference.
```

The interpretation layer remains unmodelled. The Shared Understanding
supplies its substrate:

- **Why and how (F:4.1/F:4.2).** A Perspective is the *why* — the
  interpretive stance or purpose under which knowledge is read. A Lens is
  the *how* — the configured mechanism through which understanding occurs,
  carrying Goals, Filters, Vocabulary configuration, Relationship
  Preferences, Fact Thresholds and Confidence Thresholds.
- **Tripartite distinction (F:4.5).** Assertions are what is known; Engrams
  are what is understood; Lenses are how understanding occurs. A Lens is not
  a Knowledge Artefact and not an Understanding — it may be persisted,
  versioned, governed, shared and composed without ever becoming one.
- **Registry artefacts (F:4.16).** Lenses are governed Registry Artefacts,
  in the same class of governed, canonically defined structures as other
  RegistryHub-stewarded definitions.
- **Perspective Definitions (F:4.17).** A Perspective has an executable
  registry representation — an ordered Lens Chain with purpose, governance,
  scope and lineage. One Perspective assembles many Lenses; one Lens serves
  many Perspectives (many-to-many, F:4.17); Lenses are reused across
  Perspectives without coupling (F:4.19).
- **Conflict as interpretation (F:4.10).** Vocabulary Conflict and its
  sibling conflict classes are interpretation-level events governed by the
  Knowledge Preservation Principle: interpretation may prioritise, weight,
  rank, suppress, hide, promote or deprioritise knowledge — it may never
  remove it. Constraint accumulates; knowledge is not filtered away.
- **Immutable versions (F:4.15).** Lens Behaviour is Understanding
  Behaviour. Every lens change is a new version; versions are immutable and
  retained for replay and audit; the lens version is recorded in resulting
  Engrams for historical reproducibility.
- **Provisional material.** Lens execution flows are Provisionally Accepted
  (F4-OQ2 Closed at review); the lens and perspective data models are
  candidate structures. This ADR elevates them to ratified responsibility
  grade, as ADR-0118 did for the relationship working model.

Unresolved in the source material: perspective inheritance (F4-OQ6, F4-FC2),
perspective conflict resolution routing (F4-FC3), and the deliberately
deferred Paradigm concept (F4-OQ4) and Chord representation (F4-FC4).

## Problem Statement

The Knowledge Fabric ratifies what knowledge is (ADR-0116), how it gains
legitimacy (ADR-0117) and how it connects (ADR-0118) — but not how it is
*interpreted*. Without a ratified interpretation layer:

```text
- No architectural record defines what a Perspective or a Lens is,
  or how they relate to each other and to Knowledge.
- No owner is assigned for interpretation configuration, so
  preference could drift into relationship semantics or registry
  semantics.
- Vocabulary preferences have no ratified representation boundary,
  risking collapse of ADR-0119's preference separation.
- Interpretation conflict has no model, risking interpretation
  events that mutate knowledge instead of constraining views.
- Lens evolution is unversioned, destroying historical
  reproducibility of Understanding.
- Successor ADRs (Engram, Understanding, Governance, Discovery)
  have no interpretation contract to consume.
```

The ADR must establish the interpretation layer without redefining
relationships, vocabulary, storage, governance workflows or understanding
execution — all owned elsewhere.

## Decision Drivers

1. **Preference separation (ADR-0119).** Registry owns meaning; lenses own
   preference. Lenses configure; they never define.
2. **Immutable inputs (ADR-0120).** Perspective Context on relationship
   records is context references, never preference ownership; vocabulary
   references resolve through the registry; cached forms are
   non-authoritative.
3. **Knowledge preservation (F:4.10).** Interpretation constrains views; it
   never removes, invalidates or demotes knowledge. ADR-0117 challenge
   discipline and ADR-0118 contradiction discipline remain untouched.
4. **Synaptic ownership (ADR-0118).** Relationships remain Synaptic-owned;
   interpretation never transfers relationship ownership.
5. **Determinism and reproducibility (F:4.4, F:4.15).** Composition order is
   part of the deterministic definition; versions are immutable; versions
   are recorded in resulting Engrams.
6. **Registry stewardship (F:4.16, ADR-0115).** Lenses and Perspectives are
   governed Registry Artefacts; RegistryHub stewards canonical definitions;
   Governance determines approval and acceptance.
7. **Lens execution is settled.** F4-OQ2 (flow types) and F4-OQ5 (registry
   artefact status) are closed at review; execution mechanics belong to
   CAND-0124, not here.
8. **Honest provenance.** Candidate-grade data models are elevated to
   responsibility grade with the elevation recorded, not silently asserted.

## Options Considered

**OC-1 — Lenses as Knowledge Artefacts.** Treat lenses as first-class
knowledge with their own Fact Status. Rejected: directly contradicts F:4.5's
tripartite distinction; a lens would then need its own acceptance ladder,
polluting ADR-0117's knowledge governance with configuration governance and
making every lens edit a knowledge event.

**OC-2 — Lenses and Perspectives as governed Registry Artefacts (selected).**
Both are canonical, versioned, RegistryHub-stewarded definitions —
configuration, not knowledge. Semantics stay owned by the registry (ADR-0119),
understanding stays owned by the Understanding layer (CAND-0124), and the
tripartite distinction survives intact.

**OC-3 — Merge Perspective and Lens.** One artefact carrying both purpose and
configuration. Rejected: F:4.17's hierarchy requires Perspective (why) and
Lens Chain (how) to be independently governable and separately versioned
(F:4.20); merging couples purpose evolution to configuration evolution and
destroys cross-Perspective lens reuse (F:4.19).

**OC-4 — Mutable lens configuration.** Lenses edited in place, with history
kept informally. Rejected: violates F:4.15 — Lens Behaviour is Understanding
Behaviour; mutable configuration destroys historical reproducibility of
Engrams and makes replay and audit impossible. Immutable versions are the
ratified discipline.

**OC-5 — Preferences stored on records or in the registry.** Relationship
preferences materialised as fields on relationship records or as registry
entries. Rejected by two ratified boundaries at once: ADR-0119 Determination 7
(held by lenses) and ADR-0120 (Perspective Context on records is context
references, never preference state); registry entries would create competing
canonical meanings.

**OC-6 — Structural perspective inheritance as the reuse model.** Perspectives
inherit from parent Perspectives, overriding lens chains. Rejected: F:4.6
rules that composition is "not inheritance, an execution pipeline", and the
register records inheritance as Open (F4-OQ6/F4-FC2) precisely because
composition already provides powerful reuse. Inheritance adds a second reuse
mechanism with unmodelled override semantics.

## Decision

Interpretation is **governed configuration in service of understanding**:
Perspectives and Lenses are canonical, versioned Registry Artefacts that own
preference and interpretive context, never meaning and never knowledge. Ten
determinations follow.

### Determination 1 — Perspective and Lens Identity

```text
Perspective  = why      the interpretive stance or purpose
Lens         = how      the configured mechanism of understanding
Assertion    = what     is known            (ADR-0116)
Engram       = what     is understood       (CAND-0123)
Lens         = how      understanding occurs
```

Ratified positions:

1. **The tripartite distinction is ratified.** A Lens is not a Knowledge
   Artefact and not an Understanding (F:4.5). It may be persisted, versioned,
   governed, shared and composed without becoming knowledge. No lens or
   perspective state ever acquires Fact Status, Canonical Confidence or any
   ADR-0117 epistemic property.
2. **Perspective Definition is the executable registry form.** A Perspective
   is registered as an executable representation assembling an ordered Lens
   Chain, with identity, purpose, governance rules, scope, lifecycle, lineage
   and metadata (F:4.17 candidate structure, elevated to responsibility
   grade). The composition order is part of the deterministic definition
   (F:4.4).
3. **Many-to-many participation.** One Perspective assembles many Lenses;
   one Lens serves many Perspectives (F:4.17). Lenses are reused across
   Perspectives without coupling (F:4.19): reuse does not create ownership,
   dependency or lifecycle coupling between Perspectives.
4. **Exactly-one-Perspective for Engrams.** An Engram belongs to exactly one
   Perspective; Engrams may also exist without a Perspective (F:4.18). This
   is a consumption obligation recorded for CAND-0123; this ADR does not
   define Engram structure.
5. **Hierarchy placement.** The ratified interpretation hierarchy is
   Paradigm (unresolved) → Perspective (why) → Lens Chain (how) →
   Understanding (process) → Engram (what) → Assertions and Relationships
   (knowledge). Paradigm remains deliberately undefined (F4-OQ4 deferred);
   it occupies the hierarchy position but has no ratified model.
6. **Reuse without inheritance (resolution of F4-OQ6 / F4-FC2).** The
   ratified reuse model is lens reuse (F:4.19) plus composition (F:4.6).
   Structural perspective inheritance is **not ratified**: perspectives do
   not inherit from parent perspectives, and no override semantics exist.
   Composition — an explicit, ordered, versioned lens chain — is the sole
   sanctioned reuse and specialisation mechanism. Introducing inheritance
   would require formal amendment of this ADR.

### Determination 2 — Registry Model

Perspectives and Lenses are governed Registry Artefacts (F:4.16) stewarded
by RegistryHub, consistent with ADR-0115's stewardship foundations.

```text
Lens Registry         Canonical definitions of Lenses
Perspective Registry  Canonical definitions of Perspectives
                      (executable Lens Chain representations)
```

Ratified positions:

1. **Identity.** Every Lens and Perspective possesses a globally unique,
   stable identity, independently addressable, with the version as part of
   its identification in use (a perspective *runs* a specific version of
   each lens).
2. **Versioning.** Every change to a Lens or Perspective produces a new
   version; versions are immutable once superseded from Active and are
   retained for replay, audit and historical reproducibility (F:4.15,
   F:4.20).
3. **Discoverability.** Both registries expose their artefacts for
   discovery by consumers (Synthesis, Understanding, Governance, Discovery)
   without transferring ownership; discovery behaviour itself is owned by
   CAND-0130.
4. **Separate governance tracks.** Perspective changes are versioned and
   governed separately from Lens changes (F:4.20): changing a lens does not
   change the perspectives that reference it beyond advancing the referenced
   version; changing a perspective's chain does not change its member
   lenses.
5. **Data model elevation.** The §4.12 lens data model and §4.17 perspective
   data model are adopted at responsibility grade — identity, purpose,
   configuration, governance, scope, lifecycle, lineage and metadata
   responsibilities are ratified; field-level serialisation remains an
   implementation concern. The candidate-grade status of the source models
   is recorded as an elevation with provenance, not silently accepted.

### Determination 3 — Preference Model

Lenses own preference. Preference state lives in lens (and perspective)
configuration — never on knowledge records, never in the registry.

```text
Relationship Preference    Which relationship types a lens
                           prioritises, weights, demotes or
                           filters during interpretation
Relationship Weighting     Relative weight a lens assigns to
                           a referenced relationship type
Interpretation Preference  Fact Thresholds and Confidence
                           Thresholds — selection boundaries
                           for what an interpretation attends to
```

Ratified positions:

1. **Thresholds select; they never modify.** Fact Thresholds reference Fact
   Status values (ADR-0117) as *selection* criteria — which Assertions an
   interpretation attends to. Confidence Thresholds reference confidence
   values as selection boundaries. Neither ever modifies, assigns or demotes
   Fact Status, any confidence class, or Relationship Acceptance State.
2. **Preferences reference registry types.** A Relationship Preference or
   Weighting is expressed over a referenced ADR-0119 registry entry
   (Determination 4); it adds no type semantics and creates no registry
   entries.
3. **Preference is not knowledge state.** Preference state on a lens has no
   epistemic authority; it never appears as a field on Assertions,
   Relationships or Engrams. Relationship records carry only Perspective
   Context references (ADR-0120).
4. **Preference evolution follows lens versioning.** Changing a preference
   changes the lens, producing a new version (Determination 7); prior
   versions remain for reproducibility.

### Determination 4 — Vocabulary Boundaries

Lens vocabulary configuration is **references to registry values**, per
ADR-0119 Determination 7 and ADR-0120's vocabulary reference model.

Ratified positions:

1. **Reference, not definition.** A lens's Vocabulary field stores
   references to registry entry identities. It does not embed semantics,
   spellings with semantic weight, or alternate definitions. Locally cached
   display forms are non-authoritative (ADR-0120).
2. **Lenses may configure.** Within the boundary, lenses may prioritise,
   weight, filter, rank and suppress the *interpretation* of referenced
   types (F:4.10 modes) without altering the types themselves.
3. **Lenses may not extend or self-accept.** A lens can never create,
   rename, redefine or approve a vocabulary entry. New types enter solely
   through the ADR-0119 supplier pipeline with Governance acceptance; a lens
   requiring an unadmitted type references `related_to` per the ADR-0120
   fallback, with the asserted verb preserved in provenance — never as a
   self-declared entry.
4. **Aliases resolve canonically.** Lens vocabulary references resolve to
   canonical entries; alias names may appear only as non-authoritative
   presentation data, if at all.
5. **Vocabulary Conflict stays at reconciliation.** Interpretation-level
   vocabulary conflict is handled by Determination 6; registry-side
   Vocabulary Conflict remains ADR-0119 reconciliation and never produces
   competing canonical entries. The two never mix.

### Determination 5 — Classification Context

Interpretation participates in classification as **context, never
ownership** — the ratified form of F3-D8 (contributed, never owned).

```text
Classification Context   The perspectives that influenced the
                         creation or classification of an artefact
Interpretation Context   The lens configuration in effect during
                         an act of interpretation
Perspective Context      The perspective reference recorded on
                         knowledge records (ADR-0120 field)
```

Ratified positions:

1. **Context references only.** Perspective Context on a relationship record
   is a reference to the influencing Perspective (ADR-0120 Determination 2).
   It records influence; it stores no preference state and carries no
   interpretive authority.
2. **Classification status values are unchanged.** Classification remains
   the ADR-0118/ADR-0120 ratified statuses (Automatic / Human Reviewed /
   Governed / Ratified). Lenses do not introduce new classification states.
3. **Influence is not authority.** A perspective that influenced
   classification does not own, ratify or accept the artefact; acceptance
   authority remains with Governance (ADR-0115), and relationship ownership
   remains with Synaptic (ADR-0118).
4. **Interpretation context is session-bound.** The lens configuration in
   effect during interpretation is recorded where reproducibility requires
   it (Determination 7 — lens and perspective versions in resulting
   Engrams), not on the knowledge itself.

### Determination 6 — Conflict Model

Conflict is an **interpretation event**, not a knowledge event (F:4.10).
Resolution routes by conflict class.

Ratified positions:

1. **Conflict classes.** Five classes are ratified:
   ```text
   Vocabulary Conflict       Competing or ambiguous vocabulary
                             configuration across lenses
   Significance Conflict     Competing significance or priority
                             judgements
   Threshold Conflict        Competing fact or confidence
                             threshold settings
   Relationship Preference   Competing preferences or weightings
   Conflict                  over the same relationship types
   Governance Conflict       Competing governance directives or
                             participation constraints
   ```
2. **Resolution modes are lens configuration.** Override, Merge, Preserve,
   Abort, Escalate and Least Privilege (F:4.10) are ratified as
   configurable lens/perspective properties selecting how a composition or
   interpretation responds to conflict. Where lenses within a composition
   carry conflicting modes, the composition's own configuration governs —
   the composition declares the applicable mode, consistent with
   composition order as part of the deterministic definition (F:4.4);
   mode precedence during execution is CAND-0124's. The modes' *execution*
   is Understanding's concern (CAND-0124); their *escalation policy* is
   Governance's (CAND-0126).
3. **Knowledge Preservation Principle.** Interpretation may Prioritise,
   Weight, Rank, Suppress, Hide, Promote or Deprioritise knowledge. It may
   never remove, invalidate, demote or destroy knowledge. Suppression is a
   view constraint on the interpretation, never a change to the knowledge.
4. **Constraint accumulation.** Composition accumulates constraints; it does
   not filter knowledge out of the fabric. Every lens in a chain contributes
   constraints to the interpretive view; the underlying knowledge remains
   whole and addressable.
5. **Perspective conflict routing (resolution of F4-OQ3 / F4-FC3).**
   Perspectives may conflict — different perspectives can produce different
   Engrams from the same knowledge, and competing conflict resolutions
   across a composition require an outcome. This ADR ratifies the *model*
   (classes and modes above) and routes outcomes: conflict execution during
   understanding is CAND-0124's; escalation and governance-directed
   resolution policy is CAND-0126's, per the register's deferral to the
   Governance Model.
6. **Contradiction discipline untouched.** Interpretation conflict is
   distinct from Relationship Contradiction (ADR-0118 — relationship state,
   Synaptic-owned) and from Assertion Challenge (ADR-0117 — challenge →
   review, never direct demotion). A lens that surfaces a contradiction
   contributes evidence; it does not demote, invalidate or change Fact
   Status.

### Determination 7 — Lens Versioning and Lifecycle

**Lens Behaviour is Understanding Behaviour** (F:4.15). Versioning exists so
that any historical act of understanding can be reproduced.

Ratified positions:

1. **Six-state lifecycle for both classes.**
   ```text
   Draft → Review → Approved → Active → Superseded → Archived
   ```
   applies to Lenses (F:4.15) and Perspectives (F:4.20). Transitions are
   governance acts (Determination 9); this ADR ratifies the states and
   their meaning, not the workflow mechanics.
2. **Immutable versions.** Every change — configuration, thresholds,
   preferences, vocabulary references, composition order, purpose —
   produces a new version. Active versions are immutable in place.
3. **Historical reproducibility.** The lens version and perspective version
   in effect are recorded in any Engram an interpretation produces (F:4.15,
   F:4.20). Engram-side structure is CAND-0123's consumption obligation;
   the recording *requirement* is ratified here.
4. **Engram impact on lens change.** A lens version change never
   auto-invalidates existing Engrams. Reconstructable engrams may be marked
   Stale, Requires Review or Eligible For Rebuild per governance policy
   (F:4.15) — the marking *policy* is CAND-0126's; the no-auto-invalidation
   rule is ratified here.
5. **Compound-lens dependency tracking.** Compositions track the specific
   versions of their member lenses; dependency implications of lens changes
   are recorded so impact can be assessed without coupling lifecycles
   (F:4.15).
6. **Separate evolution tracks.** Perspective versions and lens versions
   evolve and are governed independently (F:4.20, Determination 2).

### Determination 8 — Storage Consumption

This ADR **consumes** the ADR-0120 storage contract; it does not define
storage representation.

Ratified positions:

1. **Perspective Context as ratified record field.** Relationship records
   carry Perspective Context as context references (ADR-0120 Determination
   2). This ADR defines what the reference *means* (influence, Determination
   5); ADR-0120 remains the sole authority for how it is *stored*.
2. **Registry references over embedding.** All lens and perspective
   references to vocabulary resolve through the ADR-0119 registry per
   ADR-0120's reference model; cached names and display forms are
   non-authoritative presentation data everywhere in the interpretation
   layer.
3. **Canonical record boundaries hold.** Interpretation never writes
   preference or interpretation state into canonical knowledge records. The
   interpretation layer's own artefacts (lenses, perspectives) are Registry
   Artefacts whose storage follows ADR-0120's principles — storage
   represents ratified semantics and never defines them. Detailed registry
   storage architecture for lenses and perspectives, if required, is a
   successor storage concern following the ADR-0120 pattern; it is not
   authored here.
4. **Aggregates are consumed, not authored.** Where interpretation consumes
   Relationship Aggregates, they remain derived, non-authoritative,
   rebuildable structures per ADR-0120 Determination 7 — never sources of
   truth for interpretation.

### Determination 9 — Governance and Stewardship Boundaries

```text
RegistryHub   Stewards the Lens and Perspective Registries
              (canonical definitions, identity, versioning)
Governance    Determines approval and acceptance (lifecycle
              transitions, escalation policy, participation
              constraints)
Synaptic      Consumes interpretation; records Perspective
              Context on relationship records; retains sole
              relationship ownership
Understanding Consumes lens chains as execution input
              (CAND-0124)
```

Ratified positions:

1. **RegistryHub stewards; Governance accepts.** Canonical lens and
   perspective definitions are RegistryHub-stewarded (F:4.16, ADR-0115);
   approval, activation, supersession and escalation are Governance
   determinations. The two are distinct: stewardship of definitions is not
   authority over acceptance.
2. **Interpretation never transfers ownership.** No perspective, lens,
   interpretation or conflict outcome transfers relationship ownership from
   Synaptic, knowledge ownership from Lattice, or acceptance authority from
   Governance.
3. **Composition participation modes are governance concerns.** Additive,
   Override, Merge and Protected participation (F:4.4) are ratified as
   governance-configurable properties of composition; their enforcement
   mechanics are CAND-0126's.
4. **Lens execution flows are settled inputs.** F4-OQ2 (execution flow
   types) and F4-OQ5 (registry artefact status) are closed at review and
   adopted as settled; execution itself remains CAND-0124's.

### Determination 10 — Successor Consumption Map

Interpretation-layer contracts this ADR establishes for successors:

| Successor | Consumes |
| --- | --- |
| **CAND-0123** Engram Model | Perspective Identity; the exactly-one-Perspective rule (with the may-exist-without rule); lens and perspective version recording for historical reproducibility; Perspective Contributors — the perspectives whose interpretation influenced an Engram's creation — as successor-defined Engram-side context references |
| **CAND-0124** Understanding Model | Lens chains as execution input; composition as execution pipeline (never inheritance); conflict-mode execution; constraint accumulation; the no-removal invariant; Lens Behaviour = Understanding Behaviour |
| **CAND-0126** Governance Stewardship Model | Governance-rules enforcement on lenses/perspectives; lifecycle transition authority; escalation policy for Governance Conflict (F4-FC3); engram invalidation/rebuild marking policy; composition participation-mode enforcement |
| **CAND-0130** Discovery Model | Lens/Perspective discoverability from the registries; preference-aware discovery without preference ownership |
| **CAND-0137** Mesh Re-Evaluation and Contradiction | Lens version staleness as a re-evaluation trigger; contradiction surfacing as interpretation evidence without demotion |

Ratified positions:

1. **Closed concerns.** Upon ratification, the following are closed and
   shall not be redefined without formal amendment: Perspective and Lens
   identity, registry model, preference model, vocabulary boundaries,
   classification context, conflict classes and modes, versioning and
   lifecycle, reuse-without-inheritance.
2. **Deferred, not resolved.** F4-OQ4 (Paradigm) and F4-FC4 (Chord
   representation) remain deliberately undefined. Paradigm occupies its
   hierarchy position as an unresolved concept; no successor may assume
   Paradigm semantics from this ADR.

## Non-Goals

This ADR does not define:

```text
Relationship semantics            ADR-0118
Relationship vocabulary           ADR-0119
Relationship storage              ADR-0120
Fact Status / governance of it    ADR-0117
Engram structure                  CAND-0123
Understanding execution           CAND-0124
Governance workflow / RBAC        CAND-0126
Discovery / classification
  algorithms                      CAND-0130
Collection governance             CAND-0128
Storage products / technologies   Implementation
```

Lens execution mechanics — how a chain is evaluated at runtime — are
Understanding's (CAND-0124); this ADR defines the configuration those
mechanics consume.

## Consequences

### Benefits

- The interpretation layer has an architectural owner and a ratified
  identity, closing the last unmodelled conceptual layer before Engram and
  Understanding authoring.
- The ADR-0119 preference separation becomes enforceable: preference has a
  ratified home (lens configuration) and a ratified non-home (records,
  registry, knowledge state).
- Historical reproducibility of Understanding is architecturally guaranteed
  through immutable lens/perspective versioning and version recording.
- Conflict acquires a disciplined model that protects knowledge: views may
  be constrained, knowledge may never be removed, and ADR-0117/ADR-0118
  discipline is preserved by construction.
- Two open areas resolve legitimately: F4-OQ3/F4-FC3 by routing outcomes to
  their owning ADRs, and F4-OQ6/F4-FC2 by the reuse-without-inheritance
  ruling.

### Costs

- Registry stewardship scope grows: RegistryHub now stewards two further
  Registry Artefact classes with versioning obligations.
- Immutable versioning imposes discipline on lens authors — every change is
  a versioned event with governance review on the Active path.
- The many-to-many model means lens changes can fan out across every
  perspective referencing them; dependency tracking (Determination 7) is a
  permanent obligation.

### Trade-offs

- Reuse-without-inheritance favours explicit composition over inheritance
  convenience: chains must be assembled deliberately rather than derived
  from a hierarchy. This was accepted deliberately — composition provides
  the reuse power (register finding) without unmodelled override semantics.
- Deferring conflict *execution* to CAND-0124 and *escalation policy* to
  CAND-0126 leaves this ADR's conflict model declarative; consumers cannot
  resolve conflict outcomes from this record alone. This is intentional
  layering, not a gap.
- Data models are ratified at responsibility grade, not field grade;
  serialisation decisions remain open to implementation, consistent with
  ADR-0118 and ADR-0120 precedent.

## Risks

- **R-1 — Preference leakage.** Implementations may be tempted to cache
  preferences onto records for performance. Mitigation: ADR-0120's
  context-reference contract and the non-authoritative cached-forms
  invariant; quality review should test the boundary explicitly.
- **R-2 — Semantic drift via vocabulary configuration.** Rich lens
  vocabulary configuration could mutate into de facto definitions.
  Mitigation: Determination 4's reference-only rule; unadmitted types fall
  back to `related_to` with provenance, never self-admission.
- **R-3 — Version proliferation.** Strict immutable versioning may produce
  many near-identical versions, complicating discovery. Mitigation: the
  six-state lifecycle and supersession give registries an explicit
  current-vs-historical structure; discovery behaviour is CAND-0130's.
- **R-4 — Paradigm ambiguity.** An unresolved hierarchy position above
  Perspective may attract premature modelling. Mitigation: F4-OQ4 is
  recorded as deliberately deferred; successors are barred from assuming
  Paradigm semantics.

## Alternatives Rejected

**AR-1 — Lenses as Knowledge Artefacts (OC-1).** Rejected because it
collapses F:4.5's tripartite distinction and drags configuration governance
into ADR-0117's epistemic governance: lenses would need Fact Status,
challenge would apply to configuration, and every lens edit would become a
knowledge event. The consequence — interpretation artefacts and knowledge
artefacts sharing an acceptance ladder — inverts the ratified separation of
epistemic standing from interpretive capability.

**AR-2 — Merged Perspective/Lens artefact (OC-3).** Rejected because purpose
and mechanism evolve on different cadences under different governance.
Merging would force a lens tweak to re-version every perspective using it
(or vice versa), destroying F:4.19's uncoupled reuse and F:4.20's separate
governance tracks. The many-to-many registry model preserves both.

**AR-3 — Structural perspective inheritance (OC-6).** Rejected as the
default reuse model. Inheritance would introduce override semantics the
source material never models, create hidden coupling between perspective
versions, and conflict with F:4.6's explicit ruling that composition is an
execution pipeline, not inheritance. The register records inheritance as
Open precisely because composition already suffices; this ADR closes that
openness by ruling composition the sole sanctioned mechanism, with
inheritance available only through formal amendment.

**AR-4 — Mutable lens configuration with informal history (OC-4).** Rejected
because Lens Behaviour is Understanding Behaviour: unversioned change makes
historical Engrams unreproducible and audit impossible. F:4.15's immutable
version discipline is the only option consistent with the Historical
Reproducibility finding, even at the cost of version ceremony.

**AR-5 — Preferences on records or in the registry (OC-5).** Rejected on
double ratified grounds: ADR-0119 Determination 7 locates preference in
lenses, and ADR-0120 fixes Perspective Context as context references on
records. Registry-side preference entries would additionally create
competing canonical meanings, violating the one-entry-per-meaning
invariant. No location other than lens configuration satisfies both
boundaries simultaneously.

## Follow-On Considerations

1. **CAND-0123 (Engram Model)** must consume: Perspective Identity, the
   exactly-one-Perspective rule (with the may-exist-without rule), lens and
   perspective version recording, and Perspective Contributors as context
   references — without redefining interpretation semantics.
2. **CAND-0124 (Understanding Model)** must consume: lens chains as
   execution input, composition as execution pipeline, conflict-mode
   execution, constraint accumulation and the no-removal invariant —
   defining execution mechanics for the declarative model ratified here.
3. **CAND-0126 (Governance Stewardship Model)** must consume: governance
   enforcement on lenses and perspectives, lifecycle transition authority,
   escalation policy for Governance Conflict (resolving F4-FC3's deferred
   outcome), engram invalidation/rebuild marking policy, and
   participation-mode enforcement.
4. **CAND-0130 (Discovery Model)** consumes registry discoverability and
   preference-aware discovery without preference ownership.
5. **CAND-0137 (Mesh Re-Evaluation)** consumes lens version staleness as a
   re-evaluation trigger and contradiction-as-evidence without demotion.
6. **Deferred items carried forward:** F4-OQ4 (Paradigm — deliberately
   undefined) and F4-FC4 (Chord representation — intentionally unresolved).
   Neither may be assumed resolved by any successor without formal
   commissioning.
7. **Promotion note:** on ratification this candidate is expected to
   promote as ADR-0121 under the established corpus numbering policy
   (corpus numbers follow ratification order).
