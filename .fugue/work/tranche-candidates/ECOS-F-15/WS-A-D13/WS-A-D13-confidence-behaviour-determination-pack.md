# WS-A-D13 — Confidence Behaviour Determination Pack

<!-- RETIREMENT METADATA (ADDENDUM-03 §5 — additive only, content unaltered) -->
<!-- Status: HISTORICAL-CANDIDATE (CA-15-2: ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE) -->
<!-- Superseded By: Tranche-15-Understanding-Realisation/WS-A-D13-confidence-behaviour-determination-pack.md (Authoritative Confidence Baseline) -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-03; dispositioned by AUTHORITY-ECOS-F-15-D13-DISPOSITION-01 (DG-01 CLOSED) -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Authority status: PROVENANCE ONLY — do not use as authoritative reference -->

**Parent Act:** AUTHORITY-ECOS-F-15-WS-A-D13-COMMISSION-01
**Gate:** DG-01 Confidence Behaviour Gate (AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-01)
**Status:** DISPOSITIONED — DG-01 CLOSED by AUTHORITY-ECOS-F-15-D13-DISPOSITION-01 (CONF-1..CONF-5 adopted; CONF-7..CONF-10 issued; DP-1=B, DP-2=A, DP-3=B, DP-4=B, DP-5=B, DP-6=HYBRID, DP-7=B). Work product remains uncommitted pending its own grant.
**Date:** 2026-12-03
**Evidence classification:** All findings carry citations (file + locator). Where the corpus is silent this is stated as SILENT — never inferred into existence. Analyst recommendations are labelled RECOMMENDED and remain subject to Authority determination.

---

## D13-D1 — Confidence Doctrine Review

### D1.1 The ratified doctrine spine

The corpus contains a coherent, consistent confidence doctrine with one central owner and named stewards per class. No contradiction was found across shared-understanding, implementation-architecture, platform-decisions, ADRs, F:14 matrices or Authority dispositions.

**Central ruling — ADR-0117 Determination 7 (Canonical Confidence), `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` L434–473 (RATIFIED):**

> "Canonical Confidence is the Assertion's own confidence in its statement. It records strength of belief in the statement as made… a property of the canonical Assertion itself, not of any evaluation of it."
> "Fact Status = acceptance position… Canonical Confidence = strength of belief… Both may influence one another; neither determines the other."
> "Canonical Confidence is distinct from every derived or structural confidence class: … Perspective Confidence … Reserved to CAND-0122. Relationship Confidence … Reserved to CAND-0119. Understanding Confidence — the confidence of understanding outputs and Engrams; derived from the understanding process, not canonical. Reserved to CAND-0123 and CAND-0124. Governance Confidence … Reserved to CAND-0126. … Only Canonical Confidence is Assertion semantics. Every other confidence class is a derived, structural or process evaluation and belongs to its own steward and ADR."

**Consequence:** Confidence in Lattice is not one concept — it is a *family of per-class-owned epistemic states* with a ratified independence discipline. Any D13 determination must be made per class, not globally.

### D1.2 The ratified class register

| Confidence class | Owner / steward | Governing source | Status |
|---|---|---|---|
| **Canonical Confidence** | Lattice (Assertion semantics) | ADR-0117 D7; knowledge-foundations F:2.5, F:2.13A | Ratified, defined |
| **Perspective Confidence** | Perspective steward | ADR-0117 D7 → CAND-0122 | Ratified as class; semantics reserved |
| **Relationship Confidence** | Synaptic | ADR-0118 D4 ("epistemic state of the connection itself"; "Synaptic evolves confidence; Lattice stores resulting knowledge", D9) | Ratified |
| **Understanding Confidence** | Understanding steward | ADR-0117 D7 → CAND-0123/0124 | Ratified as class; **semantics reserved — no corpus text defines it** |
| **Governance Confidence** | Governance steward | ADR-0117 D7 → CAND-0126 | Ratified as class; semantics reserved |
| **Engram Confidence** | Engram trust metadata | ADR-0122 D5 ("recorded understanding state, never Fact Status") | Ratified |
| **Fabric-plane trust confidence** | Federation trust posture | ADR-0148 FT-2 (Trust Posture Record: "level, confidence, basis, lineage, status"); ADR-0134 D3 ("an ordinal confidence discipline in the ADR-0117 style, never a hidden numeric score") | Ratified; distinct from knowledge confidence |

### D1.3 Ratified independence and separation guarantees

