# CAND-0120 — Readiness Determination

**Candidate Under Determination:** CAND-0120 — Relationship Vocabulary
**Determination Date:** 2026-11-11
**Path Used:** A (Quality only)
**DECOR Status:** No DECOR Assessment Present.

## Inputs Consumed

- `.fugue/work/adr-candidates/CAND-0120-relationship-vocabulary.md` (candidate under determination)
- `.fugue/work/adr-candidates/CAND-0120-relationship-vocabulary-quality-review.md` (quality assessment — 49/50 PASS, DR-01 PASS)
- Ratified baseline by reference: `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md`, `docs/adr/ADR-0116-knowledge-assertion-model.md`, `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md`, `docs/adr/ADR-0118-relationship-model.md`
- Supporting inputs by reference: ECOS-F-01…05 (`.fugue/work/adr-extraction/`)
- CAND-0119 readiness Output 6 successor guidance (Vocabulary Ownership, Acceptance-State Semantics, Relationship Type Governance, Supersession Vocabulary Alignment)

## Quality Evidence Review

The quality assessment records **49/50 — PASS** (Strong ADR band), **DR-01 PASS**, no anti-pattern instances across AP-01…AP-10, no Critical findings and no Major findings. One Minor finding (F-1 — interim handling of asserted relationships carrying unadmitted verbs) was identified and remediated during authoring before review close; no outstanding remediation remains. The single point deduction (Q-06) is recorded for transparency against the remediated gap and does not represent residual risk.

## Determination Questions

### D-01 Vocabulary Sufficiency — SATISFIED

CAND-0120 establishes all five required dimensions at architectural grade:

- **Vocabulary Model** — the three-layer Core/Extended/Emergent model (Determination 1) with layer defined as supply path and governance posture, not semantic privilege.
- **Vocabulary Identity** — one canonical registry entry per meaning, with the alias model carrying synonymous forms (Determination 4, positions 5–6; Determination 2).
- **Vocabulary Governance** — the full A.3 resolution (Determination 4): RegistryHub stewards the registry, Synaptic discovers and classifies without self-acceptance, Governance determines acceptance, suppliers propose.
- **Vocabulary Evolution** — the seven-stage pipeline from proposal through deprecation (Determination 6), with defined Emergent→Extended and Extended→Core paths.
- **Vocabulary Ownership** — unambiguous: the registry owns meaning; lenses own preference; suppliers never own relationships (Determination 7).

Relationship Meaning is now architecturally complete at the vocabulary level. ADR-0118 established what Relationships are; CAND-0120 establishes what they mean, and the two records close the Synaptic conceptual layer without overlap.

### D-02 ADR Alignment — SATISFIED

The candidate **refines ADR-0115 and ADR-0118 and redefines neither**. Verified against each ratified concept:

- **Assertion Canonicality** — untouched; vocabulary operations never require Assertion mutation (Determination 3, position 3), preserving ADR-0118 Determination 3 by construction.
- **Fact Status** — never referenced as a vocabulary value; the ADR explicitly separates type values from acceptance semantics (Determination 2, position 4).
- **Relationship Identity** — vocabulary classifies existing first-class artefacts; it does not alter their identity, ownership or independence.
- **Relationship Confidence** — not defined, not redefined; excluded in Non-Goals.
- **Relationship Acceptance State** — the type system classifies the connection, never the standing (Determination 2, position 4), exactly per the CAND-0119 successor guidance.
- **Challenge Discipline** — `contradicts` and `challenges` are pinned as Reserved to the ADR-0118 contradiction model and the ADR-0117 challenge discipline: evidence → review, never demotion.

The four ADR-0118 immutable constraints are carried as commission constraints and are respected by construction in every determination.

### D-03 Layer Model Readiness — SATISFIED

Determination 1 defines all three layers with supply path, governance posture and admission rules. The "layer = supply path, not semantic privilege" position is explicit (Determination 1, position 4), which correctly prevents Extended types being second-class in interpretation while keeping Core types architecturally protected. The model is authoring-ready: CAND-0121 can store layer designations; CAND-0130 can classify into the layers; CAND-0128 can supply collection-family Extended types through the fixed channel.

