ADR-0119
Relationship Vocabulary

Status: Ratified
 Date: 2026-11-11
 Category: Knowledge Fabric Architecture — Relationship Vocabulary
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model)
 Blocks: None (authorises CAND-0121, CAND-0122, CAND-0126, CAND-0128, CAND-0130, CAND-0137)
 Source Candidate: .fugue/work/adr-candidates/CAND-0120-relationship-vocabulary.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-11)
 Numbering: Promoted as ADR-0119 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0119 Authority Disposition (ECOS-F Architecture Authority, 2026-11-11) — ratifying act; disposition ACCEPTED; RATIFIED; promotion authorised as ADR-0119; numbering policy reaffirmed (CAND-0120 → ADR-0119 accepted and intentional)
    - `.fugue/work/adr-candidates/CAND-0120-relationship-vocabulary-quality-review.md` (quality assessment: 49/50 PASS; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical/Major findings; Minor F-1 remediated during authoring before review close; Observations O-1/O-2/O-3 successor-facing)
    - `.fugue/work/adr-candidates/CAND-0120-relationship-vocabulary-readiness-determination.md` (readiness determination: READY; Path A; Category C; all determination questions D-01…D-10 satisfied; disposition recommendation Recommend Ratification)
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root; refined, not redefined — RegistryHub canonical-definition ownership and the Governance/Synaptic stewardship split consumed by Determination 4)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified; refined, not redefined — Assertion canonicality and evidence-as-relationship preserved; vocabulary was an ADR-0116 non-goal, resolved here)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified; refined, not redefined — confidence boundary classes and challenge discipline preserved; `supersedes`/`refines` vocabulary aligned to status-evolution event classes)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified; refined, not redefined — Non-Goals routing of vocabulary values, layered model, vocabulary governance and naming authority fully consumed; all four immutable constraints respected by construction)
    - `.fugue/work/adr-candidates/CAND-0119-relationship-model-readiness-determination.md` (Output 6 Successor Guidance to CAND-0120: Vocabulary Ownership; Acceptance-State Semantics; Relationship Type Governance; Supersession Vocabulary Alignment — all four consumed)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` … `ECOS-F-05-architectural-understanding-review.md` (reviewed extraction package; open-area routing honoured — A.3 resolved here; F8-OQ4 remains Open and routed to CAND-0128; naming-authority deferral resolved here)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/synaptic-model.md` (F:3 — §9 Relationship Vocabulary three-layer model and supplier list; A.3 Vocabulary Governance open questions, all resolved; §10 discovery and classification discipline; §16 Perspective contribution; F3-D8, F3-D9)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (F:10.7 — Contradiction Relationship Model; candidate epistemic types elevated to ratified core vocabulary)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2.8, F:2.11)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-ontology.md` (F:1 §10 — asserted vs emergent relationship origins)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/perspective-model.md` (F:4.2, F:4.10, F:4.12, F:4.15 — lens vocabulary as interpretation-layer configuration)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/collection-model.md` (F8-OQ4 — collection relationship vocabulary unresolved; routed to CAND-0128)
    - ECOS-F ADR Authoring Commission — CAND-0120 Relationship Vocabulary and CAND-0120 Authorisation Guidance (architect direction, 2026-11-11) — authoring direction for the seven determinations, constraints 1–4 and AC-01…AC-10 acceptance criteria
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0120 is promoted as ADR-0119,
accepting the continuing candidate/corpus offset. The optional-track
candidate CAND-0116 (Declaration, Storage and Execution Independence — not
yet drafted) retains no reserved corpus identifier and shall receive the next
available corpus identifier at the time of its ratification. Candidate
numbers are working reservations per the reviewed backlog numbering
discipline (ECOS-F-04, note 5).

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on 2026-11-11
(Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion Status:
AUTHORISED as ADR-0119; Effective Date: 2026-11-11). Promoted from
`.fugue/work/adr-candidates/CAND-0120-relationship-vocabulary.md` per the
promotion authorisation. The Minor quality-review finding (F-1) was
remediated during authoring; no promotion-time editorial applications of
architectural substance were outstanding.

This ADR refines ADR-0115, ADR-0116, ADR-0117 and ADR-0118 and must not
redefine their ratified ontology, terminology, stewardship boundaries,
confidence semantics or relationship semantics. Successor ADRs (CAND-0121,
CAND-0122, CAND-0126, CAND-0128, CAND-0130, CAND-0137) refine this ADR's
vocabulary semantics and must not redefine them without an explicit amendment
to this record. Vocabulary governance questions A.1–A.7 of the Synaptic
Addendum A.3 are resolved within this ADR at architectural grade; per-type
governance policy mechanics remain routed to CAND-0126.

## Context

The Knowledge Fabric's connective model is now ratified:

```text
ADR-0115   Knowledge Ontology and Stewardship Foundations
ADR-0116   Knowledge Assertion Model
ADR-0117   Fact Status and Behaviour Profiles
ADR-0118   Relationship Model
```

ADR-0118 establishes what Relationships **are**: independent first-class
fabric artefacts owned by Synaptic, with ratified lifecycle, confidence,
strength, contradiction, decay and Relationship Acceptance State semantics,
and a promotion pipeline that crosses the Lattice/Synaptic boundary exactly
once. ADR-0118 explicitly routes the remaining question — what Relationships
**mean** — to this ADR: vocabulary values, the layered vocabulary model,
vocabulary governance and naming authority are recorded as Non-Goals of
ADR-0118.

The Synaptic Shared Understanding supplies the ratified substrate:

- **Layering (F:3 §9, settled per ECOS-F-01):** the vocabulary is organised
  into Core, Extended and Emergent layers. Core types are built in; Extended
  types are domain-specific and "**may be supplied by: Collections,
  Perspectives, Governance, Plugins**"; Emergent types are AI-discovered and
  "**enter as candidates requiring classification and acceptance**".
- **Epistemic types (F:10.7):** a candidate set of epistemic relationship
  types — Contradicts, Challenges, Supports, Corroborates, Supersedes,
  Refines, Derived From — with settled definitions, under the principle
  "**Contradictions are relationships. Contradictions are not deletion
  events.**"
- **Origin discipline (F:1 §10, F3-D9):** relationships are either asserted
  (explicitly stated) or emergent (arising through Synaptic correlation);
  discovery and classification are distinct acts; human escalation applies
  where classification is insufficient.
- **Perspective participation (F3-D8, F:3 §16):** Perspectives contribute
  Vocabulary, Relationship Preference, Relationship Weighting and
  Classification Context — shaping interpretation without owning
  relationships.
- **Unresolved governance (A.3):** seven open questions — whether Synaptic,
  Perspectives, Collections or Plugins may introduce verbs; how duplicate and
  synonymous verbs are reconciled; how verb governance is performed. The
  ECOS-F-01 register records these as Open and routed to this ADR.
- **Unresolved naming (ECOS-F-01 CAND-0120 entry):** naming authority rules
  were explicitly deferred to authoring; source material uses lowercase verb
  forms (F:3 §9) and title-case forms (F:10.7) without a ratified convention.

What the fabric lacks is a ratified vocabulary: no canonical type set, no
registry governance model, no naming convention, and no defined path by which
new relationship meanings may be introduced, classified, accepted, promoted
or deprecated. Without this, every consumer of relationships — traversal,
discovery, understanding, governance — must interpret unbounded, unregulated
type strings, and the epistemic distinctions ADR-0118 depends upon (evidence,
review, contradiction) remain informal.

## Problem Statement

The Knowledge Fabric possesses a ratified Relationship Model but no ratified
Relationship Vocabulary. Consequently:

1. There is no canonical set of relationship types, so consumers cannot
   interpret relationship semantics uniformly across the fabric.
2. The epistemic distinctions required by ADR-0118 and ADR-0117 — supports,
   corroborates, contradicts, challenges, supersedes, refines — exist only as
   source-material candidates, not ratified architecture.
3. The three-layer vocabulary model is settled in Shared Understanding but
   not ratified into the architecture, leaving the supply path for new
   relationship meanings undefined.
4. Vocabulary governance is unresolved (A.3): it is unknown who may introduce
   types, who accepts them, how duplicates and synonyms are reconciled, and
   where canonical definitions live.
5. No naming convention or naming authority exists, so the same meaning may
   appear under competing spellings and competing type values may silently
   diverge.
6. The boundary between vocabulary and interpretation is undrawn: without it,
   perspective-supplied vocabulary could drift into relationship ownership,
   contrary to ADR-0118 and F3-D8.

The problem is therefore not how relationships are represented or stored —
that is CAND-0121 — but **how the fabric governs meaning between knowledge**.

## Decision Drivers

- **DD-1 — ADR-0118 immutable constraints.** Relationships are independent
  first-class artefacts; contradiction flows to evidence and review, never
  demotion; Relationship Confidence never directly alters Fact Status;
  relationships evolve while Assertions remain unchanged. Vocabulary must
  preserve all four by construction.
- **DD-2 — Settled layering model.** F:3 §9's Core/Extended/Emergent layers
  are accepted per the ECOS-F-01 register and require ratification, not
  reinvention.
- **DD-3 — A.3 resolution obligation.** All seven vocabulary governance
  questions resolve within this ADR at architectural grade.
- **DD-4 — Stewardship alignment.** RegistryHub owns canonical definitions
  (ADR-0115); Synaptic stewards relationships and classification (F3-D9);
  Governance determines acceptance (ADR-0115). Vocabulary governance must
  respect all three.
- **DD-5 — Epistemic fidelity.** The F:10.7 epistemic set and its definitions
  are the authoritative source for the core epistemic types.
- **DD-6 — Perspective boundary.** F3-D8 permits perspectives to contribute
  vocabulary and interpretation context; nothing in vocabulary may transfer
  relationship ownership to perspectives (F:4.10, F:4.12 place vocabulary in
  lens configuration, the interpretation layer).
- **DD-7 — Collection boundary.** F8-OQ4 (standard relationship vocabulary
  for Collections) is Open and routed to CAND-0128; this ADR may fix only the
  supply channel, not the values.
- **DD-8 — Concept-grade consumption.** Per ECOS-F-04 sequencing note 1,
  governance mechanisms (CAND-0126) are consumed at concept grade only;
  per-type policy detail is out of scope.
- **DD-9 — Naming authority.** Explicitly deferred to this authoring; must be
  resolved, not left open.

## Options Considered

**OC-1 — Flat vocabulary.** One undifferentiated set of types, all supplied
equally by any actor. Rejected: it erases the settled layer distinction, gives
built-in and domain types equal standing, and provides no governance path —
contrary to F:3 §9 and DD-2.

**OC-2 — Layered vocabulary with registry governance (selected).** Three
layers (Core, Extended, Emergent) with a canonical vocabulary registry
stewarded by RegistryHub, classification by Synaptic, acceptance by
Governance, and defined supplier channels. Consistent with every source.

**OC-3 — Perspective-owned vocabularies.** Each Perspective maintains its own
vocabulary with no canonical registry; interpretation resolves types locally.
Rejected: perspectives are interpretation-layer configuration (F:4.12), not
owners; local vocabularies would fragment the fabric and contradict F3-D8's
contribution model and ADR-0118's ownership settlement.

**OC-4 — Closed fixed vocabulary.** The canonical set is complete and
immutable; no extension path. Rejected: contradicts the Emergent layer, F3-D9
(discovery is a ratified Synaptic capability) and the Extended supplier list;
a growing fabric cannot anticipate every domain relationship meaning.

**OC-5 — Fully open vocabulary.** Any actor may introduce any type value with
effect immediately; no acceptance gate. Rejected: removes the acceptance
discipline ADR-0115 establishes ("Governance determines acceptance"), invites
synonym fragmentation, and leaves the epistemic types unprotected.

## Decision

The Knowledge Fabric adopts a **layered Relationship Vocabulary** governed
through a **canonical vocabulary registry**. Seven determinations follow.

### Determination 1 — Vocabulary Layer Model

The Relationship Vocabulary comprises three layers. A layer defines the
**supply path and governance posture** of a type — not its semantic strength.
A type's meaning is exactly the semantics recorded for it in the registry,
regardless of layer.

```text
Core        Fabric-universal types, built into the architecture,
            ratified by this ADR. Stable across all domains.