1. **Confidence ≠ Fact Status.** "Both may influence one another; neither determines the other" (ADR-0117 D7). Unification on one scale rejected (ADR-0117 Alternatives Rejected L695–703).
2. **Confidence ≠ acceptance.** "Confidence alone does not cause acceptance" (ADR-0118 D8); "confidence does not pre-assign status" — promoted knowledge admits at Supposed "regardless of the confidence that produced the promotion" (ADR-0118 D9).
3. **Confidence ≠ contradiction.** "What does not constitute a contradiction — uncertainty (modelled by confidence…)" (ADR-0132 D2).
4. **Confidence ≠ visibility.** "a visibility denial is not a status signal and a status signal is not a visibility rule" (ADR-0133 Evidence basis).
5. **Confidence ≠ health/truth signal.** "health indicators never change Fact Status, confidence, canonical content, identity or authority" (ADR-0138 D1).
6. **Confidence ≠ maturity.** "Assertion Confidence, Relationship Confidence, Engram Maturity remain distinct concepts and are not treated as interchangeable measures" (IA-08-AC18, contract guarantee).
7. **Confidence ≠ stimulus magnitude.** "Magnitude does not imply: Importance, Trust, Confidence, Truth" (IA-06 §4.4/A.9).
8. **Engram trust ≠ source-assertion trust.** "Trust in an Engram is not automatically derived from trust in its source Assertions" (engram-model L773; perspective-model L2243).
9. **Confidence ≠ reference property.** "References do not provide: … Confidence …" (PSU-002 L527–539).

### D1.4 Ratified mutation boundaries

Confidence may only be altered through specific, named, non-direct channels:

- **Understanding shall not mutate it.** "Understanding execution shall not directly mutate: … Confidence values, Trust values … during Understanding execution" (IA-05 §12.1, §6.5, IA-05-AC9 — stated three times; ADR-0123 D5 for conflict execution).
- **Stimulus shall not mutate it.** "Stimulus Events shall not directly modify: Assertions, Relationships, Engrams, Confidence, Trust, Maturity" (IA-06 §11.3; IA-06-AC14).
- **Re-Evaluation shall not directly mutate it.** "Re-Evaluation shall not directly mutate authoritative artefacts. All mutations shall occur through existing governance and lifecycle processes" (IA-09; IA-09.16). Re-evaluation *recomposes* — Confidence Review is one of four ratified review passes (ADR-0132 Status/D4) producing "Confidence Candidate" outcomes.
- **Usage alone shall not raise it.** "Usage alone shall not imply confidence increase. Additional evidence may be required" (IA-07 §12.5).
- **Evolution must be evidence-backed and policy-approved.** "Canonical and Perspective Confidence may evolve. Such evolution must be evidence-backed and policy-approved" (IA-07 §12.4). "Policies own: Decision. Handlers own: Recommendation" (IA-07 §10.3). Adjustment algorithms are explicitly implementation-defined (IA-07-O2).
- **Thresholds select, never modify.** "Thresholds select; they never modify" (ADR-0121 D3).

### D1.5 Doctrine posture at F:14 close

The realised estate is **infrastructure-complete, interpretively incomplete** for confidence (IL-3, accepted posture; F14-D4-D12 L81, L110):

- Confidence is stored, validated at admission, carried as `ConfidenceValue` across FA-* contracts, and evolves only by riding UPS-2 succession (0.60→0.72→0.84, LS-5).
- Retrieval and discovery ordering are **confidence-invariant** (G-5, digest-proven; active tracked finding under COND-DS-B / COND-RC-1).
- WTW-10-B (AUTHORITY-ECOS-F-14-4-ADDENDUM-03 L91–95, adopted in full by AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01 §2): Confidence-Aware Retrieval is among the capability domains "not yet substantially realised", Authority-routed to F:15 (RC-R-2; Closure Disposition §5 WTW-10 AUTHORITY ACCEPTED, §9 F:15 baseline).

### D1.6 Explicitly open doctrine questions carried into D13

| Open item | Where recorded | Disposition state |
|---|---|---|
| **F12-OQ1** — single confidence vs Perspective-Specific Confidence Profiles | operational-model F12-OQ1 L1165–1177; ADR-0136 D11 ("F12-OQ1 REMAINS OPEN — … the single-versus-per-profile question is recorded standing, not discharged") | OPEN — Authority |
| Confidence adjustment algorithms | IA-07-O2 ("remain implementation-defined") | OPEN — becomes WS-B Confidence Formalisation obligation |
| Understanding Result schema (incl. any confidence field) | IA-05-O1 ("Formal Understanding Result schema remains implementation-defined") | OPEN |
| Confidence thresholds as maturity-transition gates | IA-08-O3 (named as one possible threshold type) | OPEN — Authority |
| Initial-confidence assignment rules | SILENT across all estates | OPEN — no corpus position |
| Trust-scoring mechanism (confidence-in-trust) | F11-OQ8 (knowledge-exchange-model L1947–1961); partially addressed by ADR-0134 D3 | OPEN (federation scope — D-3 dormant) |
| Relationship acceptance role of confidence | synaptic A.2 — resolved by ADR-0118 D8 (admissibility input, never acceptance decision) | CLOSED (0118) |

---

## D13-D2 — Existing Confidence Matrix

Where confidence exists today, what it is, and how it behaves — per class and per level.

### D2.1 Level × class matrix