### D-04 Canonical Type Readiness — SATISFIED

The twelve-type canonical registry set matches the union of the F:3 §9 core examples and the F:10.7 epistemic set, validated and ratified rather than copied. Determination 3 provides all five semantic facets — Definition, Purpose, Interpretation, Expected Usage, Governance Expectations — for every canonical type in a single table, with the F:10.7 definitions adopted and marked as adopted, and the epistemic types' boundary to acceptance state stated per type. The `related_to` fallback and curation-signal rule give the set operational integrity under F3-D9.

### D-05 Governance Resolution — SATISFIED

A.3 is fully resolved. Each element verifies:

- **Supplier rights** — Collections, Perspectives, Governance and Plugins supply Extended candidates (the F:3 §9 supplier list ratified verbatim); supply is proposal, not admission.
- **Registry ownership** — RegistryHub stewards the canonical registry, consistent with ADR-0115's "RegistryHub owns canonical definitions".
- **Acceptance authority** — Governance determines acceptance; Synaptic never self-accepts (A.3 Q1 answered).
- **Duplicate handling** — one canonical entry per meaning; first accepted form stands, later duplicates become aliases or are rejected (A.3 Q5).
- **Synonym resolution** — synonym sets map to one canonical type with recorded aliases, resolved by RegistryHub curation under Governance acceptance (A.3 Q6, with the `travelling_with` example).
- **Naming authority** — resolved explicitly: lowercase snake_case canonical form; RegistryHub assigns canonical names under Governance acceptance (A.3 naming-authority deferral closed).
- **Vocabulary evolution** — the Determination 6 pipeline covers introduction through deprecation (A.3 Q7).

No ownership ambiguity remains. The ratified governance sentence — Governance determines acceptance; Synaptic stewards relationships and classification; RegistryHub records canonical vocabulary — preserves ADR-0115 exactly.

### D-06 Registry and Alias Integrity — SATISFIED

"One canonical entry per meaning" is established as a registry invariant (Determination 4, position 5). Duplicate types, synonymous types and competing names are each governed: duplicates are reconciled at acceptance; synonyms are alias-mapped to the canonical entry; competing names cannot arise because only RegistryHub records canonical names (Determination 5, position 6). The alias model preserves semantic integrity because aliases are recorded *as aliases of* a canonical entry — interpretation always resolves through the canonical semantics — and the remediated Determination 5 position 4 ensures asserted verbs from unadmitted sources are preserved as provenance rather than silently discarded or recorded as types.

### D-07 Boundary Integrity — SATISFIED

No leakage was found into any protected scope:

- **Relationship confidence, lifecycle, acceptance state** — excluded in Non-Goals and untouched in the determinations; vocabulary never carries acceptance semantics.
- **Storage models / implementation design** — routed to CAND-0121 (registry storage representation, alias encoding); no storage semantics appear in the ADR.
- **Discovery mechanics** — Determination 5 fixes that discovery and classification are distinct but defines neither's execution; routed to CAND-0130.
- **Perspective semantics** — lens vocabulary fields are treated as configuration referencing registry values; lens models routed to CAND-0122.
- **Governance workflows** — per-type policy mechanics explicitly consumed at concept grade only; routed to CAND-0126.
- **Collection governance** — F8-OQ4 remains Open and routed to CAND-0128; only the supply channel is fixed.

The ADR refines without redefining; all closed ADR-0118 concerns appear only as immutable inputs.

### D-08 Vocabulary Evolution Readiness — SATISFIED

The Determination 6 pipeline is complete: Proposal → Candidate → Classification → Acceptance → Admission → Promotion → Deprecation, with entry conditions and constraints at each stage. The Emergent→Extended path is defined (governance admission, Extended by default); the Extended→Core path is defined (demonstrated fabric-universal utility, semantic stability, absence of collision, plus architectural ratification — deliberately stricter than governance acceptance alone). Deprecation never forces mutation, preserving relationship independence. No pipeline stage can violate the four ADR-0118 constraints (Determination 6, position 4).

### D-09 Dependency Readiness — SATISFIED