Extended    Domain-specific types supplied by Collections,
            Perspectives, Governance or Plugins, admitted to the
            registry through the acceptance path.

Emergent    Relationship meanings discovered through Synaptic
            correlation. They exist first as candidates requiring
            classification and acceptance; they are not registry
            types until admitted.
```

Ratified positions:

1. **Core types are built in.** They are ratified by this ADR and may not be
   supplied, shadowed or redefined by any supplier.
2. **Extended types are supplied.** Collections, Perspectives, Governance and
   Plugins may supply Extended type candidates (F:3 §9 supplier list). Supply
   is proposal, not admission.
3. **Emergent types are discovered.** Synaptic correlation may surface
   candidate types from asserted and emergent relationship patterns
   (F:1 §10, F3-D9). Discovery creates a candidate; only the acceptance path
   creates a type.
4. **Layer is provenance, not privilege.** An Extended type is not weaker
   than a Core type; it is narrower in scope and governed through admission
   rather than ratification.

### Determination 2 — Canonical Relationship Type Set

The registry admits the following canonical set. Two designations apply:

```text
Core        Fabric-universal; ratified here.
Reserved    A Core type whose semantics are architecturally
            pinned by a ratified ADR. Reserved types may not
            be redefined, overridden, deprecated or competing-
            shadowed by any supplier or future ADR short of
            formal amendment of the pinning ADR.