| Level | Carries confidence? | Form | Evidence |
|---|---|---|---|
| **Assertion** | YES — Canonical Confidence (Lattice-owned) + Perspective Confidence Profiles (overlay evaluations) | Stored, validated at admission, evolves via evidence-backed policy-approved succession | ADR-0117 D7; knowledge-foundations L185–204, L610–624; F14-D4-D11 Confidence row (stored CC 0.55/0.80 verified) |
| **Relationship** | YES — Relationship Confidence (Synaptic-owned epistemic state) | Part of relationship state; evidence-accumulating (0.4→0.7→0.95 example) | ADR-0118 D4; synaptic-model §6, §8 |
| **Engram** | YES — Engram Confidence (candidate trust metadata) | Recorded understanding state; never Fact Status; never derived from source-assertion trust | ADR-0122 D5; engram-model L758, L727 ("Low-confidence exploratory Engrams may be highly mutable") |
| **Perspective** | YES — Perspective Confidence Profiles; perspectives also *express* confidence thresholds consumed by governance | Overlay evaluation; never creates new Assertions (F:2.5) | ADR-0116 D2/D3; PSU-006 L922–925 (per-perspective confidence 0.8/0.6 illustration) |
| **Lens** | YES — Confidence Thresholds ("Controls uncertainty tolerance. Examples: 0.50, 0.75, 0.95") + Confidence Interpretation output | Selection constraint; conflict resolved by Least Privilege (most restrictive wins); part of Constraint Accumulation | perspective-model F:4.2 L128, F:4.12 L1632/L1795–1807, F:4.10 L1073–1083, L1186–1195, L1227 |
| **Understanding Event / Result** | **NO field defined** — IA-05 §9.3 result structure (Interpretation/Explanation/Candidates/Signals/Attribution/Provider Metadata) has no confidence field | "Understanding Confidence" is ratified as a *class* (ADR-0117 D7) but its semantics are reserved to CAND-0123/0124 and no corpus text defines it | IA-05 §9.3; ADR-0117 D7 — **semantics SILENT** |
| **Maturity (understanding)** | Confidence is **one composite dimension** | "Illustrative maturity dimensions may include: [Confidence / Trust / Challenge History / Corroboration / Usage / Governance Acceptance / Decay Risk]… No single dimension is considered sufficient on its own" | PSU-008.17 L616–648 |
| **Fabric trust** | YES — ordinal confidence-in-trust in Trust Posture Records | Federation-plane, distinct from knowledge confidence | ADR-0148 FT-2; ADR-0134 D3 |

### D2.2 Confidence lifecycle matrix (as defined vs open)

| Lifecycle phase | Corpus position | Definition state |
|---|---|---|
| **Origin / initial value** | No model states how initial confidence is assigned at creation. Admission validation occurs ("recorded and validated at admission" — F14-D4-D11) but no origin rule | **SILENT** — Authority decision point |
| **Evolution** | "Confidence may evolve over time" (IA-07 §12.1); "must be evidence-backed and policy-approved" (§12.4); handlers recommend deltas, policies decide (IA-07 §8.4, §9.3, §10.3); relationship confidence accumulates with evidence (synaptic §6); "Synaptic evolves confidence. Lattice stores resulting knowledge" (synaptic §8; ADR-0118 D9) | Mechanism defined; **algorithms implementation-defined (IA-07-O2)** |
| **Promotion (of confidence value)** | No thresholds or formulas anywhere. Confidence evolves through succession (UPS-2 0.60→0.72→0.84) or review outcomes | **No promotion formula defined** — SILENT on mechanics |
| **Demotion** | Review outcomes include "Decrease Confidence" (operational-model §3 L173–185; ADR-0136 D4 lifecycle review outcomes); handlers may recommend reduction deltas (IA-07 §8.4 example −0.005) | Outcome classes defined; mechanics open |
| **Decay** | "Confidence Decline" is a decay *indicator* (operational-model L131–153); lifecycle consumes confidence-decline signals read-only (ADR-0136 D1); relationship decay "may reduce" confidence and is reversible (ADR-0118 D7); trust posture confidence is "derived from recorded evidence, never from silent decay" (ADR-0134 D2) | Signal-driven, read-only consumption; **no decay formula** |
| **Reinforcement** | Re-Evaluation "Enriched" outcome: artefact "gains evidence, confidence, relationships or provenance" (ADR-0132 D5; distributed-fabric L1028–1040); imported knowledge "may influence confidence … without bypassing existing fabric controls" (knowledge-exchange F:11.10) | Outcome defined; no reinforcement formula |
| **Re-evaluation coupling** | Confidence Review is a ratified re-evaluation pass (IA-09 §6.1/§6.2, Addendum B; ADR-0132 D4). Confidence change is **not** listed among re-evaluation triggers (IA-09 §7.1) | Review pass defined; **confidence-change-as-trigger SILENT** — decision point |
| **Representation** | Single vs perspective-profile split: F12-OQ1 explicitly OPEN (ADR-0136 D11) | **OPEN — Authority** |

### D2.3 What confidence demonstrably does today vs what is deferred

From F14-D4-D11 / F14-D4-D12 (ACCEPTED-DELIVERABLE):

