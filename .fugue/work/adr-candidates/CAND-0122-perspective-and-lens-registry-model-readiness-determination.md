# CAND-0122 — Readiness Determination

**Candidate:** CAND-0122 — Perspective and Lens Registry Model
**Determination Date:** 2026-11-11
**Path Used:** Path A (quality only)
**DECOR Status:** No DECOR Assessment Present.

## Inputs Consumed

- `.fugue/work/adr-candidates/CAND-0122-perspective-and-lens-registry-model.md` (candidate under determination)
- `.fugue/work/adr-candidates/CAND-0122-perspective-and-lens-registry-model-quality-review.md` (quality assessment — by reference)
- Ratified baseline: ADR-0115, ADR-0116, ADR-0117, ADR-0118, ADR-0119, ADR-0120
- Supporting inputs by reference: ECOS-F-01 (register — CAND-0122 entry; F4-OQ5/OQ2 Closed, lens execution Provisionally Accepted, data models Provisional, inheritance Open, conflict resolution deferred to Governance), ECOS-F-02, ECOS-F-03, ECOS-F-04, ECOS-F-05
- Primary source by reference: `perspective-model.md` (F:4 — §§4.1–4.20, F4-OQ1…OQ6, F4-FC2…FC4)
- Storage-contract input: ADR-0120 (Perspective Context references, vocabulary reference model, cached-forms invariant, successor guidance to CAND-0122)

## Quality Result

- **49 / 50 — PASS** (band 40–50)
- **DR-01: PASS**
- **Anti-patterns:** AP-01…AP-10 all not found
- **Findings:** No Critical; No Major; one Minor (F-1 resolution-mode ownership in composition conflict), **remediated during authoring before review close** — no outstanding remediation
- **Risk/evidence assessments:** clean; candidate-grade data models (F:4.12, F:4.17) transparently recorded as adopted-with-elevation, not inherited as ratified; deferred areas (F4-OQ4, F4-FC4) marked deferred with an explicit successor-assumption bar

## Determination Questions

### D-01 Interpretation Layer Sufficiency — Satisfied

The candidate establishes all six ownership surfaces at architectural grade. Perspective and Lens identity are ratified with the why/how split and the tripartite distinction (Determination 1); interpretation ownership is fixed to the interpretation layer via the Registry Artefact model (Determination 2); preference ownership is fixed to lens configuration and its ratified non-homes are named — records, registry, knowledge state (Determinations 3–4); conflict ownership is fixed to the declarative model here with execution and escalation routed to their owning ADRs (Determination 6); version ownership is fixed to the registries under immutable-version discipline (Determinations 2 and 7). Interpretation is architecturally complete at the registry-model level: a successor author can consume any interpretation concern without improvisation, and no determination reopens ratified semantics.

### D-02 ADR Alignment — Confirmed

The candidate refines ADR-0118, ADR-0119 and ADR-0120 and redefines none. The refinements are additive by construction: Perspective Context gains meaning (influence, Determination 5) atop ADR-0120's ratified storage form (context references, never preference state); lens vocabulary gains configuration semantics atop ADR-0119's registry entries without extending or altering any type (Determination 4 — reference-only, `related_to` fallback, no self-admission); interpretation behaviour gains a model atop ADR-0118 without touching relationship ownership, Relationship Acceptance State, contradiction discipline or classification statuses. Assertion canonicality (ADR-0116) and Fact Status (ADR-0117) are consumed as immutable: thresholds select, they never modify (Determination 3, position 1). No redefinition found.

### D-03 Perspective and Lens Identity Readiness — Confirmed

Determination 1 establishes Perspective = why, Lens = how as stable, sourced constructs (F:4.1/F:4.2/F:4.17), held apart from Assertion = what is known and Engram = what is understood. The hierarchy position of every construct is stated; the Paradigm position is honestly marked unresolved rather than quietly filled. The Engram side of the distinction is deliberately not authored — CAND-0123's obligation — but the *distinction* itself is complete: a lens can never be knowledge, knowledge can never be a lens, and the exactly-one-Perspective and may-exist-without rules are recorded as consumption obligations rather than invented here. Downstream authoring can proceed on this identity model without amendment.