```

| Type | Family | Designation | Pinning |
| --- | --- | --- | --- |
| `supports` | Epistemic | Core | ADR-0116 Determination 5 (evidential support) |
| `corroborates` | Epistemic | Core | F:10.7 definition |
| `refines` | Epistemic | Core | F:10.7 definition; ADR-0117 Status Split alignment |
| `contradicts` | Epistemic | Core — Reserved | ADR-0118 Determination 6 (contradiction → evidence → review) |
| `challenges` | Epistemic | Core — Reserved | ADR-0118 Determination 6; ADR-0117 challenge discipline |
| `supersedes` | Lineage | Core — Reserved | ADR-0118 Determination 9 (supersession lineage) |
| `derived_from` | Lineage | Core — Reserved | ADR-0118 Determination 9 (promotion pipeline) |
| `depends_on` | Structural | Core | F:3 §9 core set |
| `contains` | Structural | Core | F:3 §9 core set |
| `references` | Structural | Core | F:3 §9 core set |
| `related_to` | Structural | Core | F:3 §9 core set (generic fallback) |
| `governs` | Structural | Core | F:3 §9 core set |

Ratified positions:

1. **The epistemic set is ratified.** The F:10.7 candidate types — Supports,
   Corroborates, Contradicts, Challenges, Supersedes, Refines, Derived From —
   are admitted as canonical types with the F:10.7 definitions, subject to
   the constraints of ADR-0117 and ADR-0118.
2. **Reserved designations protect architectural pins.** `contradicts`,
   `challenges`, `supersedes` and `derived_from` carry semantics fixed by
   ratified ADRs. No supplier, Extended type or Emergent candidate may
   introduce a type that competes with, aliases into or redefines a Reserved
   type's semantics.
3. **Structural types are validated from source.** `contains`, `references`,
   `related_to` and `governs` appear in the F:3 §9 core examples and are
   admitted; `related_to` is the generic fallback for unclassified
   relationships pending classification (F3-D9).
4. **Epistemic types classify the connection, never the standing.** Consistent
   with the CAND-0119 successor guidance, no type value carries acceptance
   semantics: `contradicts` and `challenges` classify the epistemic relation
   between participants; they never express or alter the Relationship
   Acceptance State of the relationship nor the Fact Status of participant
   Assertions.
5. **No collection-specific values are fixed.** Whether `contains` and
   `related_to` carry collection-specific semantics remains Open (F8-OQ4) and
   routed to CAND-0128.

### Determination 3 — Per-Type Semantics

Every canonical type carries five recorded semantic facets in the registry:
**Definition**, **Purpose**, **Interpretation**, **Expected Usage** and
**Governance Expectations**. The ratified core set is defined as follows.

| Type | Definition | Purpose | Interpretation | Expected Usage | Governance Expectations |
| --- | --- | --- | --- | --- | --- |
| `supports` | Reinforcing knowledge between participants | Express evidential reinforcement | The target strengthens the epistemic position of the source | Evidential support chains; ADR-0116 evidence-as-relationship structure | Contributes evidence toward review; never alters Fact Status directly |
| `corroborates` | Independent evidence supporting an existing assertion | Distinguish corroboration from generic support | Independent confirmation, not restatement | Corroboration recording during synthesis and mesh re-evaluation | Corroboration contributes to promotion criteria under ADR-0117; never assigns status |
| `refines` | Increased precision rather than contradiction | Express narrowing or sharpening of knowledge | The target refines the source without invalidating it | Precision evolution; Status Split lineage expression | Refinement is not contradiction; it never triggers demotion review by itself |
| `contradicts` | Directly conflicting assertions; both remain in the fabric | Surface epistemic conflict without deletion | The participants cannot both hold in the same context | Contradiction modelling per ADR-0118 Determination 6 | Contradiction → evidence → review, never → demotion; no deletion events |
| `challenges` | Questions validity without directly contradicting | Raise review pressure short of conflict | Doubt cast on validity; conflict not asserted | Challenge initiation per ADR-0117 challenge discipline | Challenge creates review; challenge does not change status |
| `supersedes` | Intentional replacement of one knowledge unit by another | Express succession of knowledge | The target replaces the source going forward | Supersession chains aligned to ADR-0117 status-evolution event classes | Supersession follows ADR-0118 Determination 9 lineage semantics; Reserved |
| `derived_from` | Knowledge admitted through derivation from other knowledge | Express promotion-pipeline lineage | The target originated from the source | The single ratified stewardship-crossing lineage mechanism | Semantics fixed by ADR-0118 Determination 9; Reserved |
| `depends_on` | Structural dependency between participants | Express prerequisite structure | The source requires the target | Structural and dependency modelling | Interpretation context may be supplied by Perspectives (F:3 §16) |
| `contains` | Containment of one participant by another | Express structural composition | Part–whole or membership-style structure | Structural organisation; collection semantics remain F8-OQ4 (CAND-0128) | Collection-specific values remain Open |
| `references` | Non-semantic pointer between participants | Express citation or linkage without epistemic commitment | The source points at the target | Cross-linking where no stronger semantics apply | Weakest semantic commitment in the core set |
| `related_to` | Undifferentiated relation | Provide a classification fallback | A relationship exists; semantics pending classification | Initial classification of emergent relationships; never a terminal value where classification is achievable | Persistent `related_to` where classification is achievable is a curation signal (F3-D9) |
| `governs` | Governance-domain authority relation | Express that one participant governs another | Governance-context authority | Governance Perspectives' preferred vocabulary (F:3 §16: `governs, authorises, ratifies, supersedes`) | Governance vocabulary contributions are Extended suppliers beyond the core value |

Ratified positions:

1. **F:10.7 definitions are adopted verbatim in substance.** The Contradicts,
   Challenges, Supports, Corroborates, Supersedes and Refines definitions
   above are the F:10.7 definitions restated at architectural grade.
2. **Vocabulary never carries acceptance state.** The type system classifies
   the connection between participants. Relationship Acceptance State (ADR-0118
   Determination 8) and Fact Status (ADR-0117) are owned state values, never
   vocabulary values.
3. **Vocabulary never requires Assertion mutation.** Classification,
   reclassification and deprecation of types operate on relationships only —
   ADR-0118 Determination 3 by construction.

### Determination 4 — Vocabulary Governance (Resolution of A.3)

Vocabulary governance is distributed across the ratified stewards as follows:

```text
RegistryHub   Stewards the canonical vocabulary registry.
              Owns canonical definitions of relationship types
              (ADR-0115). Records canonical names, aliases,
              semantic facets and designation.