- **Does today:** carried as `ConfidenceValue` on FA-* records; validated at admission; evolves by riding succession; consumed as `TRUST:`-line evaluation in the demonstrator; per-perspective profiles cross-recorded (LS-7).
- **Does not today:** "confidence changes nothing" at retrieval/discovery (G-5, IBM-2 L63); "Nothing interpretive changes retrieval: perspectives, lenses, confidence and engram content do not (or do not yet, where DEFERRED)" (IBM-1 L56); "Confidence changes only by riding succession. No evidence-driven, re-evaluation-driven or perspective-driven evolution exists anywhere in the executed estate" (IBM-4 L74–75); interpretation weighting not executable (IL-3).
- **Disposition:** every inoperative confidence behaviour is Authority-routed to F:15 (WTW-10-B → RC-R-2 → Closure Disposition §9), not silently absent. G-5 remains an active tracked finding (COND-RC-1).

---

## D13-D3 — Runtime Impact Matrix

The mandatory commission questions × the F:15 runtime consumers, resolved against the corpus.

Legend: **MAY (ratified)** = corpus explicitly permits/supports · **MAY-NOT (ratified)** = corpus explicitly prohibits · **DECISION** = corpus silent or explicitly open — requires Authority determination before implementation · **DEFERRED-TO-F15** = ratified as F:15 capability, realisation outstanding.