All six successor ADRs may author against CAND-0120 without reopening vocabulary semantics:

- **CAND-0121 (Relationship Storage Representation)** — the registry is defined as persisted structure with values as referenced data; CAND-0121 authors storage representation and alias encoding against Determinations 1–4 without redefining them.
- **CAND-0122 (Perspective and Lens Registry Model)** — lens vocabulary fields, Relationship Preference, Weighting and Classification Context (F:3 §16, F:4.12, F:4.15) author against Determination 7's boundary; Vocabulary Conflict reconciliation is routed as an interpretation-layer concern.
- **CAND-0126 (Governance Stewardship Model)** — consumes the acceptance pipeline and stewardship split at concept grade and authors the per-type policy mechanics this ADR deliberately excludes.
- **CAND-0128 (Collection Model)** — resolves F8-OQ4 within the Extended supplier channel fixed here; the Core admission of `contains` is structural, with collection semantics layered without redefinition.
- **CAND-0130 (Discovery Model)** — authors discovery and classification mechanics against Determination 5's distinction, the fallback rule and human escalation.
- **CAND-0137 (Mesh Re-Evaluation and Contradiction)** — consumes the ratified epistemic types under the Reserved-pinned contradiction → evidence → review discipline.

No dependency requires additional foundational clarification.

### D-10 Architectural Completeness — SATISFIED

A future architect can answer all six questions using this ADR and the ratified baseline alone:

- *What relationship types exist?* — the Determination 2 canonical set, plus registry-admitted Extended types (Determination 1, 6).
- *Who defines them?* — RegistryHub records canonical definitions under the Determination 4 split.
- *Who approves them?* — Governance, through the acceptance stage (Determination 4, 6).
- *How do new types appear?* — the Determination 6 pipeline, via supplier proposal or Synaptic discovery.
- *How are duplicate meanings handled?* — one canonical entry per meaning, alias reconciliation (Determination 4).
- *How are types deprecated?* — Determination 6, with historical preservation and no forced mutation.

DR-01 PASS from the quality review independently confirms reconstructability.

## Output 1 — Determination Summary

**Determination Category: Category C — Ready For Ratification.**

**Overall Assessment:** CAND-0120 is architecturally sound, fully evidenced, properly scoped and dependency complete. It resolves the A.3 vocabulary governance questions and the naming-authority deferral in full, ratifies the settled layering model and the epistemic type set with ADR-0118-aligned protections, and closes the Synaptic conceptual layer by pairing ADR-0118 (what Relationships are) with this ADR (what Relationships mean).

**Supporting Rationale:** Quality 49/50 PASS with DR-01 PASS and no Critical, Major or outstanding findings; every determination question D-01…D-10 is satisfied; boundary discipline is clean against the ADR-0118 closed list and all reserved successor scopes; and the sole Minor finding was remediated during authoring before review close.

## Output 2 — Findings Review

| Severity | Count | Detail | Readiness Impact |
| --- | --- | --- | --- |
| Critical | 0 | — | None |
| Major | 0 | — | None |
| Minor | 1 | F-1 (interim handling of asserted relationships carrying unadmitted verbs) — remediated during authoring, Determination 5 position 4, before review close | None — no outstanding remediation |
| Observations | 3 | O-1 (`contains` Core admission with F8-OQ4 collection semantics routed to CAND-0128); O-2 (Core-promotion ratification mechanics formalisable by CAND-0126); O-3 (governance-family Extended set enumeration deferred to CAND-0126) | None — all successor-facing guidance, correctly routed |

No finding remains readiness-impacting.

## Output 3 — Dependency Assessment

**CAND-0120 may now serve as the authoritative Relationship Vocabulary record.** Rationale: the vocabulary model, canonical set, per-type semantics, governance resolution, alias integrity and evolution pipeline are all complete at architectural grade; all six downstream ADRs (CAND-0121, 0122, 0126, 0128, 0130, 0137) have defined authoring surfaces against it; and no determination requires supplementary foundational clarification. The ADR-0118 Non-Goals that routed vocabulary values, the layered model, vocabulary governance and naming authority to this candidate are fully consumed.