Synaptic      Stewards relationship usage and classification.
              Discovers emergent type candidates (F3-D9).
              Proposes; never self-accepts.

Governance    Determines acceptance of new and changed types
              (ADR-0115: Governance determines what may occur).

Suppliers     Collections, Perspectives, Governance and Plugins
              supply Extended type candidates through the
              acceptance path.
```

The seven A.3 questions resolve as follows:

1. **Can Synaptic invent new verbs?** Synaptic discovers emergent type
   candidates through correlation and proposes them. Synaptic does not
   self-accept types into the registry. Discovery creates candidates;
   acceptance creates types.
2. **Can Perspectives provide new verbs?** Yes — as Extended-layer
   candidates through the acceptance path. A lens's vocabulary configuration
   (F:4.2, F:4.12) references registry values and records interpretation
   preferences; it never constitutes ownership of relationships (F3-D8,
   F:3 §16).
3. **Can Collections provide new verbs?** Yes — Collections are Extended
   suppliers. The specific standard relationship vocabulary for Collections
   remains unresolved (F8-OQ4) and is routed to CAND-0128; this ADR fixes the
   supply channel only.
4. **Can Plugins extend the vocabulary?** Yes — Plugins are Extended
   suppliers, subject to the acceptance path.
5. **How are duplicate verbs reconciled?** The registry admits one canonical
   entry per type. At acceptance, duplicate proposals for the same meaning are
   reconciled: the first accepted canonical form stands; later duplicates are
   recorded as aliases of it or rejected. No duplicate canonical entries exist.
6. **How are synonymous verbs resolved?** Synonym sets map to one canonical
   type with recorded aliases. Example from source: `travelling_with`,
   `journeyed_with` and `holidayed_with` may represent similar concepts; the
   registry resolves them to a single canonical value with the alternates
   recorded as aliases. Resolution authority is RegistryHub curation under
   Governance acceptance, informed by Synaptic classification.
7. **How is verb governance performed?** Through the acceptance pipeline:
   proposal (supplier or Synaptic discovery) → classification (Synaptic) →
   acceptance (Governance) → registry admission (RegistryHub). Per-type
   governance policy mechanics remain CAND-0126's concern; this ADR fixes the
   pipeline and the stewardship split.

The ratified governance sentence, preserving ADR-0115:

```text
Governance determines acceptance.
Synaptic stewards relationships and classification.
RegistryHub records canonical vocabulary.
```

### Determination 5 — Classification Discipline

Classification is distinct from discovery, and both are distinct from
acceptance.

1. **Discovery ≠ classification (F3-D9).** Synaptic may discover that a
   relationship exists independently of classifying it. Discovery identifies
   the connection; classification assigns the type.
2. **Fallback classification.** A discovered relationship that cannot yet be
   classified is recorded as `related_to`. Persistent unclassified
   relationships where classification is achievable constitute a curation
   signal.
3. **Human escalation.** Where Synaptic classification is insufficient, the
   classification escalates to human curation rather than defaulting
   permanently to the fallback (F3-D9).
4. **Asserted relationships carrying unadmitted verbs.** A relationship that
   arrives already asserting a supplier or domain verb that is not yet a
   registry entry — imported knowledge, pre-registry content — is recorded
   under the fallback classification `related_to`, with the supplied verb
   captured as provenance and registered as an alias candidate where the
   meaning is novel. The asserted verb is never silently discarded, and a
   relationship is never recorded under an unadmitted type value.
5. **Naming convention.** The canonical form of a relationship type is
   **lowercase snake_case verb form** — `supports`, `derived_from`,
   `travelling_with`. The title-case forms used in F:10.7 are source
   presentation, not canonical form; the canonical registry entries adopt
   lowercase snake_case.
6. **Naming authority.** RegistryHub assigns canonical names under Governance
   acceptance. Suppliers propose names; RegistryHub curates the canonical
   form; Governance accepts. No actor other than RegistryHub records
   canonical names.
7. **Perspective interpretation context.** Perspectives may supply
   Classification Context for relationship interpretation (F:3 §16) — how a
   type reads within the perspective's interpretation. Context shapes
   interpretation; it never rewrites registry semantics.

### Determination 6 — Emergent Type Pipeline and Vocabulary Evolution

New relationship meanings move through a defined pipeline:

```text
Proposal     Supplier submission (Collections, Perspectives,
             Governance, Plugins) or Synaptic discovery.