| # | Mandatory question | Determination basis | Which runtime consumer it binds |
|---|---|---|---|
| 1 | **Can confidence weight retrieval?** | **MAY (ratified).** Confidence is a ratified read-only ranking-input surface: ADR-0126 D7, ADR-0128 D2 ("Confidence — ADR-0117 knowledge-side discipline"); discovery-model §7 ranking types include "Confidence"; IA-04 §9.2 Computed Field, §13.2 SORT. Realisation is F:15 scope (Confidence-Aware Retrieval). | WS-E Confidence-Aware Retrieval; WS-E Interpretive Discovery |
| 2 | **Can confidence filter retrieval?** | **MAY (ratified, declarative selection only).** IA-04 §6.2 (`confidence > 0.7`), §18.2 capability advertisement; Lens Confidence Thresholds as selection boundaries (ADR-0121 D3; perspective-model F:4.12); admissibility input (ADR-0125 D5). **DECISION:** whether confidence becomes a *discovery-pipeline filter stage* — the ratified pipeline is "Governance Filter → Collection Filter → Discovery" only (discovery-model L149–175); confidence is currently a ranking surface, not a filter stage. | WS-E Interpretive Discovery; WS-A-D6 visibility posture (adjacent) |
| 3 | **Can confidence re-order discovery?** | **MAY (ratified).** Ranking is strategy-driven over candidate sets (discovery-model F:9.3); IA-04 §13.2 sort on confidence; ADR-0146 DM-7 confirms ranking occurs after candidate-set construction and is not an authority/visibility mechanism. Realisation outstanding (G-5 → Confidence-Aware Retrieval). | WS-E Confidence-Aware Retrieval |
| 4 | **Can confidence influence lens execution?** | **MAY (ratified, as consumed constraint).** Lenses define Confidence Thresholds (selection constraint, least-privilege conflict resolution, constraint accumulation) and emit Confidence Interpretation "which influence Engram generation" (perspective-model F:4.7 L530–546). **MAY-NOT (ratified):** lens execution never mutates confidence — "Thresholds select; they never modify" (ADR-0121 D3); IA-05 §4.4 lens-adjustable dimensions (Relevance, Visibility, Priority, Interpretive Weight, Narrative Importance, Relationship Interest) omit confidence; IA-05 §12.1/AC9 prohibit mutation. | WS-C Lens Execution |
| 5 | **Can confidence influence perspective execution?** | **MAY (ratified, partial).** Perspective Confidence Profiles are derived evaluations of the same Assertion (ADR-0116 D2/D3); perspectives inform governance expectations including confidence thresholds (ADR-0124 F7-OQ7; governance-model §17). **MAY-NOT (ratified):** perspective confidence never creates new Assertions (F:2.5 L202–204) and never alters governance authority. **DECISION:** F12-OQ1 representation (single vs per-profile) remains OPEN (ADR-0136 D11). | WS-C Perspective Execution; WS-A-D1 Mutability Law (interaction) |
| 6 | **Can confidence influence understanding generation?** | **DECISION + partial ratified surface.** Ratified surfaces: understanding consumes confidence classes as "selection-only references by execution" (ADR-0123 Evidence basis L17–21); produces "Confidence Adjustment Candidates" (ADR-0123 D2); "Confidence Behaviour" is a ratified element of the Understanding Strategy structure (ADR-0123 D10) — but its semantics are SILENT corpus-wide. **MAY-NOT (ratified):** understanding execution shall not mutate confidence (IA-05 §12.1/AC9). **DECISION:** whether input confidence may weight IES composition / provider-prompt emphasis for generation. | WS-D Understanding Generation; DG-07 IES definition |
| 7 | **Can confidence influence candidate creation?** | **MAY (ratified, as candidate classes).** Confidence Adjustment Candidates are a defined Understanding output class (understanding-model §10 L613–625; ADR-0123 D2); evolution candidates carry proposed confidence deltas (IA-07 §9.3 "PerspectiveConfidenceReduction… −0.005"). Confidence-related candidates are proposals, never direct mutation (IA-05 §10). | WS-D Understanding Generation; WS-D Engram Production |
| 8 | **Can confidence influence candidate promotion?** | **MAY-NOT (ratified, explicit).** "Confidence alone does not cause acceptance" (ADR-0118 D8); "confidence does not pre-assign status" — promoted knowledge admits at Supposed regardless of producing confidence (ADR-0118 D9); confidence-only auto-acceptance explicitly rejected (ADR-0118 Alternatives Rejected); governance consumes, never alters, confidence semantics (ADR-0124 D3). Confidence *may* be weighed as one admissibility input (ADR-0125 D5) and may raise challenge/escalation thresholds (governance-model §10; ADR-0124 D4). | WS-D Engram Production; WS-F Services |
| 9 | **Can confidence influence derived assertion creation?** | **MAY (indirect, ratified pipeline).** "The evolution of relationship state may eventually justify creation of new Assertions" (synaptic L337) with confidence part of that state (L326–335); promotion pipeline "Synaptic evolves confidence; Lattice stores resulting knowledge" (ADR-0118 D9; ADR-0116 D7). **MAY-NOT (ratified):** promoted derived knowledge admits at Supposed "regardless of the confidence that produced the promotion" (ADR-0118 D9). **DECISION:** whether a derived assertion's own initial confidence is a function of its producing inputs — SILENT corpus-wide (initial-confidence rules absent). | WS-E Derived Assertions; DG-04 Derived Assertion Gate |
| 10 | **Can confidence influence engram production?** | **MAY (ratified, as recorded metadata + construction influence).** Lens Confidence Interpretation influences Engram generation (perspective-model F:4.7); Engram Confidence is ratified trust metadata (ADR-0122 D5); low-confidence engrams may be highly mutable (engram-model §14 L727). **MAY-NOT (ratified):** engram trust is never auto-derived from source-assertion trust (engram-model L773); IA-05 §13.3 construction responsibilities impose no confidence obligation today — production-time confidence semantics are a WS-A-D5 Engram Contract Amendment question. | WS-D Engram Production; WS-A-D5 contract amendment |
| 11 | **Can confidence influence engram maturity?** | **MAY-NOT (direct, ratified).** IA-08-AC18: assertion/relationship confidence and Engram Maturity "remain distinct concepts and are not treated as interchangeable measures"; maturity transitions are evidence-gated (IA-08 AC6, IA-08.14: "No assessment may occur without traceable supporting evidence"; §7.4 observed behaviour "does not automatically change maturity"). **DECISION:** confidence may still participate as (a) one composite maturity-profile dimension for understanding maturity (PSU-008.17 — "No single dimension is considered sufficient on its own") and (b) a possible transition threshold (IA-08-O3 names "Confidence Thresholds" as an example type). Both are open, not ratified. | WS-E Engram Maturity |
| 12 | **Can confidence influence re-evaluation?** | **MAY (ratified, as review pass and outcome).** Confidence Review is one of four ratified re-evaluation passes (IA-09 §6.1/Addendum B; ADR-0132 Status/D4); re-evaluation outcomes may change confidence ("Enriched" gains confidence, ADR-0132 D5; "Increase/Decrease Confidence" review outcomes, operational-model §3; ADR-0136 D4). Re-evaluation itself never directly mutates (IA-09 non-permitted outcome). **DECISION:** confidence change as a *trigger* of re-evaluation — IA-09 §7.1 trigger list (Evolution/Maturity/Dissonance Candidate Acceptance) excludes it; SILENT elsewhere. | WS-E Re-Evaluation; WS-A-D10 IA-09 deployment model |
| 13 | **Confidence lifecycle (decay / promotion / evolution)?** | **MAY (ratified spine; mechanics open).** Evolution: evidence-backed, policy-approved (IA-07 §12.4); recommendation/decision split (IA-07 §10.3). Decay: signal-driven decline indicators consumed read-only by lifecycle (ADR-0136 D1); relationship decay reversible (ADR-0118 D7); never silent decay for trust posture (ADR-0134 D2). Resolution degradation may reduce confidence without invalidating knowledge (PSU-006.17; PSU-007.15). **DECISION:** computation algorithms (IA-07-O2), initial values, thresholds, and representation (F12-OQ1) all open → WS-B Confidence Formalisation scope. | WS-B Confidence Formalisation (blocks WS-C/D/E) |

### D3.1 Binding consequences for the F:15 workstreams

- **WS-B (Confidence Formalisation)** inherits: IA-07-O2 algorithm obligation, F12-OQ1 representation question, initial-value rules, threshold definitions. No downstream workstream may assume these.
- **WS-C (Perspective/Lens Execution)** inherits: confidence as consumed selection constraint (thresholds, Confidence Interpretation) with the never-mutate boundary; F12-OQ1 determines whether Perspective Confidence Profiles are per-profile records at execution time.
- **WS-D (Understanding Generation)** inherits: confidence-as-selection-reference (ADR-0123), Confidence Behaviour strategy-field semantics (currently undefined), and the hard never-mutate boundary (IA-05 AC9).
- **WS-E (Maturity / Derived Assertions / Re-Evaluation / Retrieval)** inherits: AC18 separation, Supposed-admission discipline, Confidence Review pass, and the G-5 lift (Confidence-Aware Retrieval).

