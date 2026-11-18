# ADR Quality Assessment — CAND-0128 Collection Model

**Candidate reviewed:** CAND-0128 — Collection Model
(`.fugue/work/adr-candidates/CAND-0128-collection-model.md`)

**Inputs consumed (by reference):**
- Candidate ADR, read in full
- Architecture Analysis Package role: ECOS-F extraction package — `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0128 entry), ECOS-F-02 (clustering), ECOS-F-03 (dependency graph), ECOS-F-04 (authoring backlog, Wave 6), ECOS-F-05 (understanding review); plus the authoring commission (architect direction, 2026-11-11)
- Primary source: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/collection-model.md` (F:8, read in full during authoring)
- Ratified baseline: `docs/adr/ADR-0115` … `ADR-0124` (boundary verification against ADR-0118, ADR-0119, ADR-0120, ADR-0121, ADR-0122, ADR-0123, ADR-0124)

**Review date:** 2026-11-11
**Review method:** AS-T1-D3 — Q-01…Q-10 scored 0–5; AP-01…AP-10 anti-pattern register; DR-01 Decision Reproducibility Test; determination band per §18.

---

## Criterion Scores

### Q-01 Problem Clarity — 5 / 5

The Problem Statement is precise and bounded: six numbered requirements (grouping without mutation, organisation without storage/interpretation/understanding/governance, governance participation without authority, persistent membership with historical integrity, F7-OQ6 discharge, responsibility-grade structure) each trace to an identifiable gap in the ratified corpus. The Context section demonstrates importance by listing the ratified positions that already imply collections without defining them (ADR-0116 references, ADR-0124 roles, CAND-0130 ordering). No solution-looking-for-a-problem indicators.

### Q-02 Context Sufficiency — 4 / 5

Strong context: the body carries the Collection Principle, the ten accepted source decisions inline (F8-D1…D10 with their content, not just numbers), the boundary record against every ratified artefact class, and the corpus dependency chain. A future maintainer can reconstruct the decision from the ADR plus the cited ratified ADRs. **Reduction reason:** the ADR presupposes fluent command of ratified-corpus vocabulary (RegistryHub, Synaptic, Lattice, governance instruments) without local glosses, and multi-collection visibility semantics were initially absent (Finding F-2, remediated during authoring — see below). A maintainer five years out must read this ADR alongside its Depends On corpus rather than standalone. **Evidence:** Determination 9's references to RegistryHub and the Visibility instrument; the corpus-dependency structure of Determinations 3–5.

### Q-03 Alternatives Assessment — 5 / 5

Six genuine options examined (OC-1…OC-6): storage partition, knowledge artefact, governance authority, interpretation/understanding artefact, permissive untyped membership with multi-parent hierarchies, and the selected reference-set model. The alternatives are real architectural framings (several appear in the source material's own "Collection Is Not" list and in F8-OQ5's unexplored DAG alternative), not strawmen; each is rejected in Alternatives Rejected (AR-1…AR-5) with reasons tied to ratified ADR boundaries and source findings rather than preference. No single-option indicators.

### Q-04 Decision Justification — 5 / 5

Every determination carries a followable reasoning chain from source decisions/findings plus ratified constraints to the ratification. Exemplar: the F8-OQ1 resolution (Determination 6) derives the impossibility of cross-collection default conflict from the attribution-time application model — defaults are applied once into the artefact's own authoritative behaviour record, therefore no persistent per-collection default state exists to conflict; the ratified precedence (Artefact Behaviour > Collection Defaults) follows rather than being asserted. Similarly, the containment-is-not-a-relationship ruling (Determination 8) is reasoned from cycle prevention and vocabulary-pollution avoidance, consistent with ADR-0119's Registry ownership. No appeal-to-authority indicators.

### Q-05 Consequence Awareness — 5 / 5

Benefits, costs, trade-offs and risks are all present and specific. Costs include the new artefact class's implementation/audit burden and the three-way containment/membership/relationship validation obligation. Trade-offs are explicit and deliberate (single-parent rigidity vs unambiguous aggregation; typed membership vs inclusiveness; attribution-time defaults vs persistent per-collection behaviour), each paired with the recorded deferral that preserves the surrendered option. Risks R-1…R-5 each carry a mitigation. No benefits-only indicators.

