# CAND-0121 — Readiness Determination

**Candidate:** CAND-0121 — Relationship Storage Representation
**Determination Date:** 2026-11-11
**Path Used:** Path A (quality only)
**DECOR Status:** No DECOR Assessment Present.

## Inputs Consumed

- `.fugue/work/adr-candidates/CAND-0121-relationship-storage-representation.md` (candidate under determination)
- `.fugue/work/adr-candidates/CAND-0121-relationship-storage-representation-quality-review.md` (quality assessment — by reference)
- Ratified baseline: ADR-0115, ADR-0116, ADR-0118, ADR-0119 (plus ADR-0117 as consumed by ADR-0118 Determination 8)
- Supporting inputs by reference: ECOS-F-01 (register — F3-OQ10/F12-OQ2 "reserved for this ADR"), ECOS-F-02, ECOS-F-03 (optional track), ECOS-F-04 (sequencing note 1 — concept-grade consumption of CAND-0143/0144), ECOS-F-05
- Successor guidance input: CAND-0120 readiness determination Output 6 (Registry Storage Boundaries, Alias Representation, Vocabulary Reference Model, Canonical Entry Preservation)

## Quality Result

- **48 / 50 — PASS** (band 40–50)
- **DR-01: PASS**
- **Anti-patterns:** AP-01…AP-10 all not found
- **Findings:** No Critical; No Major; two Minor (F-1 confidence-history class ambiguity; F-2 unqualified internal citation), **both remediated during authoring before review close** — no outstanding remediation
- **Risk/evidence assessments:** clean; registry Tier-1 classification transparently recorded as an authored extension of F:12.3 (quality-review observation O-1), not an inherited claim

## Determination Questions

### D-01 Storage Representation Sufficiency — Satisfied

The candidate establishes all five representation surfaces at architectural grade: relationship record representation (Determination 2 — the full sixteen-field responsibility table mapped to storage responsibilities); registry representation (Determination 5 — canonical entries, designations/layers, aliases, deprecated entries, candidates, with storage-enforced Reserved protection); reference representation (Determination 1's four-class model plus Determination 3's reference integrity rules); alias representation (Determination 4 — alias records, deterministic resolution, lifecycle, candidate state); persistence representation (Determination 6 — Tier-1 classification, history classes, snapshots, hierarchical recovery, archival). Relationship storage is architecturally complete at the representation level: an implementer can represent any ratified relationship concern without improvisation, and no representation decision reopens ratified semantics.

### D-02 ADR Alignment — Confirmed

The candidate refines and does not redefine. Determination 9 states the boundary explicitly in both directions, and the body bears it out: the record table is "derived from, and subordinate to, ADR-0118's field responsibility table"; the Addendum B "Fact Status" field name is corrected to Relationship Acceptance State per ADR-0118 Determination 8's ratified ruling, with the correction itself load-bearing (risk register carries field-naming drift); vocabulary references never embed semantics (Determination 3); alias storage preserves ADR-0119's invariants structurally without performing its governance (Determination 4/5). Identity, ownership, confidence, strength, acceptance state, vocabulary and alias model are consumed as ratified inputs throughout. No redefinition found.

### D-03 Record Representation Readiness — Confirmed

Determination 2 assigns a storage responsibility to every ratified field — Identity, Participants, Type, Relationship Acceptance State, Confidence, Strength, Evidence, Provenance, Authority, Behaviour, Lifecycle, Classification, Perspective Context, Derived From, Contradictions, Metadata — at responsibility grade, with explicit guards against implementation leakage ("no implementation representation is ratified beyond responsibilities"; serialisation and physical layout remain implementation concerns). Records are steward-complete: every Synaptic-owned concern has a storage home. Sufficient for successor authoring without introducing implementation decisions.

### D-04 Vocabulary Reference Integrity — Confirmed

Relationship records reference registry entry identities, never semantic strings: the reference is to the entry, not to a spelling, layer or designation (Determination 3, position 1); interpretation resolves through the registry with cached forms non-authoritative (positions 2, 5); dangling references are forbidden, with the `related_to` fallback plus provenance-preserved asserted verbs for pre-registry content (position 3); versioning expectations are complete — entries are semantically immutable, deprecated entries are retained, so no per-record type versioning is required, and reclassification occurs through the relationship lifecycle, never silent reference mutation (position 4). Consistent with ADR-0119 Determinations 4–7 throughout.

### D-05 Alias Representation Readiness — Confirmed

The "aliases ≠ canonical entries" invariant is preserved in storage form: aliases are registry-internal records mapping to exactly one canonical entry, never record values, never canonical (Determination 4). Resolution is deterministic; lifecycle follows the canonical entry (retired for new use, retained for historical interpretation); alias candidates (pre-registry asserted verbs, synonym proposals) live in the registry's candidate area — not as entries, aliases or record values — while each record's provenance preserves its historical asserted verb, so candidate rejection loses nothing (position 4, consuming CAND-0119 successor guidance). Sufficient for successor ADRs.

### D-06 Persistence and Historical Integrity — Confirmed