---

## D13-D4 — Confidence Behaviour Proposal

**RECOMMENDED — advisory; Authority determination remains external.** This proposal adopts only what the ratified corpus already constrains and isolates every remaining semantic choice as an explicit Authority decision point. It deliberately recommends the *narrowest* posture consistent with the corpus, per the planning-reconciliation instruction to optimise for correctness and implementation realism.

### D4.1 Proposed definition

> **Confidence is a per-class-owned epistemic evaluation state recording strength of belief, never a validity, acceptance, authority, visibility or health state.** Each confidence class (Canonical, Perspective, Relationship, Understanding, Governance, Engram) is owned by its own steward under ADR-0117 D7; classes are never interchangeable (IA-08-AC18 discipline) and never conflate.

### D4.2 Proposed influence boundary (what confidence MAY do)

| Confidence may… | Grounding |
|---|---|
| **Weight retrieval** as a ranking input over candidate sets | ADR-0126 D7; ADR-0128 D2; IA-04 §9.2/§13.2 |
| **Filter retrieval declaratively** (WHERE confidence comparisons; Lens Confidence Thresholds as selection boundaries) | IA-04 §6.2/§18.2; ADR-0121 D3 |
| **Re-order discovery** as a strategy-driven ranking surface | discovery-model F:9.3; ADR-0128 D2 |
| **Constrain lens execution** (threshold accumulation; least-privilege conflict resolution) and emit Confidence Interpretation influencing engram generation | perspective-model F:4.2/F:4.7/F:4.10/F:4.12 |
| **Participate in perspective execution** as Perspective Confidence Profiles (alternative evaluation of the same Assertion) and as expressed confidence postures consumed by governance | ADR-0116 D2/D3; ADR-0124 F7-OQ7 |
| **Be consumed by understanding generation as selection-only reference** on inputs, and be emitted as **Confidence Adjustment Candidates** | ADR-0123 Evidence basis, D2 |
| **Exist as candidate classes** carrying proposed deltas (evolution candidates; Confidence Adjustment Candidates) | IA-07 §9.3; understanding-model §10 |
| **Serve as an admissibility input** (weighed, never deciding) | ADR-0125 D5; ADR-0118 D8 |
| **Raise challenge and escalation thresholds** (higher-confidence artefacts need stronger contradiction) | governance-model §10; ADR-0124 D4 |
| **Be recorded as Engram Confidence** in trust metadata, and influence engram mutability posture | ADR-0122 D5; engram-model §14 |
| **Constitute one composite dimension of understanding-maturity profiles** | PSU-008.17 |
| **Change through re-evaluation** as Confidence Review recomposition and Enriched/review outcomes | IA-09 Addendum B; ADR-0132 D4/D5; ADR-0136 D4 |
| **Evolve evidence-backed and policy-approved**, via recommendation (handlers) → decision (policies) | IA-07 §12.4, §10.3 |
| **Decline under recorded decay/degradation signals** (resolution failure, relationship decay), consumed read-only by lifecycle | PSU-007.15; ADR-0118 D7; ADR-0136 D1 |

### D4.3 Proposed prohibition boundary (what confidence MAY-NOT do)

| Confidence may not… | Grounding |
|---|---|
| Be directly mutated by Understanding execution (only via candidates) | IA-05 §12.1/§6.5/AC9 |
| Be directly mutated by Stimulus processing | IA-06 §11.3/AC14 |
| Be directly mutated by Re-Evaluation (only via candidates through governance/lifecycle) | IA-09 non-permitted outcome; IA-09.16 |
| Be directly mutated by lens/perspective/conflict execution | ADR-0121 D3; ADR-0123 D5 |
| Increase from usage alone | IA-07 §12.5 |
| Determine acceptance, promotion, or Fact Status (never pre-assigns status; admitted at Supposed) | ADR-0117 D7; ADR-0118 D8/D9 |
| Determine contradiction (uncertainty is not contradiction) | ADR-0132 D2 |
| Determine visibility or act as a visibility/status signal | ADR-0133 |
| Act as a health or truth signal | ADR-0138 D1 |
| Be inferred across classes (engram trust from source-assertion trust; class conflation) | engram-model L773; IA-08-AC18; ADR-0122 R-3 |
| Travel as local acceptance across fabrics (source-side confidence arrives as provenance, weighed not obeyed) | ADR-0130 D6; ADR-0134 D4 |
| Be carried by references | PSU-002 |
| Be silently decayed (trust posture) | ADR-0134 D2 |

### D4.4 Level determination (DG-01 sub-question)

**RECOMMENDED reading of the corpus:** confidence operates at **all four levels, but as distinct owned classes, not one scalar**:

1. **Assertion level** — Canonical Confidence (Lattice) + Perspective Confidence Profiles (overlays). Fully ratified.
2. **Relationship level** — Relationship Confidence (Synaptic). Fully ratified.
3. **Engram level** — Engram Confidence (trust metadata). Fully ratified.
4. **Perspective/Lens level** — perspectives hold profiles and express thresholds; lenses hold Confidence Thresholds. Fully ratified.
5. **Understanding level** — Understanding Confidence is ratified *as a class* (ADR-0117 D7) but **undefined in semantics**; the Understanding Result schema (IA-05 §9.3) carries no confidence field today. **This is the genuine DG-01 decision point:** either (a) Understanding-level confidence is deferred with CAND-0123/0124 and no confidence field is placed on Understanding Events/Results in F:15, or (b) F:15 defines it now as part of the Understanding Result schema (IA-05-O1 is implementation-defined and open).

### D4.5 Isolated Authority decision points

The following cannot be resolved from the corpus. Each is presented with options only — no recommendation where the corpus gives no basis:

| # | Decision point | Options | Binding |
|---|---|---|---|
| **DP-1** | **F12-OQ1 confidence representation** — single value vs Perspective Confidence Profiles | (a) single canonical value with overlays as metadata; (b) full per-profile records; (c) defer representation, implement per-class split only | WS-B Formalisation; WS-C Perspective Execution |
| **DP-2** | **Confidence as discovery filter stage** — is confidence only a ranking surface, or also a pipeline filter stage? | (a) ranking/selection-only (strict ADR-0121/0128 posture; discovery pipeline unchanged); (b) permit confidence as an explicit declarative filter stage in Interpretive Discovery | WS-E Interpretive Discovery; DG-09 Visibility Gate adjacency |
| **DP-3** | **Confidence change as re-evaluation trigger** | (a) confidence change is an outcome only, never a trigger (strict IA-09 §7.1 posture); (b) confidence deltas beyond thresholds may trigger re-evaluation sessions | WS-E Re-Evaluation; WS-A-D10 |
| **DP-4** | **Confidence thresholds as maturity-transition gates** (IA-08-O3) | (a) prohibit — maturity remains purely evidence-gated (strict AC18 posture); (b) permit confidence-in-transition as one threshold input with evidence still mandatory | WS-E Engram Maturity |
| **DP-5** | **Understanding-level confidence** — is a confidence field placed on Understanding Results/Events in F:15? | (a) defer to CAND-0123/0124 (no field; strictest reading); (b) define Understanding Confidence now as part of IA-05-O1 schema work | WS-D Understanding Generation; DG-03 Understanding Event Gate |
| **DP-6** | **Initial confidence assignment** — origin rules for canonical/engram/derived-assertion confidence at creation | (a) producer-declared with admission validation only (status quo posture); (b) computed from input evidence under WS-B formalisation | WS-B Formalisation; WS-D Engram Production |
| **DP-7** | **"Confidence Behaviour" strategy-field semantics** (ADR-0123 D10 names it; semantics SILENT) | (a) leave implementation-defined per strategy (status quo); (b) WS-D defines a bounded enumeration of permitted confidence behaviours per strategy | WS-D Understanding Generation |

### D4.6 What this proposal deliberately does NOT do

- Does not lift G-5 by assertion — Confidence-Aware Retrieval realisation is WS-E implementation work; this pack only fixes the semantics it must implement.
- Does not define confidence computation algorithms — that is WS-B Confidence Formalisation (IA-07-O2), now carrying an explicit obligation inventory (§D4.5 DP-1, DP-6 plus algorithm definition).
- Does not touch fabric-plane trust confidence (ADR-0134/0148) — dormant with D-3.
- Does not alter any ADR or ratified doctrine — every determination above is assembled from existing ratified text.

---

## D13-D5 — Recommended Authority Determination

**RECOMMENDED determination text for AUTHORITY-ECOS-F-15-D13-DISPOSITION-01.** The Authority may adopt, amend, or reject each clause independently. Clauses CONF-1..CONF-5 are corpus-grounded and therefore low-risk; DP-1..DP-7 require explicit Authority choice.

### Recommended determination clauses

**CONF-1 — Nature.** Confidence is adopted as a per-class-owned epistemic evaluation state recording strength of belief, per ADR-0117 Determination 7. Confidence classes (Canonical, Perspective, Relationship, Understanding, Governance, Engram) are distinct, steward-owned, and non-interchangeable (IA-08-AC18 discipline extended as a general confidence rule). Confidence is never a validity, acceptance, authority, visibility, contradiction, health or truth state.

**CONF-2 — Permitted influence.** Confidence may: weight retrieval; filter retrieval declaratively; order discovery as a ranking surface; constrain lens execution through Confidence Thresholds and Confidence Interpretation; participate in perspective execution through Perspective Confidence Profiles; be consumed by understanding generation as selection-only reference; exist as Confidence Adjustment and evolution candidate classes; serve as a weighed admissibility input; raise challenge/escalation thresholds; be recorded as Engram Confidence; constitute one composite dimension of maturity profiles; change through Confidence Review re-evaluation and evidence-backed policy-approved evolution; decline under recorded degradation signals.

