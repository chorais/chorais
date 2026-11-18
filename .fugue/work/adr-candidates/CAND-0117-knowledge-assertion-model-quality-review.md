**Candidate Reviewed:** CAND-0117 — Knowledge Assertion Model
**Review Type:** ADR Quality Assessment (AS-T1-D3 methodology, Q-01…Q-10)
**Reviewed:** 2026-11-11
**Inputs Consumed:**
  - Candidate: `.fugue/work/adr-candidates/CAND-0117-knowledge-assertion-model.md` (read in full)
  - Architecture Analysis Package: the reviewed ECOS-F extraction package per the candidate's provenance (ECOS-F-01…05), read at: CAND-0117 register entry; clustering §2.2 (boundary resolution) and §2.6 (two-layer merge rationale); foundational tier classification; Wave 2 backlog position
  - Authoritative origins checked for fidelity: `knowledge-foundations.md` (F:2 — F:2.3–2.7, F:2.11–2.13A, Addendum B), `knowledge-ontology.md` (F:1 — §8, §9, §10, §12, §13), `distributed-fabric-model.md` (F:10.3, F:10.4)
  - Normative root: `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified)

---

# ADR Quality Assessment — CAND-0117

## 1. Criterion Scores

### Q-01 Problem Clarity — 5/5

The Problem Statement identifies four concrete failure modes of not ratifying: the primary fabric data model is only a Provisional addendum; the canonicality principle lacks architectural standing; the F:2.5/F:10.4 reference boundary is internally inconsistent at source level; and CAND-0118 has no structural host. Each is specific, each matters downstream. This solves an architectural problem, not merely describes a structure.

### Q-02 Context Sufficiency — 5/5

The Context names ADR-0115's ratified status, the three source documents with their confidence grades, and the exact divergence being reconciled. The Determination 3 field table is self-contained with responsibilities and owners; the reference/embedding distinction is defined inline. A maintainer needs neither the ECOS-F corpus nor oral knowledge.

### Q-03 Alternatives Assessment — 5/5

Five options; four rejected with genuine architectural rationale, matching the expected competitor set: perspective-owned duplication (fails on the four prohibited failure modes plus the Registry/Knowledge separation), embedded relationships (fails on lifecycle independence F:2.11, non-mutation F3-D4, artefact independence F:10.4, proliferation, and cross-mesh composition), statement-only minimality (fails the "authoritative" requirement), and combined fact-status governance (fails on change-driver separation per ECOS-F-02 §2.6). No strawmen.

### Q-04 Decision Justification — 4/5

The reasoning chain is complete and evidence-backed: every determination cites accepted decisions (F1-D3, F1-D5), corpus sections (F:1 §8/§12/§13, F:2.3–2.7, F:2.11–2.13A, Addendum B), the ratified root (ADR-0115 Determinations 2–4), and the reviewed extraction. Reduction reason: Determination 5's ruling that evidential support modelled as traversable structure *is* a Relationship (falling to CAND-0119) is a boundary clarification whose anchor is implicit — F:1 §13 does not state where support-as-structure lives, and the nearest supporting evidence (F3-D3, content ingestion producing both Knowledge and Relationship Assertions) is not cited at the point of ruling. Improvement path: cite F3-D3 explicitly in Determination 5, or mark the routing as an explicit boundary ruling.

### Q-05 Consequence Awareness — 5/5

Three benefits, three costs/trade-offs (recomputation burden, permanent service-mediation indirection, producer-side envelope discipline), four risks with mitigations (field creep, interpretation staleness, Contradictions over-reading, structure drift against CAND-0118). No benefits-only analysis.

### Q-06 Architectural Soundness — 5/5

"One Assertion, Many Interpretations" is coherently supported: canonicality (Determination 2), interpretation separation (Determination 3 table + out-of-band linkage), self-containment (Determination 4) and global addressability (Determination 4, F:10.3) reinforce one another, and the reference/embedding reconciliation gives the model a single normative rule where the sources diverged.

### Q-07 Evidence Quality — 5/5

Evidence, Authority, Confidence and Provenance each receive an architectural responsibility, an owner, and an explicit downstream-refinement attribution. "Evidence is Knowledge" is applied consistently: evidence remains a first-class Assertion, contributes to but never assigns Fact Status, and the Evidence field is kept distinct from support-as-Relationship. All claims carry source citations; no speculation presented as fact.

### Q-08 Future Maintainability — 5/5

The "Refined By" column makes the downstream contract explicit per field; the refine-not-redefine constraint is stated in Status, Drivers and Risks; the four successor ADRs named by the commission (CAND-0118, CAND-0119, CAND-0122, CAND-0123) each have a defined attachment point. Follow-On Considerations gives the full routing.

### Q-09 Boundary Discipline — 5/5

Checked against every leak the commission flags:

- **Fact Status governance** — the field is ratified as structure; ladder values, assignment rules and per-collection status are explicitly reserved to CAND-0118 (F1-OQ3). No leak.
- **Relationship models/vocabulary** — Determination 6 routes formation, classification, confidence, strength and lifecycle to Synaptic (CAND-0119/0120); no relationship structure defined. No leak.
- **Understanding models** — Understanding excluded as process; engram structure and flows reserved. No leak.
- **Collection models** — membership/visibility reserved to CAND-0128; the reference-vs-membership distinction is drawn without defining collection behaviour. No leak.
- **Implementation design** — explicitly disclaimed twice (Determination 3 note, Non-Goals). No leak.
- **Stewardship alignment** — every field owner is Lattice, consistent with ADR-0115 Determination 4; Synaptic, RegistryHub and Governance appear only as evaluators/consumers. Aligned.

### Q-10 Knowledge Assertion Constitutional Test — 5/5

- *Could CAND-0119 define Relationships without redefining Assertions?* Yes — the boundary table and the reference/embedding rule give it everything it needs.
- *Could CAND-0123 define Engrams without redefining Assertions?* Yes — the F:2.13 relationship (engrams derive from, never replace, assertions) is ratified and Engram participation is service-mediated.
- *Could an implementer build an Assertion Store from this ADR alone?* Yes at architectural grade: field responsibilities, ownership, invariants (atomicity, canonicality, self-containment, addressability) and boundary rules are all stated; storage representation is deliberately open as an implementation concern, which is the commissioned intent.

## 2. Total Score

**49 / 50 — PASS (Strong ADR)** (band 40–50, AS-T1-D3 §18)

## 3. Strength Assessment

- The F:2.5/F:10.4 reconciliation (reference vs embedding) is the ADR's best original work: it converts a genuine source-level inconsistency into one normative rule and records it with the corpus evidence on both sides.
- The Determination 3 table is the right artefact for a responsibility-grade ratification: field, responsibility, owner, refined-by — precisely what downstream ADRs need and precisely not an implementation schema.
- The "Referenced By Engrams" decision (dropped from stored structure per F:10.4's final position) demonstrates correct supersession handling of the earlier F:2.5 draft structure.
- Boundary discipline is exceptional: every successor concern has a named owner, and the Non-Goals enumerate eleven excluded areas.

## 4. Evidence Assessment

Citation coverage is complete across all seven determinations and all rejected alternatives. Evidence classification is inherited from the extraction (Accepted decisions vs Provisional addendum vs final distributed positions) and applied correctly — Addendum B is ratified at responsibility grade precisely because it is Provisional at data-model grade. One implicit anchor found (Determination 5 routing; see Q-04).

## 5. Risk Assessment

The ADR's self-identified risks are the right ones. One additional risk worth recording for downstream awareness: the field table's "Refined By" attributions create an implicit contract with CAND-0118/0122/0126 scopes; if those ADRs' final scopes differ from the extraction register's summaries, the attributions (not the structure) would need a lightweight amendment. This is a bookkeeping risk, not an architectural one.

## 6. Missing Alternatives Assessment

No material option is missing. *Registry-side assertion shadowing* (interpretations held as registry-side copies rather than out-of-band linkage) is the only conceivable additional variant, and it is subsumed by Option 2's rejection — it is perspective duplication with different storage, failing for the same reasons.

## 7. Reproducibility Assessment (DR-01)

**PASS.** A competent architect working from the ADR and its cited evidence would reconstruct the same decision: F1-D3 fixes atomicity, F:2.6/F:2.13A fix canonicality, F:10.4 fixes self-containment, and the extraction's boundary resolution (ECOS-F-02 §2.2/§2.6) fixes the split from fact-status governance. No oral knowledge required.

## 8. Anti-Pattern Register

| # | Anti-Pattern | Found? | Location / Note |
|---|---|---|---|
| AP-01 | Solution Looking For Problem | **Not found** | Problem Statement is concrete and bounded |
| AP-02 | Single Option ADR | **Not found** | Five options, four rejected with cause |
| AP-03 | No Trade-Off Analysis | **Not found** | Each rejection names what is lost |
| AP-04 | Benefits Only | **Not found** | Costs, trade-offs, risks all present |
| AP-05 | Appeal To Authority | **Not found** | ADR-0115 is cited as evidence, not authority |
| AP-06 | Architectural Vagueness | **Not found** | All fields have responsibilities and owners |
| AP-07 | No Consequence Analysis | **Not found** | Complete consequences section |
| AP-08 | Missing Evidence | **Not found** | One implicit anchor noted (Q-04), not a missing-evidence failure |
| AP-09 | No Revisit Guidance | **Not found** | Amendment path stated; refined-by contracts explicit |
| AP-10 | Governance As Justification | **Not found** | No Fugue/process reasoning in the argument |

## 9. Findings Register

| # | Severity | Location | Issue | Recommendation |
|---|---|---|---|---|
| F-1 | Minor | Determination 5, final paragraph | The routing of support-as-traversable-structure to Relationships is a boundary ruling whose nearest anchor (F3-D3) is not cited at the point of ruling; F:1 §13 alone does not settle it | Add an explicit citation of F3-D3 (content ingestion produces both Knowledge and Relationship Assertions) or mark the sentence as an explicit boundary ruling deferred to CAND-0119 |
| F-2 | Minor | Determination 3, Canonical Confidence row | "Refined By: CAND-0118 (confidence semantics)" attributes confidence semantics to CAND-0118; the register's CAND-0118 scope summary names fact status and behaviour profiles, not confidence semantics explicitly | At CAND-0118 authoring, confirm or re-attribute confidence semantics (candidates: CAND-0118 per F:2.5 confidence discussion, or CAND-0122 for perspective confidence); a one-row amendment if needed |
| F-3 | Observation | Determination 3, structural notes | Ratifying Addendum B at "responsibility grade" rather than "data-model grade" is a deliberate softening consistent with its Provisional marker | No action; the field-creep risk mitigation already requires amendment for field-set changes |
| F-4 | Observation | Determination 3, Referenced By Engrams note | Dropping the F:2.5 draft field is well-anchored (F:10.4 final position) and correctly records supersession | No action |
| F-5 | Observation | Determination 5 | "Evidence is Knowledge" is applied without drifting into evidence-hierarchy or status mechanics | No action |

No Critical or Major findings.

## 10. Remediation Actions

**Required Actions:** None. The ADR is fit for determination as authored.

**Recommended Actions:**
- R-1 (F-1): when the candidate is next touched (any revision or pre-promotion pass), anchor Determination 5's boundary ruling to F3-D3 or mark it explicitly as a ruling deferred to CAND-0119. *Disposition rationale:* traceability completeness on a root-adjacent record; one sentence.
- R-2 (F-2): resolve the confidence-semantics attribution during CAND-0118 authoring; amend this ADR's table row only if the attribution proves wrong. *Disposition rationale:* the question cannot be settled until CAND-0118's scope is authored; recording it now prevents silent drift.

**Optional Improvements:**
- O-1: add one sentence to Non-Goals stating explicitly that adding or removing structural fields requires amendment of this ADR (currently implied by the field-creep mitigation).

## 11. Overall Determination

**49/50 — PASS (Strong ADR). DR-01: PASS. No Critical or Major findings.**

**Readiness Recommendation: Ready For Determination** — suitable input for `adr-determine`. The two Minor findings are traceability/bookkeeping items; neither requires re-drafting, re-analysis or boundary rework.

---

*Quality-review sidecar per CM-3/DN-3, retained beside the candidate. The candidate ADR was not modified by this review.*