Candidate    The proposal enters the registry as a candidate
             type: named, classified, but not yet admitted.

Classify     Synaptic classifies the candidate against the
             existing vocabulary: novelty, collision, synonymy,
             scope.

Accept       Governance determines acceptance.

Admit        RegistryHub records the canonical entry. Admission
             is to the Extended layer by default.

Promote      An Extended type demonstrating fabric-universal
             utility, semantic stability and absence of collision
             may be promoted to Core through governance acceptance
             and architectural ratification.

Deprecate    Governance may deprecate a type. Deprecated types
             remain recorded in the registry for historical
             interpretation but are not offered for new
             relationships. Existing relationships retain their
             recorded type unless reclassified through the
             relationship lifecycle.
```

Ratified positions:

1. **No type exists outside the pipeline.** An actor cannot mint a functioning
   type by using an unregistered string; unregistered values are candidates,
   not types.
2. **Emergent promotion.** An Emergent candidate admitted by governance
   becomes Extended. Core admission requires architectural ratification, not
   governance acceptance alone.
3. **Deprecation never forces mutation.** Deprecating a type never mutates
   existing relationships or their participants; reclassification, where
   warranted, occurs through the relationship lifecycle (ADR-0118
   Determination 8).
4. **Vocabulary evolution respects all four ADR-0118 constraints.** No
   pipeline stage may redefine relationship semantics, convert contradiction
   into demotion, permit confidence to alter Fact Status, or require Assertion
   mutation.

### Determination 7 — Interpretation and Ownership Boundary

The vocabulary is fabric infrastructure; interpretation is perspective
behaviour. The boundary:

1. **The registry owns meaning; lenses own preference.** Lens vocabulary
   fields (F:4.2, F:4.12) and lens versioning of vocabulary changes (F:4.15)
   are configuration referencing registry values. A lens may express
   Relationship Preference and Weighting over registry types; it may not
   extend or alter the semantics of a registry type.
2. **Vocabulary Conflict is registry reconciliation.** Where lenses express
   conflicting vocabulary or relationship preferences (F:4.10), reconciliation
   is an interpretation-layer concern; it never produces competing canonical
   registry entries.
3. **Suppliers never own relationships.** The F:3 §9 supplier list grants
   supply rights, not ownership. Relationships remain solely Synaptic's
   regardless of which actor supplied a type.

## Non-Goals

This ADR does not define:

- **Relationship identity, ownership, lifecycle, confidence, strength,
  contradiction mechanics, decay or Relationship Acceptance State** — ratified
  by ADR-0118 and closed to redefinition.
- **Fact Status, status assignment, challenge workflows or status-evolution
  rules** — ratified by ADR-0117. Vocabulary aligns to their event classes;
  it never defines them.
- **Relationship storage, aggregates, materialisation or persistence models**
  — CAND-0121.
- **Perspective semantics, lens models or interpretation engines** —
  CAND-0122.
- **Per-type governance policy mechanics, RBAC or acceptance workflows** —
  CAND-0126; consumed here at concept grade only.
- **Collection membership, visibility or the standard collection
  relationship vocabulary** — CAND-0128 (F8-OQ4 remains Open).
- **Discovery mechanics, traversal behaviour or mesh-scale classification
  processes** — CAND-0130 and CAND-0137. This ADR fixes that discovery and
  classification are distinct; it does not define how either executes.
- **Engram or Understanding models** — CAND-0123 / CAND-0124.

## Consequences

### Benefits

- **Uniform interpretation.** Every consumer of the fabric — traversal,
  discovery, understanding, governance, mesh reasoning — reads the same
  registry semantics for a type, eliminating per-consumer reinterpretation.
- **Epistemic fidelity.** The distinctions ADR-0117 and ADR-0118 depend upon
  (support vs corroboration, contradiction vs challenge, refinement vs
  contradiction) become first-class, typed fabric structure rather than
  informal convention.
- **Controlled evolution.** The fabric can absorb new relationship meanings —
  domain-specific and AI-discovered — without architectural amendment, through
  a governed pipeline.
- **Synonym control.** Alias reconciliation prevents the same meaning
  proliferating under competing values, preserving traversal and aggregation
  integrity.
- **Protected architectural pins.** Reserved designations ensure lineage and
  contradiction vocabulary cannot drift from ADR-0117/ADR-0118 semantics.

### Costs

- **Registry governance overhead.** Every new type requires proposal,
  classification, acceptance and admission — a deliberate cost that trades
  expressive immediacy for coherence.
- **Acceptance latency.** Emergent meanings serve the fabric only after
  admission; until then they are `related_to` or unregistered candidates.
- **Curation burden.** The `related_to` fallback and human escalation require
  ongoing curation attention; unclassified relationships accumulate without
  it.
- **Cross-steward coordination.** RegistryHub, Synaptic and Governance must
  coordinate on every vocabulary change; the pipeline distributes authority
  but does not eliminate coordination cost.

### Trade-offs

- **Curation over freedom.** A closed-set-plus-pipeline model constrains what
  relationships can say at any moment in exchange for a vocabulary that stays
  interpretable at fabric scale. The Emergent pipeline is the pressure valve;
  `related_to` is the honest holding state.
- **Central registry over local vocabularies.** Canonical definitions live in
  one registry rather than in each consumer; consumers gain uniformity and
  accept a dependency on registry availability and curation quality.

## Risks

| Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- |
| Vocabulary governance becomes a throughput bottleneck for new domains | Medium | Medium | Extended layer admits domain types without Core changes; promotion to Core is optional, not required for use |
| Synonym fragmentation predates registry reconciliation | Medium | Medium | Alias model absorbs existing variants (e.g. `journeyed_with` → `travelling_with`); reconciliation is retroactive through curation |
| Emergent candidates flood the acceptance path | Medium | Medium | Synaptic classification filters novelty and collision before governance sees a candidate; human escalation bounds ambiguous cases |
| Reserved-type semantics drift through supplier pressure | Low | High | Reserved designation forbids competing or aliasing types; violations are rejected at classification, before governance |
| `related_to` accumulation as a de facto terminal type | Medium | Medium | Persistent unclassified relationships are a curation signal (Determination 5); classification is a Synaptic stewardship duty, not an option |
| Governance policy detail assumed from this ADR | Medium | Low | Per-type policy is explicitly routed to CAND-0126; this ADR records only the pipeline and stewardship split |

## Alternatives Rejected

**AR-1 — Flat single-layer vocabulary (OC-1).** Rejected because it erases
the settled F:3 §9 layer distinction and gives built-in and domain types equal
standing with no governance differentiation. The layer model is accepted
source material; flattening it would reintroduce the exact ambiguity the
Shared Understanding resolved.

**AR-2 — Perspective-owned vocabularies (OC-3).** Rejected because it
contradicts the ratified interpretation/ownership boundary: perspectives
contribute vocabulary and shape interpretation (F3-D8, F:3 §16) but never own
relationships (ADR-0118). Local vocabularies would also fragment the fabric —
the same connection could mean different things to different lenses with no
canonical resolution, defeating ADR-0118's independent-addressability of
relationship meaning.

**AR-3 — Closed fixed vocabulary (OC-4).** Rejected because a growing fabric
cannot anticipate every domain relationship meaning, and because F3-D9
ratifies Synaptic discovery as a standing capability. A closed set would
force emergent meanings into `related_to` permanently — precisely the
curation failure mode Determination 5 guards against.

**AR-4 — Synaptic self-governed vocabulary (variant of OC-5).** Rejected
because it collapses the ADR-0115 stewardship split: Synaptic would both
discover and accept types, removing the Governance acceptance gate and the
RegistryHub canonical-definition role. The ratified pattern — synthesis
proposes, governance accepts, RegistryHub records — is preserved instead.

**AR-5 — Synonyms as independent types.** Rejected because it institutionalises
fragmentation: `travelling_with`, `journeyed_with` and `holidayed_with` as
three types would split traversal, aggregation and reasoning across equivalent
meanings. The alias model achieves the same expressive flexibility with one
canonical semantic entry per meaning.

## Follow-On Considerations

- **CAND-0121 (Relationship Storage Representation).** The vocabulary registry
  is persisted structure; CAND-0121 determines its storage representation,
  alias encoding and how type values reference registry entries from
  relationship records. Type values are referenced data, never embedded
  semantics.
- **CAND-0122 (Perspective and Lens Registry Model).** Lens vocabulary
  fields, Relationship Preference, Weighting and Classification Context
  (F:3 §16, F:4.12, F:4.15) author against this ADR's registry without
  redefining it. Vocabulary Conflict reconciliation (F:4.10) is an
  interpretation-layer concern.
- **CAND-0126 (Governance Stewardship Model).** Consumes the acceptance
  pipeline and stewardship split at concept grade and authors the per-type
  governance policy mechanics, acceptance workflows and RBAC this ADR
  deliberately excludes.
- **CAND-0128 (Collection Model).** Resolves F8-OQ4: the standard
  relationship vocabulary for Collections, including whether `contains` and
  `related_to` carry collection-specific semantics, within the Extended
  supplier channel this ADR fixes.
- **CAND-0130 (Discovery Model).** Authors discovery mechanics and
  classification behaviour against Determination 5's discovery/classification
  distinction, the `related_to` fallback and the human-escalation rule.
- **CAND-0137 (Mesh Re-Evaluation and Contradiction).** Consumes the ratified
  epistemic types — particularly `contradicts`, `corroborates` and `refines` —
  under the contradiction → evidence → review discipline.

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 D-9 (Controlled ADR Reconciliation Pass), executing ACA-08 condition AC-08-4. Addendum-only: the body of this ADR above is preserved unaltered as historical record.*

### ACA-09 D-9 Clarification — 'contradicts' Scope Vs IA-08 Dissonance (ADR-C05, Medium)

The Reserved relationship type `contradicts` (relationship table, body L307) is assertion-scoped: it relates Assertions to Assertions, recording directly conflicting assertions that both remain in the fabric. Dissonance is an IA-08-owned assessed dimension over Understandings and Engrams — IA-08 §2.3 Dissonance (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-08- engram-lifecycle-and-maturity-contract.md`, L156–164: "Dissonance represents observed conflict surrounding an Understanding"), operating within IA-08's independent-dimension principle (IA-08 §1.3, L91–97). Dissonance is never a relationship type.