**CONF-3 — Prohibited influence.** Confidence may not: be directly mutated by understanding, stimulus, re-evaluation, or interpretive execution (all mutation via candidates through governance and lifecycle); increase from usage alone; determine acceptance, promotion, Fact Status or admission level (derived knowledge admits at Supposed regardless of producing confidence); determine contradiction, visibility, or health; be conflated across classes or inferred across artefact trust boundaries; travel as local acceptance across authority boundaries.

**CONF-4 — Lifecycle posture.** Confidence evolution is evidence-backed and policy-approved (IA-07 §12.4); handlers recommend, policies decide (IA-07 §10.3). Decay operates through recorded decline signals consumed read-only by lifecycle processes; no silent decay. Resolution degradation may reduce confidence without invalidating knowledge (PSU-007.15).

**CONF-5 — F:15 obligation transfer.** The Authority directs that WS-B Confidence Formalisation shall produce: confidence computation algorithm definitions (discharging IA-07-O2), initial-confidence assignment rules (DP-6), threshold definitions for confidence-aware retrieval, and the representation resolution for F12-OQ1 (DP-1). No WS-C/D/E workstream may implement confidence behaviour before WS-B delivers these definitions; all are bound by DG-01.

**CONF-6 — Decision points.** The Authority dispositions DP-1 through DP-7 (§D4.5) explicitly. *(Determination pack presents options only; Authority selection recorded in the disposition.)*

### Success criteria check (commission)

| Commission requirement | Pack coverage |
|---|---|
| D13-D1 Confidence Doctrine Review | §D13-D1 — doctrine spine, class register, separations, mutation boundaries, F:14 posture, open items |
| D13-D2 Existing Confidence Matrix | §D13-D2 — level×class matrix, lifecycle matrix, does/does-not-today inventory |
| D13-D3 Runtime Impact Matrix | §D13-D3 — all 13 mandatory questions resolved with grounding + workstream binding |
| D13-D4 Confidence Behaviour Proposal | §D13-D4 — definition, MAY/MAY-NOT boundaries, level determination, isolated decision points |
| D13-D5 Recommended Authority Determination | §D13-D5 — determination clauses CONF-1..CONF-6 ready for disposition |
| "The Authority can issue AUTHORITY-ECOS-F-15-D13-DISPOSITION-01 without ambiguity" | All mandatory questions answered YES / NO(prohibition) / DECISION-point; no silent assumptions; every clause cited |

### DG-01 gate closure assessment

| DG-01 Authority question | Pack answer |
|---|---|
| Weight / Filter / Prioritise / Select / Re-order | MAY — ratified ranking + declarative selection surfaces (CONF-2) |
| Suppress | MAY-NOT as mutation; MAY as ranking demotion only (confidence ordering is never suppression of knowledge — "Filters do not remove knowledge", perspective-model L1727) |
| Escalate | MAY — raises challenge/escalation thresholds (governance-model §10; ADR-0124 D4) |
| Trigger Re-Evaluation | DECISION DP-3 |
| Promote Candidates | MAY-NOT (ratified prohibition, CONF-3) |
| Influence Engram Maturity | MAY-NOT direct; DECISION DP-4 for threshold participation |
| Influence Retrieval / Discovery | MAY (CONF-2; realisation is WS-E scope) |
| Levels: assertion / perspective / engram / understanding | All four ratified except Understanding-level — DECISION DP-5 |

---

## Appendix — Evidence source index

| Estate | Files surveyed | Authority grade |
|---|---|---|
| Shared understanding (13 models) | knowledge-foundations, knowledge-ontology, engram-model, perspective-model, understanding-model, synaptic-model, discovery-model, governance-model, operational-model, distributed-fabric-model, knowledge-exchange-model, collection-model, service-nomenclature — at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/` | Programme corpus (READ-protected) |
| Implementation architecture | IA-01..IA-09 at `.../ECOS-F/implementation-architecture/` | IA contracts |
| Platform decisions | PSU-001..PSU-008 at `.../ECOS-F/platform-decisions/` | Platform contracts |
| Ratified ADRs | ADR-0116, 0117, 0118, 0121, 0122, 0123, 0124, 0125–0139, 0145–0150 at `docs/adr/` | ADR-RATIFIED |
| F:14 deliverables | F14-D4-D11, F14-D4-D12, F14-RC-D3, F14-RC-D6 at `.../ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/` | ACCEPTED-DELIVERABLE |
| Authority dispositions | AUTHORITY-ECOS-F-14-4-ADDENDUM-03 (WTW-10 origin), 14-4-REVIEW-DISPOSITION-01 (adoption), 14-5-REVIEW-DISPOSITION-01 (RC-R-2, COND-RC-1), F:14 CLOSURE-DISPOSITION-01 §5 (WTW dispositions) | AUTHORITY-DISPOSITION |
| Design concerns | `design-concerns/candidates/chorais-foundations-01/` (full-tree confidence sweep) | CANDIDATE-GRADE (AUTH-HOLD-01) — **SILENT on all 13 D13 behaviours**; contains no confidence-behaviour testimony; contributes nothing to this determination |