### Q-06 Architectural Soundness — 5 / 5

The decision directly solves the stated problem at responsibility grade: collections become organisation artefacts with typed membership, single-parent hierarchy, a governance-profile configuration surface and independent lifecycle — none of which disturb the ratified boundaries they consume. The solution is neither over-engineered (no storage, no algorithms, no policy schemas) nor under-scoped (all ten commission outcomes are discharged). Architecture-drift check: the ADR refines ADR-0116/0118/0119/0120/0121/0122/0123/0124 and redefines none; the boundary preservation record is explicit.

### Q-07 Evidence Quality — 5 / 5

Every architectural claim is cited to a named source locator: F:8 findings and decisions (F:8.1–F:8.13, F8-D1–D10), the F:8 Addendum A working model, F:2.2/F:2.3 behaviour findings, governance-model §16 and F7-OQ6, and the ratified ADRs by determination-level content. The provenance block classifies the Addendum A model as "Not Final" and records the ratified structure as its replacement. No speculation presented as fact; no unsupported assumptions found post-remediation.

### Q-08 Future Maintainability — 5 / 5

What changed (new artefact class, ratified structure), why (ten requirements plus F7-OQ6), and when to revisit (Follow-On Considerations F-1…F-8 with named owners and reopen conditions — e.g., multi-parent hierarchy reopens only via a future ADR upon ratified demand; dynamic membership waits on CAND-0130 and GOV policy mechanics) are all recorded. Deferral registry in Determination 10 assigns every open item an explicit class and owner, preventing silent decay.

### Q-09 Traceability — 5 / 5

Full traceability in every direction: commission outcomes → determinations (one-to-one across Outcomes 1–10); source material → determinations (F8-D/F:8 citations throughout); ratified baseline → consumption (Determination 10 boundary preservation record); routed decision → discharge (F7-OQ6 → Determination 5); open questions → disposition table with owners. The ECOS-F extraction package and commission are cited as the analysis-package role in provenance.

### Q-10 Governance Independence — 5 / 5

The argument stands on architecture alone: the Collection Principle, membership/ownership separation, authority boundary and governance-profile configuration model are reasoned from the fabric's needs (canonicality, single authority, non-mutation) without process justification. Fugue/programme references are confined to the provenance block and Follow-On Considerations as metadata; no governance reference is used as a reason anywhere in the Decision section. Removing the provenance block would not weaken a single determination.

---

## Total Score

**49 / 50 — PASS (Strong ADR)**

Band applied per AS-T1-D3 §18: 40–50 = PASS.

---

## Strength Assessment

- The boundary record (Determination 3) is exhaustive and load-bearing: every ratified artefact class is separated from Collections by a stated rule with its owning ADR, making boundary violations detectable rather than arguable.
- The F7-OQ6 discharge (Determination 5) is the ADR's sharpest piece of work: it ratifies per-collection governance *variation* as configuration while zeroing out authority variation, preserving the single governance surface (F:7.11) and explicitly assigning precedence mechanics (CAND-0136) and formal policy models (GOV programme) without absorbing them.
- The three-mechanism split (containment via hierarchy, association via Registry-vocabulary relationships, co-membership via membership) with the containment-is-not-a-relationship ruling cleanly reconciles F:8 §10 hierarchies with F:8.9 Synaptic participation and ADR-0119 vocabulary ownership.
- Open-question discipline: all five F8-OQs and seven F8-FCs carry explicit classes and owners; nothing is silently resolved.

## Evidence Assessment

Classification coverage is complete: settled source decisions (F8-D1–D10) cited as ratified inputs; provisional source items (hierarchy preference, lifecycle states, Addendum A data model) either ratified with derived rationale or explicitly deferred; absent/uncertain evidence honestly handled (the Addendum A "Not Final" status is recorded and superseded by Determination 6 rather than silently adopted). One unsupported-claims pass found none post-remediation.

## Risk Assessment