Determination 6 establishes: Tier-1 persistence for every accepted relationship record (F:12.3, bounding A.6 against recomputation); mandatory history classes — lifecycle events, acceptance-state evolution, confidence evolution (retained where it forms part of lifecycle history, with mandatory-event discipline explicitly left as an ADR-0118 semantics ruling, not a storage ruling), supersession and lineage chains, classification changes; indefinite deprecated-vocabulary retention with no expiry path for referenced entries; unbroken supersession chains; Relationship Snapshot participation; hierarchical recovery with post-restoration validation; archival as lifecycle state, never deletion. Representation supports architectural history without redefining lifecycle semantics — history classes are preserved as recorded, and event discipline remains owned by ADR-0118. Consistent with ADR-0118, ADR-0119 and F:12 Tier-1.

### D-07 Aggregate Classification — Confirmed

Determination 7 classifies Relationship Aggregates unambiguously as **derived, non-authoritative, rebuildable operational structures** (a position consistent with all three of the commission's candidate classifications operating together: derived from canonical records, never canonical, maintained for optimisation). The rebuildability invariant — full reconstructibility from canonical records at any time — makes staleness detectable and repairable, and position 6 bounds update coupling: aggregate failure never fails or rolls back canonical persistence. Aggregates cannot become alternate sources of truth: they are never authoritative, never completeness-bearing, restore last in recovery, and an aggregate inconsistency is an operational defect, never a semantic statement.

### D-08 Traversal and Reference Integrity — Confirmed

Determination 8 provides the representation substrate successors need: fabric-scoped independent addressability; participant reference integrity decoupled from residency (F3-D7); content-independent traversal support over records without resolving participant content; vocabulary reference integrity; preference separation. Traversal, discovery, classification and correlation behaviour itself remains explicitly routed (CAND-0130). Storage invariants are stated, bounded and sufficient — behaviour is not defined.

### D-09 Boundary Integrity — Confirmed

No leakage found. Relationship semantics, lifecycle and stewardship remain ADR-0118's; vocabulary semantics, governance and evolution remain ADR-0119's; governance workflows route to CAND-0126; perspective/lens behaviour to CAND-0122; collection behaviour to CAND-0128; discovery/classification algorithms to CAND-0130; mesh behaviour to CAND-0137; operational persistence mechanics to CAND-0143/0144; and database products, storage engines, graph products and serialisation formats are explicitly out of scope (Non-Goals). The quality review's AP register found no vagueness or governance-as-justification patterns. Boundaries are clean against both ratified ADRs.

### D-10 Dependency Readiness — Confirmed

CAND-0122, CAND-0126, CAND-0128, CAND-0130 and CAND-0137 may each author against CAND-0121 without reopening storage semantics: Determination 8's consumption map names the storage surfaces each consumes and the behaviours each authors, and position 7 bars successor redefinition of record structure, registry invariants or the aggregate classification without formal amendment.

**CAND-0123 (Engram Model) additional assessment — recorded:** although outside the commissioning scope's consumption map, CAND-0123 is materially affected by the storage contract. Engram participants fall within the polymorphic participant representation (Determination 2 — self-describing participant class including Engram; Determination 8, position 2 — globally resolvable, residency-decoupled participant references). CAND-0123 must author engram-side relationship participation against Determinations 2 and 8 rather than inventing an engram-participant representation. The consumption map's omission of CAND-0123 faithfully matches the commission's Outcome 10 list (quality-review observation O-3); this determination records the consumption obligation explicitly so the successor cannot miss it.

### D-11 Rebuildability and Canonicality — Confirmed

F3-OQ10 and F12-OQ2 are resolved at architectural grade. The rebuildability invariant (Determination 7, position 3) permits every materialisation strategy — persisted, cached, snapshotted, rebuilt on demand, or any combination, varying by deployment — while guaranteeing the invariants that make each safe: never authoritative, never completeness-bearing, staleness detectable and rebuild-repairable, loss never knowledge loss, restore-last in recovery. Canonical relationship records remain authoritative regardless of materialisation strategy; aggregate existence, absence, staleness or failure has no semantic consequence (Determination 9, position 5). This is a resolution, not a deferral — the register's Open question is closed.

### D-12 Architectural Completeness — Confirmed

A future architect can answer all six questions from this ADR and the ratified baseline alone: what is stored (Determination 1 — canonical records and registry entries); what is referenced (participants, vocabulary entries, evidence, lineage — never embedded); what is canonical (relationship records and registry entries, stored once and independently addressable); what is derived (aggregates, indexes, caches — rebuildable, never authoritative); how aliases are represented (Determination 4); how historical integrity is preserved (Determination 6). DR-01 PASS corroborates: the decision chain is reconstructable from the ADR and its cited evidence without supplementary context.

## Required Outputs

### Output 1 — Determination Summary

**Readiness Category: Category C — Ready For Ratification.**

Overall assessment: CAND-0121 is architecturally sound, boundary-clean and dependency-complete. It resolves the register's formally-deferred aggregate-materialisation question (F3-OQ10/F12-OQ2) at architectural grade through the rebuildability invariant, converts the ADR-0119 registry invariants into enforceable storage structure, and delivers a steward-complete record representation that corrects the Addendum B working-model field naming to ratified semantics. Quality passed at 48/50 with DR-01 PASS and both Minor findings remediated during authoring; no blocking findings remain.

Supporting rationale: every determination question D-01 through D-12 is satisfied on the reviewed evidence; the two remediated Minors were ambiguity and citation defects, not architectural gaps; the one authored extension (registry Tier-1 classification) is transparently reasoned and correctly flagged for disposition visibility.

### Output 2 — Findings Review

- **Critical:** None.
- **Major:** None.
- **Minor:** F-1 (confidence-history class ambiguity, Determination 6 position 2) and F-2 (unqualified internal citation, same position) — both remediated during authoring before review close; no outstanding remediation. Neither remains readiness-impacting.
- **Observations:** O-1 (registry Tier-1 is an authored, transparently derived extension of F:12.3 — disposition authority should note it as authored, not inherited); O-2 (dual preservation of pre-registry verbs is deliberate, not redundant); O-3 (CAND-0123 absent from the commission-scoped consumption map — consumption obligation recorded under D-10); O-4 (post-restoration validation rule is architecturally precise with mechanics correctly deferred to CAND-0143/0144). None is readiness-impacting; O-1 and O-3 are carried into Output 6 successor guidance.

### Output 3 — Dependency Assessment

**CAND-0121 may now serve as the authoritative Relationship Storage Representation record.**

Rationale: the storage contract is complete at representation grade — record structure, registry structure, reference model, alias model, persistence and history requirements, aggregate classification, and the invariant set successors consume. Every downstream concern named in the commission (CAND-0122, 0126, 0128, 0130, 0137, plus CAND-0123 as assessed under D-10 and CAND-0143/0144 as concept-grade consumers) has a named consumption surface and a barred-redefinition boundary. No successor must improvise representation, and none must reopen ratified semantics.

### Output 4 — Disposition Recommendation

**Recommend Ratification.**

Justification: architecture sound (D-01, D-03, D-07, D-11, D-12); alignment confirmed without redefinition (D-02); boundaries clean in all directions (D-09); dependencies satisfied (D-10); quality passed at 48/50 with DR-01 PASS and no outstanding remediation; no blocking findings exist. No conditions attach.

### Output 5 — Promotion Readiness

**Suitable for promotion as ADR-0120 — Relationship Storage Representation**, subject to external authority and the established corpus numbering policy ("corpus numbering follows ratification order"; optional-track candidate CAND-0116 retains no reserved identifier and takes the next available number if subsequently ratified).

**Promotion-time editorial applications required: none beyond the established pattern** — ratified corpus header, Disposition Authority line, numbering note, and Evidence Basis section, per the ADR-0116/0117/0118/0119 promotion pattern; update the candidate to dispositioned status and update the `docs/adr/README.md` index and numbering note. The remediated Determination 6 position 2 text is the review-close text and requires no further amendment.

### Output 6 — Successor Guidance

**CAND-0122 (Perspective and Lens Registry Model):**
- *Reference Consumption Rules:* consume Perspective Context as context references on records (never preference state) and cached type names as non-authoritative presentation data (Determination 1's non-authoritative class); lens-owned preference storage authors against Determination 8, position 5's preference separation.
- *Canonical Record Boundaries:* lens interpretation resolves through the registry; a lens may never treat a cached form as semantic authority (Determination 3, position 5 — registry resolution is authoritative).
- *Vocabulary Conflict Routing:* conflict reconciliation remains interpretation-layer; storage does not arbitrate (Determination 3, position 5).

**CAND-0123 (Engram Model):**
- *Polymorphic Participant Representation:* engram participants are represented through the self-describing participant reference of Determination 2 — participant identity plus participant class — with no engram-specific schema redesign required or permitted at storage level.
- *Reference Consumption Rules:* engram-side relationship participation must author against Determination 8's participant reference integrity (globally resolvable, residency-decoupled, F3-D7 content-independent traversal) rather than introducing an alternative engram-participant representation.
- *Canonical Record Boundaries:* engram lifecycle coupling is barred — relationship records reference engrams, never embed or mutate them (Determination 1, position 2; ADR-0118 independence principle).

**CAND-0130 (Discovery Model):**
- *Traversal Invariants:* author traversal behaviour against Determination 8's content-independent traversal support and fabric-scoped identity; discovery never requires participant-content resolution to traverse.
- *Alias-Candidate Handling:* unadmitted verbs are stored under the `related_to` fallback with the asserted verb preserved in record provenance (Determination 3, position 3; Determination 4, position 4); discovery may surface these as curation signals but may not treat fallback records as a distinct type or reclassify them outside the relationship lifecycle.
- *Aggregate Consumption Rules:* discovery consumes aggregates purely as acceleration — never authoritative, never completeness-bearing (Determination 7); divergence between aggregate and canonical record is resolved in favour of the canonical record by definition.

## Determination Discipline

No re-authoring, scope expansion, technology selection, or semantic alteration was performed; the quality review was not re-run. This determination is advisory — authority remains external, and ratification, promotion and disposition are authority acts.