## Output 4 — Disposition Recommendation

**Recommend Ratification.**

Justification: the architecture is sound and internally consistent; it refines ADR-0115 and ADR-0118 without redefining either; the quality review passed at 49/50 with DR-01 PASS and no Critical or Major findings; all dependencies are satisfied; no blocking findings exist. No conditions are required. Per the conservative-outcome rule, Category B was considered and rejected because no mandatory corrections, required amendments or blocking editorial actions remain — the sole Minor finding is already remediated.

## Output 5 — Promotion Readiness

**Suitable for promotion as ADR-0119 — Relationship Vocabulary**, subject to external authority confirmation and the established corpus numbering policy (corpus numbers follow ratification order; the candidate/corpus offset is accepted and intentional per the policy reaffirmed at ADR-0116/0117/0118 ratification).

**Promotion-time editorial applications required:** none of architectural substance. The following are recording-only actions for the ratifying authority:

1. Update the candidate Status section from *Draft — Ready For Quality Review* to the ratified posture, recording the disposition outcome and quality/ready evidence, mirroring the ADR-0116…0118 promotion pattern.
2. Record the disposition date and corpus identifier in the provenance block's `Disposition` field (external authority act only).
3. Verify corpus numbering continuity against `docs/adr/README.md` at promotion time (next free identifier expected to be ADR-0119).

## Output 6 — Successor Guidance

### CAND-0121 — Relationship Storage Representation

- **Registry Storage Boundaries.** The vocabulary registry is persisted structure; CAND-0121 determines its storage representation. Relationship records reference type values; they never embed semantics. Layer designations (Core/Extended/Emergent) and Reserved flags are registry metadata carried by storage, not by relationship records.
- **Alias Representation.** Aliases are recorded as aliases *of* a canonical entry (Determination 4, positions 5–6); storage must make alias→canonical resolution deterministic and must not admit duplicate canonical entries. Pre-registry asserted verbs captured as provenance (Determination 5, position 4) require a storage representation for alias-candidate state.
- **Vocabulary Reference Model.** Type values on relationship records are referenced data; CAND-0121 defines the reference mechanics (identifier form, resolution path) without altering registry semantics. Unadmitted type values must not be storable as type values — the `related_to` fallback governs.
- **Canonical Entry Preservation.** Deprecation retains registry entries for historical interpretation (Determination 6); storage must preserve deprecated entries and the recorded types of existing relationships across vocabulary evolution. Storage never forces reclassification.

### CAND-0122 — Perspective and Lens Registry Model

- **Perspective Preference Boundaries.** Lens vocabulary fields, Relationship Preference, Relationship Weighting and Classification Context (F:3 §16, F:4.2, F:4.12, F:4.15) are interpretation-layer configuration referencing registry values (Determination 7). A lens may express preference and weight over registry types; it may never extend, alter or shadow registry semantics. Perspectives supplying Extended candidates do so through the acceptance path as suppliers, not as configuration.
- **Vocabulary Conflict Routing.** Vocabulary Conflict and Relationship Preference Conflict (F:4.10) are interpretation-layer reconciliation concerns; they never produce competing canonical registry entries. CAND-0122 authors the reconciliation behaviour within this boundary.
- **Canonical Entry Preservation.** Lens configuration must degrade gracefully when a referenced type is deprecated: preferences over deprecated types remain recorded but cannot mint new semantic authority. Interpretation context (Determination 5, position 7) shapes how a type reads within a perspective; it never rewrites the registry entry.

## Determination Discipline

This determination is strictly a readiness assessment, dependency assessment, disposition recommendation and promotion-readiness evaluation over completed authoring and review evidence. The candidate was not re-authored, no scope was expanded, no new relationship types were created, no governance ownership was altered, and the quality review was not re-run.

## Expected Outcome Record

```text
CAND-0120 Readiness Determination
Readiness Category:  Category C — Ready For Ratification
Dependency Assessment: Satisfied — authoritative Relationship Vocabulary record
Disposition Recommendation: Recommend Ratification
Promotion Recommendation: ADR-0119 (subject to external authority)
```

Suitable for submission to the ECOS-F Architecture Authority.