### D-04 Reuse and Composition Resolution — Confirmed

F4-OQ6 and F4-FC2 are resolved with minimum mechanism. The ratified reuse model is lens reuse without coupling (F:4.19) plus composition as an explicit, ordered, versioned execution pipeline (F:4.6) — structural perspective inheritance is not ratified, no override semantics exist, and the determination bars reintroduction except through formal amendment (Determination 1, position 6). The resolution follows the register's own recorded reasoning (composition already provides the reuse power) rather than asserting a preference; the OC-6/AR-3 pair engages the open area genuinely rather than strawmanning it. The closure is legitimate and durable.

### D-05 Registry and Stewardship Readiness — Confirmed

The Lens Registry and Perspective Registry are sufficiently defined: identity, immutable versioning, discoverability responsibilities, separate governance tracks and responsibility-grade data models with recorded elevation (Determination 2). Ownership is unambiguous across all four parties and conflict-free by construction — RegistryHub stewards canonical definitions (F:4.16, ADR-0115); Governance determines approval, activation, supersession, escalation and participation-mode enforcement (routed, not authored); Synaptic retains sole relationship ownership and records Perspective Context only; Understanding consumes lens chains as execution input (Determination 9). Stewardship of definitions and authority over acceptance are explicitly separated, so no stewardship conflict remains.

### D-06 Preference Boundary Integrity — Confirmed

"Registry owns meaning; lenses own preference" is not merely restated — it is made enforceable. Preference, weighting and thresholds have a ratified home (lens/perspective configuration, Determinations 3–4) and ratified non-homes (knowledge records, registry entries, any epistemic field). The selection-only rule is airtight: Fact Thresholds and Confidence Thresholds reference ADR-0117 values as attention boundaries and never modify, assign or demote Fact Status, any confidence class or Relationship Acceptance State (Determination 3, position 1); Relationship Preferences are expressed over referenced registry types and add no type semantics (Determination 4). Vocabulary Conflict stays at ADR-0119 reconciliation and never produces competing canonical entries (Determination 4, position 5). No boundary erosion found.

### D-07 Conflict Model Readiness — Confirmed