The two operate on different artefact planes: `contradicts` is an epistemic relation between Assertions; Dissonance is a degree of dispute assessed over an Understanding. The co-occurrence of Dissonance language in re-evaluation and contradiction contexts does not imply any expansion of this ADR's Reserved vocabulary. No vocabulary expansion is made or required by this annotation.

### ACA-09 D-9 Clarification — 'supersedes' Scope Vs Understanding-Artefact Supersession (ADR-C06, Medium)

The Reserved relationship type `supersedes` (relationship table, body L309) governs Knowledge supersession: succession of one knowledge unit by another, following ADR-0118 Determination 9 lineage semantics.

Supersession of understanding artefacts (Engrams, Understanding Events) does not travel via this Reserved relationship type. It travels through lineage and event-lifecycle fields: ADR-0124 Determination 7 (`docs/adr/ADR-0124-governance-stewardship-model.md` L1011–1016: supersession of prior understanding is an approval-gated act, by Governance Authority under Evolution Authority) and ADR-0123 Determination 8 event lifecycle states (`docs/adr/ADR-0123-understanding-model.md` L978–1047; Superseded state at L997–1001; supersession non-mutation rules at L1037–1041). Engram standing on the understanding plane remains governed by IA-08 lifecycle disciplines (IA-08 §2.3, L156–164).

This annotation records scoping only: no new relationship type, no change to the Reserved set, and no change to the ratified semantics of `supersedes` or of understanding-artefact supersession.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-09 D-9; Review basis ACA-08 execution record (cited conflict IDs, O2); Mutation type: addendum only, zero body-text changes.