The ADR under-weights nothing material. Residual risk concentrated correctly in R-1 (profile sprawl) and R-3 (visibility misconfiguration), both mitigated by ADR-0124's enforcement-side instruments and the CAND-0136 precedence routing. One initially unrecorded risk (multi-collection visibility semantics ambiguity) was identified during this review and routed (Finding F-2, remediated — see below).

## Missing Alternatives Assessment

No material missing alternatives. Two marginal framings were considered and judged non-viable: (a) *collection as registry artefact* (discovery-first view) — collapses organisation into discovery and contradicts F8-D9's Registry-concern finding; (b) *collection as projection/view* (derived, non-persisted grouping) — contradicts F:8.4 independent identity and F:8.13's persisting membership references. Neither rises to a required option under Q-03; both are recorded here for completeness.

## Reproducibility Assessment (DR-01)

**PASS.** A competent architect using only the candidate and its cited evidence could reconstruct every determination: each traces through named F:8 decisions/findings, the F:8 Addendum A model, governance-model §16/F7-OQ6, and the ratified ADR boundaries, with the reasoning chains (not just conclusions) present in the text — exemplified by the F8-OQ1 attribution-time derivation and the containment-not-relationship cycle argument. The F7-OQ6 discharge reconstructs from ADR-0124's routing text plus governance-model §16 without oral knowledge.

## Anti-Pattern Register

| # | Anti-Pattern | Result |
|---|---|---|
| AP-01 | Solution Looking For Problem | Not found — bounded, motivated problem statement precedes the decision |
| AP-02 | Single Option ADR | Not found — six options; alternatives genuine and distinct |
| AP-03 | No Trade-Off Analysis | Not found — trade-offs explicit per option and in Consequences |
| AP-04 | Benefits Only | Not found — costs, trade-offs and risks all present |
| AP-05 | Appeal To Authority | Not found — rationale traces to source findings and ratified boundaries, not to who decided |
| AP-06 | Architectural Vagueness | Not found — every determination actionable at responsibility grade; terms defined or corpus-referenced |
| AP-07 | No Consequence Analysis | Not found — full consequence analysis present |
| AP-08 | Missing Evidence | Not found — all claims cited post-remediation |
| AP-09 | No Revisit Guidance | Not found — Follow-On Considerations F-1…F-8 with owners and reopen conditions |
| AP-10 | Governance As Justification | Not found — governance references are boundary consumptions, never reasons |

## Findings and Improvement Recommendations

**F-1 (Minor — citation drift, three instances).** Location: Determination 7 (split/merge bullet), Determination 8 (opening), Determination 9 (optional-accelerators bullet). Reason: (a) a phantom decision citation "F8-D11" — the source decisions register ends at F8-D10; (b) two mis-citations attributing relationship-participation and entry-point findings to F8-D9 (whose actual content is discovery-as-Registry-concern) instead of findings F:8.9 and F:8.7. Improvement path: correct to the true locators. **Status: remediated during authoring** — corrected to "(finding F:8.11)", "(finding F:8.9)" and "(finding F:8.7)" respectively; verified by search before review close.

**F-2 (Minor — unrecorded semantics gap).** Location: Determination 9 (standing principles). Reason: the ratified pre-understanding-filter principle left multi-collection visibility semantics (artefact visible through one collection while held by a non-visible one — union vs intersection) undefined and undispositioned, risking silent resolution downstream in violation of the ADR's own open-question discipline. Improvement path: record an explicit routing. **Status: remediated during authoring** — a "Multi-collection collection visibility" standing principle now routes union/intersection semantics to the ADR-0124 Visibility instrument and CAND-0130 discovery filtering, and Follow-On Consideration F-1 was extended accordingly.

**No outstanding remediation.** No Critical or Major findings. One observation: O-1 — the Addendum A field list (14-field Collection, 8-field Membership) is superseded by Determination 6's responsibility-grade structure; persistence consumers must treat Determination 6 as authoritative, as recorded in Follow-On Consideration F-8.

## Readiness Recommendation

**READY.** The candidate is structurally complete (AC-01…AC-10 satisfied), boundary-clean against the ratified baseline, and suitable for the readiness determination by the established ECOS-F sequence.