The conflict model is complete at declarative grade: five conflict classes (Vocabulary, Significance, Threshold, Relationship Preference, Governance), six resolution modes as configurable properties, the Knowledge Preservation Principle (prioritise/weight/rank/suppress/hide/promote/deprioritise — never remove, invalidate or demote), and constraint accumulation over knowledge-filtering (Determination 6). The three-way routing is explicit and non-overlapping: the declarative model here; execution in CAND-0124 (with the composition-governs rule and mode precedence fixed by the F-1 remediation); escalation policy in CAND-0126 (resolving F4-FC3's deferral destination). Contradiction discipline is preserved untouched — interpretation conflict is distinct from ADR-0118 Relationship Contradiction and ADR-0117 Assertion Challenge, and surfacing either contributes evidence, never demotion. Ownership is clear.

### D-08 Versioning and Reproducibility Readiness — Confirmed

Immutable versions, the six-state lifecycle (applied to both classes), the no-auto-invalidation rule for downstream Engrams, compound-lens dependency tracking and separate evolution tracks are all sufficiently defined (Determination 7, consuming F:4.15/F:4.20). Historical reproducibility is architecturally guaranteed: the recording *requirement* — lens version and perspective version in effect recorded in any resulting Engram — is ratified here, with Engram-side structure correctly routed to CAND-0123. Future architects can reproduce historical understanding from rooted artefacts once CAND-0123 ratifies its side of the recording obligation; this ADR supplies everything on the interpretation side and bars nothing on the Engram side. Lifecycle *transitions* remain governance acts, correctly not authored as workflow mechanics.

### D-09 Storage Contract Consumption — Confirmed

ADR-0120 is consumed correctly and conservatively (Determination 8): Perspective Context is consumed as the ratified context-reference field with this ADR defining only its meaning; vocabulary references resolve through the registry with cached names non-authoritative everywhere in the interpretation layer; canonical record boundaries hold (no preference or interpretation state written into knowledge records); aggregates are consumed as derived, non-authoritative, rebuildable structures only. Interpretation-layer registry storage is appropriately out of scope — the determination explicitly declines to author it and names the boundary source (Determination 8, position 3) a future storage ADR would consume, following the ADR-0120 pattern. This is correct layering, not a gap: the commission's non-goals bar storage representation here.

### D-10 Dependency Readiness — Confirmed

All five successors may author against CAND-0122 without reopening interpretation semantics:

- **CAND-0123 (Engram Model)** — consumes Perspective Identity, the exactly-one-Perspective rule (with the may-exist-without rule), lens/perspective version recording, and Perspective Contributors as Engram-side context references; Determination 10 names the surfaces and bars semantic redefinition.
- **CAND-0124 (Understanding Model)** — consumes lens chains as execution input, composition as execution pipeline, conflict-mode execution, constraint accumulation and the no-removal invariant; execution mechanics are wholly its own.
- **CAND-0126 (Governance Stewardship Model)** — consumes governance-rules enforcement, lifecycle transition authority, escalation policy (F4-FC3's outcome), engram invalidation/rebuild marking policy and participation-mode enforcement.
- **CAND-0130 (Discovery Model)** — consumes registry discoverability and preference-aware discovery without preference ownership.
- **CAND-0137 (Mesh Re-Evaluation)** — consumes lens-version staleness as a re-evaluation trigger and contradiction-as-evidence without demotion.

Each consumer's obligations are named, each closed concern is listed, and the deferred areas are barred from assumption — no consumer can be forced to reopen interpretation semantics.

### D-11 Deferred-Area Discipline — Confirmed

F4-OQ4 (Paradigm) and F4-FC4 (Chord representation) are treated with correct discipline: both are recorded as explicitly deferred in the Status section, Paradigm occupies its hierarchy position as an unresolved concept rather than being quietly defined, and Determination 10, position 2 bars any successor from assuming Paradigm or Chord semantics without formal commissioning. No semantic leakage occurred: the ADR neither defines nor implies definitions for either area, and the prohibition is recorded where successor authors will encounter it.

### D-12 Architectural Completeness — Confirmed

A future architect can answer all six questions from this ADR and the ratified baseline alone: what a Perspective is (Determination 1 — why, executable registry form); what a Lens is (Determination 1 — how, configuration mechanism); who owns preferences (Determinations 3–4 — lens configuration, with named non-homes); how interpretations are versioned (Determination 7 — immutable versions, six states, reproducibility recording); how conflict works (Determination 6 — classes, modes, preservation, accumulation, routing); and how interpretation differs from knowledge (Determination 1 — the tripartite distinction, no epistemic status for configuration). The DR-01 PASS conclusion remains valid under readiness review: the reasoning chain is complete, self-sufficient and reconstructable from the ADR plus its cited evidence.

## Output 1 — Determination Summary

```text
Determination Category:  Category C — Ready For Ratification

Overall Assessment:      The interpretation layer is architecturally
                         complete at the registry-model level. Identity,
                         ownership, preference boundaries, conflict
                         model, versioning and storage consumption are
                         all established at architectural grade without
                         redefining any ratified concern.

Supporting Rationale:    49/50 PASS, DR-01 PASS, no anti-patterns,
                         the single Minor finding remediated during
                         authoring, boundaries clean against ADR-0115
                         through ADR-0120, open areas resolved with
                         minimum mechanism, deferred areas protected,
                         and all five successor consumption surfaces
                         defined.
```

## Output 2 — Findings Review

```text
Critical:     None
Major:        None
Minor:        F-1 (resolution-mode ownership in composition
              conflict) — remediated during authoring before
              review close; verified present in the reviewed
              text. Not readiness-impacting.
Observations: O-1 OC-6/AR-3 overlap is deliberate house pattern.
              O-2 Perspective Contributors glossed inline;
              Engram-side definition is CAND-0123's.
              O-3 Interpretation-layer registry storage correctly
              declined; boundary source recorded for any future
              storage commission.
              O-4 Deferred-area bars are load-bearing and should be
              repeated in successor commissions.
None remain readiness-impacting.
```

## Output 3 — Dependency Assessment

CAND-0122 may now serve as the authoritative Perspective and Lens Registry Model record. The candidate closes every concern the commission scoped — identity, registry model, preference model, vocabulary boundaries, classification context, conflict model, versioning — resolves two open register areas (F4-OQ6/F4-FC2 by ruling; F4-OQ3/F4-FC3 by routing), elevates the provisional source models honestly, and establishes consumption contracts precise enough that each of the five named successors has a named surface set with redefinition barred. No architectural gap, dependency blocker or boundary violation remains.

## Output 4 — Disposition Recommendation

```text
Recommendation: Recommend Ratification
```

Justification: quality passed at 49/50 with DR-01 PASS and no anti-patterns; the only Minor finding was remediated before review close; the candidate refines and never redefines the ratified baseline; the ADR-0119 preference separation and ADR-0120 storage contract are preserved by construction rather than by assertion; the conflict model protects knowledge (no-removal, constraint accumulation) while routing execution and policy to their owning ADRs; and the reuse-without-inheritance ruling closes an open area with the minimum defensible mechanism. No conditions are required.

## Output 5 — Promotion Readiness

The candidate is suitable for promotion as:

```text
ADR-0121

Perspective and Lens Registry Model
```

within `docs/adr/`, subject to external authority disposition and the established corpus numbering policy (corpus numbers follow ratification order — the candidate/corpus offset is accepted and intentional; optional-track CAND-0116 retains no reserved identifier).

Promotion-time editorial applications required: **none beyond the established promotion pattern** — ratified corpus header, Disposition Authority line, Numbering Note, Evidence Basis section, and candidate status update to Dispositioned, following the ADR-0118/0119/0120 precedent. The candidate's Follow-On Considerations already record the expected corpus identifier; no content amendment is needed at promotion.

## Output 6 — Successor Guidance

### CAND-0123 — Engram Model

```text
Perspective Identity Consumption
  Engrams record the Perspective under which they were
  produced. Exactly one Perspective per Engram; Engrams
  may exist without one (Determination 1, position 4).
  Do not redefine either rule.

Version Recording Obligations
  Record the lens version and perspective version in
  effect for every produced Engram (Determination 7,
  position 3). The recording requirement is ratified
  here; the Engram-side structure is CAND-0123's to
  define.

Perspective Contributor Handling
  Perspective Contributors — perspectives whose
  interpretation influenced an Engram's creation — are
  recorded as context references (Determination 5,
  Determination 10). Contributors never own the Engram,
  never carry preference state onto it, and never gain
  acceptance authority.

Historical Reproducibility Requirements
  Engram-side structure must make replay possible from
  recorded versions alone; superseded lens versions
  remain retrievable from the Lens Registry (immutable
  versions, Determination 7). No auto-invalidation:
  stale/rebuild marking is a governance policy consumed
  from CAND-0126.
```

### CAND-0124 — Understanding Model

```text
Conflict Execution Boundaries
  Execute the six resolution modes over the five
  conflict classes exactly as ratified (Determination 6).
  Where member lenses conflict on modes, the
  composition's declared mode governs; mode precedence
  is CAND-0124's to define (F-1 remediation). Do not
  alter the class taxonomy or the modes themselves.

Composition Rules
  Composition is an execution pipeline, never
  inheritance (Determination 1, position 6). Composition
  order is part of the deterministic definition (F:4.4).
  Accumulate constraints; never filter knowledge out of
  the fabric (no-removal invariant, Determination 6,
  positions 3–4).

Interpretation Boundaries
  Execution may constrain views only. Suppression,
  hiding and deprioritisation are view constraints; no
  execution path may remove, invalidate or demote
  knowledge, alter Fact Status, or transfer Synaptic
  relationship ownership. Lens Behaviour is
  Understanding Behaviour — define execution mechanics,
  not new configuration semantics.
```

## Determination Discipline Compliance

This determination re-authored nothing, introduced no interpretation semantics, resolved no deferred areas, expanded no scope and re-ran no review. It is strictly a readiness assessment, dependency assessment, disposition recommendation and promotion-readiness evaluation using completed authoring and review evidence.
